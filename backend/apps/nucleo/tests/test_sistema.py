import pytest
from django.contrib.auth.models import User
from django.test import Client
from django.urls import reverse
from django_otp.plugins.otp_totp.models import TOTPDevice


@pytest.mark.django_db
def test_saude(client: Client):
    resposta = client.get("/saude/")
    assert resposta.status_code == 200
    assert resposta.json() == {"estado": "ok", "bd": "ok", "armazenamento": "ok"}


@pytest.mark.django_db
def test_schema_openapi(client: Client):
    resposta = client.get("/api/schema/")
    assert resposta.status_code == 200
    assert b"openapi: 3.1.0" in resposta.content


@pytest.mark.django_db
def test_gestao_exige_2fa(client: Client):
    """Um superutilizador sem verificação OTP não entra no painel de /gestao/."""
    utilizador = User.objects.create_superuser("direccao", "d@exemplo.ao", "palavra-passe-longa-1")
    client.force_login(utilizador)
    resposta = client.get(reverse("admin:index"))
    assert resposta.status_code == 302
    assert "/gestao/login/" in resposta["Location"]


@pytest.mark.django_db
def test_login_sem_codigo_falha_e_com_codigo_entra(client: Client):
    from django_otp.oath import totp

    utilizador = User.objects.create_superuser("direccao", "d@exemplo.ao", "palavra-passe-longa-1")
    dispositivo = TOTPDevice.objects.create(user=utilizador, name="app", confirmed=True)
    url = reverse("admin:login")

    sem_codigo = client.post(url, {"username": "direccao", "password": "palavra-passe-longa-1"})
    assert sem_codigo.status_code == 200
    assert "código de verificação" in sem_codigo.content.decode()

    codigo = (
        f"{totp(dispositivo.bin_key, dispositivo.step, dispositivo.t0, dispositivo.digits):06d}"
    )
    com_codigo = client.post(
        url, {"username": "direccao", "password": "palavra-passe-longa-1", "otp_token": codigo}
    )
    assert com_codigo.status_code == 302, com_codigo.context["form"].errors
    painel = client.get(reverse("admin:index"))
    assert painel.status_code == 200
    assert "Painel editorial" in painel.content.decode()


def test_admin_nao_esta_em_admin(client: Client):
    assert client.get("/admin/").status_code == 404
