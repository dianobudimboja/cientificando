"""Páginas legais provisórias (Fase 9, ponto 6): JSON igual a docs/site/legais/ e o essencial."""

import json
from pathlib import Path

import pytest
from django.conf import settings

from apps.nucleo.validators import termos_proibidos

JSON = Path(settings.BASE_DIR) / "apps" / "institucional" / "dados" / "paginas-legais.json"
LEGAIS = Path(settings.REPO_DIR) / "docs" / "site" / "legais"
NOTA = "> **Versão de 07/12/2026 — em revisão jurídica.**"


def paginas() -> dict[str, dict[str, str]]:
    return {p["slug"]: p for p in json.loads(JSON.read_text(encoding="utf-8"))["paginas"]}


@pytest.mark.parametrize("slug", ["privacidade", "termos"])
def test_json_igual_ao_texto_para_o_admin(slug):
    texto = (LEGAIS / f"{slug}.md").read_text(encoding="utf-8").strip() + "\n"
    assert paginas()[slug]["conteudo"] == texto


@pytest.mark.parametrize("slug", ["privacidade", "termos"])
def test_nota_de_versao_provisoria_visivel_e_sem_termos_proibidos(slug):
    pagina = paginas()[slug]
    assert pagina["conteudo"].startswith(NOTA)
    assert pagina["actualizada_em"] == "2026-12-07"
    assert termos_proibidos(pagina["conteudo"]) == []


def test_privacidade_cobre_o_essencial():
    texto = paginas()["privacidade"]["conteudo"]
    for essencial in (
        "Lei n.º 22/11",
        "24 meses",
        "cientificando17@gmail.com",
        "Agência de Protecção de Dados",
        "Render",
        "Neon",
        "Cloudinary",
        "Resend",
        "Cloudflare Turnstile",
        "Vercel",
    ):
        assert essencial in texto, essencial
