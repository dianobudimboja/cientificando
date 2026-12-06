"""Equipa: membros por área funcional e contributo. Não existe o campo "cargo" (§7)."""

from __future__ import annotations

from django.core.exceptions import ValidationError
from django.db import models
from django.db.models import Q
from simple_history.models import HistoricalRecords

from apps.nucleo.enums import AreaFuncional
from apps.nucleo.models import Publicavel, SlugUnicoMixin


class Membro(SlugUnicoMixin, Publicavel):
    CAMPO_ORIGEM_SLUG = "nome_publico"

    nome_publico = models.CharField("nome público", max_length=80)
    slug = models.SlugField(max_length=80, unique=True, blank=True)
    fundador = models.BooleanField(
        default=False, help_text="Único título usado no site. Só pode existir um fundador."
    )
    areas = models.JSONField(
        "áreas funcionais",
        default=list,
        help_text="1 ou 2 áreas funcionais (Documentação Oficial §7).",
    )
    contributo = models.CharField(max_length=220)
    funcao_validada = models.BooleanField("função validada", default=False)
    autoriza_foto = models.BooleanField("autoriza a publicação da foto", default=False)
    autorizacao_registada_em = models.DateField("autorização registada em", null=True, blank=True)
    foto = models.ImageField(
        upload_to="equipa/",
        blank=True,
        width_field="foto_largura",
        height_field="foto_altura",
        help_text="Retrato 4:5, fundo neutro, sem filtros.",
    )
    foto_largura = models.PositiveIntegerField(null=True, blank=True, editable=False)
    foto_altura = models.PositiveIntegerField(null=True, blank=True, editable=False)
    linkedin_url = models.URLField("LinkedIn", blank=True)
    github_url = models.URLField("GitHub", blank=True)
    notas_internas = models.TextField(blank=True, help_text="Nunca publicado.")

    history = HistoricalRecords()

    CAMPOS_TEXTO = ("nome_publico", "contributo")

    class Meta:
        ordering = ["ordem", "nome_publico"]
        verbose_name = "membro"
        verbose_name_plural = "equipa"
        constraints = [
            models.UniqueConstraint(
                fields=["fundador"], condition=Q(fundador=True), name="fundador_unico"
            )
        ]

    def __str__(self) -> str:
        return self.nome_publico

    @property
    def iniciais(self) -> str:
        partes = [p for p in self.nome_publico.replace(".", " ").split() if p[:1].isupper()]
        if not partes:
            return self.nome_publico[:2].upper()
        return (partes[0][0] + (partes[-1][0] if len(partes) > 1 else "")).upper()

    @property
    def foto_publica(self) -> bool:
        return bool(self.foto) and self.autoriza_foto

    def clean(self) -> None:
        validos = set(AreaFuncional.values)
        if (
            not isinstance(self.areas, list)
            or not 1 <= len(self.areas) <= 2
            or any(a not in validos for a in self.areas)
            or len(set(self.areas)) != len(self.areas)
        ):
            raise ValidationError({"areas": "Indique 1 ou 2 áreas funcionais válidas (§7)."})
        if self.fundador:
            outro = Membro.objects.filter(fundador=True).exclude(pk=self.pk)
            if outro.exists():
                raise ValidationError({"fundador": "Já existe um membro marcado como fundador."})
        super().clean()

    def validar_publicacao(self) -> list[str]:
        erros: list[str] = []
        if not self.funcao_validada:
            erros.append("A função tem de ser validada internamente antes de publicar (§7).")
        if self.foto and not self.autoriza_foto:
            erros.append("Sem autorização registada, a foto não é publicada.")
        return erros
