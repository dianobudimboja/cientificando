"""Catálogo PT-PT do admin (Unfold, django-axes e simple-history)."""

import gettext
from pathlib import Path

import pytest
from django.apps import apps
from django.conf import settings
from django.utils import translation

from apps.nucleo.traducoes import compilar_mo, ler_po

PO = Path(settings.LOCALE_PATHS[0]) / "pt_PT" / "LC_MESSAGES" / "django.po"


def test_mo_corresponde_ao_po():
    """Quem editar o .po tem de correr `manage.py compilar_traducoes`."""
    esperado = compilar_mo(ler_po(PO.read_text(encoding="utf-8")))
    assert PO.with_suffix(".mo").read_bytes() == esperado


def test_mo_e_legivel_pelo_gettext():
    with PO.with_suffix(".mo").open("rb") as f:
        catalogo = gettext.GNUTranslations(f)
    assert catalogo.gettext("Return to site") == "Voltar ao site"
    assert catalogo.info()["language"] == "pt_PT"


@pytest.mark.parametrize(
    ("ingles", "portugues"),
    [
        ("Return to site", "Voltar ao site"),
        ("Search apps and models...", "Pesquisar aplicações e modelos…"),
        ("Change History", "Histórico de alterações"),
        ("access attempts", "tentativas de acesso"),
        ("access failures", "falhas de acesso"),
        ("access logs", "registos de acesso"),
        ("IP Address", "Endereço IP"),
    ],
)
def test_textos_do_admin_em_pt_pt(ingles, portugues):
    with translation.override("pt-pt"):
        assert translation.gettext(ingles) == portugues


def test_nome_da_app_do_axes():
    assert apps.get_app_config("axes").verbose_name == "Bloqueio de tentativas de entrada"


def test_leitor_do_po_trata_continuacoes_e_ignora_vazios():
    po = (
        'msgid ""\nmsgstr "X: y\\n"\n\n'
        'msgid "a"\n"b"\nmsgstr "c"\n"d"\n\n'
        'msgid "vazio"\nmsgstr ""\n'
    )
    assert ler_po(po) == {"": "X: y\n", "ab": "cd"}
