"""Regras de publicação do portefólio (04 §5): um caso válido e um inválido por regra."""

from datetime import date, timedelta

import pytest
from django.core.exceptions import ValidationError

from apps.nucleo.enums import EstadoEditorial, Fase
from apps.nucleo.tests.fabricas import AreaFactory, LinkFactory, MarcoFactory, ProjectoFactory
from apps.portfolio.models import LinkPublico, Projecto

pytestmark = pytest.mark.django_db


def erros(obj) -> list[str]:
    with pytest.raises(ValidationError) as e:
        obj.full_clean()
    return e.value.messages


def test_projecto_valido_publica():
    ProjectoFactory().full_clean()


def test_so_institucionais():
    assert "Só projectos institucionais podem ser publicados (Documentação Oficial §6)." in erros(
        ProjectoFactory(institucional=False)
    )


@pytest.mark.parametrize("fase,rotulo", [(Fase.IDEIA, "Ideia"), (Fase.SUSPENSO, "Suspenso")])
def test_fase_nao_publicavel(fase, rotulo):
    assert f"A fase «{rotulo}» não é publicável." in erros(ProjectoFactory(fase=fase))


@pytest.mark.parametrize("fase", [Fase.DESCOBERTA, Fase.MVP, Fase.ENCERRADO])
def test_fase_publicavel(fase):
    ProjectoFactory(fase=fase).full_clean()


@pytest.mark.parametrize(
    "campo,valor", [("problema", ""), ("publico", ""), ("fase_actualizada_em", None)]
)
def test_campos_obrigatorios_para_publicar(campo, valor):
    projecto = ProjectoFactory(**{campo: valor})
    assert "Preencha o problema, o público e a data da fase." in erros(projecto)


def test_rascunho_nao_exige_campos():
    ProjectoFactory(problema="", estado_editorial=EstadoEditorial.RASCUNHO).full_clean()


def test_dominio_sensivel_exige_aviso():
    assert "Projectos em domínios sensíveis exigem aviso (§10)." in erros(
        ProjectoFactory(sensivel=True, aviso_dominio_sensivel="")
    )
    ProjectoFactory(
        sensivel=True, aviso_dominio_sensivel="Não substitui um profissional."
    ).full_clean()


def test_link_de_utilizacao_so_a_partir_do_piloto():
    projecto = ProjectoFactory(fase=Fase.PROTOTIPO)
    LinkPublico.objects.create(projecto=projecto, rotulo="Demo", url="https://x.ao", tipo="demo")
    assert "Só projectos em piloto ou produção podem ter link de utilização." in erros(projecto)
    projecto.fase = Fase.PILOTO
    projecto.full_clean()


def test_link_clean_bloqueia_demo_em_prototipo():
    link = LinkFactory(projecto__fase=Fase.PROTOTIPO, tipo="site")
    with pytest.raises(ValidationError):
        link.full_clean()
    LinkFactory(projecto__fase=Fase.PROTOTIPO, tipo="repositorio").full_clean()


def test_marco_concluido_exige_data():
    with pytest.raises(ValidationError) as e:
        MarcoFactory(estado="concluido", data=None).full_clean()
    assert "Um marco concluído exige data." in e.value.messages
    MarcoFactory(estado="concluido", data=date(2026, 12, 1)).full_clean()


def test_texto_proibido_bloqueia_publicacao():
    assert "Termo não permitido: «de ponta» (Documentação Oficial §7 e §13)." in erros(
        ProjectoFactory(resumo="Tecnologia de ponta para todos.")
    )


def test_placeholder_bloqueia_publicacao():
    assert "Termo não permitido: «[A CONFIRMAR]» (Documentação Oficial §7 e §13)." in erros(
        ProjectoFactory(problema="[A CONFIRMAR]")
    )


@pytest.mark.parametrize("nome", ["Talvion", "Lusona", "Imbono", "Cientificando AI"])
def test_projectos_excluidos_do_portfolio(nome):
    projecto = ProjectoFactory.build(nome=nome, area=AreaFactory(), estado_editorial="rascunho")
    with pytest.raises(ValidationError):
        projecto.full_clean()


def test_fase_posicao_e_desactualizacao():
    assert ProjectoFactory(fase=Fase.IDEIA).fase_posicao == 0
    assert ProjectoFactory(fase=Fase.MANUTENCAO).fase_posicao == 6
    assert ProjectoFactory(fase=Fase.SUSPENSO).fase_posicao is None
    antigo = ProjectoFactory(fase_actualizada_em=date.today() - timedelta(days=200))
    assert antigo.fase_desactualizada
    assert not ProjectoFactory().fase_desactualizada


def test_slug_automatico_unico_e_sem_acentos():
    a = ProjectoFactory(nome="Gestão Ágil", slug="")
    b = ProjectoFactory(nome="Gestão Ágil", slug="")
    assert a.slug == "gestao-agil"
    assert b.slug == "gestao-agil-2"
    a.save()
    assert Projecto.objects.get(pk=a.pk).slug == "gestao-agil"


def test_publicado_em_preenchido_ao_publicar():
    projecto = ProjectoFactory(estado_editorial="rascunho")
    assert projecto.publicado_em is None
    projecto.estado_editorial = "publicado"
    projecto.save()
    assert projecto.publicado_em is not None
    assert Projecto.objects.publicados().count() == 1
