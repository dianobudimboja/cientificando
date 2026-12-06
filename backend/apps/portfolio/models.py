"""Portfólio: projectos institucionais com fase oficial, marcos, links e parceiros."""

from __future__ import annotations

from datetime import date, timedelta
from typing import Any

from django.core.exceptions import ValidationError
from django.db import models
from django.utils import timezone
from simple_history.models import HistoricalRecords

from apps.institucional.models import AreaActuacao
from apps.nucleo.enums import (
    ESCALA_PIPELINE,
    FASES_COM_LINK_DE_UTILIZACAO,
    FASES_PUBLICAVEIS,
    TIPOS_LINK_DE_UTILIZACAO,
    AreaFuncional,
    EstadoMarco,
    Fase,
    TipoLink,
    TipoProjecto,
    Titularidade,
)
from apps.nucleo.icones import ESCOLHAS_ICONE, validar_icone
from apps.nucleo.models import Carimbado, Publicavel, SlugUnicoMixin, TextoInstitucionalMixin

# Decisão da Direcção (CLAUDE.md §4.6 e 00 §3): não entram no portefólio institucional.
NOMES_EXCLUIDOS_DO_PORTFOLIO = frozenset({"talvion", "lusona", "imbono", "cientificando ai"})
DIAS_SEM_ACTUALIZACAO = 180


class Tecnologia(models.Model):
    nome = models.CharField(max_length=60, unique=True)

    class Meta:
        ordering = ["nome"]
        verbose_name = "tecnologia"
        verbose_name_plural = "tecnologias"

    def __str__(self) -> str:
        return self.nome


class Parceiro(TextoInstitucionalMixin, Carimbado):
    nome = models.CharField(max_length=120, unique=True)
    url = models.URLField(blank=True)
    confirmado = models.BooleanField(
        default=False, help_text="Só parceiros confirmados por escrito aparecem no site."
    )

    history = HistoricalRecords()

    CAMPOS_TEXTO = ("nome",)

    class Meta:
        ordering = ["nome"]
        verbose_name = "parceiro"
        verbose_name_plural = "parceiros"

    def __str__(self) -> str:
        return self.nome


class Projecto(SlugUnicoMixin, Publicavel):
    slug = models.SlugField(max_length=80, unique=True, blank=True)
    nome = models.CharField(max_length=80)
    tipo = models.CharField(max_length=20, choices=TipoProjecto)
    institucional = models.BooleanField(
        default=False, help_text="Obrigatório para publicar (Documentação Oficial §6)."
    )
    area = models.ForeignKey(
        AreaActuacao, on_delete=models.PROTECT, related_name="projectos", verbose_name="área"
    )
    etiqueta = models.CharField(max_length=32, blank=True)
    resumo = models.CharField(max_length=180)
    fase = models.CharField(max_length=12, choices=Fase, default=Fase.IDEIA, db_index=True)
    fase_actualizada_em = models.DateField("fase actualizada em", null=True, blank=True)
    problema = models.TextField(max_length=800, blank=True)
    publico = models.CharField("público", max_length=200, blank=True)
    visao = models.TextField("visão", blank=True, help_text="Markdown.")
    sensivel = models.BooleanField(
        "domínio sensível", default=False, help_text="Saúde, finanças… exige aviso (§10)."
    )
    aviso_dominio_sensivel = models.TextField(
        "aviso de domínio sensível", max_length=400, blank=True
    )
    responsavel_area = models.CharField(
        "área responsável", max_length=12, choices=AreaFuncional, blank=True
    )
    titularidade = models.CharField(max_length=20, choices=Titularidade, blank=True)
    tecnologias = models.ManyToManyField(Tecnologia, blank=True, related_name="projectos")
    parceiros = models.ManyToManyField(
        Parceiro, through="ProjectoParceiro", blank=True, related_name="projectos"
    )
    logotipo = models.ImageField(
        upload_to="projectos/logotipos/",
        blank=True,
        width_field="logotipo_largura",
        height_field="logotipo_altura",
    )
    logotipo_largura = models.PositiveIntegerField(null=True, blank=True, editable=False)
    logotipo_altura = models.PositiveIntegerField(null=True, blank=True, editable=False)
    capa = models.ImageField(
        upload_to="projectos/capas/",
        blank=True,
        width_field="capa_largura",
        height_field="capa_altura",
        help_text="Opcional, 16:9.",
    )
    capa_largura = models.PositiveIntegerField(null=True, blank=True, editable=False)
    capa_altura = models.PositiveIntegerField(null=True, blank=True, editable=False)
    capa_alt = models.CharField("texto alternativo da capa", max_length=160, blank=True)
    destaque = models.BooleanField(
        default=False, help_text="Aparece no pipeline da página inicial."
    )
    seo_descricao = models.CharField("descrição SEO", max_length=200, blank=True)
    notas_internas = models.TextField(blank=True, help_text="Nunca publicado.")

    history = HistoricalRecords()

    CAMPOS_TEXTO = (
        "nome",
        "etiqueta",
        "resumo",
        "problema",
        "publico",
        "visao",
        "aviso_dominio_sensivel",
        "seo_descricao",
        "capa_alt",
    )

    class Meta:
        ordering = ["ordem", "nome"]
        verbose_name = "projecto"
        verbose_name_plural = "projectos"

    def __str__(self) -> str:
        return self.nome

    @property
    def fase_posicao(self) -> int | None:
        """Índice na escala de 7 posições do pipeline (0–6); None para suspenso/encerrado."""
        try:
            return ESCALA_PIPELINE.index(Fase(self.fase))
        except ValueError:
            return None

    @property
    def fase_desactualizada(self) -> bool:
        if not self.fase_actualizada_em:
            return True
        limite: date = timezone.localdate() - timedelta(days=DIAS_SEM_ACTUALIZACAO)
        return self.fase_actualizada_em < limite

    def clean(self) -> None:
        if self.nome and self.nome.strip().lower() in NOMES_EXCLUIDOS_DO_PORTFOLIO:
            raise ValidationError(
                {
                    "nome": "Este projecto não integra o portefólio institucional (decisão da Direcção)."  # noqa: E501
                }
            )
        super().clean()

    def validar_publicacao(self) -> list[str]:
        erros: list[str] = []
        if not self.institucional:
            erros.append(
                "Só projectos institucionais podem ser publicados (Documentação Oficial §6)."
            )
        if self.fase not in FASES_PUBLICAVEIS:
            erros.append(f"A fase «{Fase(self.fase).label}» não é publicável.")
        if not (
            self.problema.strip()
            and self.publico.strip()
            and self.resumo.strip()
            and self.fase_actualizada_em
        ):
            erros.append("Preencha o problema, o público e a data da fase.")
        if self.sensivel and not self.aviso_dominio_sensivel.strip():
            erros.append("Projectos em domínios sensíveis exigem aviso (§10).")
        if (
            self.pk
            and self.fase not in FASES_COM_LINK_DE_UTILIZACAO
            and self.links.filter(tipo__in=TIPOS_LINK_DE_UTILIZACAO).exists()
        ):
            erros.append("Só projectos em piloto ou produção podem ter link de utilização.")
        return erros


