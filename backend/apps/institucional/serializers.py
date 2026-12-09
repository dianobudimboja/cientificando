from __future__ import annotations

from typing import Any

from drf_spectacular.utils import extend_schema_field
from rest_framework import serializers

from apps.nucleo.enums import FaseMetodo

from .models import (
    AreaActuacao,
    AreaColaboracao,
    Canal,
    Organizacao,
    PadraoEngenharia,
    PaginaLegal,
    PassoMetodo,
    Principio,
)


class CanalSerializer(serializers.ModelSerializer[Canal]):
    class Meta:
        model = Canal
        fields = ("tipo", "url", "identificador")


class AssinaturasSerializer(serializers.Serializer[Any]):
    institucional = serializers.CharField()
    proposito = serializers.CharField()


class OrganizacaoSerializer(serializers.ModelSerializer[Organizacao]):
    email = serializers.EmailField(source="email_publico")
    missao_na_pratica = serializers.ListField(child=serializers.CharField(), read_only=True)
    whatsapp_url = serializers.URLField(allow_null=True, read_only=True)
    whatsapp_numero = serializers.SerializerMethodField()
    assinaturas = serializers.SerializerMethodField()
    canais = serializers.SerializerMethodField()

    class Meta:
        model = Organizacao
        fields = (
            "nome",
            "declaracao_identidade",
            "proposito",
            "visao",
            "missao",
            "missao_na_pratica",
            "proposta_valor",
            "assinaturas",
            "localizacao",
            "email",
            "whatsapp_url",
            "whatsapp_numero",
            "tempo_resposta",
            "canais",
            "google_verificacao",
        )

    @extend_schema_field(serializers.CharField(allow_null=True))
    def get_whatsapp_numero(self, obj: Organizacao) -> str | None:
        return obj.whatsapp_numero if obj.whatsapp_url else None

    @extend_schema_field(AssinaturasSerializer)
    def get_assinaturas(self, obj: Organizacao) -> dict[str, str]:
        return {
            "institucional": obj.assinatura_institucional,
            "proposito": obj.assinatura_proposito,
        }

    @extend_schema_field(CanalSerializer(many=True))
    def get_canais(self, obj: Organizacao) -> Any:
        return CanalSerializer(Canal.objects.filter(confirmado=True), many=True).data


class PrincipioSerializer(serializers.ModelSerializer[Principio]):
    class Meta:
        model = Principio
        fields = ("nome", "descricao", "icone")


class PassoMetodoSerializer(serializers.ModelSerializer[PassoMetodo]):
    fase_rotulo = serializers.SerializerMethodField()

    class Meta:
        model = PassoMetodo
        fields = ("numero", "fase", "fase_rotulo", "nome", "descricao")

    def get_fase_rotulo(self, obj: PassoMetodo) -> str:
        return str(FaseMetodo(obj.fase).label)


class PadraoSerializer(serializers.ModelSerializer[PadraoEngenharia]):
    class Meta:
        model = PadraoEngenharia
        fields = ("nome", "descricao", "icone")


class AreaColaboracaoSerializer(serializers.ModelSerializer[AreaColaboracao]):
    class Meta:
        model = AreaColaboracao
        fields = ("nome", "descricao")


class InstitucionalSerializer(serializers.Serializer[Any]):
    principios = PrincipioSerializer(many=True)
    metodo = PassoMetodoSerializer(many=True)
    padroes = PadraoSerializer(many=True)
    areas_colaboracao = AreaColaboracaoSerializer(many=True)


class AreaSerializer(serializers.ModelSerializer[AreaActuacao]):
    entregaveis = serializers.ListField(child=serializers.CharField(), read_only=True)

    class Meta:
        model = AreaActuacao
        fields: tuple[str, ...] = (
            "slug",
            "nome",
            "icone",
            "resumo",
            "entregaveis",
            "pagina_propria",
            "ordem",
        )


class AreaResumoSerializer(serializers.ModelSerializer[AreaActuacao]):
    class Meta:
        model = AreaActuacao
        fields = ("slug", "nome", "icone")


class PaginaLegalSerializer(serializers.ModelSerializer[PaginaLegal]):
    class Meta:
        model = PaginaLegal
        fields = ("slug", "titulo", "conteudo", "actualizada_em")
