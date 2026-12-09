"""
Importa os pedidos de contacto do site antigo (04 §comandos; 10 §4).

Só os pedidos de contacto, como "arquivado". Nada mais: o conteúdo vem dos dados oficiais.
Telefone e orçamento não são importados (dados mínimos). O site antigo não registava
consentimento, por isso `consentimento` fica a False. Idempotente (e-mail + data de recepção).
"""

import sqlite3
from collections.abc import Iterator
from datetime import UTC, datetime
from typing import Any

from django.core.management.base import BaseCommand, CommandError, CommandParser
from django.db import transaction

from apps.contactos.models import PedidoContacto
from apps.nucleo.enums import EstadoPedido, TipoPedido

CONSULTA = (
    "SELECT name, email, company, project_type, message, created_at "
    "FROM contact_contactsubmission ORDER BY created_at"
)
# Tipos antigos → tipos oficiais (consultoria não existe na v3).
TIPOS = {
    "software": TipoPedido.SOFTWARE,
    "ia": TipoPedido.IA,
    "dados": TipoPedido.DADOS,
    "parceria": TipoPedido.PARCERIA,
}

Linha = tuple[str, str, str, str, str, Any]


def _ler(dsn: str) -> Iterator[Linha]:
    if dsn.startswith("sqlite:///"):
        ligacao = sqlite3.connect(f"file:{dsn.removeprefix('sqlite:///')}?mode=ro", uri=True)
        try:
            yield from ligacao.execute(CONSULTA)
        finally:
            ligacao.close()
        return
    import psycopg

    with (
        psycopg.connect(dsn, options="-c default_transaction_read_only=on") as pg,
        pg.cursor() as cursor,
    ):
        cursor.execute(CONSULTA)
        yield from cursor


def _data(valor: Any) -> datetime:
    data = valor if isinstance(valor, datetime) else datetime.fromisoformat(str(valor))
    return data if data.tzinfo else data.replace(tzinfo=UTC)


class Command(BaseCommand):
    help = "Importa os pedidos de contacto do site antigo para PedidoContacto (estado arquivado)."

    def add_arguments(self, parser: CommandParser) -> None:
        parser.add_argument(
            "--dsn",
            required=True,
            help="URL da BD antiga (postgres://… ou sqlite:///caminho). Aberta só para leitura.",
        )
        parser.add_argument("--simular", action="store_true", help="Conta sem gravar.")

    def handle(self, *args: Any, **opcoes: Any) -> None:
        try:
            linhas = list(_ler(opcoes["dsn"]))
        except Exception as erro:
            raise CommandError(
                f"Não foi possível ler a BD antiga: {erro.__class__.__name__}"
            ) from erro

        novos = ignorados = 0
        with transaction.atomic():
            for nome, email, empresa, tipo, mensagem, criado in linhas:
                quando = _data(criado)
                if PedidoContacto.objects.filter(email=email, criado_em=quando).exists():
                    ignorados += 1
                    continue
                novos += 1
                if opcoes["simular"]:
                    continue
                pedido = PedidoContacto.objects.create(
                    nome=(nome or "")[:150],
                    email=email,
                    organizacao=(empresa or "")[:150],
                    tipo=TIPOS.get(tipo, TipoPedido.OUTRO),
                    mensagem=(mensagem or "")[:5000],
                    consentimento=False,
                    estado=EstadoPedido.ARQUIVADO,
                    notas_internas="Importado do site anterior.",
                )
                # criado_em é auto_now_add: repõe-se a data original.
                PedidoContacto.objects.filter(pk=pedido.pk).update(criado_em=quando)
            if opcoes["simular"]:
                transaction.set_rollback(True)

        accao = "seriam importados" if opcoes["simular"] else "importados"
        self.stdout.write(
            self.style.SUCCESS(f"{len(linhas)} lidos; {novos} {accao}; {ignorados} já existiam.")
        )
