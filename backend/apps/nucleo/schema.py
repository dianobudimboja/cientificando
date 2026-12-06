"""Pós-processamento do schema OpenAPI."""

from __future__ import annotations

from typing import Any


def respostas_completas(result: dict[str, Any], **kwargs: Any) -> dict[str, Any]:
    """Nas respostas, todos os campos estão sempre presentes: marcá-los como obrigatórios.

    Os componentes de pedido (sufixo «Request») mantêm a obrigatoriedade real dos campos.
    """
    for nome, componente in result.get("components", {}).get("schemas", {}).items():
        if nome.endswith("Request") or "properties" not in componente:
            continue
        componente["required"] = list(componente["properties"])
    return result
