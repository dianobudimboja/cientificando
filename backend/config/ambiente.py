"""Validação de variáveis de ambiente sensíveis (produção).

Um segredo colado com um espaço ou uma quebra de linha no painel do fornecedor falha de forma
silenciosa e difícil de diagnosticar (ex.: o Turnstile rejeita todos os envios). Em produção,
estas variáveis são verificadas no arranque. A mensagem nunca inclui o valor.
"""

from __future__ import annotations

import re

from django.core.exceptions import ImproperlyConfigured

_ESPACOS = re.compile(r"\s")

#: Variáveis que, em produção, não podem ter espaços nem quebras de linha (Fase 9, ponto 10).
SEM_ESPACOS = (
    "TURNSTILE_SECRET_KEY",
    "FRONTEND_API_KEY",
    "REVALIDATE_SECRET",
    "DATABASE_URL",
    "EMAIL_URL",
)


def sem_espacos(nome: str, valor: str) -> str:
    """Devolve `valor` se não tiver espaços nem quebras de linha; senão falha o arranque."""
    if _ESPACOS.search(valor):
        raise ImproperlyConfigured(
            f"A variável {nome} contém espaços ou quebras de linha. Volte a colar o valor no "
            "painel do fornecedor, sem espaços, aspas nem o nome da variável."
        )
    return valor
