from typing import Any

from django.contrib import admin
from django.http import HttpRequest
from unfold.decorators import display

from apps.nucleo.admin_base import InstitucionalAdmin, PublicavelAdmin, markdown_seguro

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


@admin.register(Organizacao)
class OrganizacaoAdmin(InstitucionalAdmin):
    list_display = ("nome", "localizacao", "email_publico", "actualizado_em")
    fieldsets = (
        (
            "Identidade",
            {
                "classes": ["tab"],
                "fields": (
                    "nome",
                    "declaracao_identidade",
                    "proposito",
                    "visao",
                    "missao",
                    "missao_na_pratica",
                    "proposta_valor",
                    "assinatura_institucional",
                    "assinatura_proposito",
                ),
            },
        ),
        (
            "Contactos",
            {
                "classes": ["tab"],
                "fields": (
                    "localizacao",
                    "email_publico",
                    "whatsapp_numero",
                    "whatsapp_confirmado",
                    "tempo_resposta",
                ),
            },
        ),
        ("SEO", {"classes": ["tab"], "fields": ("google_verificacao",)}),
    )

    def has_add_permission(self, request: HttpRequest) -> bool:
        return not Organizacao.objects.exists()

    def has_delete_permission(self, request: HttpRequest, obj: Any = None) -> bool:
        return False


@admin.register(Canal)
class CanalAdmin(InstitucionalAdmin):
    list_display = ("tipo", "identificador", "url", "confirmado", "ordem")
    list_editable = ("ordem",)
    list_filter = ("confirmado",)


@admin.register(AreaActuacao)
class AreaActuacaoAdmin(PublicavelAdmin):
    caminho_no_site = "/solucoes/{slug}/"
    list_display = ("nome", "icone", "estado", "pagina_propria", "ordem", "actualizado_em")
    list_filter = ("estado_editorial", "pagina_propria")
    search_fields = ("nome", "resumo")
    readonly_fields = ("pre_visualizacao", "publicado_em")
    fieldsets = (
        (
            "Geral",
            {
                "classes": ["tab"],
                "fields": (
                    "nome",
                    "slug",
                    "icone",
                    "resumo",
                    "pagina_propria",
                    "ordem",
                    "estado_editorial",
                    "publicado_em",
                ),
            },
        ),
        (
            "Conteúdo",
            {"classes": ["tab"], "fields": ("descricao", "pre_visualizacao", "entregaveis")},
        ),
        ("SEO", {"classes": ["tab"], "fields": ("seo_descricao",)}),
    )

    @display(description="Pré-visualização")
    def pre_visualizacao(self, obj: AreaActuacao) -> str:
        return markdown_seguro(obj.descricao)


@admin.register(Principio)
class PrincipioAdmin(InstitucionalAdmin):
    list_display = ("nome", "icone", "ordem")
    list_editable = ("ordem",)


@admin.register(PassoMetodo)
class PassoMetodoAdmin(InstitucionalAdmin):
    list_display = ("numero", "nome", "fase", "descricao")
    list_filter = ("fase",)


@admin.register(PadraoEngenharia)
class PadraoEngenhariaAdmin(InstitucionalAdmin):
    list_display = ("nome", "icone", "ordem")
    list_editable = ("ordem",)


@admin.register(AreaColaboracao)
class AreaColaboracaoAdmin(InstitucionalAdmin):
    list_display = ("nome", "activa", "ordem")
    list_editable = ("activa", "ordem")


@admin.register(PaginaLegal)
class PaginaLegalAdmin(PublicavelAdmin):
    caminho_no_site = "/{slug}/"
    list_display = ("titulo", "estado", "validada_por_jurista", "actualizada_em")
    readonly_fields = ("pre_visualizacao", "publicado_em")
    fieldsets = (
        (
            "Geral",
            {
                "classes": ["tab"],
                "fields": (
                    "slug",
                    "titulo",
                    "actualizada_em",
                    "validada_por_jurista",
                    "estado_editorial",
                    "publicado_em",
                ),
            },
        ),
        ("Conteúdo", {"classes": ["tab"], "fields": ("conteudo", "pre_visualizacao")}),
    )

    def view_on_site(self, obj: PaginaLegal) -> str | None:  # type: ignore[override]
        from django.conf import settings

        return f"{settings.FRONTEND_URL}/{obj.slug}/" if obj.esta_publicado else None

    @display(description="Pré-visualização")
    def pre_visualizacao(self, obj: PaginaLegal) -> str:
        return markdown_seguro(obj.conteudo)
