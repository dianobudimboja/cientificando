"""Peças comuns da API pública: erros, cache, paginação."""

from typing import Any

from django.utils.cache import patch_cache_control
from rest_framework import exceptions
from rest_framework.pagination import PageNumberPagination
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.views import exception_handler


def tratar_excepcao(exc: Exception, context: dict[str, Any]) -> Response | None:
    """Formato de erro único: `{"detail": "…"}` ou `{"erros": {"campo": ["…"]}}`."""
    resposta = exception_handler(exc, context)
    if resposta is None:
        return None
    if isinstance(exc, exceptions.ValidationError):
        dados = resposta.data
        resposta.data = {"erros": dados if isinstance(dados, dict) else {"geral": dados}}
    elif isinstance(exc, exceptions.Throttled):
        resposta.data = {"detail": "Demasiados pedidos. Tente novamente mais tarde."}
    return resposta


CACHE_PUBLICO = {
    "public": True,
    "max_age": 60,
    "s_maxage": 300,
    "stale_while_revalidate": 86400,
}


# Acrescenta Cache-Control às respostas GET bem-sucedidas (o ETag vem do middleware).
# Sem docstring de propósito: o drf-spectacular usá-la-ia como descrição de todas as vistas.
class CachePublicoMixin:

    def finalize_response(
        self, request: Request, response: Response, *args: Any, **kwargs: Any
    ) -> Response:
        response = super().finalize_response(request, response, *args, **kwargs)  # type: ignore[misc]
        if request.method in ("GET", "HEAD") and response.status_code == 200:
            patch_cache_control(response, **CACHE_PUBLICO)
        return response


class Paginacao(PageNumberPagination):
    page_size = 12
    page_query_param = "page"
    max_page_size = 50
