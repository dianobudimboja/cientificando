"""Fase 9, ponto 10: variáveis sensíveis sem espaços nem quebras de linha em produção."""

import os
import subprocess
import sys
from pathlib import Path

import pytest
from django.core.exceptions import ImproperlyConfigured

from config.ambiente import SEM_ESPACOS, sem_espacos

BACKEND = Path(__file__).resolve().parents[3]

PRODUCAO = {
    "DJANGO_SETTINGS_MODULE": "config.settings.prod",
    "DJANGO_SECRET_KEY": "teste-chave-longa-apenas-para-verificar-o-arranque-0123456789",
    "DJANGO_ALLOWED_HOSTS": "api.exemplo.ao",
    "DJANGO_CSRF_TRUSTED_ORIGINS": "https://api.exemplo.ao",
    "DATABASE_URL": "postgres://u:p@localhost:5432/db",
    "FRONTEND_URL": "https://cientificando.vercel.app",
    "FRONTEND_API_KEY": "chave",
    "REVALIDATE_SECRET": "segredo",
    "CONTACTO_IP_SAL": "sal",
    "TURNSTILE_SECRET_KEY": "0x4AAAAAAAteste",
    "CLOUDINARY_URL": "cloudinary://chave:segredo@nuvem",
    "EMAIL_URL": "smtp+tls://resend:chave@smtp.resend.com:2587",
}


def importar_prod(**alteracoes: str) -> subprocess.CompletedProcess[str]:
    """Importa os settings de produção num processo limpo (como no arranque do Gunicorn)."""
    ambiente = {k: v for k, v in os.environ.items() if not k.startswith(("DJANGO_", "DATABASE_"))}
    ambiente.update(PRODUCAO | alteracoes)
    return subprocess.run(
        [sys.executable, "-c", "import django; django.setup()"],
        cwd=BACKEND,
        env=ambiente,
        capture_output=True,
        text=True,
        timeout=120,
        check=False,
    )


@pytest.mark.parametrize("valor", ["abc def", "abc\n", "\tabc", "abc\r\n"])
def test_sem_espacos_recusa(valor):
    with pytest.raises(ImproperlyConfigured, match="TURNSTILE_SECRET_KEY") as erro:
        sem_espacos("TURNSTILE_SECRET_KEY", valor)
    assert valor.strip() not in str(erro.value)  # a mensagem nunca mostra o valor


def test_sem_espacos_aceita():
    assert sem_espacos("FRONTEND_API_KEY", "abc-123_XYZ") == "abc-123_XYZ"


def test_lista_de_variaveis_verificadas():
    assert set(SEM_ESPACOS) == {
        "TURNSTILE_SECRET_KEY",
        "FRONTEND_API_KEY",
        "REVALIDATE_SECRET",
        "DATABASE_URL",
        "EMAIL_URL",
    }


def test_prod_arranca_com_valores_limpos():
    resultado = importar_prod()
    assert resultado.returncode == 0, resultado.stderr[-2000:]


@pytest.mark.parametrize("nome", SEM_ESPACOS)
def test_prod_falha_com_quebra_de_linha(nome):
    resultado = importar_prod(**{nome: PRODUCAO[nome] + "\n"})
    assert resultado.returncode != 0
    assert "ImproperlyConfigured" in resultado.stderr
    assert f"A variável {nome} contém espaços" in resultado.stderr
