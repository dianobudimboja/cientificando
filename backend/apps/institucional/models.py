"""Conteúdo institucional: organização, canais, áreas, princípios, método, padrões, legais."""

from __future__ import annotations

import re
from typing import Any, ClassVar

from django.core.exceptions import ValidationError
from django.core.validators import MaxValueValidator, MinValueValidator, RegexValidator
from django.db import models
from simple_history.models import HistoricalRecords

from apps.nucleo.enums import FaseMetodo, TipoCanal
from apps.nucleo.icones import ESCOLHAS_ICONE, validar_icone
from apps.nucleo.models import Carimbado, Publicavel, SlugUnicoMixin, TextoInstitucionalMixin


def validar_lista_de_textos(valor: Any, maximo: int, nome: str) -> None:
    if not isinstance(valor, list) or not all(isinstance(v, str) and v.strip() for v in valor):
        raise ValidationError(f"«{nome}» tem de ser uma lista de textos não vazios.")
    if len(valor) > maximo:
        raise ValidationError(f"«{nome}» aceita no máximo {maximo} itens.")


class Organizacao(TextoInstitucionalMixin, Carimbado):
    """Registo único (singleton) com a identidade e os contactos públicos."""

    nome = models.CharField(max_length=80, default="Cientificando")
    declaracao_identidade = models.TextField("declaração de identidade", max_length=400)
    proposito = models.TextField("propósito", max_length=400)
    visao = models.TextField("visão", max_length=400)
    missao = models.TextField("missão", max_length=400)
    missao_na_pratica = models.JSONField(
        "missão na prática", default=list, blank=True, help_text="Lista de frases curtas (até 8)."
    )
    proposta_valor = models.TextField("proposta de valor", max_length=300)
    assinatura_institucional = models.CharField(max_length=80)
    assinatura_proposito = models.CharField("assinatura de propósito", max_length=80)
    localizacao = models.CharField("localização", max_length=80)
    email_publico = models.EmailField("e-mail público")
    whatsapp_numero = models.CharField(
        "número de WhatsApp",
        max_length=20,
        blank=True,
        validators=[RegexValidator(r"^\+\d{8,15}$", "Use o formato internacional: +244…")],
    )
    whatsapp_confirmado = models.BooleanField("WhatsApp confirmado", default=False)
    tempo_resposta = models.CharField("tempo de resposta", max_length=60, blank=True)
    google_verificacao = models.CharField("verificação Google", max_length=80, blank=True)

    history = HistoricalRecords()

    CAMPOS_TEXTO = (
        "nome",
        "declaracao_identidade",
        "proposito",
        "visao",
        "missao",
        "missao_na_pratica",
        "proposta_valor",
        "assinatura_institucional",
        "assinatura_proposito",
        "localizacao",
        "tempo_resposta",
    )

    class Meta:
        verbose_name = "organização"
        verbose_name_plural = "organização"

    def __str__(self) -> str:
        return self.nome

    def save(self, *args: Any, **kwargs: Any) -> None:
        # Registo único: grava sempre na linha 1 (cria ou actualiza).
        self.pk = 1
        kwargs.pop("force_insert", None)
        existente = type(self).objects.filter(pk=1).values_list("criado_em", flat=True).first()
        self._state.adding = existente is None
        if existente is not None and not self.criado_em:
            self.criado_em = existente
        super().save(*args, **kwargs)

    def clean(self) -> None:
        super().clean()
        validar_lista_de_textos(self.missao_na_pratica, 8, "Missão na prática")

    @classmethod
    def obter(cls) -> Organizacao | None:
        return cls.objects.filter(pk=1).first()

    @property
    def whatsapp_url(self) -> str | None:
        if not (self.whatsapp_confirmado and self.whatsapp_numero):
            return None
        return "https://wa.me/" + re.sub(r"\D", "", self.whatsapp_numero)


class Canal(Carimbado):
    """Rede ou canal público. Só os confirmados aparecem no site (§13)."""

    tipo = models.CharField(max_length=12, choices=TipoCanal, unique=True)
    url = models.URLField(blank=True)
    identificador = models.CharField(max_length=60, blank=True, help_text="Ex.: @cientificando17")
    confirmado = models.BooleanField(default=False)
    ordem = models.PositiveSmallIntegerField(default=0)

    history = HistoricalRecords()

    class Meta:
        ordering = ["ordem", "tipo"]
        verbose_name = "canal"
        verbose_name_plural = "canais"

    def __str__(self) -> str:
        return self.get_tipo_display()

    def clean(self) -> None:
        super().clean()
        if self.confirmado and not self.url:
            raise ValidationError({"url": "Um canal confirmado tem de ter URL."})