class ProjectoParceiro(models.Model):
    projecto = models.ForeignKey(Projecto, on_delete=models.CASCADE)
    parceiro = models.ForeignKey(Parceiro, on_delete=models.PROTECT)
    ordem = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["ordem"]
        constraints = [
            models.UniqueConstraint(fields=["projecto", "parceiro"], name="projecto_parceiro_unico")
        ]
        verbose_name = "parceiro do projecto"
        verbose_name_plural = "parceiros do projecto"

    def __str__(self) -> str:
        return f"{self.projecto} · {self.parceiro}"


class PilarVisao(TextoInstitucionalMixin, models.Model):
    projecto = models.ForeignKey(Projecto, on_delete=models.CASCADE, related_name="pilares_visao")
    titulo = models.CharField("título", max_length=60)
    descricao = models.CharField("descrição", max_length=160)
    icone = models.CharField(
        "ícone", max_length=40, choices=ESCOLHAS_ICONE, validators=[validar_icone]
    )
    ordem = models.PositiveSmallIntegerField(default=0)

    CAMPOS_TEXTO = ("titulo", "descricao")

    class Meta:
        ordering = ["ordem", "id"]
        verbose_name = "pilar da visão"
        verbose_name_plural = "pilares da visão"

    def __str__(self) -> str:
        return self.titulo


class Marco(TextoInstitucionalMixin, models.Model):
    projecto = models.ForeignKey(Projecto, on_delete=models.CASCADE, related_name="marcos")
    titulo = models.CharField("título", max_length=120)
    estado = models.CharField(max_length=10, choices=EstadoMarco, default=EstadoMarco.PREVISTO)
    data = models.DateField(null=True, blank=True)
    evidencia_url = models.URLField("URL da evidência", blank=True)
    ordem = models.PositiveSmallIntegerField(default=0)

    CAMPOS_TEXTO = ("titulo",)

    class Meta:
        ordering = ["ordem", "data", "id"]
        verbose_name = "marco"
        verbose_name_plural = "marcos"

    def __str__(self) -> str:
        return self.titulo

    def clean(self) -> None:
        super().clean()
        if self.estado == EstadoMarco.CONCLUIDO and not self.data:
            raise ValidationError({"data": "Um marco concluído exige data."})


class LinkPublico(models.Model):
    projecto = models.ForeignKey(Projecto, on_delete=models.CASCADE, related_name="links")
    rotulo = models.CharField("rótulo", max_length=60)
    url = models.URLField()
    tipo = models.CharField(max_length=12, choices=TipoLink)
    ordem = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["ordem", "id"]
        verbose_name = "link público"
        verbose_name_plural = "links públicos"

    def __str__(self) -> str:
        return self.rotulo

    def clean(self) -> None:
        super().clean()
        projecto: Any = getattr(self, "projecto", None)
        if (
            projecto is not None
            and self.tipo in TIPOS_LINK_DE_UTILIZACAO
            and projecto.fase not in FASES_COM_LINK_DE_UTILIZACAO
        ):
            raise ValidationError(
                {"tipo": "Só projectos em piloto ou produção podem ter link de utilização."}
            )
