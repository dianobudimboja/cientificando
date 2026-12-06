"""Rotas da API v1 (contrato em docs/site/05-api.md)."""

from django.urls import URLPattern, URLResolver, path

from apps.conhecimento import api as conhecimento
from apps.contactos import api as contactos
from apps.institucional import api as institucional
from apps.participacoes import api as participacoes
from apps.pessoas import api as pessoas
from apps.portfolio import api as portfolio
from apps.publicacao import api as publicacao

urlpatterns: list[URLPattern | URLResolver] = [
    path("organizacao/", institucional.OrganizacaoView.as_view(), name="organizacao"),
    path("institucional/", institucional.InstitucionalView.as_view(), name="institucional"),
    path("areas/", institucional.AreasView.as_view(), name="areas"),
    path("areas/<slug:slug>/", institucional.AreaDetalheView.as_view(), name="area"),
    path("projectos/", portfolio.ProjectosView.as_view(), name="projectos"),
    path("projectos/<slug:slug>/", portfolio.ProjectoDetalheView.as_view(), name="projecto"),
    path("membros/", pessoas.MembrosView.as_view(), name="membros"),
    path("participacoes/", participacoes.ParticipacoesView.as_view(), name="participacoes"),
    path("artigos/", conhecimento.ArtigosView.as_view(), name="artigos"),
    path("artigos/<slug:slug>/", conhecimento.ArtigoDetalheView.as_view(), name="artigo"),
    path("categorias/", conhecimento.CategoriasView.as_view(), name="categorias"),
    path("videos/", conhecimento.VideosView.as_view(), name="videos"),
    path("investigacao/", conhecimento.InvestigacaoView.as_view(), name="investigacao"),
    path(
        "paginas-legais/<slug:slug>/",
        institucional.PaginaLegalView.as_view(),
        name="pagina-legal",
    ),
    path("mapa-do-site/", publicacao.MapaDoSiteView.as_view(), name="mapa-do-site"),
    path("contactos/", contactos.ContactoView.as_view(), name="contactos"),
    path("contactos/tipos/", contactos.TiposPedidoView.as_view(), name="contactos-tipos"),
]
