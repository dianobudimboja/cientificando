from __future__ import annotations

from typing import Any

import django_filters
from django.contrib.postgres.aggregates import ArrayAgg
from django.db.models import Case, Prefetch, Q, QuerySet, Subquery, Value, When
from django.http import Http404
from drf_spectacular.utils import OpenApiParameter, extend_schema
from rest_framework import generics
from rest_framework.request import Request
from rest_framework.response import Response

from apps.nucleo.api import CachePublicoMixin
from apps.participacoes.models import Participacao

from .models import Marco, Parceiro, Projecto
from .serializers import (
    ListaProjectosSerializer,
    ProjectoDetalheSerializer,
    ProjectoResumoSerializer,
    escala_fases,
)


def base_projectos() -> QuerySet[Projecto]:
    """Projectos publicados com área e participações publicadas (1 query + 1 prefetch)."""
    return (
        Projecto.objects.publicados()
        .select_related("area")
        .prefetch_related(
            Prefetch(
                "participacoes",
                queryset=Participacao.objects.publicados().select_related("programa", "projecto"),
                to_attr="participacoes_publicadas",
            )
        )
    )


class FiltroProjectos(django_filters.FilterSet):
    area = django_filters.CharFilter(field_name="area__slug", label="Slug da área")
    destaque = django_filters.BooleanFilter()

    class Meta:
        model = Projecto
        fields = ["area", "destaque"]


class ProjectosView(CachePublicoMixin, generics.GenericAPIView[Projecto]):
    serializer_class = ProjectoResumoSerializer
    filterset_class = FiltroProjectos
    pagination_class = None

    def get_queryset(self) -> QuerySet[Projecto]:
        return base_projectos()

    @extend_schema(
        operation_id="projectos_list",
        responses=ListaProjectosSerializer,
        parameters=[
            OpenApiParameter("area", str, description="Slug da área"),
            OpenApiParameter("destaque", bool, description="Só projectos em destaque"),
        ],
    )
    def get(self, request: Request, *args: Any, **kwargs: Any) -> Response:
        projectos = list(self.filter_queryset(self.get_queryset()))
        return Response(
            {
                "count": len(projectos),
                "escala_fases": escala_fases(),
                "results": self.get_serializer(projectos, many=True).data,
            }
        )


class ProjectoDetalheView(CachePublicoMixin, generics.RetrieveAPIView[Projecto]):
    """Detalhe com 2 relacionados (primeiro da mesma área). O projecto e os relacionados vêm
    numa só query, e as tecnologias são agregadas no Postgres: 6 queries no total."""

    serializer_class = ProjectoDetalheSerializer
    lookup_field = "slug"

    def get_queryset(self) -> QuerySet[Projecto]:
        return (
            base_projectos()
            .annotate(
                tecnologias_nomes=ArrayAgg(
                    "tecnologias__nome",
                    distinct=True,
                    order_by="tecnologias__nome",
                    filter=Q(tecnologias__isnull=False),
                    default=Value([]),
                )
            )
            .prefetch_related(
                "pilares_visao",
                Prefetch("marcos", queryset=Marco.objects.order_by("ordem", "data", "id")),
                "links",
                Prefetch("parceiros", queryset=Parceiro.objects.filter(confirmado=True)),
            )
        )

    def retrieve(self, request: Request, *args: Any, **kwargs: Any) -> Response:
        slug = kwargs["slug"]
        area = Projecto.objects.filter(slug=slug).values("area_id")[:1]
        candidatos = list(
            self.get_queryset()
            .annotate(
                prioridade=Case(
                    When(slug=slug, then=Value(0)),
                    When(area_id=Subquery(area), then=Value(1)),
                    default=Value(2),
                )
            )
            .order_by("prioridade", "ordem", "nome")[:3]
        )
        if not candidatos or candidatos[0].slug != slug:
            raise Http404
        contexto = {**self.get_serializer_context(), "relacionados": candidatos[1:]}
        return Response(ProjectoDetalheSerializer(candidatos[0], context=contexto).data)
