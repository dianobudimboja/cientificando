"""Bases do admin editorial: fluxo de estados, acções, histórico e pré-visualização."""

from __future__ import annotations

from typing import Any

import markdown
import nh3
from django import forms
from django.conf import settings
from django.contrib import admin, messages
from django.core.exceptions import PermissionDenied, ValidationError
from django.db.models import QuerySet
from django.http import HttpRequest
from django.utils.safestring import SafeString, mark_safe
from simple_history.admin import SimpleHistoryAdmin
from unfold.admin import ModelAdmin
from unfold.decorators import display

from apps.nucleo.enums import EstadoEditorial

CORES_ESTADO = {
    EstadoEditorial.RASCUNHO.label: "warning",
    EstadoEditorial.REVISAO.label: "info",
    EstadoEditorial.PUBLICADO.label: "success",
    EstadoEditorial.ARQUIVADO.label: "danger",
}
ESTADOS_SO_DIRECCAO = {EstadoEditorial.PUBLICADO, EstadoEditorial.ARQUIVADO}


def markdown_seguro(texto: str) -> SafeString:
    """Converte Markdown em HTML sanitizado (só para pré-visualização no admin)."""
    html = markdown.markdown(texto or "", extensions=["extra", "sane_lists"])
    return mark_safe(nh3.clean(html))  # noqa: S308 - HTML sanitizado pelo nh3


class FormularioEditorial(forms.ModelForm):
    """Impede que quem não é da Direcção publique ou arquive pelo formulário."""

    pedido: HttpRequest | None = None

    def clean(self) -> dict[str, Any]:
        from apps.publicacao.services import pode_publicar

        dados = super().clean() or {}
        novo = dados.get("estado_editorial")
        anterior = self.initial.get("estado_editorial")
        utilizador = getattr(self.pedido, "user", None)
        if novo in ESTADOS_SO_DIRECCAO and novo != anterior and not pode_publicar(utilizador):
            raise ValidationError("Só a Direcção pode publicar ou arquivar. Submeta para revisão.")
        return dados


class RevalidarMixin:
    """Acção «Revalidar no site»: força a actualização imediata das páginas afectadas."""

    @admin.action(description="Revalidar no site")
    def accao_revalidar(self, request: HttpRequest, queryset: QuerySet[Any]) -> None:
        from apps.publicacao.revalidacao import enviar, tags_de

        tags = {tag for obj in queryset for tag in tags_de(obj)}
        if enviar(tags):
            self.message_user(request, "Pedido de revalidação enviado ao site.", messages.SUCCESS)  # type: ignore[attr-defined]
        else:
            self.message_user(  # type: ignore[attr-defined]
                request,
                "Não foi possível contactar o site. As páginas actualizam-se no ciclo diário.",
                messages.WARNING,
            )


class ContadorMedia:
    """Contadores de caracteres nos campos com limite (04 §6)."""

    class Media:
        js = ("gestao/contador.js",)


class PublicavelAdmin(RevalidarMixin, ContadorMedia, SimpleHistoryAdmin, ModelAdmin):  # type: ignore[type-arg]
    form = FormularioEditorial
    actions = ["accao_submeter", "accao_publicar", "accao_arquivar", "accao_revalidar"]
    list_filter_submit = True
    warn_unsaved_form = True
    caminho_no_site: str | None = None  # ex.: "/portfolio/{slug}/"

    def get_form(
        self, request: HttpRequest, obj: Any = None, change: bool = False, **kwargs: Any
    ) -> Any:
        formulario = super().get_form(request, obj, change, **kwargs)
        formulario.pedido = request
        return formulario

    def save_model(self, request: HttpRequest, obj: Any, form: Any, change: bool) -> None:
        obj._history_user = request.user
        super().save_model(request, obj, form, change)

    def view_on_site(self, obj: Any) -> str | None:  # type: ignore[override]
        if not self.caminho_no_site or not obj.esta_publicado:
            return None
        return settings.FRONTEND_URL + self.caminho_no_site.format(slug=getattr(obj, "slug", ""))

    @display(description="Estado", label=CORES_ESTADO, ordering="estado_editorial")
    def estado(self, obj: Any) -> str:
        return obj.get_estado_editorial_display()

    def _aplicar(
        self, request: HttpRequest, queryset: QuerySet[Any], funcao: Any, verbo: str
    ) -> None:
        ok = 0
        for obj in queryset:
            try:
                funcao(obj, request.user)
                ok += 1
            except PermissionDenied as erro:
                self.message_user(request, str(erro), messages.ERROR)
                return
            except ValidationError as erro:
                self.message_user(request, f"«{obj}»: {' '.join(erro.messages)}", messages.ERROR)
        if ok:
            self.message_user(request, f"{ok} registo(s) {verbo}.", messages.SUCCESS)

    @admin.action(description="Submeter para revisão")
    def accao_submeter(self, request: HttpRequest, queryset: QuerySet[Any]) -> None:
        from apps.publicacao.services import submeter_para_revisao

        self._aplicar(request, queryset, submeter_para_revisao, "submetido(s) para revisão")

    @admin.action(description="Publicar (Direcção)")
    def accao_publicar(self, request: HttpRequest, queryset: QuerySet[Any]) -> None:
        from apps.publicacao.services import publicar

        self._aplicar(request, queryset, publicar, "publicado(s)")

    @admin.action(description="Arquivar (Direcção)")
    def accao_arquivar(self, request: HttpRequest, queryset: QuerySet[Any]) -> None:
        from apps.publicacao.services import arquivar

        self._aplicar(request, queryset, arquivar, "arquivado(s)")


class InstitucionalAdmin(RevalidarMixin, ContadorMedia, SimpleHistoryAdmin, ModelAdmin):  # type: ignore[type-arg]
    """Conteúdo institucional sem fluxo editorial (sempre público; validado no clean)."""

    warn_unsaved_form = True
    actions = ["accao_revalidar"]

    def save_model(self, request: HttpRequest, obj: Any, form: Any, change: bool) -> None:
        obj._history_user = request.user
        super().save_model(request, obj, form, change)
