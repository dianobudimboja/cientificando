import pytest
from django.core.exceptions import ValidationError

from apps.conhecimento.models import calcular_tempo_leitura
from apps.nucleo.tests.fabricas import ArtigoFactory, MembroFactory, VideoFactory

pytestmark = pytest.mark.django_db


def test_tempo_de_leitura():
    assert calcular_tempo_leitura("") == 1
    assert calcular_tempo_leitura("palavra " * 401) == 3
    assert ArtigoFactory(corpo="palavra " * 600).tempo_leitura == 3


def test_artigo_exige_autor_publicado():
    with pytest.raises(ValidationError):
        ArtigoFactory(autor=MembroFactory(estado_editorial="rascunho")).full_clean()
    ArtigoFactory().full_clean()


def test_artigo_slug_a_partir_do_titulo():
    assert ArtigoFactory(titulo="Introdução à IA").slug == "introducao-a-ia"


def test_video_so_youtube():
    with pytest.raises(ValidationError):
        VideoFactory(url_youtube="https://vimeo.com/1").full_clean()
    VideoFactory().full_clean()
