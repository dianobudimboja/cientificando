"""POST /contactos/ (só para o frontend) e GET /contactos/tipos/."""

from __future__ import annotations

import hmac
from typing import Any

from django.conf import settings
from django.db import transaction
from drf_spectacular.utils import OpenApiParameter, OpenApiResponse, extend_schema
from rest_framework import permissions, status
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.throttling import SimpleRateThrottle
from rest_framework.views import APIView

from apps.nucleo.api import CachePublicoMixin
from apps.nucleo.enums import ICONES_TIPO_PEDIDO, TipoPedido

from .models import PedidoContacto, hash_ip
from .serializers import PedidoContactoSerializer, RespostaOkSerializer, TipoPedidoSerializer
from .services import notificar_pedido, verificar_turnstile


def ip_do_visitante(request: Request) -> str:
    """IP real enviado pelo frontend (X-Visitor-IP), só depois de validada a chave."""
    ip = request.headers.get("X-Visitor-IP", "").split(",")[0].strip()
    return ip[:64] or request.META.get("REMOTE_ADDR", "")


class ChaveDoFrontend(permissions.BasePermission):
    message = "Pedido não autorizado."

    def has_permission(self, request: Request, view: Any) -> bool:
        esperada = settings.FRONTEND_API_KEY
        recebida = request.headers.get("X-Frontend-Key", "")
        return bool(esperada) and hmac.compare_digest(recebida.encode(), esperada.encode())


class LimitePorVisitante(SimpleRateThrottle):
    scope = "contactos"

    def get_cache_key(self, request: Request, view: Any) -> str:
        return self.cache_format % {"scope": self.scope, "ident": hash_ip(ip_do_visitante(request))}


class ContactoView(APIView):
    permission_classes = [ChaveDoFrontend]
    throttle_classes = [LimitePorVisitante]

    @extend_schema(
        operation_id="contactos_create",
        request=PedidoContactoSerializer,
        parameters=[
            OpenApiParameter("X-Frontend-Key", str, OpenApiParameter.HEADER, required=True),
            OpenApiParameter("X-Visitor-IP", str, OpenApiParameter.HEADER, required=False),
        ],
        responses={
            201: RespostaOkSerializer,
            400: OpenApiResponse(description='Erros de validação: {"erros": {...}}'),
            403: OpenApiResponse(description="Sem chave do frontend"),
            429: OpenApiResponse(description="Demasiados pedidos"),
        },
    )
    def post(self, request: Request) -> Response:
        serializer = PedidoContactoSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        dados = serializer.validated_data
        if dados.get("website"):
            # Honeypot preenchido: responder como se tivesse corrido bem, sem gravar.
            return Response({"ok": True}, status=status.HTTP_201_CREATED)
        ip = ip_do_visitante(request)
        if not verificar_turnstile(dados.get("turnstile_token", ""), ip):
            return Response(
                {
                    "erros": {
                        "turnstile_token": ["A verificação anti-spam falhou. Tente novamente."]
                    }
                },
                status=status.HTTP_400_BAD_REQUEST,
            )
        with transaction.atomic():
            pedido = PedidoContacto.objects.create(
                nome=dados["nome"].strip(),
                email=dados["email"],
                organizacao=dados.get("organizacao", "").strip(),
                tipo=dados["tipo"],
                mensagem=dados["mensagem"].strip(),
                consentimento=True,
                ip_hash=hash_ip(ip),
                user_agent=request.headers.get("X-Visitor-UA", "")[:255],
            )
            transaction.on_commit(lambda: notificar_pedido(pedido.pk))
        return Response({"ok": True}, status=status.HTTP_201_CREATED)


class TiposPedidoView(CachePublicoMixin, APIView):
    @extend_schema(operation_id="contactos_tipos_list", responses=TipoPedidoSerializer(many=True))
    def get(self, request: Request) -> Response:
        return Response(
            [
                {"valor": t.value, "rotulo": str(t.label), "icone": ICONES_TIPO_PEDIDO[t.value]}
                for t in TipoPedido
            ]
        )
