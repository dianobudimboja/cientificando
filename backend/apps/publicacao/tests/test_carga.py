import json
from io import StringIO

import pytest
from django.core.management import CommandError, call_command

from apps.institucional.models import AreaActuacao, Canal, Organizacao, PaginaLegal
from apps.nucleo.enums import EstadoEditorial
from apps.participacoes.models import Participacao
from apps.pessoas.models import Membro
from apps.portfolio.models import Projecto

pytestmark = pytest.mark.django_db


def carregar(**kw) -> str:
    saida = StringIO()
    call_command("carregar_dados_oficiais", stdout=saida, **kw)
    return saida.getvalue()


def contagens():
    return {
        m.__name__: m.objects.count()
        for m in (Organizacao, Canal, AreaActuacao, Projecto, Membro, Participacao, PaginaLegal)
    }


def test_carga_oficial_e_idempotente():
    """Aceitação da Fase 2: o comando corre duas vezes sem duplicar nada."""
    carregar()
    primeira = contagens()
    carregar(forcar=True)
    assert contagens() == primeira
    assert primeira["AreaActuacao"] == 7 and primeira["Projecto"] == 5 and primeira["Membro"] == 5


def test_estados_respeitam_decisoes_da_direccao():
    carregar()
    publicados = set(Projecto.objects.publicados().values_list("slug", flat=True))
    assert publicados == {"nexa", "agrointel"}
    assert Projecto.objects.get(slug="nexa").fase == "mvp"
    assert set(Participacao.objects.publicados().values_list("chave", flat=True)) == {
        "lispa-jumpstart-4",
        "angotic-2026",
    }
    assert not Participacao.objects.publicados().exclude(papel="participacao").exists()
    assert Membro.objects.publicados().count() == 5
    assert Membro.objects.get(fundador=True).slug == "diano-c-budimbo-ja"
    ruben = Membro.objects.get(slug="ruben-muapessa")
    assert not ruben.foto and not ruben.autoriza_foto
    assert Membro.objects.get(slug="rafael-m-muhilica").foto
    assert Canal.objects.filter(confirmado=True).count() == 1
    assert not PaginaLegal.objects.publicados().exists()


def test_notas_e_campos_de_confirmacao_ficam_internos():
    carregar()
    lispa = Participacao.objects.get(chave="lispa-jumpstart-4")
    assert lispa.nota == ""
    assert "seleccionado" in lispa.notas_internas
    assert "Fase confirmada" in Projecto.objects.get(slug="agrointel").notas_internas


def test_publicado_que_falha_regras_fica_em_rascunho(tmp_path, settings):
    dados = json.loads(settings.DADOS_OFICIAIS.read_text(encoding="utf-8"))
    dados["participacoes"] = [
        {
            "chave": "pmi",
            "programa": "PMI Hackathon",
            "papel": "vencedor",
            "categoria": "",
            "evidencia_url": "",
            "estado_editorial": "publicado",
        }
    ]
    ficheiro = tmp_path / "dados.json"
    ficheiro.write_text(json.dumps(dados), encoding="utf-8")
    saida = carregar(ficheiro=ficheiro)
    assert "RASCUNHO" in saida
    assert Participacao.objects.get(chave="pmi").estado_editorial == EstadoEditorial.RASCUNHO


def test_ficheiro_inexistente(tmp_path):
    with pytest.raises(CommandError):
        carregar(ficheiro=tmp_path / "nao-existe.json")


def test_verificar_conteudo():
    carregar()
    saida = StringIO()
    call_command("verificar_conteudo", stdout=saida)
    assert "sem problemas" in saida.getvalue()
    Projecto.objects.filter(slug="nexa").update(resumo="Solução disruptiva")
    with pytest.raises(CommandError):
        call_command("verificar_conteudo", stdout=StringIO(), stderr=StringIO())


def test_recusa_carregar_outra_vez_sem_forcar():
    """Fase 9, ponto 5: com projectos na BD, a carga exige --forcar e não toca em nada."""
    carregar()
    nexa = Projecto.objects.get(slug="nexa")
    nexa.resumo = "Editado no admin."
    nexa.save(update_fields=["resumo"])
    with pytest.raises(CommandError, match="--forcar"):
        carregar()
    nexa.refresh_from_db()
    assert nexa.resumo == "Editado no admin."


def test_forcar_repoe_o_json():
    carregar()
    Projecto.objects.filter(slug="nexa").update(resumo="Editado no admin.")
    carregar(forcar=True)
    assert Projecto.objects.get(slug="nexa").resumo != "Editado no admin."
