"""Sinais: qualquer alteração a conteúdo público agenda a revalidação do frontend."""

from __future__ import annotations

from typing import Any

from django.db.models.signals import m2m_changed, post_delete, post_save
from django.dispatch import receiver

from .revalidacao import agendar, tags_de


@receiver(post_save, dispatch_uid="revalidar_ao_gravar")
@receiver(post_delete, dispatch_uid="revalidar_ao_apagar")
def revalidar(sender: Any, instance: Any, **kwargs: Any) -> None:
    if kwargs.get("raw"):
        return
    agendar(tags_de(instance))


@receiver(m2m_changed, dispatch_uid="revalidar_relacoes")
def revalidar_relacoes(sender: Any, instance: Any, action: str, **kwargs: Any) -> None:
    if action in ("post_add", "post_remove", "post_clear"):
        agendar(tags_de(instance))
