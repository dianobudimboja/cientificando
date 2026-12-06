"""Mapa do site: slugs e datas de actualização do conteúdo publicado (usado por sitemap.ts)."""

from __future__ import annotations

from typing import Any

from drf_spectacular.utils import extend_schema
from rest_framework import serializers
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.conhecimento.models import Artigo
from apps.institucional.models import AreaActuacao, PaginaLegal
from apps.nucleo.api import CachePublicoMixin
from apps.portfolio.models import Projecto


class EntradaMapaSerializer(serializers.Serializer[Any]):
    slug = serializers.CharField()
    actualizado_em = serializers.DateTimeField()


class MapaDoSiteSerializer(serializers.Serializer[Any]):
    areas = EntradaMapaSerializer(many=True)
    projectos = EntradaMapaSerializer(many=True)
    artigos = EntradaMapaSerializer(many=True)
    paginas_legais = EntradaMapaSerializer(many=True)


class MapaDoSiteView(CachePublicoMixin, APIView):
    @extend_schema(operation_id="mapa_do_site_retrieve", responses=MapaDoSiteSerializer)
    def get(self, request: Request) -> Response:
        def entradas(qs: Any) -> list[dict[str, Any]]:
            return list(qs.publicados().order_by("slug").values("slug", "actualizado_em"))

        dados = {
            "areas": entradas(AreaActuacao.objects.filter(pagina_propria=True)),
            "projectos": entradas(Projecto.objects),
            "artigos": entradas(Artigo.objects),
            "paginas_legais": entradas(PaginaLegal.objects),
        }
        return Response(MapaDoSiteSerializer(dados).data)
