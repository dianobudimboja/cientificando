"""Participações em programas, com papel oficial e evidência (§6, §12, §13)."""

from __future__ import annotations

from django.db import models
from simple_history.models import HistoricalRecords

from apps.nucleo.enums import (
    ORDEM_PAPEIS,
    PAPEIS_COM_EVIDENCIA,
    PAPEIS_PUBLICAVEIS,
    Papel,
    QuemParticipa,
)
from apps.nucleo.models import Carimbado, Publicavel, TextoInstitucionalMixin


class Programa(TextoInstitucionalMixin, Carimbado):
    nome_oficial = models.CharField("nome oficial", max_length=120, unique=True)
    organizador = models.CharField(max_length=120, blank=True)
    url = models.URLField(blank=True)

    history = HistoricalRecords()

    CAMPOS_TEXTO = ("nome_oficial", "organizador")

    class Meta:
        ordering = ["nome_oficial"]
        verbose_name = "programa"
        verbose_name_plural = "programas"

    def __str__(self) -> str:
        return self.nome_oficial


class Participacao(Publicavel):
    chave = models.SlugField(
        max_length=80, unique=True, help_text="Identificador estável (usado na carga de dados)."
    )
    programa = models.ForeignKey(Programa, on_delete=models.PROTECT, related_name="participacoes")
    edicao = models.CharField("edição", max_length=60, blank=True)
    data = models.DateField(null=True, blank=True)
    papel = models.CharField(max_length=14, choices=Papel)
    quem = models.CharField(max_length=12, choices=QuemParticipa, default=QuemParticipa.ORGANIZACAO)
    membros = models.ManyToManyField("pessoas.Membro", blank=True, related_name="participacoes")
    projecto = models.ForeignKey(
        "portfolio.Projecto",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="participacoes",
    )
    categoria = models.CharField(max_length=120, blank=True)
    evidencia_url = models.URLField("URL da evidência", blank=True)
    evidencia_ficheiro = models.FileField(
        "ficheiro de evidência",
        upload_to="evidencias/",
        blank=True,
        help_text="Privado: nunca exposto na API.",
    )
    nota = models.CharField(max_length=200, blank=True, help_text="Texto público curto.")
    notas_internas = models.TextField(blank=True, help_text="Nunca publicado.")

    history = HistoricalRecords()

    CAMPOS_TEXTO = ("edicao", "categoria", "nota")

    class Meta:
        ordering = ["-data", "ordem", "programa__nome_oficial"]
        verbose_name = "participação"
        verbose_name_plural = "participações"

    def __str__(self) -> str:
        edicao = f" ({self.edicao})" if self.edicao else ""
        return f"{self.programa}{edicao} · {self.get_papel_display()}"

    @property
    def peso(self) -> int:
        return ORDEM_PAPEIS.index(Papel(self.papel))

    @property
    def tem_evidencia(self) -> bool:
        return bool(self.evidencia_url or self.evidencia_ficheiro)

    def validar_publicacao(self) -> list[str]:
        erros: list[str] = []
        if self.papel not in PAPEIS_PUBLICAVEIS:
            erros.append("Registo e candidatura não são publicáveis como resultado.")
        if self.papel in PAPEIS_COM_EVIDENCIA and not self.tem_evidencia:
            erros.append("Finalista, seleccionado e vencedor exigem evidência (§6).")
        if self.papel == Papel.VENCEDOR and not self.categoria.strip():
            erros.append("Indique a categoria em que a participação foi vencedora.")
        return erros
