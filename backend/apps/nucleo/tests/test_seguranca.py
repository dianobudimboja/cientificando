"""Cabeçalhos de segurança do backend (09, Fase 8; 05 §segurança)."""

import pytest
from django.test import Client

pytestmark = pytest.mark.django_db


@pytest.mark.parametrize("caminho", ["/api/v1/organizacao/", "/gestao/login/"])
def test_cabecalhos_de_seguranca(client: Client, caminho: str) -> None:
    resposta = client.get(caminho)
    assert resposta["X-Frame-Options"] == "DENY"
    assert resposta["X-Content-Type-Options"] == "nosniff"
    assert resposta["Referrer-Policy"] == "strict-origin-when-cross-origin"
    assert resposta["Cross-Origin-Opener-Policy"] == "same-origin"


def test_admin_tem_csp_restritiva(client: Client) -> None:
    csp = client.get("/gestao/login/")["Content-Security-Policy"]
    assert "frame-ancestors 'none'" in csp
    assert "object-src 'none'" in csp
    assert "default-src 'self'" in csp


def test_api_publica_nao_aceita_escrita(client: Client) -> None:
    assert client.post("/api/v1/projectos/", {}).status_code == 405
    assert client.delete("/api/v1/organizacao/").status_code == 405


def test_sem_admin_no_caminho_por_defeito(client: Client) -> None:
    assert client.get("/admin/").status_code == 404
