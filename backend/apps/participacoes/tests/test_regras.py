import pytest
from django.core.exceptions import ValidationError

from apps.nucleo.enums import Papel
from apps.nucleo.tests.fabricas import ParticipacaoFactory, ProgramaFactory

pytestmark = pytest.mark.django_db


def mensagens(obj):
    with pytest.raises(ValidationError) as e:
        obj.full_clean()
    return e.value.messages


def test_participacao_valida():
    ParticipacaoFactory().full_clean()


def test_pmi_vencedor_sem_evidencia_falha():
    """Aceitação da Fase 2: «PMI Hackathon / vencedor» sem evidência não se publica."""
    pmi = ParticipacaoFactory(
        programa=ProgramaFactory(nome_oficial="PMI Hackathon"),
        papel=Papel.VENCEDOR,
        categoria="Geral",
    )
    assert "Finalista, seleccionado e vencedor exigem evidência (§6)." in mensagens(pmi)
    pmi.evidencia_url = "https://exemplo.ao/resultado"
    pmi.full_clean()


@pytest.mark.parametrize("papel", [Papel.REGISTO, Papel.CANDIDATURA])
def test_registo_e_candidatura_nao_publicaveis(papel):
    assert "Registo e candidatura não são publicáveis como resultado." in mensagens(
        ParticipacaoFactory(papel=papel)
    )
    ParticipacaoFactory(papel=papel, estado_editorial="rascunho").full_clean()


@pytest.mark.parametrize("papel", [Papel.SELECCIONADO, Papel.FINALISTA])
def test_seleccionado_e_finalista_exigem_evidencia(papel):
    assert "Finalista, seleccionado e vencedor exigem evidência (§6)." in mensagens(
        ParticipacaoFactory(papel=papel)
    )
    ParticipacaoFactory(papel=papel, evidencia_url="https://exemplo.ao/prova").full_clean()


def test_vencedor_exige_categoria():
    assert "Indique a categoria em que a participação foi vencedora." in mensagens(
        ParticipacaoFactory(papel=Papel.VENCEDOR, evidencia_url="https://exemplo.ao/prova")
    )


def test_peso_e_texto():
    assert ParticipacaoFactory(papel=Papel.VENCEDOR).peso > ParticipacaoFactory().peso
    assert "Participação" in str(ParticipacaoFactory())
