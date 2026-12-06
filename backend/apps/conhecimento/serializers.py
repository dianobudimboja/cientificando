from __future__ import annotations

from typing import Any

from drf_spectacular.utils import extend_schema_field
from rest_framework import serializers

from apps.nucleo.serializers import ImagemSerializer, imagem
from apps.pessoas.serializers import AutorSerializer

from .models import AreaInvestigacao, Artigo, Categoria, Video


class CategoriaSerializer(serializers.ModelSerializer[Categoria]):
    class Meta:
        model = Categoria
        fields = ("slug", "nome")


class ArtigoResumoSerializer(serializers.ModelSerializer[Artigo]):
    categoria = CategoriaSerializer()
    autor = serializers.SerializerMethodField()
    capa = serializers.SerializerMethodField()

    class Meta:
        model = Artigo
        fields: tuple[str, ...] = (
            "slug",
            "titulo",
            "resumo",
            "categoria",
            "autor",
            "publicado_em",
            "tempo_leitura",
            "capa",
        )

    @extend_schema_field(AutorSerializer(allow_null=True))
    def get_autor(self, obj: Artigo) -> dict[str, str] | None:
        if obj.autor is None or not obj.autor.esta_publicado:
            return None
        return {"slug": obj.autor.slug, "nome": obj.autor.nome_publico}

    @extend_schema_field(ImagemSerializer(allow_null=True))
    def get_capa(self, obj: Artigo) -> dict[str, Any] | None:
        return imagem(obj.capa, obj.capa_largura, obj.capa_altura, obj.capa_alt, self.context)


class ArtigoDetalheSerializer(ArtigoResumoSerializer):
    relacionados = serializers.SerializerMethodField()

    class Meta(ArtigoResumoSerializer.Meta):
        fields = (*ArtigoResumoSerializer.Meta.fields, "corpo", "seo_descricao", "relacionados")

    @extend_schema_field(ArtigoResumoSerializer(many=True))
    def get_relacionados(self, obj: Artigo) -> Any:
        return ArtigoResumoSerializer(
            self.context.get("relacionados", []), many=True, context=self.context
        ).data


class VideoSerializer(serializers.ModelSerializer[Video]):
    class Meta:
        model = Video
        fields = ("titulo", "url_youtube", "publicado_em", "destaque")


class AreaInvestigacaoSerializer(serializers.ModelSerializer[AreaInvestigacao]):
    class Meta:
        model = AreaInvestigacao
        fields = ("nome", "descricao", "icone")
