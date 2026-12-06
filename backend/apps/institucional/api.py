from __future__ import annotations

from django.db.models import Prefetch, QuerySet
from django.http import Http404
from drf_spectacular.utils import extend_schema
from rest_framework import generics
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.nucleo.api import CachePublicoMixin
from apps.portfolio.models import Projecto
from apps.portfolio.serializers import ProjectoResumoSerializer

from .models import (
    AreaActuacao,
    AreaColaboracao,
    Organizacao,
    PadraoEngenharia,
    PaginaLegal,
    PassoMetodo,
    Principio,
)
from .serializers import (
    AreaSerializer,
    InstitucionalSerializer,
    OrganizacaoSerializer,
    PaginaLegalSerializer,
)


class OrganizacaoView(CachePublicoMixin, APIView):
    @extend_schema(operation_id="organizacao_retrieve", responses=OrganizacaoSerializer)
    def get(self, request: Request) -> Response:
        org = Organizacao.obter()
        if org is None:
            raise Http404
        return Response(OrganizacaoSerializer(org, context={"request": request}).data)


class InstitucionalView(CachePublicoMixin, APIView):
    @extend_schema(operation_id="institucional_retrieve", responses=InstitucionalSerializer)
    def get(self, request: Request) -> Response:
        dados = {
            "principios": Principio.objects.all(),
            "metodo": PassoMetodo.objects.all(),
            "padroes": PadraoEngenharia.objects.all(),
            "areas_colaboracao": AreaColaboracao.objects.filter(activa=True),
        }
        return Response(InstitucionalSerializer(dados).data)


class AreaDetalheSerializer(AreaSerializer):
    projectos = ProjectoResumoSerializer(many=True, source="projectos_publicados")

    class Meta(AreaSerializer.Meta):
        fields = (*AreaSerializer.Meta.fields, "descricao", "seo_descricao", "projectos")


def projectos_publicados() -> QuerySet[Projecto]:
    from apps.portfolio.api import base_projectos

    return base_projectos()


class AreasView(CachePublicoMixin, generics.ListAPIView[AreaActuacao]):
    serializer_class = AreaSerializer
    pagination_class = None
    queryset = AreaActuacao.objects.publicados()


class AreaDetalheView(CachePublicoMixin, generics.RetrieveAPIView[AreaActuacao]):
    serializer_class = AreaDetalheSerializer
    lookup_field = "slug"

    def get_queryset(self) -> QuerySet[AreaActuacao]:
        return AreaActuacao.objects.publicados().prefetch_related(
            Prefetch("projectos", queryset=projectos_publicados(), to_attr="projectos_publicados")
        )


class PaginaLegalView(CachePublicoMixin, generics.RetrieveAPIView[PaginaLegal]):
    serializer_class = PaginaLegalSerializer
    lookup_field = "slug"
    queryset = PaginaLegal.objects.publicados()
