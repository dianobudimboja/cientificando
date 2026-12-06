from __future__ import annotations

from typing import Any

from drf_spectacular.utils import extend_schema_field
from rest_framework import serializers

from apps.nucleo.enums import AreaFuncional
from apps.nucleo.serializers import ImagemSerializer, ValorRotuloSerializer, imagem

from .models import Membro


class MembroSerializer(serializers.ModelSerializer[Membro]):
    """Não existe o campo «cargo»: só áreas funcionais e contributo (§7)."""

    nome = serializers.CharField(source="nome_publico")
    iniciais = serializers.CharField(read_only=True)
    areas = serializers.SerializerMethodField()
    foto = serializers.SerializerMethodField()

    class Meta:
        model = Membro
        fields = (
            "slug",
            "nome",
            "iniciais",
            "fundador",
            "areas",
            "contributo",
            "foto",
            "linkedin_url",
            "github_url",
        )

    @extend_schema_field(ValorRotuloSerializer(many=True))
    def get_areas(self, obj: Membro) -> list[dict[str, str]]:
        return [
            {"valor": a, "rotulo": str(AreaFuncional(a).label)}
            for a in obj.areas
            if a in AreaFuncional.values
        ]

    @extend_schema_field(ImagemSerializer(allow_null=True))
    def get_foto(self, obj: Membro) -> dict[str, Any] | None:
        if not obj.foto_publica:
            return None
        return imagem(obj.foto, obj.foto_largura, obj.foto_altura, obj.nome_publico, self.context)


class AutorSerializer(serializers.Serializer[Any]):
    slug = serializers.SlugField()
    nome = serializers.CharField()
