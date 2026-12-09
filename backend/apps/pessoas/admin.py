from django import forms
from django.contrib import admin
from unfold.decorators import display
from unfold.widgets import UnfoldBooleanWidget

from apps.nucleo.admin_base import FormularioEditorial, PublicavelAdmin
from apps.nucleo.enums import AreaFuncional

from .models import Membro


class FormularioMembro(FormularioEditorial):
    areas = forms.MultipleChoiceField(
        label="Áreas funcionais",
        choices=AreaFuncional.choices,
        widget=forms.CheckboxSelectMultiple,
        help_text="1 ou 2 áreas (Documentação Oficial §7). Não são cargos.",
    )

    class Meta:
        model = Membro
        fields = "__all__"
        widgets = {"fundador": UnfoldBooleanWidget}


@admin.register(Membro)
class MembroAdmin(PublicavelAdmin):
    form = FormularioMembro
    caminho_no_site = "/organizacao/equipa/"
    list_display = (
        "nome_publico",
        "areas_rotulo",
        "estado",
        "fundador",
        "funcao_validada",
        "autoriza_foto",
        "ordem",
    )
    list_filter = ("estado_editorial", "funcao_validada", "autoriza_foto")
    search_fields = ("nome_publico", "contributo")
    readonly_fields = ("publicado_em",)
    fieldsets = (
        (
            "Geral",
            {
                "classes": ["tab"],
                "fields": (
                    "nome_publico",
                    "slug",
                    "fundador",
                    "areas",
                    "contributo",
                    "ordem",
                    "estado_editorial",
                    "publicado_em",
                ),
            },
        ),
        (
            "Validação e foto",
            {
                "classes": ["tab"],
                "fields": ("funcao_validada", "autoriza_foto", "autorizacao_registada_em", "foto"),
            },
        ),
        (
            "Ligações",
            {"classes": ["tab"], "fields": ("linkedin_url", "github_url", "notas_internas")},
        ),
    )

    @display(description="Áreas funcionais")
    def areas_rotulo(self, obj: Membro) -> str:
        return ", ".join(AreaFuncional(a).label for a in obj.areas if a in AreaFuncional.values)
