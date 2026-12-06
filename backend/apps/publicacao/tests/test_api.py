"""Contrato da API pública (docs/site/05-api.md): forma, só publicados, filtros, cache, queries."""

from __future__ import annotations

import pytest
from django.urls import reverse

from apps.nucleo.enums import EstadoEditorial, Fase, Papel
from apps.nucleo.tests.fabricas import (
    AreaFactory,
    AreaInvestigacaoFactory,
    ArtigoFactory,
    CanalFactory,
    CategoriaFactory,
    LinkFactory,
    MarcoFactory,
    MembroFactory,
    OrganizacaoFactory,
    PadraoFactory,
    PaginaLegalFactory,
    ParticipacaoFactory,
    PassoFactory,
    PrincipioFactory,
    ProjectoFactory,
    VideoFactory,
)

pytestmark = pytest.mark.django_db
RASCUNHO = EstadoEditorial.RASCUNHO
MAX_QUERIES = 6


def url(nome: str, **kwargs: str) -> str:
    return reverse(f"api:{nome}", kwargs=kwargs or None)


def test_cabecalhos_de_cache_e_etag(api):
    OrganizacaoFactory()
    resposta = api.get(url("organizacao"))
    assert resposta.status_code == 200
    controlo = resposta["Cache-Control"]
    for parte in ("public", "max-age=60", "s-maxage=300", "stale-while-revalidate=86400"):
        assert parte in controlo
    assert resposta.has_header("ETag")
    repetida = api.get(url("organizacao"), HTTP_IF_NONE_MATCH=resposta["ETag"])
    assert repetida.status_code == 304


def test_organizacao_so_canais_confirmados_e_whatsapp(api):
    OrganizacaoFactory()
    CanalFactory(tipo="youtube", confirmado=True)
    CanalFactory(tipo="linkedin", url="https://linkedin.com/x", confirmado=False)
    dados = api.get(url("organizacao")).json()
    assert dados["assinaturas"] == {
        "institucional": "Tecnologia • Inteligência • Impacto",
        "proposito": "Analisar • Compreender • Transformar",
    }
    assert [c["tipo"] for c in dados["canais"]] == ["youtube"]
    assert dados["whatsapp_url"] == "https://wa.me/244900000000"
    assert dados["email"] == "teste@exemplo.ao"


def test_organizacao_whatsapp_nao_confirmado(api):
    OrganizacaoFactory(whatsapp_confirmado=False)
    dados = api.get(url("organizacao")).json()
    assert dados["whatsapp_url"] is None
    assert dados["whatsapp_numero"] is None


def test_organizacao_inexistente_404(api):
    assert api.get(url("organizacao")).status_code == 404


def test_institucional(api, django_assert_max_num_queries):
    PrincipioFactory.create_batch(2)
    PassoFactory(numero=1)
    PadraoFactory()
    with django_assert_max_num_queries(MAX_QUERIES):
        dados = api.get(url("institucional")).json()
    assert len(dados["principios"]) == 2
    assert dados["metodo"][0] == {
        "numero": 1,
        "fase": "analisar",
        "fase_rotulo": "Analisar",
        "nome": "Identificar",
        "descricao": "Descrição.",
    }
    assert set(dados) == {"principios", "metodo", "padroes", "areas_colaboracao"}


def test_areas_so_publicadas(api, django_assert_max_num_queries):
    AreaFactory(slug="dados")
    AreaFactory(slug="oculta", estado_editorial=RASCUNHO)
    with django_assert_max_num_queries(MAX_QUERIES):
        dados = api.get(url("areas")).json()
    assert [a["slug"] for a in dados] == ["dados"]
    assert {"slug", "nome", "icone", "resumo", "entregaveis", "ordem"} <= set(dados[0])


def test_area_detalhe_com_projectos_publicados(api, django_assert_max_num_queries):
    area = AreaFactory(slug="dados")
    ProjectoFactory.create_batch(3, area=area)
    ProjectoFactory(area=area, estado_editorial=RASCUNHO)
    with django_assert_max_num_queries(MAX_QUERIES):
        dados = api.get(url("area", slug="dados")).json()
    assert len(dados["projectos"]) == 3
    assert "descricao" in dados and "seo_descricao" in dados


def test_area_rascunho_404(api):
    AreaFactory(slug="oculta", estado_editorial=RASCUNHO)
    assert api.get(url("area", slug="oculta")).status_code == 404


