"""Validadores de texto institucional (Documentação Oficial §7 e §13; CLAUDE.md §4)."""

import re

from django.core.exceptions import ValidationError

# (padrão, rótulo mostrado na mensagem). Sem distinção de maiúsculas, salvo indicação.
_TERMOS_PROIBIDOS: tuple[tuple[re.Pattern[str], str], ...] = (
    (re.compile(r"\bCEO\b", re.IGNORECASE), "CEO"),
    (re.compile(r"\bCTO\b", re.IGNORECASE), "CTO"),
    (re.compile(r"\bCOO\b", re.IGNORECASE), "COO"),
    (re.compile(r"\bCFO\b", re.IGNORECASE), "CFO"),
    (re.compile(r"\bchief\b", re.IGNORECASE), "Chief"),
    (re.compile(r"\bhead\s+of\b", re.IGNORECASE), "Head of"),
    (re.compile(r"\blead\b", re.IGNORECASE), "Lead"),
    (re.compile(r"\bfounder\b", re.IGNORECASE), "Founder"),
    # "todo" é palavra portuguesa; só a marca de desenvolvimento em maiúsculas é proibida.
    (re.compile(r"\bTODO\b"), "TODO"),
    (re.compile(r"\blorem\b", re.IGNORECASE), "lorem"),
    (re.compile(r"\bde\s+ponta\b", re.IGNORECASE), "de ponta"),
    (re.compile(r"\brevolucion\w*", re.IGNORECASE), "revolucionário"),
    (re.compile(r"\bdisruptiv\w*", re.IGNORECASE), "disruptivo"),
    (re.compile(r"\bworld[\s-]class\b", re.IGNORECASE), "world-class"),
    (re.compile(r"\bl[íi]der\s+de\s+mercado\b", re.IGNORECASE), "líder de mercado"),
    # Placeholders nunca chegam a produção (CLAUDE.md §4.1)
    (re.compile(r"\[\s*A\s+CONFIRMAR", re.IGNORECASE), "[A CONFIRMAR]"),
)


def termos_proibidos(texto: str | None) -> list[str]:
    """Devolve os rótulos dos termos proibidos encontrados no texto (sem repetidos)."""
    if not texto:
        return []
    encontrados: list[str] = []
    for padrao, rotulo in _TERMOS_PROIBIDOS:
        if padrao.search(texto) and rotulo not in encontrados:
            encontrados.append(rotulo)
    return encontrados


def mensagem_termo(rotulo: str) -> str:
    return f"Termo não permitido: «{rotulo}» (Documentação Oficial §7 e §13)."


def validar_texto_institucional(texto: str | None) -> None:
    """Rejeita cargos executivos, títulos em inglês, superlativos e placeholders."""
    encontrados = termos_proibidos(texto)
    if encontrados:
        raise ValidationError([mensagem_termo(r) for r in encontrados], code="termo_proibido")