class AreaActuacao(SlugUnicoMixin, Publicavel):
    """Área de actuação (§5). As que têm página própria aparecem em /solucoes/<slug>/."""

    slug = models.SlugField(max_length=80, unique=True, blank=True)
    nome = models.CharField(max_length=80)
    icone = models.CharField(
        "ícone", max_length=40, choices=ESCOLHAS_ICONE, validators=[validar_icone]
    )
    resumo = models.CharField(max_length=220)
    descricao = models.TextField("descrição", blank=True, help_text="Markdown.")
    entregaveis = models.JSONField(
        "entregáveis", default=list, blank=True, help_text="Lista de até 6 entregáveis."
    )
    pagina_propria = models.BooleanField(
        "página própria",
        default=True,
        help_text="Sem página própria, liga para outra secção (ex.: Divulgação → Conhecimento).",
    )
    seo_descricao = models.CharField("descrição SEO", max_length=200, blank=True)

    history = HistoricalRecords()

    CAMPOS_TEXTO = ("nome", "resumo", "descricao", "entregaveis", "seo_descricao")

    class Meta:
        ordering = ["ordem", "nome"]
        verbose_name = "área de actuação"
        verbose_name_plural = "áreas de actuação"

    def __str__(self) -> str:
        return self.nome

    def clean(self) -> None:
        validar_lista_de_textos(self.entregaveis, 6, "Entregáveis")
        super().clean()

    def validar_publicacao(self) -> list[str]:
        erros = []
        if not self.resumo.strip():
            erros.append("Preencha o resumo da área.")
        return erros


class Principio(TextoInstitucionalMixin, Carimbado):
    """Os nove princípios (§3)."""

    nome = models.CharField(max_length=60, unique=True)
    descricao = models.CharField("descrição", max_length=220)
    icone = models.CharField(
        "ícone", max_length=40, choices=ESCOLHAS_ICONE, validators=[validar_icone]
    )
    ordem = models.PositiveSmallIntegerField(default=0)

    history = HistoricalRecords()

    CAMPOS_TEXTO = ("nome", "descricao")

    class Meta:
        ordering = ["ordem"]
        verbose_name = "princípio"
        verbose_name_plural = "princípios"

    def __str__(self) -> str:
        return self.nome


class PassoMetodo(TextoInstitucionalMixin, Carimbado):
    """Os oito passos do ciclo de execução (§9)."""

    numero = models.PositiveSmallIntegerField(
        "número", unique=True, validators=[MinValueValidator(1), MaxValueValidator(8)]
    )
    fase = models.CharField(max_length=12, choices=FaseMetodo)
    nome = models.CharField(max_length=40)
    descricao = models.CharField("descrição", max_length=220)

    history = HistoricalRecords()

    CAMPOS_TEXTO = ("nome", "descricao")

    class Meta:
        ordering = ["numero"]
        verbose_name = "passo do método"
        verbose_name_plural = "método (8 passos)"

    def __str__(self) -> str:
        return f"{self.numero:02d} · {self.nome}"


class PadraoEngenharia(TextoInstitucionalMixin, Carimbado):
    """Os cinco padrões de engenharia (§10)."""

    nome = models.CharField(max_length=40, unique=True)
    descricao = models.CharField("descrição", max_length=220)
    icone = models.CharField(
        "ícone", max_length=40, choices=ESCOLHAS_ICONE, validators=[validar_icone]
    )
    ordem = models.PositiveSmallIntegerField(default=0)

    history = HistoricalRecords()

    CAMPOS_TEXTO = ("nome", "descricao")

    class Meta:
        ordering = ["ordem"]
        verbose_name = "padrão de engenharia"
        verbose_name_plural = "padrões de engenharia"

    def __str__(self) -> str:
        return self.nome


class AreaColaboracao(TextoInstitucionalMixin, Carimbado):
    """Áreas onde a organização procura apoio (página Colaborar, 08 §10)."""

    nome = models.CharField(max_length=80)
    descricao = models.CharField("descrição", max_length=220, blank=True)
    activa = models.BooleanField(default=True)
    ordem = models.PositiveSmallIntegerField(default=0)

    history = HistoricalRecords()

    CAMPOS_TEXTO = ("nome", "descricao")

    class Meta:
        ordering = ["ordem", "nome"]
        verbose_name = "área de colaboração"
        verbose_name_plural = "áreas de colaboração"

    def __str__(self) -> str:
        return self.nome


class PaginaLegal(Publicavel):
    """Privacidade e Termos. Validar com um jurista antes de publicar (§15)."""

    class Slug(models.TextChoices):
        PRIVACIDADE = "privacidade", "Privacidade"
        TERMOS = "termos", "Termos"

    slug = models.SlugField(max_length=20, unique=True, choices=Slug)
    titulo = models.CharField("título", max_length=120)
    conteudo = models.TextField("conteúdo", help_text="Markdown.")
    actualizada_em = models.DateField("actualizada em")
    validada_por_jurista = models.BooleanField("validada por jurista", default=False)

    history = HistoricalRecords()

    CAMPOS_TEXTO: ClassVar[tuple[str, ...]] = ("titulo", "conteudo")

    class Meta:
        ordering = ["slug"]
        verbose_name = "página legal"
        verbose_name_plural = "páginas legais"

    def __str__(self) -> str:
        return self.titulo

    def validar_publicacao(self) -> list[str]:
        if not self.validada_por_jurista:
            return ["As páginas legais só se publicam depois de validadas por um jurista (§15)."]
        return []