def test_projectos_lista_forma_e_escala(api, django_assert_max_num_queries):
    for _ in range(4):
        projecto = ProjectoFactory()
        ParticipacaoFactory(projecto=projecto)
    ProjectoFactory(estado_editorial=RASCUNHO)
    with django_assert_max_num_queries(MAX_QUERIES):
        dados = api.get(url("projectos")).json()
    assert dados["count"] == 4
    assert [f["valor"] for f in dados["escala_fases"]] == [
        "ideia",
        "descoberta",
        "prototipo",
        "mvp",
        "piloto",
        "producao",
        "manutencao",
    ]
    projecto = dados["results"][0]
    assert projecto["fase"] == "prototipo"
    assert projecto["fase_rotulo"] == "Protótipo"
    assert projecto["fase_posicao"] == 2
    assert projecto["participacao_destaque"]["papel"] == "participacao"
    assert "notas_internas" not in projecto


def test_projectos_filtros(api):
    dados_area = AreaFactory(slug="dados")
    ProjectoFactory(area=dados_area, destaque=True)
    ProjectoFactory(area=dados_area)
    ProjectoFactory()
    assert api.get(url("projectos"), {"area": "dados"}).json()["count"] == 2
    assert api.get(url("projectos"), {"area": "dados", "destaque": "true"}).json()["count"] == 1


def test_projecto_participacao_destaque_e_a_de_papel_mais_alto(api):
    projecto = ProjectoFactory()
    ParticipacaoFactory(projecto=projecto, papel=Papel.PARTICIPACAO)
    ParticipacaoFactory(
        projecto=projecto, papel=Papel.FINALISTA, evidencia_url="https://exemplo.ao/e"
    )
    ParticipacaoFactory(projecto=projecto, papel=Papel.VENCEDOR, estado_editorial=RASCUNHO)
    dados = api.get(url("projecto", slug=projecto.slug)).json()
    assert dados["participacao_destaque"]["papel"] == "finalista"
    assert len(dados["participacoes"]) == 2


def test_projecto_detalhe(api, django_assert_max_num_queries):
    area = AreaFactory()
    projecto = ProjectoFactory(area=area, sensivel=True, aviso_dominio_sensivel="Aviso.")
    MarcoFactory(projecto=projecto)
    LinkFactory(projecto=projecto)
    ProjectoFactory.create_batch(3, area=area)
    with django_assert_max_num_queries(MAX_QUERIES):
        dados = api.get(url("projecto", slug=projecto.slug)).json()
    for campo in (
        "problema",
        "publico",
        "visao",
        "pilares_visao",
        "aviso_dominio_sensivel",
        "responsavel_area_rotulo",
        "titularidade_rotulo",
        "marcos",
        "parceiros",
        "tecnologias",
        "links",
        "participacoes",
        "seo_descricao",
    ):
        assert campo in dados
    assert dados["sensivel"] is True
    assert len(dados["relacionados"]) == 2
    assert projecto.slug not in {r["slug"] for r in dados["relacionados"]}
    assert "notas_internas" not in dados


def test_projecto_tecnologias_e_parceiros_confirmados(api):
    from apps.portfolio.models import Parceiro, ProjectoParceiro, Tecnologia

    projecto = ProjectoFactory()
    projecto.tecnologias.add(Tecnologia.objects.create(nome="Python"))
    projecto.tecnologias.add(Tecnologia.objects.create(nome="Django"))
    ProjectoParceiro.objects.create(
        projecto=projecto, parceiro=Parceiro.objects.create(nome="Confirmado", confirmado=True)
    )
    ProjectoParceiro.objects.create(
        projecto=projecto, parceiro=Parceiro.objects.create(nome="Por confirmar")
    )
    dados = api.get(url("projecto", slug=projecto.slug)).json()
    assert dados["tecnologias"] == ["Django", "Python"]
    assert [p["nome"] for p in dados["parceiros"]] == ["Confirmado"]
    sem = ProjectoFactory()
    assert api.get(url("projecto", slug=sem.slug)).json()["tecnologias"] == []


def test_projecto_relacionados_completa_com_outras_areas(api):
    projecto = ProjectoFactory()
    ProjectoFactory()
    dados = api.get(url("projecto", slug=projecto.slug)).json()
    assert len(dados["relacionados"]) == 1


def test_projecto_rascunho_404(api):
    projecto = ProjectoFactory(estado_editorial=RASCUNHO)
    assert api.get(url("projecto", slug=projecto.slug)).status_code == 404


def test_projecto_suspenso_sem_posicao():
    projecto = ProjectoFactory.build(fase=Fase.SUSPENSO)
    assert projecto.fase_posicao is None


def test_membros_sem_cargo_e_foto_so_com_autorizacao(api, django_assert_max_num_queries):
    MembroFactory(fundador=True, nome_publico="Fundador Teste")
    MembroFactory()
    MembroFactory(estado_editorial=RASCUNHO)
    with django_assert_max_num_queries(MAX_QUERIES):
        dados = api.get(url("membros")).json()
    assert len(dados) == 2
    assert dados[0]["fundador"] is True
    assert "cargo" not in dados[0]
    assert dados[0]["areas"] == [{"valor": "engenharia", "rotulo": "Engenharia e Produto"}]
    assert dados[0]["foto"] is None


