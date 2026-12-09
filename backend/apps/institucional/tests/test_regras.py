import pytest
from django.core.exceptions import ValidationError

from apps.institucional.models import Canal, Organizacao
from apps.nucleo.tests.fabricas import (
    AreaFactory,
    OrganizacaoFactory,
    PaginaLegalFactory,
    PrincipioFactory,
)

pytestmark = pytest.mark.django_db


def test_organizacao_singleton_e_whatsapp():
    org = OrganizacaoFactory()
    OrganizacaoFactory(nome="Cientificando")
    assert Organizacao.objects.count() == 1
    assert Organizacao.obter().pk == 1
    assert org.whatsapp_url == "https://wa.me/244900000000"
    org.whatsapp_confirmado = False
    assert org.whatsapp_url is None


def test_organizacao_rejeita_termos_e_listas_invalidas():
    with pytest.raises(ValidationError):
        OrganizacaoFactory(proposta_valor="Somos líder de mercado").full_clean()
    with pytest.raises(ValidationError):
        OrganizacaoFactory(missao_na_pratica="texto").full_clean()


def test_canal_confirmado_exige_url():
    with pytest.raises(ValidationError):
        Canal(tipo="instagram", confirmado=True, url="").full_clean()
    Canal(tipo="instagram", confirmado=False, url="").full_clean()


def test_area_entregaveis_maximo_6():
    with pytest.raises(ValidationError):
        AreaFactory(entregaveis=[f"E{i}" for i in range(7)]).full_clean()
    AreaFactory().full_clean()


def test_area_icone_fora_da_whitelist():
    with pytest.raises(ValidationError):
        AreaFactory(icone="rocket").full_clean()


def test_principio_valida_texto():
    with pytest.raises(ValidationError):
        PrincipioFactory(descricao="Uma abordagem disruptiva").full_clean()


def test_pagina_legal_so_publica_validada_por_jurista():
    with pytest.raises(ValidationError) as e:
        PaginaLegalFactory(validada_por_jurista=False).full_clean()
    assert "jurista" in e.value.messages[0]
    PaginaLegalFactory(slug="termos", titulo="Termos").full_clean()
