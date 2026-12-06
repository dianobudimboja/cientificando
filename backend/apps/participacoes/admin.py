from django.contrib import admin
from unfold.decorators import display

from apps.nucleo.admin_base import InstitucionalAdmin, PublicavelAdmin

from .models import Participacao, Programa


@admin.register(Programa)
class ProgramaAdmin(InstitucionalAdmin):
    list_display = ("nome_oficial", "organizador", "url")
    search_fields = ("nome_oficial", "organizador")


@admin.register(Participacao)
class ParticipacaoAdmin(PublicavelAdmin):
    caminho_no_site = "/organizacao/#participacoes"
    list_display = (
        "programa",
        "edicao",
        "papel_rotulo",
        "estado",
        "com_evidencia",
        "projecto",
        "data",
    )
    list_filter = ("estado_editorial", "papel", "quem")
    search_fields = ("programa__nome_oficial", "edicao", "notas_internas")
    autocomplete_fields = ("programa", "membros")
    readonly_fields = ("publicado_em",)
    fieldsets = (
        (
            "Geral",
            {
                "classes": ["tab"],
                "fields": (
                    "chave",
                    "programa",
                    "edicao",
                    "data",
                    "papel",
                    "categoria",
                    "quem",
                    "membros",
                    "projecto",
                    "estado_editorial",
                    "publicado_em",
                ),
            },
        ),
        ("Evidência", {"classes": ["tab"], "fields": ("evidencia_url", "evidencia_ficheiro")}),
        ("Notas", {"classes": ["tab"], "fields": ("nota", "notas_internas")}),
    )

    @display(
        description="Papel",
        label={
            "Vencedor": "success",
            "Finalista": "success",
            "Seleccionado": "info",
            "Participação": "info",
            "Candidatura": "warning",
            "Registo": "warning",
        },
    )
    def papel_rotulo(self, obj: Participacao) -> str:
        return obj.get_papel_display()

    @display(description="Evidência", boolean=True)
    def com_evidencia(self, obj: Participacao) -> bool:
        return obj.tem_evidencia
