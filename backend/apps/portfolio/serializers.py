from __future__ import annotations

from typing import Any

from drf_spectacular.utils import extend_schema_field
from rest_framework import serializers

from apps.institucional.serializers import AreaResumoSerializer
from apps.nucleo.enums import ESCALA_PIPELINE
from apps.nucleo.serializers import ImagemSerializer, imagem
from apps.participacoes.serializers import ParticipacaoDestaqueSerializer, ParticipacaoSerializer

from .models import LinkPublico, Marco, PilarVisao, Projecto


class EscalaFaseSerializer(serializers.Serializer[Any]):
    valor = serializers.CharField()
    rotulo = serializers.CharField()


def escala_fases() -> list[dict[str, str]]:
    return [{"valor": f.value, "rotulo": str(f.label)} for f in ESCALA_PIPELINE]


def _publicadas(projecto: Projecto) -> list[Any]:
    # `participacoes_publicadas` vem de um Prefetch na vista (sem queries extra).
    return list(getattr(projecto, "participacoes_publicadas", []))


class ProjectoResumoSerializer(serializers.ModelSerializer[Projecto]):
    tipo_rotulo = serializers.CharField(source="get_tipo_display")
    fase_rotulo = serializers.CharField(source="get_fase_display")
    fase_posicao = serializers.IntegerField(allow_null=True)
    area = AreaResumoSerializer()
    participacao_destaque = serializers.SerializerMethodField()
    logotipo = serializers.SerializerMethodField()
    capa = serializers.SerializerMethodField()

    class Meta:
        model = Projecto
        fields: tuple[str, ...] = (
            "slug",
            "nome",
            "tipo",
            "tipo_rotulo",
            "etiqueta",
            "resumo",
            "area",
            "fase",
            "fase_rotulo",
            "fase_posicao",
            "fase_actualizada_em",
            "participacao_destaque",
            "logotipo",
            "capa",
            "destaque",
            "sensivel",
        )

    @extend_schema_field(ParticipacaoDestaqueSerializer(allow_null=True))
    def get_participacao_destaque(self, obj: Projecto) -> dict[str, str] | None:
        publicadas = _publicadas(obj)
        if not publicadas:
            return None
        melhor = max(publicadas, key=lambda p: p.peso)
        return {
            "papel": melhor.papel,
            "papel_rotulo": melhor.get_papel_display(),
            "programa": melhor.programa.nome_oficial,
        }

    @extend_schema_field(ImagemSerializer(allow_null=True))
    def get_logotipo(self, obj: Projecto) -> dict[str, Any] | None:
        return imagem(
            obj.logotipo,
            obj.logotipo_largura,
            obj.logotipo_altura,
            f"Logótipo {obj.nome}",
            self.context,
        )

    @extend_schema_field(ImagemSerializer(allow_null=True))
    def get_capa(self, obj: Projecto) -> dict[str, Any] | None:
        return imagem(obj.capa, obj.capa_largura, obj.capa_altura, obj.capa_alt, self.context)


class ListaProjectosSerializer(serializers.Serializer[Any]):
    count = serializers.IntegerField()
    escala_fases = EscalaFaseSerializer(many=True)
    results = ProjectoResumoSerializer(many=True)


class PilarSerializer(serializers.ModelSerializer[PilarVisao]):
    class Meta:
        model = PilarVisao
        fields = ("titulo", "descricao", "icone")


class MarcoSerializer(serializers.ModelSerializer[Marco]):
    estado_rotulo = serializers.CharField(source="get_estado_display")

    class Meta:
        model = Marco
        fields = ("titulo", "estado", "estado_rotulo", "data", "evidencia_url")


class LinkSerializer(serializers.ModelSerializer[LinkPublico]):
    tipo_rotulo = serializers.CharField(source="get_tipo_display")

    class Meta:
        model = LinkPublico
        fields = ("rotulo", "url", "tipo", "tipo_rotulo")


class ParceiroSerializer(serializers.Serializer[Any]):
    nome = serializers.CharField()
    url = serializers.CharField()


class ProjectoDetalheSerializer(ProjectoResumoSerializer):
    pilares_visao = PilarSerializer(many=True)
    responsavel_area_rotulo = serializers.CharField(source="get_responsavel_area_display")
    titularidade_rotulo = serializers.CharField(source="get_titularidade_display")
    marcos = MarcoSerializer(many=True)
    parceiros = serializers.SerializerMethodField()
    tecnologias = serializers.ListField(
        child=serializers.CharField(), source="tecnologias_nomes", read_only=True
    )
    links = LinkSerializer(many=True)
    participacoes = serializers.SerializerMethodField()
    relacionados = serializers.SerializerMethodField()

    class Meta(ProjectoResumoSerializer.Meta):
        fields = (
            *ProjectoResumoSerializer.Meta.fields,
            "problema",
            "publico",
            "visao",
            "pilares_visao",
            "aviso_dominio_sensivel",
            "responsavel_area",
            "responsavel_area_rotulo",
            "titularidade",
            "titularidade_rotulo",
            "marcos",
            "parceiros",
            "tecnologias",
            "links",
            "participacoes",
            "seo_descricao",
            "relacionados",
        )

    @extend_schema_field(ParceiroSerializer(many=True))
    def get_parceiros(self, obj: Projecto) -> list[dict[str, str]]:
        # O Prefetch da vista já filtra os confirmados; o filtro repete-se por segurança.
        return [{"nome": p.nome, "url": p.url} for p in obj.parceiros.all() if p.confirmado]

    @extend_schema_field(ParticipacaoSerializer(many=True))
    def get_participacoes(self, obj: Projecto) -> Any:
        return ParticipacaoSerializer(_publicadas(obj), many=True, context=self.context).data

    @extend_schema_field(ProjectoResumoSerializer(many=True))
    def get_relacionados(self, obj: Projecto) -> Any:
        relacionados = self.context.get("relacionados", [])
        return ProjectoResumoSerializer(relacionados, many=True, context=self.context).data
