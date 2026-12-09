import csv
from typing import Any

from django.contrib import admin, messages
from django.db.models import QuerySet
from django.http import HttpRequest, HttpResponse
from unfold.admin import ModelAdmin
from unfold.decorators import display

from apps.nucleo.enums import EstadoPedido
from apps.publicacao.services import pode_publicar

from .models import PedidoContacto


@admin.register(PedidoContacto)
class PedidoContactoAdmin(ModelAdmin):  # type: ignore[type-arg]
    list_display = ("nome", "email", "tipo", "estado_rotulo", "atribuido_a", "criado_em")
    list_filter = ("estado", "tipo")
    search_fields = ("nome", "email", "organizacao", "mensagem")
    date_hierarchy = "criado_em"
    actions = ["marcar_respondido", "atribuir_a_mim", "exportar_csv"]
    readonly_fields = (
        "nome",
        "email",
        "organizacao",
        "tipo",
        "mensagem",
        "consentimento",
        "criado_em",
        "ip_hash",
        "user_agent",
    )
    fieldsets = (
        (
            "Pedido",
            {
                "fields": (
                    "nome",
                    "email",
                    "organizacao",
                    "tipo",
                    "mensagem",
                    "consentimento",
                    "criado_em",
                )
            },
        ),
        ("Tratamento", {"fields": ("estado", "atribuido_a", "notas_internas")}),
        ("Técnico", {"classes": ["collapse"], "fields": ("ip_hash", "user_agent")}),
    )

    def has_add_permission(self, request: HttpRequest) -> bool:
        return False

    @display(
        description="Estado",
        label={
            "Novo": "danger",
            "Em análise": "warning",
            "Respondido": "success",
            "Arquivado": "info",
        },
        ordering="estado",
    )
    def estado_rotulo(self, obj: PedidoContacto) -> str:
        return obj.get_estado_display()

    @admin.action(description="Marcar como respondido")
    def marcar_respondido(self, request: HttpRequest, queryset: QuerySet[Any]) -> None:
        n = queryset.update(estado=EstadoPedido.RESPONDIDO)
        self.message_user(request, f"{n} pedido(s) marcados como respondidos.", messages.SUCCESS)

    @admin.action(description="Atribuir a mim")
    def atribuir_a_mim(self, request: HttpRequest, queryset: QuerySet[Any]) -> None:
        n = queryset.update(atribuido_a=request.user, estado=EstadoPedido.EM_ANALISE)
        self.message_user(request, f"{n} pedido(s) atribuídos a si.", messages.SUCCESS)

    @admin.action(description="Exportar CSV (Direcção)")
    def exportar_csv(self, request: HttpRequest, queryset: QuerySet[Any]) -> HttpResponse | None:
        if not pode_publicar(request.user):
            self.message_user(request, "Só a Direcção pode exportar pedidos.", messages.ERROR)
            return None
        resposta = HttpResponse(content_type="text/csv; charset=utf-8")
        resposta["Content-Disposition"] = 'attachment; filename="pedidos-de-contacto.csv"'
        resposta.write("﻿")
        escritor = csv.writer(resposta)
        escritor.writerow(
            ["Recebido em", "Nome", "E-mail", "Organização", "Tipo", "Estado", "Mensagem"]
        )
        for p in queryset:
            escritor.writerow(
                [
                    p.criado_em.isoformat(),
                    p.nome,
                    p.email,
                    p.organizacao,
                    p.get_tipo_display(),
                    p.get_estado_display(),
                    p.mensagem,
                ]
            )
        return resposta
