"""Pedidos de contacto: mini-CRM com estados. O IP nunca é guardado em claro."""

from __future__ import annotations

import hashlib

from django.conf import settings
from django.db import models
from simple_history.models import HistoricalRecords

from apps.nucleo.enums import EstadoPedido, TipoPedido


def hash_ip(ip: str) -> str:
    """SHA-256 do IP com sal (CONTACTO_IP_SAL)."""
    if not ip:
        return ""
    return hashlib.sha256(f"{settings.CONTACTO_IP_SAL}:{ip}".encode()).hexdigest()


class PedidoContacto(models.Model):
    nome = models.CharField(max_length=150)
    email = models.EmailField("e-mail")
    organizacao = models.CharField("organização", max_length=150, blank=True)
    tipo = models.CharField(max_length=20, choices=TipoPedido, default=TipoPedido.OUTRO)
    mensagem = models.TextField(max_length=5000)
    consentimento = models.BooleanField()
    estado = models.CharField(
        max_length=12, choices=EstadoPedido, default=EstadoPedido.NOVO, db_index=True
    )
    notas_internas = models.TextField(blank=True)
    atribuido_a = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="pedidos_atribuidos",
        verbose_name="atribuído a",
    )
    ip_hash = models.CharField("hash do IP", max_length=64, blank=True, editable=False)
    user_agent = models.CharField(max_length=255, blank=True, editable=False)
    criado_em = models.DateTimeField("recebido em", auto_now_add=True, db_index=True)
    actualizado_em = models.DateTimeField(auto_now=True)

    history = HistoricalRecords(excluded_fields=["mensagem", "email", "nome", "organizacao"])

    class Meta:
        ordering = ["-criado_em"]
        verbose_name = "pedido de contacto"
        verbose_name_plural = "pedidos de contacto"

    def __str__(self) -> str:
        return f"{self.nome} · {self.get_tipo_display()}"
