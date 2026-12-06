"""Serializers partilhados: imagens com dimensões e alt, pares valor/rótulo."""

from __future__ import annotations

from collections.abc import Mapping
from typing import Any

from django.db.models.fields.files import ImageFieldFile
from rest_framework import serializers


class ImagemSerializer(serializers.Serializer[Any]):
    url = serializers.URLField()
    largura = serializers.IntegerField()
    altura = serializers.IntegerField()
    alt = serializers.CharField(allow_blank=True)


class ValorRotuloSerializer(serializers.Serializer[Any]):
    valor = serializers.CharField()
    rotulo = serializers.CharField()


def imagem(
    ficheiro: ImageFieldFile | None,
    largura: int | None,
    altura: int | None,
    alt: str,
    contexto: Mapping[str, Any],
) -> dict[str, Any] | None:
    """URL absoluto com largura, altura e alt (05: princípios), ou None."""
    if not ficheiro or not largura or not altura:
        return None
    url = ficheiro.url
    pedido = contexto.get("request")
    if url.startswith("/") and pedido is not None:
        url = pedido.build_absolute_uri(url)
    return {"url": url, "largura": largura, "altura": altura, "alt": alt}


def valor_rotulo(choices: Any, valor: str) -> dict[str, str]:
    return {"valor": valor, "rotulo": str(choices(valor).label)}
