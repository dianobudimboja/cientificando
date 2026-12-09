"""Revalidação do frontend (03 §5 e 04 §8)."""

from __future__ import annotations

from unittest import mock

import pytest
import requests
from django.db import transaction

from apps.nucleo.tests.fabricas import (
    AreaFactory,
    ArtigoFactory,
    MarcoFactory,
    OrganizacaoFactory,
    ProjectoFactory,
    UtilizadorFactory,
)
from apps.publicacao import revalidacao

pytestmark = pytest.mark.django_db
POST = "apps.publicacao.revalidacao.requests.post"
OK = mock.Mock(status_code=200)


@pytest.fixture
def activa(settings):
    settings.REVALIDACAO_ACTIVA = True
    revalidacao._local.pendentes = None
    yield settings
    revalidacao._local.pendentes = None


def reiniciar() -> None:
    """Esquece o envio agendado pela preparação (o teste corre numa só transacção)."""
    revalidacao._local.pendentes = None


def tags_enviadas(post: mock.Mock) -> set[str]:
    return set(post.call_args.kwargs["json"]["tags"])


def test_gravar_projecto_envia_as_tags_certas(activa, django_capture_on_commit_callbacks):
    area = AreaFactory(slug="dados")
    reiniciar()
    with (
        mock.patch(POST, return_value=OK) as post,
        django_capture_on_commit_callbacks(execute=True),
    ):
        ProjectoFactory(nome="AgroIntel", area=area)
    assert post.call_count == 1
    assert {"projectos", "projecto:agrointel", "areas", "mapa-do-site"} <= tags_enviadas(post)
    assert post.call_args.args[0] == "http://frontend.teste/api/revalidate"
    assert post.call_args.kwargs["headers"] == {"x-revalidate-secret": "segredo-revalidacao-teste"}
    assert post.call_args.kwargs["timeout"] == 3


def test_tags_juntam_se_num_unico_pedido_por_transaccao(activa, django_capture_on_commit_callbacks):
    with (
        mock.patch(POST, return_value=OK) as post,
        django_capture_on_commit_callbacks(execute=True),
        transaction.atomic(),
    ):
        OrganizacaoFactory()
        ArtigoFactory(titulo="Primeiro artigo")
    assert post.call_count == 1
    assert {"organizacao", "artigos", "artigo:primeiro-artigo", "membros"} <= tags_enviadas(post)


def test_marco_revalida_o_projecto(activa, django_capture_on_commit_callbacks):
    projecto = ProjectoFactory(nome="Nexa")
    reiniciar()
    with (
        mock.patch(POST, return_value=OK) as post,
        django_capture_on_commit_callbacks(execute=True),
    ):
        MarcoFactory(projecto=projecto)
    assert "projecto:nexa" in tags_enviadas(post)


def test_apagar_tambem_revalida(activa, django_capture_on_commit_callbacks):
    projecto = ProjectoFactory(nome="Kiva")
    reiniciar()
    with (
        mock.patch(POST, return_value=OK) as post,
        django_capture_on_commit_callbacks(execute=True),
    ):
        projecto.delete()
    assert "projecto:kiva" in tags_enviadas(post)


def test_falha_de_rede_nao_levanta_excepcao(activa, django_capture_on_commit_callbacks, caplog):
    with (
        mock.patch(POST, side_effect=requests.ConnectTimeout("timeout")),
        django_capture_on_commit_callbacks(execute=True),
    ):
        ProjectoFactory()
    assert "Revalidação falhou" in caplog.text


def test_resposta_de_erro_e_registada(activa, caplog):
    with mock.patch(POST, return_value=mock.Mock(status_code=401)):
        assert revalidacao.enviar(["projectos"]) is False
    assert "HTTP 401" in caplog.text


def test_sem_segredo_nao_envia(activa):
    activa.REVALIDATE_SECRET = ""
    with mock.patch(POST, return_value=OK) as post:
        assert revalidacao.enviar(["projectos"]) is False
    post.assert_not_called()


def test_desactivada_nao_agenda(settings, django_capture_on_commit_callbacks):
    settings.REVALIDACAO_ACTIVA = False
    with (
        mock.patch(POST, return_value=OK) as post,
        django_capture_on_commit_callbacks(execute=True),
    ):
        ProjectoFactory()
    post.assert_not_called()


def test_modelo_nao_publico_sem_tags():
    assert revalidacao.tags_de(UtilizadorFactory.build()) == []


def test_transaccao_revertida_nao_bloqueia_as_seguintes(activa, django_capture_on_commit_callbacks):
    with mock.patch(POST, return_value=OK) as post:
        with pytest.raises(RuntimeError), transaction.atomic():
            ProjectoFactory(nome="Revertido")
            raise RuntimeError
        with django_capture_on_commit_callbacks(execute=True):
            ProjectoFactory(nome="Seguinte")
    assert post.call_count == 1
    assert "projecto:seguinte" in tags_enviadas(post)
    assert "projecto:revertido" not in tags_enviadas(post)


def test_accao_revalidar_no_admin(activa, rf):
    from django.contrib.messages.storage.fallback import FallbackStorage

    from apps.portfolio.admin import ProjectoAdmin
    from apps.portfolio.models import Projecto

    ProjectoFactory(nome="Nexa")
    modelo_admin = ProjectoAdmin(Projecto, admin_site=mock.Mock())
    pedido = rf.post("/")
    pedido.user = UtilizadorFactory()
    pedido.session = {}
    pedido._messages = FallbackStorage(pedido)
    with mock.patch(POST, return_value=mock.Mock(status_code=200)) as post:
        modelo_admin.accao_revalidar(pedido, Projecto.objects.all())
    assert "projecto:nexa" in tags_enviadas(post)
    with mock.patch(POST, side_effect=requests.ConnectionError):
        modelo_admin.accao_revalidar(pedido, Projecto.objects.all())
    textos = [str(m) for m in pedido._messages]
    assert any("enviado" in t for t in textos)
    assert any("Não foi possível" in t for t in textos)
