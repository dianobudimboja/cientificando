"""Tarefas do painel inicial do admin (03 §4)."""

from __future__ import annotations

from datetime import timedelta
from typing import Any

from django.db.models import Q
from django.http import HttpRequest
from django.urls import reverse
from django.utils import timezone

from apps.contactos.models import PedidoContacto
from apps.nucleo.enums import PAPEIS_COM_EVIDENCIA, EstadoEditorial, EstadoPedido
from apps.participacoes.models import Participacao
from apps.portfolio.models import DIAS_SEM_ACTUALIZACAO, Projecto


def tarefas_editoriais(request: HttpRequest) -> dict[str, Any]:
    limite = timezone.localdate() - timedelta(days=DIAS_SEM_ACTUALIZACAO)
    projectos = Projecto.objects.exclude(estado_editorial=EstadoEditorial.ARQUIVADO).filter(
        Q(fase_actualizada_em__isnull=True) | Q(fase_actualizada_em__lt=limite)
    )
    sem_evidencia = (
        Participacao.objects.exclude(estado_editorial=EstadoEditorial.ARQUIVADO)
        .filter(papel__in=PAPEIS_COM_EVIDENCIA, evidencia_url="")
        .filter(Q(evidencia_ficheiro="") | Q(evidencia_ficheiro__isnull=True))
        .select_related("programa")
    )
    por_tratar = PedidoContacto.objects.filter(estado=EstadoPedido.NOVO)
    em_revisao = sum(
        modelo.objects.filter(estado_editorial=EstadoEditorial.REVISAO).count()
        for modelo in (Projecto, Participacao)
    )
    return {
        "tarefas": [
            {
                "titulo": "Fases por actualizar",
                "descricao": f"Projectos sem actualização há mais de {DIAS_SEM_ACTUALIZACAO} dias",
                "total": projectos.count(),
                "unidade": "projectos",
                "itens": [p.nome for p in projectos[:5]],
                "link": reverse("admin:portfolio_projecto_changelist"),
            },
            {
                "titulo": "Participações sem evidência",
                "descricao": "Seleccionado, finalista ou vencedor sem prova anexada",
                "total": sem_evidencia.count(),
                "unidade": "participações",
                "itens": [str(p) for p in sem_evidencia[:5]],
                "link": reverse("admin:participacoes_participacao_changelist"),
            },
            {
                "titulo": "Pedidos por tratar",
                "descricao": f"Contactos novos · {em_revisao} conteúdos em revisão",
                "total": por_tratar.count(),
                "unidade": "pedidos",
                "itens": [],
                "link": reverse("admin:contactos_pedidocontacto_changelist")
                + "?estado__exact=novo",
            },
        ]
    }