def test_participacoes_filtro_e_sem_ficheiro(api, django_assert_max_num_queries):
    projecto = ProjectoFactory()
    ParticipacaoFactory(projecto=projecto, nota="Nota pública.")
    ParticipacaoFactory()
    ParticipacaoFactory(estado_editorial=RASCUNHO, projecto=projecto)
    with django_assert_max_num_queries(MAX_QUERIES):
        todas = api.get(url("participacoes")).json()
    assert len(todas) == 2
    filtradas = api.get(url("participacoes"), {"projecto": projecto.slug}).json()
    assert len(filtradas) == 1
    assert filtradas[0]["projecto"]["slug"] == projecto.slug
    assert "evidencia_ficheiro" not in filtradas[0]
    assert "notas_internas" not in filtradas[0]


def test_artigos_paginados_e_filtrados(api, django_assert_max_num_queries):
    autor = MembroFactory()
    engenharia = CategoriaFactory(nome="Engenharia")
    dados_cat = CategoriaFactory(nome="Dados")
    ArtigoFactory.create_batch(13, categoria=engenharia, autor=autor)
    ArtigoFactory(categoria=dados_cat, autor=autor)
    ArtigoFactory(categoria=dados_cat, autor=autor, estado_editorial=RASCUNHO)
    with django_assert_max_num_queries(MAX_QUERIES):
        pagina = api.get(url("artigos")).json()
    assert pagina["count"] == 14
    assert len(pagina["results"]) == 12
    assert pagina["next"]
    assert api.get(url("artigos"), {"categoria": dados_cat.slug}).json()["count"] == 1
    artigo = pagina["results"][0]
    assert artigo["autor"] == {"slug": autor.slug, "nome": autor.nome_publico}
    assert artigo["tempo_leitura"] >= 1


def test_artigo_detalhe_e_rascunho(api, django_assert_max_num_queries):
    artigo = ArtigoFactory()
    ArtigoFactory(categoria=artigo.categoria)
    rascunho = ArtigoFactory(estado_editorial=RASCUNHO)
    with django_assert_max_num_queries(MAX_QUERIES):
        dados = api.get(url("artigo", slug=artigo.slug)).json()
    assert dados["corpo"].startswith("Texto do artigo.")
    assert len(dados["relacionados"]) == 1
    assert api.get(url("artigo", slug=rascunho.slug)).status_code == 404


def test_categorias_so_com_artigos_publicados(api):
    ArtigoFactory(categoria=CategoriaFactory(nome="Engenharia"))
    ArtigoFactory(categoria=CategoriaFactory(nome="Vazia"), estado_editorial=RASCUNHO)
    assert [c["nome"] for c in api.get(url("categorias")).json()] == ["Engenharia"]


def test_videos_e_investigacao(api):
    VideoFactory()
    AreaInvestigacaoFactory()
    AreaInvestigacaoFactory(activa=False)
    assert len(api.get(url("videos")).json()) == 1
    investigacao = api.get(url("investigacao")).json()
    assert len(investigacao) == 1
    assert set(investigacao[0]) == {"nome", "descricao", "icone"}


def test_pagina_legal(api):
    PaginaLegalFactory()
    PaginaLegalFactory(slug="termos", titulo="Termos", estado_editorial=EstadoEditorial.REVISAO)
    dados = api.get(url("pagina-legal", slug="privacidade")).json()
    assert dados["titulo"] == "Política de Privacidade"
    assert api.get(url("pagina-legal", slug="termos")).status_code == 404


def test_mapa_do_site(api, django_assert_max_num_queries):
    area = AreaFactory(slug="dados")
    AreaFactory(slug="divulgacao", pagina_propria=False)
    ProjectoFactory(area=area)
    ProjectoFactory(area=area, estado_editorial=RASCUNHO)
    ArtigoFactory()
    PaginaLegalFactory()
    with django_assert_max_num_queries(MAX_QUERIES):
        dados = api.get(url("mapa-do-site")).json()
    assert [a["slug"] for a in dados["areas"]] == ["dados"]
    assert len(dados["projectos"]) == 1
    assert len(dados["artigos"]) == 1
    assert dados["paginas_legais"][0]["slug"] == "privacidade"
    assert "actualizado_em" in dados["projectos"][0]


def test_api_publica_so_leitura(api):
    ProjectoFactory()
    assert api.post(url("projectos"), {}).status_code == 405
    assert api.delete(url("areas")).status_code == 405


def test_tipos_de_pedido(api):
    dados = api.get(url("contactos-tipos")).json()
    assert {"valor": "ia", "rotulo": dados[1]["rotulo"], "icone": "bot"} in dados
    assert all(set(t) == {"valor", "rotulo", "icone"} for t in dados)
