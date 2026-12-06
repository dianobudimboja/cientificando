import pytest
from django.core.exceptions import ValidationError
from django.core.files.uploadedfile import SimpleUploadedFile
from django.db import IntegrityError

from apps.nucleo.tests.fabricas import MembroFactory

pytestmark = pytest.mark.django_db

# GIF 1x1 válido
PIXEL = (
    b"GIF89a\x01\x00\x01\x00\x80\x00\x00\x00\x00\x00\xff\xff\xff!\xf9\x04\x01\x00\x00\x00\x00,"
    b"\x00\x00\x00\x00\x01\x00\x01\x00\x00\x02\x02D\x01\x00;"
)


def mensagens(obj):
    with pytest.raises(ValidationError) as e:
        obj.full_clean()
    return e.value.messages


def test_membro_valido():
    MembroFactory().full_clean()


def test_contributo_ceo_falha():
    """Aceitação da Fase 2: publicar um membro com o contributo «CEO da organização» falha."""
    assert "Termo não permitido: «CEO» (Documentação Oficial §7 e §13)." in mensagens(
        MembroFactory(contributo="CEO da organização")
    )


def test_funcao_por_validar_nao_publica():
    assert "A função tem de ser validada internamente antes de publicar (§7)." in mensagens(
        MembroFactory(funcao_validada=False)
    )
    MembroFactory(funcao_validada=False, estado_editorial="rascunho").full_clean()


def test_foto_sem_autorizacao_nao_publica():
    membro = MembroFactory(
        autoriza_foto=False, foto=SimpleUploadedFile("f.gif", PIXEL, content_type="image/gif")
    )
    assert "Sem autorização registada, a foto não é publicada." in mensagens(membro)
    assert not membro.foto_publica
    membro.autoriza_foto = True
    membro.full_clean()
    assert membro.foto_publica


@pytest.mark.parametrize(
    "areas", [[], ["direccao", "engenharia", "dados"], ["cargo"], ["dados", "dados"]]
)
def test_areas_funcionais_invalidas(areas):
    with pytest.raises(ValidationError):
        MembroFactory(areas=areas).full_clean()


def test_fundador_unico_no_clean_e_na_bd():
    MembroFactory(fundador=True)
    segundo = MembroFactory.build(fundador=True)
    with pytest.raises(ValidationError):
        segundo.full_clean()
    with pytest.raises(IntegrityError):
        MembroFactory(fundador=True)


def test_iniciais():
    assert MembroFactory(nome_publico="Rúben Muapessa").iniciais == "RM"
    assert MembroFactory(nome_publico="Diano C. Budimbo Já").iniciais == "DJ"
