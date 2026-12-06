import pytest
from django.contrib.admin.sites import site
from django.contrib.auth.models import User
from django.urls import reverse

from apps.institucional.models import AreaActuacao
from apps.nucleo.enums import EstadoEditorial
from apps.nucleo.tests.fabricas import (
    AreaFactory,
    ArtigoFactory,
    OrganizacaoFactory,
    ParticipacaoFactory,
    PedidoFactory,
    ProjectoFactory,
    UtilizadorFactory,
)

pytestmark = pytest.mark.django_db


@pytest.fixture(autouse=True)
def _sem_2fa(settings):
    # A exigência de 2FA é testada em apps/nucleo/tests/test_sistema.py
    settings.GESTAO_EXIGE_2FA = False


def dados_area(area, estado):
    return {
        "nome": area.nome,
        "slug": area.slug,
        "icone": area.icone,
        "resumo": area.resumo,
        "pagina_propria": "on",
        "ordem": 1,
        "estado_editorial": estado,
        "descricao": "Descrição.",
        "entregaveis": '["Entregável"]',
        "seo_descricao": "",
    }


def test_editor_nao_publica_pelo_formulario(client):
    editor = UtilizadorFactory(username="editor", grupo="Editores")
    area = AreaFactory(estado_editorial=EstadoEditorial.RASCUNHO)
    client.force_login(editor)
    url = reverse("admin:institucional_areaactuacao_change", args=[area.pk])
    resposta = client.post(url, dados_area(area, "publicado"))
    assert resposta.status_code == 200
    assert "Só a Direcção pode publicar" in resposta.content.decode()
    area.refresh_from_db()
    assert area.estado_editorial == EstadoEditorial.RASCUNHO
    # mas pode submeter para revisão
    resposta = client.post(url, dados_area(area, "revisao"))
    assert resposta.status_code == 302
    area.refresh_from_db()
    assert area.estado_editorial == EstadoEditorial.REVISAO


def test_direccao_publica_e_historico_regista_autor(client):
    direccao = UtilizadorFactory(username="direccao", grupo="Direcção")
    area = AreaFactory(estado_editorial=EstadoEditorial.REVISAO)
    client.force_login(direccao)
    url = reverse("admin:institucional_areaactuacao_change", args=[area.pk])
    resposta = client.post(url, dados_area(area, "publicado"))
    assert resposta.status_code == 302
    area = AreaActuacao.objects.get(pk=area.pk)
    assert area.estado_editorial == EstadoEditorial.PUBLICADO
    assert area.history.first().history_user == direccao


def test_accao_publicar_editor_recusada(client):
    editor = UtilizadorFactory(username="editor", grupo="Editores")
    projecto = ProjectoFactory(estado_editorial=EstadoEditorial.REVISAO)
    client.force_login(editor)
    resposta = client.post(
        reverse("admin:portfolio_projecto_changelist"),
        {"action": "accao_publicar", "_selected_action": [projecto.pk]},
        follow=True,
    )
    assert "Só a Direcção pode publicar." in resposta.content.decode()
    projecto.refresh_from_db()
    assert projecto.estado_editorial == EstadoEditorial.REVISAO


def test_accao_publicar_mostra_erros_das_regras(client):
    client.force_login(UtilizadorFactory(username="direccao", grupo="Direcção"))
    projecto = ProjectoFactory(estado_editorial=EstadoEditorial.REVISAO, institucional=False)
    resposta = client.post(
        reverse("admin:portfolio_projecto_changelist"),
        {"action": "accao_publicar", "_selected_action": [projecto.pk]},
        follow=True,
    )
    assert "Só projectos institucionais" in resposta.content.decode()


def test_todas_as_paginas_do_admin_abrem(client):
    raiz = User.objects.create_superuser("raiz", "r@exemplo.ao", "palavra-passe-longa-1")
    client.force_login(raiz)
    OrganizacaoFactory()
    ProjectoFactory()
    ParticipacaoFactory()
    ArtigoFactory()
    PedidoFactory()
    assert client.get(reverse("admin:index")).status_code == 200
    for modelo, _ in site._registry.items():
        meta = modelo._meta
        lista = reverse(f"admin:{meta.app_label}_{meta.model_name}_changelist")
        assert client.get(lista).status_code == 200, lista
        obj = modelo._default_manager.first()
        if obj is not None:
            ficha = reverse(f"admin:{meta.app_label}_{meta.model_name}_change", args=[obj.pk])
            assert client.get(ficha).status_code == 200, ficha


def test_contactos_accoes_e_csv(client):
    direccao = UtilizadorFactory(username="direccao", grupo="Direcção")
    client.force_login(direccao)
    pedido = PedidoFactory()
    url = reverse("admin:contactos_pedidocontacto_changelist")
    client.post(url, {"action": "atribuir_a_mim", "_selected_action": [pedido.pk]})
    pedido.refresh_from_db()
    assert pedido.atribuido_a == direccao and pedido.estado == "em_analise"
    client.post(url, {"action": "marcar_respondido", "_selected_action": [pedido.pk]})
    pedido.refresh_from_db()
    assert pedido.estado == "respondido"
    csv = client.post(url, {"action": "exportar_csv", "_selected_action": [pedido.pk]})
    assert csv["Content-Type"].startswith("text/csv")
    assert "pessoa@exemplo.ao" in csv.content.decode("utf-8-sig")


def test_editor_nao_exporta_csv(client):
    client.force_login(UtilizadorFactory(username="editor", grupo="Editores"))
    pedido = PedidoFactory()
    resposta = client.post(
        reverse("admin:contactos_pedidocontacto_changelist"),
        {"action": "exportar_csv", "_selected_action": [pedido.pk]},
        follow=True,
    )
    assert "Só a Direcção pode exportar" in resposta.content.decode()
