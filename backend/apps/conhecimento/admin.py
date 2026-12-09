from django.contrib import admin
from unfold.admin import ModelAdmin
from unfold.decorators import display

from apps.nucleo.admin_base import InstitucionalAdmin, PublicavelAdmin, markdown_seguro

from .models import AreaInvestigacao, Artigo, Categoria, Video


@admin.register(Categoria)
class CategoriaAdmin(ModelAdmin):  # type: ignore[type-arg]
    list_display = ("nome", "slug")
    search_fields = ("nome",)


@admin.register(Artigo)
class ArtigoAdmin(PublicavelAdmin):
    caminho_no_site = "/conhecimento/artigos/{slug}/"
    list_display = ("titulo", "categoria", "autor", "estado", "tempo_leitura", "publicado_em")
    list_filter = ("estado_editorial", "categoria")
    search_fields = ("titulo", "resumo", "corpo")
    autocomplete_fields = ("categoria",)
    readonly_fields = ("pre_visualizacao", "tempo_leitura", "publicado_em")
    fieldsets = (
        (
            "Geral",
            {
                "classes": ["tab"],
                "fields": (
                    "titulo",
                    "slug",
                    "resumo",
                    "categoria",
                    "autor",
                    "estado_editorial",
                    "publicado_em",
                ),
            },
        ),
        (
            "Conteúdo",
            {
                "classes": ["tab"],
                "fields": ("corpo", "pre_visualizacao", "tempo_leitura", "capa", "capa_alt"),
            },
        ),
        ("SEO", {"classes": ["tab"], "fields": ("seo_descricao",)}),
    )

    @display(description="Pré-visualização")
    def pre_visualizacao(self, obj: Artigo) -> str:
        return markdown_seguro(obj.corpo)


@admin.register(Video)
class VideoAdmin(InstitucionalAdmin):
    list_display = ("titulo", "publicado_em", "destaque")
    list_filter = ("destaque",)
    search_fields = ("titulo",)


@admin.register(AreaInvestigacao)
class AreaInvestigacaoAdmin(InstitucionalAdmin):
    list_display = ("nome", "icone", "activa", "ordem")
    list_editable = ("activa", "ordem")
