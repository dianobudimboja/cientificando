"""Fluxo editorial: submeter, publicar e arquivar, com permissões e histórico (03 §4)."""

from __future__ import annotations

from typing import Any

from django.core.exceptions import PermissionDenied
from django.db import transaction
from django.utils import timezone

from apps.nucleo.admin_site import GRUPO_DIRECCAO, GRUPO_EDITORES
from apps.nucleo.enums import EstadoEditorial
from apps.nucleo.models import Publicavel


def pertence(utilizador: Any, grupo: str) -> bool:
    return bool(
        utilizador is not None
        and utilizador.is_authenticated
        and utilizador.groups.filter(name=grupo).exists()
    )


def pode_publicar(utilizador: Any) -> bool:
    """Só a Direcção (ou um superutilizador) publica e arquiva."""
    return bool(utilizador is not None and utilizador.is_superuser) or pertence(
        utilizador, GRUPO_DIRECCAO
    )


def pode_editar(utilizador: Any) -> bool:
    return pode_publicar(utilizador) or pertence(utilizador, GRUPO_EDITORES)


def _gravar(obj: Publicavel, utilizador: Any, motivo: str) -> Publicavel:
    obj._history_user = utilizador  # type: ignore[attr-defined]
    obj._change_reason = motivo  # type: ignore[attr-defined]
    obj.save()
    return obj


@transaction.atomic
def submeter_para_revisao(obj: Publicavel, utilizador: Any) -> Publicavel:
    if not pode_editar(utilizador):
        raise PermissionDenied("Sem permissão para submeter conteúdo.")
    if obj.estado_editorial == EstadoEditorial.PUBLICADO:
        return obj
    obj.estado_editorial = EstadoEditorial.REVISAO
    obj.full_clean()
    return _gravar(obj, utilizador, "Submetido para revisão")


@transaction.atomic
def publicar(obj: Publicavel, utilizador: Any) -> Publicavel:
    """Publica depois de correr todas as validações (full_clean). Só Direcção."""
    if not pode_publicar(utilizador):
        raise PermissionDenied("Só a Direcção pode publicar.")
    obj.estado_editorial = EstadoEditorial.PUBLICADO
    obj.full_clean()
    obj.publicado_em = obj.publicado_em or timezone.now()
    return _gravar(obj, utilizador, "Publicado")


@transaction.atomic
def arquivar(obj: Publicavel, utilizador: Any) -> Publicavel:
    if not pode_publicar(utilizador):
        raise PermissionDenied("Só a Direcção pode arquivar.")
    obj.estado_editorial = EstadoEditorial.ARQUIVADO
    return _gravar(obj, utilizador, "Arquivado")
