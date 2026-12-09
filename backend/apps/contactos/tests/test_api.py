"""POST /contactos/ (05 e 04 §8)."""

from __future__ import annotations

import logging
from unittest import mock

import pytest
import requests
from django.core import mail
from django.urls import reverse

from apps.contactos.models import PedidoContacto
from apps.contactos.services import verificar_turnstile

pytestmark = pytest.mark.django_db
CHAVE = {"HTTP_X_FRONTEND_KEY": "chave-frontend-teste", "HTTP_X_VISITOR_IP": "102.0.0.1"}
URL = "/api/v1/contactos/"


def corpo(**extra: object) -> dict[str, object]:
    dados: dict[str, object] = {
        "nome": "Ana Teste",
        "email": "ana@exemplo.ao",
        "organizacao": "Exemplo, Lda.",
        "tipo": "software",
        "mensagem": "Precisamos de apoio para um sistema interno de gestão.",
        "consentimento": True,
        "website": "",
        "turnstile_token": "token-valido",
    }
    dados.update(extra)
    return dados


@pytest.fixture
def turnstile_ok():
    with mock.patch("apps.contactos.api.verificar_turnstile", return_value=True) as simulado:
        yield simulado


def test_url_coincide_com_o_contrato():
    assert reverse("api:contactos") == URL


def test_sem_chave_403(api, turnstile_ok):
    assert api.post(URL, corpo(), format="json").status_code == 403
    resposta = api.post(URL, corpo(), format="json", HTTP_X_FRONTEND_KEY="errada")
    assert resposta.status_code == 403
    assert PedidoContacto.objects.count() == 0


def test_turnstile_invalido_400(api):
    with mock.patch("apps.contactos.api.verificar_turnstile", return_value=False):
        resposta = api.post(URL, corpo(), format="json", **CHAVE)
    assert resposta.status_code == 400
    assert "turnstile_token" in resposta.json()["erros"]
    assert PedidoContacto.objects.count() == 0


def test_validacao_mensagens_pt(api, turnstile_ok):
    resposta = api.post(
        URL,
        corpo(nome="A", email="invalido", mensagem="curta", consentimento=False),
        format="json",
        **CHAVE,
    )
    assert resposta.status_code == 400
    erros = resposta.json()["erros"]
    assert set(erros) >= {"nome", "email", "mensagem", "consentimento"}
    assert "2" in erros["nome"][0]


def test_honeypot_201_sem_gravar(api, turnstile_ok, django_capture_on_commit_callbacks):
    with django_capture_on_commit_callbacks(execute=True):
        resposta = api.post(URL, corpo(website="http://spam.example"), format="json", **CHAVE)
    assert resposta.status_code == 201
    assert resposta.json() == {"ok": True}
    assert PedidoContacto.objects.count() == 0
    assert len(mail.outbox) == 0
    turnstile_ok.assert_not_called()


def test_sexto_pedido_na_hora_429(api, turnstile_ok):
    for _ in range(5):
        assert api.post(URL, corpo(), format="json", **CHAVE).status_code == 201
    resposta = api.post(URL, corpo(), format="json", **CHAVE)
    assert resposta.status_code == 429
    assert resposta.json() == {"detail": "Demasiados pedidos. Tente novamente mais tarde."}
    outro_ip = {**CHAVE, "HTTP_X_VISITOR_IP": "102.0.0.2"}
    assert api.post(URL, corpo(), format="json", **outro_ip).status_code == 201


def test_sucesso_um_registo_e_um_email_apos_commit(
    api, turnstile_ok, django_capture_on_commit_callbacks
):
    with django_capture_on_commit_callbacks(execute=False) as callbacks:
        resposta = api.post(URL, corpo(), format="json", HTTP_X_VISITOR_UA="Teste/1.0", **CHAVE)
        assert len(mail.outbox) == 0  # o e-mail só sai depois do commit
    assert resposta.status_code == 201
    for callback in callbacks:
        callback()
    pedido = PedidoContacto.objects.get()
    assert pedido.estado == "novo"
    assert pedido.ip_hash and pedido.ip_hash != "102.0.0.1"
    assert pedido.user_agent == "Teste/1.0"
    assert len(mail.outbox) == 1
    assert mail.outbox[0].reply_to == ["ana@exemplo.ao"]


def test_verificar_turnstile(settings):
    resposta = mock.Mock()
    resposta.json.return_value = {"success": True}
    with mock.patch("apps.contactos.services.requests.post", return_value=resposta) as post:
        assert verificar_turnstile("token", "1.2.3.4") is True
    assert post.call_args.kwargs["data"]["remoteip"] == "1.2.3.4"
    assert verificar_turnstile("", "1.2.3.4") is False
    with mock.patch("apps.contactos.services.requests.post", side_effect=requests.ConnectionError):
        assert verificar_turnstile("token", "1.2.3.4") is False
    settings.TURNSTILE_SECRET_KEY = ""
    assert verificar_turnstile("", "1.2.3.4") is True


def test_turnstile_rejeitado_regista_error_codes_sem_token_nem_segredo(settings, caplog):
    """Fase 9, ponto 9b: o WARNING diz porquê, sem expor o token nem o segredo."""
    settings.TURNSTILE_SECRET_KEY = "segredo-de-teste"
    resposta = mock.Mock()
    resposta.json.return_value = {"success": False, "error-codes": ["timeout-or-duplicate"]}
    with (
        caplog.at_level(logging.WARNING, logger="apps.contactos"),
        mock.patch("apps.contactos.services.requests.post", return_value=resposta),
    ):
        assert verificar_turnstile("token-do-visitante", "1.2.3.4") is False
    avisos = [r for r in caplog.records if r.levelno == logging.WARNING]
    assert len(avisos) == 1
    assert "timeout-or-duplicate" in avisos[0].getMessage()
    assert avisos[0].turnstile_error_codes == ["timeout-or-duplicate"]
    assert "token-do-visitante" not in caplog.text
    assert "segredo-de-teste" not in caplog.text


def test_turnstile_rejeitado_mensagem_ao_visitante(api):
    with mock.patch("apps.contactos.api.verificar_turnstile", return_value=False):
        resposta = api.post(URL, corpo(), format="json", **CHAVE)
    assert resposta.json()["erros"]["turnstile_token"] == [
        "A verificação anti-spam expirou ou falhou. Aguarde o novo visto e envie outra vez."
    ]
