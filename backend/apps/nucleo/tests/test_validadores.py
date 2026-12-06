import pytest
from django.core.exceptions import ValidationError

from apps.nucleo.icones import ICONES_PERMITIDOS, validar_icone
from apps.nucleo.validators import termos_proibidos, validar_texto_institucional


@pytest.mark.parametrize(
    "texto,termo",
    [
        ("CEO da organização", "CEO"),
        ("cto e fundador", "CTO"),
        ("Head of Engineering", "Head of"),
        ("Tech Lead", "Lead"),
        ("Chief Data Officer", "Chief"),
        ("Founder & Engineer", "Founder"),
        ("TODO: rever", "TODO"),
        ("Lorem ipsum dolor", "lorem"),
        ("Tecnologia de ponta", "de ponta"),
        ("Uma solução revolucionária", "revolucionário"),
        ("Modelo disruptivo", "disruptivo"),
        ("Equipa world-class", "world-class"),
        ("Somos líder de mercado", "líder de mercado"),
        ("[A CONFIRMAR] texto", "[A CONFIRMAR]"),
    ],
)
def test_termos_proibidos_sao_detectados(texto, termo):
    assert termo in termos_proibidos(texto)
    with pytest.raises(ValidationError) as erro:
        validar_texto_institucional(texto)
    assert f"«{termo}»" in erro.value.messages[0]


@pytest.mark.parametrize(
    "texto",
    [
        "Direcção institucional, orientação estratégica, produto e liderança tecnológica.",
        "Todo o trabalho é documentado.",  # "todo" é português
        "Cooperação com instituições.",
        "",
        None,
    ],
)
def test_texto_institucional_valido(texto):
    assert termos_proibidos(texto) == []
    validar_texto_institucional(texto)


def test_icones_whitelist():
    validar_icone("code-xml")
    assert "brain-circuit" in ICONES_PERMITIDOS
    with pytest.raises(ValidationError):
        validar_icone("rocket")
