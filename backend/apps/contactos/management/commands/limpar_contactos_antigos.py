"""Retenção dos pedidos de contacto (04 §contactos; política de privacidade: 24 meses)."""

from datetime import datetime, timedelta
from typing import Any

from django.core.management.base import BaseCommand, CommandError, CommandParser
from django.db import transaction
from django.utils import timezone

from apps.contactos.models import PedidoContacto


def meses_atras(agora: datetime, meses: int) -> datetime:
    """A mesma hora, `meses` meses antes (o dia é limitado ao último dia do mês de destino)."""
    total = agora.year * 12 + (agora.month - 1) - meses
    ano, mes = divmod(total, 12)
    mes += 1
    seguinte = datetime(ano + (mes // 12), mes % 12 + 1, 1, tzinfo=agora.tzinfo)
    ultimo_dia = (seguinte - timedelta(days=1)).day
    return agora.replace(year=ano, month=mes, day=min(agora.day, ultimo_dia))


class Command(BaseCommand):
    help = "Apaga os pedidos de contacto (e o seu histórico) com mais de N meses. Por defeito, 24."

    def add_arguments(self, parser: CommandParser) -> None:
        parser.add_argument("--meses", type=int, default=24, help="Prazo de retenção em meses.")
        parser.add_argument(
            "--simular", action="store_true", help="Mostra quantos seriam apagados, sem apagar."
        )

    def handle(self, *args: Any, **opcoes: Any) -> None:
        meses: int = opcoes["meses"]
        if meses < 1:
            raise CommandError("--meses tem de ser pelo menos 1.")
        limite = meses_atras(timezone.now(), meses)
        antigos = PedidoContacto.objects.filter(criado_em__lt=limite)
        ids = list(antigos.values_list("pk", flat=True))
        if opcoes["simular"]:
            self.stdout.write(
                f"{len(ids)} pedido(s) anteriores a {limite:%Y-%m-%d} seriam apagados."
            )
            return
        with transaction.atomic():
            apagados, _ = PedidoContacto.objects.filter(pk__in=ids).delete()
            # Depois: apagar um pedido cria um registo de histórico "-" que também sai.
            PedidoContacto.history.model.objects.filter(id__in=ids).delete()  # type: ignore[attr-defined]
        self.stdout.write(
            self.style.SUCCESS(f"{apagados} pedido(s) anteriores a {limite:%Y-%m-%d} apagados.")
        )
