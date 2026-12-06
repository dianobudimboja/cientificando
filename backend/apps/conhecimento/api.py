from __future__ import annotations

from typing import Any

import django_filters
from django.db.models import QuerySet
from rest_framework import generics

from apps.nucleo.api import CachePublicoMixin, Paginacao

from .models import AreaInvestigacao, Artigo, Categoria, Video
from .serializers import (
    AreaInvestigacaoSerializer,
    ArtigoDetalheSerializer,
    ArtigoResumoSerializer,
    CategoriaSerializer,
    VideoSerializer,
)


def base_artigos() -> QuerySet[Artigo]:
    return Artigo.objects.publicados().select_related("categoria", "autor")


class FiltroArtigos(django_filters.FilterSet):
    categoria = django_filters.CharFilter(field_name="categoria__slug", label="Slug da categoria")

    class Meta:
        model = Artigo
        fields = ["categoria"]


class ArtigosView(CachePublicoMixin, generics.ListAPIView[Artigo]):
    serializer_class = ArtigoResumoSerializer
    filterset_class = FiltroArtigos
    pagination_class = Paginacao

    def get_queryset(self) -> QuerySet[Artigo]:
        return base_artigos()


class ArtigoDetalheView(CachePublicoMixin, generics.RetrieveAPIView[Artigo]):
    serializer_class = ArtigoDetalheSerializer
    lookup_field = "slug"

    def get_queryset(self) -> QuerySet[Artigo]:
        return base_artigos()

    def get_serializer_context(self) -> dict[str, Any]:
        contexto = dict(super().get_serializer_context())
        slug = self.kwargs.get("slug")
        artigo = base_artigos().filter(slug=slug).first() if slug else None
        if artigo is not None:
            contexto["relacionados"] = list(
                base_artigos().exclude(pk=artigo.pk).filter(categoria=artigo.categoria)[:2]
            )
        return contexto


class CategoriasView(CachePublicoMixin, generics.ListAPIView[Categoria]):
    serializer_class = CategoriaSerializer
    pagination_class = None

    def get_queryset(self) -> QuerySet[Categoria]:
        return Categoria.objects.filter(artigos__estado_editorial="publicado").distinct()


class VideosView(CachePublicoMixin, generics.ListAPIView[Video]):
    serializer_class = VideoSerializer
    pagination_class = None
    queryset = Video.objects.all()


class InvestigacaoView(CachePublicoMixin, generics.ListAPIView[AreaInvestigacao]):
    serializer_class = AreaInvestigacaoSerializer
    pagination_class = None
    queryset = AreaInvestigacao.objects.filter(activa=True)
