"""Revalidação imediata do frontend (03 §5).

Em `post_save`/`post_delete` juntam-se as tags afectadas; depois do commit faz-se um único
`POST {FRONTEND_URL}/api/revalidate`. Timeout de 3 s; falhas são registadas e nunca
interrompem o admin.
"""

from __future__ import annotations

import logging
import threading
from collections.abc import Callable, Iterable
from typing import Any

import requests
from django.conf import settings
from django.db import connection, transaction

registo = logging.getLogger("apps.publicacao")


def _slug(tag: str) -> Callable[[Any], list[str]]:
    def tags(obj: Any) -> list[str]:
        slug = getattr(obj, "slug", "")
        return [f"{tag}:{slug}"] if slug else []

    return tags


def _do_projecto(obj: Any) -> list[str]:
    projecto = getattr(obj, "projecto", None)
    slug = getattr(projecto, "slug", "") if projecto is not None else ""
    return [f"projecto:{slug}"] if slug else []


# Modelo → (tags fixas, função que devolve tags dependentes da instância).
MAPA_TAGS: dict[str, tuple[tuple[str, ...], Callable[[Any], list[str]] | None]] = {
    "institucional.organizacao": (("organizacao",), None),
    "institucional.canal": (("organizacao",), None),
    "institucional.areaactuacao": (("areas", "projectos", "mapa-do-site"), _slug("area")),
    "institucional.principio": (("principios",), None),
    "institucional.passometodo": (("principios",), None),
    "institucional.padraoengenharia": (("principios",), None),
    "institucional.areacolaboracao": (("principios",), None),
    "institucional.paginalegal": (("paginas-legais", "mapa-do-site"), _slug("pagina-legal")),
    "portfolio.projecto": (("projectos", "areas", "mapa-do-site"), _slug("projecto")),
    "portfolio.pilarvisao": (("projectos",), _do_projecto),
    "portfolio.marco": (("projectos",), _do_projecto),
    "portfolio.linkpublico": (("projectos",), _do_projecto),
    "portfolio.projectoparceiro": (("projectos",), _do_projecto),
    "portfolio.parceiro": (("projectos",), None),
    "portfolio.tecnologia": (("projectos",), None),
    "pessoas.membro": (("membros", "artigos"), None),
    "participacoes.participacao": (("participacoes", "projectos", "areas"), _do_projecto),
    "participacoes.programa": (("participacoes", "projectos", "areas"), None),
    "conhecimento.artigo": (("artigos", "mapa-do-site"), _slug("artigo")),
    "conhecimento.categoria": (("artigos",), None),
    "conhecimento.video": (("videos",), None),
    "conhecimento.areainvestigacao": (("investigacao",), None),
}

_local = threading.local()


def tags_de(obj: Any) -> list[str]:
    """Tags a revalidar quando `obj` muda (lista vazia se o modelo não é público)."""
    entrada = MAPA_TAGS.get(obj._meta.label_lower)
    if entrada is None:
        return []
    fixas, dinamicas = entrada
    tags = list(fixas)
    if dinamicas is not None:
        tags += dinamicas(obj)
    return tags


def enviar(tags: Iterable[str]) -> bool:
    """Faz o POST ao frontend. Devolve True se o frontend aceitou; nunca levanta excepção."""
    lista = sorted(set(tags))
    url, segredo = settings.FRONTEND_URL, settings.REVALIDATE_SECRET
    if not lista or not url or not segredo:
        return False
    try:
        resposta = requests.post(
            f"{url}/api/revalidate",
            json={"tags": lista},
            headers={"x-revalidate-secret": segredo},
            timeout=settings.REVALIDACAO_TIMEOUT,
        )
    except requests.RequestException as erro:
        registo.warning("Revalidação falhou (%s): %s", ", ".join(lista), erro)
        return False
    if resposta.status_code >= 400:
        registo.warning(
            "Revalidação recusada (%s): HTTP %s", ", ".join(lista), resposta.status_code
        )
        return False
    registo.info("Revalidação enviada: %s", ", ".join(lista))
    return True


def _enviar_pendentes() -> None:
    pendentes: set[str] = getattr(_local, "pendentes", set())
    _local.pendentes = None
    enviar(pendentes)


def _agendado() -> bool:
    return any(entrada[1] is _enviar_pendentes for entrada in connection.run_on_commit)


def agendar(tags: Iterable[str]) -> None:
    """Junta as tags e envia uma única vez depois do commit da transacção."""
    if not settings.REVALIDACAO_ACTIVA:
        return
    novas = set(tags)
    if not novas:
        return
    pendentes: set[str] | None = getattr(_local, "pendentes", None)
    if pendentes is not None and not _agendado():
        pendentes = None  # a transacção anterior foi revertida: o callback perdeu-se
    if pendentes is None:
        _local.pendentes = novas
        transaction.on_commit(_enviar_pendentes)
    else:
        pendentes |= novas
