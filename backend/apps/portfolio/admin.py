from django.contrib import admin
from unfold.admin import ModelAdmin, StackedInline, TabularInline
from unfold.decorators import display

from apps.nucleo.admin_base import InstitucionalAdmin, PublicavelAdmin, markdown_seguro

from .models import LinkPublico, Marco, Parceiro, PilarVisao, Projecto, ProjectoParceiro, Tecnologia


class PilarInline(TabularInline):
    model = PilarVisao
    extra = 0
    tab = True
    verbose_name_plural = "Pilares da visão"


class MarcoInline(TabularInline):
    model = Marco
    extra = 0
    tab = True


class LinkInline(TabularInline):
    model = LinkPublico
    extra = 0
    tab = True


class ParceiroInline(StackedInline):
    model = ProjectoParceiro
    extra = 0
    tab = True
    autocomplete_fields = ("parceiro",)


@admin.register(Projecto)
class ProjectoAdmin(PublicavelAdmin):
    caminho_no_site = "/portfolio/{slug}/"
    list_display = (
        "nome",
        "area",
        "fase_rotulo",
        "estado",
        "destaque",
        "fase_actualizada_em",
        "actualizado_em",
    )
    list_filter = ("estado_editorial", "fase", "area", "destaque", "sensivel")
    search_fields = ("nome", "resumo", "problema")
    autocomplete_fields = ("tecnologias",)
    readonly_fields = ("pre_visualizacao", "publicado_em")
    inlines = (PilarInline, MarcoInline, LinkInline, ParceiroInline)
    fieldsets = (
        (
            "Geral",
            {
                "classes": ["tab"],
                "fields": (
                    "nome",
                    "slug",
                    "tipo",
                    "institucional",
                    "area",
                    "etiqueta",
                    "resumo",
                    "destaque",
                    "ordem",
                    "estado_editorial",
                    "publicado_em",
                ),
            },
        ),
        (
            "Conteúdo",
            {
                "classes": ["tab"],
                "fields": (
                    "problema",
                    "publico",
                    "visao",
                    "pre_visualizacao",
                    "sensivel",
                    "aviso_dominio_sensivel",
                ),
            },
        ),
        (
            "Ficha",
            {
                "classes": ["tab"],
                "fields": (
                    "fase",
                    "fase_actualizada_em",
                    "responsavel_area",
                    "titularidade",
                    "tecnologias",
                    "logotipo",
                    "capa",
                    "capa_alt",
                    "notas_internas",
                ),
            },
        ),
        ("SEO", {"classes": ["tab"], "fields": ("seo_descricao",)}),
    )

    @display(description="Fase", ordering="fase")
    def fase_rotulo(self, obj: Projecto) -> str:
        aviso = " · desactualizada" if obj.fase_desactualizada else ""
        return f"{obj.get_fase_display()}{aviso}"

    @display(description="Pré-visualização da visão")
    def pre_visualizacao(self, obj: Projecto) -> str:
        return markdown_seguro(obj.visao)


@admin.register(Tecnologia)
class TecnologiaAdmin(ModelAdmin):  # type: ignore[type-arg]
    search_fields = ("nome",)


@admin.register(Parceiro)
class ParceiroAdmin(InstitucionalAdmin):
    list_display = ("nome", "url", "confirmado")
    list_filter = ("confirmado",)
    search_fields = ("nome",)
