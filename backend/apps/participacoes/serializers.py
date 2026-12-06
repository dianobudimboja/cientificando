from __future__ import annotations

from typing import Any

from drf_spectacular.utils import extend_schema_field
from rest_framework import serializers

from .models import Participacao


class ProjectoRefSerializer(serializers.Serializer[Any]):
    slug = serializers.SlugField()
    nome = serializers.CharField()


class ParticipacaoSerializer(serializers.ModelSerializer[Participacao]):
    programa = serializers.CharField(source="programa.nome_oficial")
    organizador = serializers.CharField(source="programa.organizador")
    programa_url = serializers.CharField(source="programa.url")
    papel_rotulo = serializers.CharField(source="get_papel_display")
    quem_rotulo = serializers.CharField(source="get_quem_display")
    projecto = serializers.SerializerMethodField()

    class Meta:
        model = Participacao
        fields = (
            "chave",
            "programa",
            "organizador",
            "programa_url",
            "edicao",
            "data",
            "papel",
            "papel_rotulo",
            "quem",
            "quem_rotulo",
            "projecto",
            "categoria",
            "evidencia_url",
            "nota",
        )

    @extend_schema_field(ProjectoRefSerializer(allow_null=True))
    def get_projecto(self, obj: Participacao) -> dict[str, str] | None:
        if obj.projecto is None or not obj.projecto.esta_publicado:
            return None
        return {"slug": obj.projecto.slug, "nome": obj.projecto.nome}


class ParticipacaoDestaqueSerializer(serializers.Serializer[Any]):
    papel = serializers.CharField()
    papel_rotulo = serializers.CharField()
    programa = serializers.CharField()
