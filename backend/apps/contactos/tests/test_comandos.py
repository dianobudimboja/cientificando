import sqlite3
from datetime import UTC, datetime, timedelta
from io import StringIO
from pathlib import Path

import pytest
from django.core.management import CommandError, call_command
from django.utils import timezone

from apps.contactos.management.commands.limpar_contactos_antigos import meses_atras
from apps.contactos.models import PedidoContacto
from apps.nucleo.enums import EstadoPedido, TipoPedido

pytestmark = pytest.mark.django_db


def _pedido(dias: int) -> PedidoContacto:
    p = PedidoContacto.objects.create(
        nome="Pessoa",
        email=f"p{dias}@exemplo.org",
        tipo="outro",
        mensagem="x" * 30,
        consentimento=True,
    )
    PedidoContacto.objects.filter(pk=p.pk).update(criado_em=timezone.now() - timedelta(days=dias))
    return p


def test_meses_atras_limita_o_dia() -> None:
    assert meses_atras(datetime(2026, 3, 31, tzinfo=UTC), 1) == datetime(2026, 2, 28, tzinfo=UTC)
    assert meses_atras(datetime(2026, 12, 6, tzinfo=UTC), 24) == datetime(2024, 12, 6, tzinfo=UTC)
    assert meses_atras(datetime(2026, 1, 15, tzinfo=UTC), 13) == datetime(2024, 12, 15, tzinfo=UTC)


def test_limpar_apaga_so_os_antigos_e_o_historico() -> None:
    antigo, recente = _pedido(800), _pedido(30)
    saida = StringIO()
    call_command("limpar_contactos_antigos", "--meses", "24", stdout=saida)
    assert "1 pedido(s)" in saida.getvalue()
    assert list(PedidoContacto.objects.values_list("pk", flat=True)) == [recente.pk]
    assert not PedidoContacto.history.filter(id=antigo.pk).exists()


def test_limpar_simular_nao_apaga() -> None:
    _pedido(800)
    call_command("limpar_contactos_antigos", "--simular", stdout=StringIO())
    assert PedidoContacto.objects.count() == 1


def test_limpar_recusa_prazo_invalido() -> None:
    with pytest.raises(CommandError):
        call_command("limpar_contactos_antigos", "--meses", "0")


def _bd_antiga(caminho: Path) -> str:
    ligacao = sqlite3.connect(caminho)
    ligacao.execute(
        "CREATE TABLE contact_contactsubmission (id INTEGER PRIMARY KEY, name TEXT, email TEXT,"
        " company TEXT, phone TEXT, project_type TEXT, budget TEXT, message TEXT,"
        " created_at TEXT, handled INTEGER)"
    )
    ligacao.executemany(
        "INSERT INTO contact_contactsubmission"
        " (name, email, company, phone, project_type, budget, message, created_at, handled)"
        " VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
        [
            (
                "Ana",
                "ana@exemplo.org",
                "Org",
                "+244 900",
                "ia",
                "1000",
                "Mensagem A",
                "2025-03-01 10:00:00",
                1,
            ),
            (
                "Rui",
                "rui@exemplo.org",
                "",
                "",
                "consultoria",
                "",
                "Mensagem B",
                "2025-04-02 11:30:00",
                0,
            ),
        ],
    )
    ligacao.commit()
    ligacao.close()
    return f"sqlite:///{caminho}"


def test_importar_legado_arquiva_sem_dados_extra_e_e_idempotente(tmp_path: Path) -> None:
    dsn = _bd_antiga(tmp_path / "antiga.sqlite3")
    call_command("importar_legado", "--dsn", dsn, stdout=StringIO())
    assert PedidoContacto.objects.count() == 2
    ana = PedidoContacto.objects.get(email="ana@exemplo.org")
    assert ana.estado == EstadoPedido.ARQUIVADO
    assert ana.tipo == TipoPedido.IA
    assert ana.consentimento is False
    assert ana.criado_em == datetime(2025, 3, 1, 10, 0, tzinfo=UTC)
    assert "900" not in ana.notas_internas + ana.mensagem  # telefone e orçamento não entram
    assert PedidoContacto.objects.get(email="rui@exemplo.org").tipo == TipoPedido.OUTRO

    saida = StringIO()
    call_command("importar_legado", "--dsn", dsn, stdout=saida)
    assert PedidoContacto.objects.count() == 2
    assert "2 já existiam" in saida.getvalue()


def test_importar_legado_simular_nao_grava(tmp_path: Path) -> None:
    dsn = _bd_antiga(tmp_path / "antiga.sqlite3")
    call_command("importar_legado", "--dsn", dsn, "--simular", stdout=StringIO())
    assert PedidoContacto.objects.count() == 0


def test_importar_legado_falha_com_mensagem_clara(tmp_path: Path) -> None:
    with pytest.raises(CommandError, match="Não foi possível ler"):
        call_command("importar_legado", "--dsn", f"sqlite:///{tmp_path / 'nao-existe.sqlite3'}")
