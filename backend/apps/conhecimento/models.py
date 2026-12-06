"""Conhecimento: artigos, vídeos e áreas de investigação."""

from __future__ import annotations

import math
import re
from typing import Any
from urllib.parse import urlparse

from django.core.exceptions import ValidationError
from django.db import models
from simple_history.models import HistoricalRecords

from apps.nucleo.icones import ESCOLHAS_ICONE, validar_icone
from apps.nucleo.models import Carimbado, Publicavel, SlugUnicoMixin, TextoInstitucionalMixin

PALAVRAS_POR_MINUTO = 200
DOMINIOS_YOUTUBE = frozenset({"youtube.com", "www.youtube.com", "m.youtube.com", "youtu.be"})


def calcular_tempo_leitura(texto: str) -> int:
    palavras = len(re.findall(r"\w+", texto or ""))
    return max(1, math.ceil(palavras / PALAVRAS_POR_MINUTO))


class Categoria(SlugUnicoMixin, models.Model):
    nome = models.CharField(max_length=60, unique=True)
    slug = models.SlugField(max_length=80, unique=True, blank=True)

    class Meta:
        ordering = ["nome"]
        verbose_name = "categoria"
        verbose_name_plural = "categorias"

    def __str__(self) -> str:
        return self.nome


class Artigo(SlugUnicoMixin, Publicavel):
    CAMPO_ORIGEM_SLUG = "titulo"

    titulo = models.CharField("título", max_length=140)
    slug = models.SlugField(max_length=80, unique=True, blank=True)
    resumo = models.CharField(max_length=220)
    categoria = models.ForeignKey(Categoria, on_delete=models.PROTECT, related_name="artigos")
    autor = models.ForeignKey(
        "pessoas.Membro", on_delete=models.PROTECT, related_name="artigos", null=True, blank=True
    )
    corpo = models.TextField(help_text="Markdown.")
    capa = models.ImageField(
        upload_to="artigos/",
        blank=True,
        width_field="capa_largura",
        height_field="capa_altura",
    )
    capa_largura = models.PositiveIntegerField(null=True, blank=True, editable=False)
    capa_altura = models.PositiveIntegerField(null=True, blank=True, editable=False)
    capa_alt = models.CharField("texto alternativo da capa", max_length=160, blank=True)
    tempo_leitura = models.PositiveSmallIntegerField(
        "tempo de leitura (min)", default=1, editable=False
    )
    seo_descricao = models.CharField("descrição SEO", max_length=200, blank=True)

    history = HistoricalRecords()

    CAMPOS_TEXTO = ("titulo", "resumo", "corpo", "seo_descricao", "capa_alt")

    class Meta:
        ordering = ["-publicado_em", "-criado_em"]
        verbose_name = "artigo"
        verbose_name_plural = "artigos"

    def __str__(self) -> str:
        return self.titulo

    def save(self, *args: Any, **kwargs: Any) -> None:
        self.tempo_leitura = calcular_tempo_leitura(self.corpo)
        super().save(*args, **kwargs)

    def validar_publicacao(self) -> list[str]:
        erros: list[str] = []
        if not self.corpo.strip() or not self.resumo.strip():
            erros.append("Preencha o resumo e o corpo do artigo.")
        if self.autor is None or not self.autor.esta_publicado:
            erros.append("O artigo precisa de um autor publicado na equipa.")
        if self.capa and not self.capa_alt.strip():
            erros.append("Indique o texto alternativo da capa.")
        return erros


class Video(TextoInstitucionalMixin, Carimbado):
    titulo = models.CharField("título", max_length=140)
    url_youtube = models.URLField("URL do YouTube", unique=True)
    publicado_em = models.DateField("publicado em")
    destaque = models.BooleanField(default=False)

    history = HistoricalRecords()

    CAMPOS_TEXTO = ("titulo",)

    class Meta:
        ordering = ["-publicado_em"]
        verbose_name = "vídeo"
        verbose_name_plural = "vídeos"

    def __str__(self) -> str:
        return self.titulo

    def clean(self) -> None:
        super().clean()
        if urlparse(self.url_youtube).hostname not in DOMINIOS_YOUTUBE:
            raise ValidationError({"url_youtube": "Indique um endereço do YouTube."})


class AreaInvestigacao(TextoInstitucionalMixin, Carimbado):
    nome = models.CharField(max_length=80, unique=True)
    descricao = models.CharField("descrição", max_length=260)
    icone = models.CharField(
        "ícone", max_length=40, choices=ESCOLHAS_ICONE, validators=[validar_icone]
    )
    ordem = models.PositiveSmallIntegerField(default=0)
    activa = models.BooleanField(default=True)

    history = HistoricalRecords()

    CAMPOS_TEXTO = ("nome", "descricao")

    class Meta:
        ordering = ["ordem", "nome"]
        verbose_name = "área de investigação"
        verbose_name_plural = "áreas de investigação"

    def __str__(self) -> str:
        return self.nome
