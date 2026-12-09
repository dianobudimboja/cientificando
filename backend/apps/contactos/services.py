"""Serviços do contacto: verificação Turnstile e notificação por e-mail."""

from __future__ import annotations

import logging

import requests
from django.conf import settings
from django.core.mail import EmailMessage

from .models import PedidoContacto

registo = logging.getLogger("apps.contactos")


#: Mostrada ao visitante quando o Turnstile rejeita o token (expirado, repetido ou inválido).
MENSAGEM_TURNSTILE = (
    "A verificação anti-spam expirou ou falhou. Aguarde o novo visto e envie outra vez."
)


def verificar_turnstile(token: str, ip: str) -> bool:
    """Verifica o token no servidor da Cloudflare. Sem segredo configurado (só dev), aceita.

    Quando a Cloudflare rejeita o token, regista em WARNING os `error-codes` devolvidos
    (ex.: `timeout-or-duplicate`, `invalid-input-secret`). Nunca regista o token nem o segredo.
    """
    segredo = settings.TURNSTILE_SECRET_KEY
    if not segredo:
        registo.warning("Turnstile sem segredo configurado: verificação ignorada (apenas dev).")
        return True
    if not token:
        registo.warning("Turnstile: pedido sem token (o widget não chegou a validar).")
        return False
    try:
        resposta = requests.post(
            settings.TURNSTILE_VERIFY_URL,
            data={"secret": segredo, "response": token, "remoteip": ip},
            timeout=5,
        )
        dados = resposta.json()
    except (requests.RequestException, ValueError):
        registo.exception("Falha ao contactar o Turnstile")
        return False
    if dados.get("success"):
        return True
    codigos = dados.get("error-codes") or []
    registo.warning(
        "Turnstile rejeitou o token: %s",
        ", ".join(str(c) for c in codigos) if codigos else "sem error-codes",
        extra={"turnstile_error_codes": [str(c) for c in codigos]},
    )
    return False


def notificar_pedido(pedido_id: int) -> None:
    """Envia a notificação à equipa. Falhas são registadas; o pedido já está na BD."""
    pedido = PedidoContacto.objects.filter(pk=pedido_id).first()
    if pedido is None:
        return
    corpo = (
        f"Novo pedido de contacto ({pedido.get_tipo_display()})\n\n"
        f"Nome: {pedido.nome}\nE-mail: {pedido.email}\n"
        f"Organização: {pedido.organizacao or '—'}\n\n{pedido.mensagem}\n\n"
        "Trate este pedido no admin: /gestao/contactos/pedidocontacto/"
    )
    try:
        EmailMessage(
            subject=f"[Cientificando] Pedido de contacto — {pedido.nome}",
            body=corpo,
            to=[settings.CONTACTO_EMAIL_DESTINO],
            reply_to=[pedido.email],
        ).send(fail_silently=False)
    except Exception:
        registo.exception("Falha ao enviar a notificação do pedido %s", pedido_id)
