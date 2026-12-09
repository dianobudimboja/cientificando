from __future__ import annotations

from rest_framework import generics

from apps.nucleo.api import CachePublicoMixin

from .models import Membro
from .serializers import MembroSerializer


class MembrosView(CachePublicoMixin, generics.ListAPIView[Membro]):
    serializer_class = MembroSerializer
    pagination_class = None
    queryset = Membro.objects.publicados().order_by("-fundador", "ordem", "nome_publico")
