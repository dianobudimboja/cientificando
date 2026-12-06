"""Modelos abstractos comuns: carimbo temporal, fluxo editorial e slugs."""

from __future__ import annotations

from typing import Any, ClassVar, Self

from django.core.exceptions import ValidationError
from django.db import models
from django.utils import timezone
from django.utils.text import slugify

from .enums import EstadoEditorial
from .validators import mensagem_termo, termos_proibidos


class Carimbado(models.Model):
    criado_em = models.DateTimeField("criado em", auto_now_add=True)
    actualizado_em = models.DateTimeField("actualizado em", auto_now=True)

    class Meta:
        abstract = True


class PublicavelQuerySet(models.QuerySet[Any]):
    def publicados(self) -> Self:
        return self.filter(estado_editorial=EstadoEditorial.PUBLICADO)


def erros_de_texto(instancia: models.Model, campos: tuple[str, ...]) -> list[str]:
    """Aplica `validar_texto_institucional` aos campos indicados (texto ou lista de textos)."""
    erros: list[str] = []
    for campo in campos:
        valor = getattr(instancia, campo, "")
        textos = valor if isinstance(valor, list | tuple) else [valor]
        for texto in textos:
            for rotulo in termos_proibidos(str(texto or "")):
                mensagem = mensagem_termo(rotulo)
                if mensagem not in erros:
                    erros.append(mensagem)
    return erros


class Publicavel(Carimbado):
    """Conteúdo com fluxo editorial: rascunho → em revisão → publicado → arquivado.

    As regras de publicação (04 §5) correm em `clean()` quando o estado é "publicado":
    o admin mostra o erro e não grava; o comando de carga despublica com aviso.
    """

    estado_editorial = models.CharField(
        "estado editorial",
        max_length=12,
        choices=EstadoEditorial,
        default=EstadoEditorial.RASCUNHO,
        db_index=True,
    )
    publicado_em = models.DateTimeField("publicado em", null=True, blank=True)
    ordem = models.PositiveSmallIntegerField("ordem", default=0)

    objects = PublicavelQuerySet.as_manager()

    # Campos de texto público sujeitos a `validar_texto_institucional`.
    CAMPOS_TEXTO: ClassVar[tuple[str, ...]] = ()

    class Meta:
        abstract = True

    def save(self, *args: Any, **kwargs: Any) -> None:
        if self.esta_publicado and self.publicado_em is None:
            self.publicado_em = timezone.now()
        super().save(*args, **kwargs)

    @property
    def esta_publicado(self) -> bool:
        return self.estado_editorial == EstadoEditorial.PUBLICADO

    def validar_publicacao(self) -> list[str]:
        """Regras próprias de cada modelo. Devolve mensagens de erro em PT-PT."""
        return []

    def erros_de_publicacao(self) -> list[str]:
        erros = list(self.validar_publicacao())
        for mensagem in erros_de_texto(self, self.CAMPOS_TEXTO):
            if mensagem not in erros:
                erros.append(mensagem)
        return erros

    def clean(self) -> None:
        super().clean()
        if self.esta_publicado:
            erros = self.erros_de_publicacao()
            if erros:
                raise ValidationError(erros)


class TextoInstitucionalMixin:
    """Para modelos sem fluxo editorial: valida sempre os textos públicos no `clean()`."""

    CAMPOS_TEXTO: ClassVar[tuple[str, ...]] = ()

    def clean(self) -> None:
        super().clean()  # type: ignore[misc]
        erros = erros_de_texto(self, self.CAMPOS_TEXTO)  # type: ignore[arg-type]
        if erros:
            raise ValidationError(erros)


def slug_unico(instancia: models.Model, origem: str, campo: str = "slug", maximo: int = 80) -> str:
    """Gera um slug sem acentos e único no modelo (sufixos -2, -3…)."""
    base = slugify(origem)[:maximo].strip("-") or "item"
    modelo = type(instancia)
    candidato = base
    n = 2
    qs = modelo._default_manager.all()
    if instancia.pk:
        qs = qs.exclude(pk=instancia.pk)
    while qs.filter(**{campo: candidato}).exists():
        sufixo = f"-{n}"
        candidato = f"{base[: maximo - len(sufixo)]}{sufixo}"
        n += 1
    return candidato


class SlugUnicoMixin:
    """Preenche `slug` a partir de `CAMPO_ORIGEM_SLUG` quando estiver vazio."""

    CAMPO_ORIGEM_SLUG: ClassVar[str] = "nome"

    def save(self, *args: Any, **kwargs: Any) -> None:
        if not getattr(self, "slug", ""):
            origem = str(getattr(self, self.CAMPO_ORIGEM_SLUG, ""))
            self.slug = slug_unico(self, origem)  # type: ignore[arg-type]
        super().save(*args, **kwargs)  # type: ignore[misc]
