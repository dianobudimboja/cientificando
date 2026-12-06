from __future__ import annotations

import django_filters
from django.db.models import QuerySet
from rest_framework import generics

from apps.nucleo.api import CachePublicoMixin

from .models import Participacao
from .serializers import ParticipacaoSerializer


class FiltroParticipacoes(django_filters.FilterSet):
    projecto = django_filters.CharFilter(field_name="projecto__slug", label="Slug do projecto")

    class Meta:
        model = Participacao
        fields = ["projecto"]


class ParticipacoesView(CachePublicoMixin, generics.ListAPIView[Participacao]):
    serializer_class = ParticipacaoSerializer
    filterset_class = FiltroParticipacoes
    pagination_class = None

    def get_queryset(self) -> QuerySet[Participacao]:
        return Participacao.objects.publicados().select_related("programa", "projecto")
