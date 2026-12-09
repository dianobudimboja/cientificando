import pytest
from django.contrib.auth.models import Group
from django.core.exceptions import PermissionDenied, ValidationError

from apps.nucleo.enums import EstadoEditorial
from apps.nucleo.tests.fabricas import ProjectoFactory, UtilizadorFactory
from apps.publicacao.services import arquivar, pode_publicar, publicar, submeter_para_revisao

pytestmark = pytest.mark.django_db


def test_grupos_criados_pela_migracao():
    direccao = Group.objects.get(name="Direcção")
    editores = Group.objects.get(name="Editores")
    assert direccao.permissions.filter(codename="delete_projecto").exists()
    assert editores.permissions.filter(codename="change_projecto").exists()
    assert not editores.permissions.filter(codename="delete_projecto").exists()


def test_editor_submete_mas_nao_publica():
    editor = UtilizadorFactory(grupo="Editores")
    projecto = ProjectoFactory(estado_editorial=EstadoEditorial.RASCUNHO)
    submeter_para_revisao(projecto, editor)
    assert projecto.estado_editorial == EstadoEditorial.REVISAO
    with pytest.raises(PermissionDenied):
        publicar(projecto, editor)
    with pytest.raises(PermissionDenied):
        arquivar(projecto, editor)
    assert not pode_publicar(editor)


def test_direccao_publica_e_historico_regista_autor():
    direccao = UtilizadorFactory(grupo="Direcção")
    projecto = ProjectoFactory(estado_editorial=EstadoEditorial.REVISAO)
    publicar(projecto, direccao)
    projecto.refresh_from_db()
    assert projecto.estado_editorial == EstadoEditorial.PUBLICADO
    ultimo = projecto.history.first()
    assert ultimo.history_user == direccao
    assert ultimo.history_change_reason == "Publicado"
    arquivar(projecto, direccao)
    assert projecto.history.first().estado_editorial == EstadoEditorial.ARQUIVADO


def test_publicar_corre_as_regras():
    direccao = UtilizadorFactory(grupo="Direcção")
    projecto = ProjectoFactory(estado_editorial=EstadoEditorial.REVISAO, institucional=False)
    with pytest.raises(ValidationError):
        publicar(projecto, direccao)


def test_sem_grupo_nao_submete():
    with pytest.raises(PermissionDenied):
        submeter_para_revisao(ProjectoFactory(), UtilizadorFactory())


def test_submeter_publicado_nao_muda():
    editor = UtilizadorFactory(grupo="Editores")
    projecto = ProjectoFactory()
    assert submeter_para_revisao(projecto, editor).estado_editorial == EstadoEditorial.PUBLICADO
