import json
import logging
from io import StringIO

import pytest
from django.contrib.auth.models import User
from django.core.management import CommandError, call_command
from django.test import RequestFactory
from django_otp.plugins.otp_totp.models import TOTPDevice
from rest_framework import exceptions
from rest_framework.response import Response

from apps.nucleo.admin_site import etiqueta_ambiente, navegacao, prefixo_ambiente
from apps.nucleo.api import CACHE_PUBLICO, CachePublicoMixin, tratar_excepcao
from apps.nucleo.registos import FormatadorJSON


@pytest.mark.django_db
def test_configurar_2fa_cria_dispositivo_e_recusa_duplicado():
    User.objects.create_user("editor", password="palavra-passe-longa-1")
    saida = StringIO()
    call_command("configurar_2fa", "editor", stdout=saida)
    assert "otpauth://" in saida.getvalue()
    assert TOTPDevice.objects.filter(user__username="editor", confirmed=True).count() == 1
    with pytest.raises(CommandError):
        call_command("configurar_2fa", "editor", stdout=StringIO())
    call_command("configurar_2fa", "editor", "--substituir", stdout=StringIO())
    assert TOTPDevice.objects.filter(user__username="editor").count() == 1
    with pytest.raises(CommandError):
        call_command("configurar_2fa", "inexistente", stdout=StringIO())


def test_formatador_json():
    registo = logging.makeLogRecord(
        {"name": "apps.teste", "levelname": "INFO", "msg": "Olá %s", "args": ("mundo",), "tags": 3}
    )
    dados = json.loads(FormatadorJSON().format(registo))
    assert dados["mensagem"] == "Olá mundo"
    assert dados["nivel"] == "INFO"
    assert dados["tags"] == 3


def test_tratar_excepcao_formatos():
    validacao = tratar_excepcao(exceptions.ValidationError({"nome": ["Obrigatório."]}), {})
    assert validacao is not None and validacao.data == {"erros": {"nome": ["Obrigatório."]}}
    lista = tratar_excepcao(exceptions.ValidationError(["Erro geral."]), {})
    assert lista is not None and lista.data == {"erros": {"geral": ["Erro geral."]}}
    limite = tratar_excepcao(exceptions.Throttled(wait=60), {})
    assert limite is not None
    assert limite.data == {"detail": "Demasiados pedidos. Tente novamente mais tarde."}
    assert tratar_excepcao(ValueError("x"), {}) is None


def test_cache_publico_mixin():
    class Base:
        def finalize_response(self, request, response, *args, **kwargs):
            return response

    class Vista(CachePublicoMixin, Base):
        pass

    pedido = RequestFactory().get("/")
    pedido.method = "GET"
    resposta = Vista().finalize_response(pedido, Response({"ok": True}))
    assert "s-maxage=300" in resposta["Cache-Control"]
    assert CACHE_PUBLICO["stale_while_revalidate"] == 86400


def test_ambiente_e_navegacao(settings):
    pedido = RequestFactory().get("/gestao/")
    settings.DEBUG = True
    assert etiqueta_ambiente(pedido)[0] == "Desenvolvimento"
    assert prefixo_ambiente(pedido) == "[DEV]"
    settings.DEBUG = False
    settings.AMBIENTE = "preview"
    assert etiqueta_ambiente(pedido) == ["Preview", "info"]
    settings.AMBIENTE = ""
    assert etiqueta_ambiente(pedido)[0] == "Produção"
    titulos = [g["title"] for g in navegacao(pedido)]
    assert titulos[0] == "Início" and titulos[-1] == "Sistema"
