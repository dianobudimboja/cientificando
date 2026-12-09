"""Compilação de catálogos gettext (.po → .mo) em Python puro.

O `compilemessages` do Django precisa do `msgfmt` do GNU gettext, que não existe nas máquinas
de desenvolvimento em Windows nem na imagem. O catálogo do admin é pequeno e escrito à mão
(locale/pt_PT/LC_MESSAGES/django.po), por isso basta este leitor/escritor mínimo: entradas
`msgid`/`msgstr` simples (com continuação de linhas), sem plurais nem contextos.
"""

from __future__ import annotations

import array
import ast
import struct
from pathlib import Path


def _texto(linha: str) -> str:
    """Conteúdo de uma linha `"..."` do .po, com os escapes de C (\n, \\", \\)."""
    valor = ast.literal_eval(linha.strip())
    if not isinstance(valor, str):
        raise ValueError(f"Linha inválida no catálogo: {linha!r}")
    return valor


def ler_po(texto: str) -> dict[str, str]:
    """Lê as entradas de um .po. Entradas com `msgstr` vazio (por traduzir) são ignoradas."""
    mensagens: dict[str, str] = {}
    msgid: str | None = None
    msgstr: str | None = None
    campo = ""

    def fechar() -> None:
        if msgid is not None and msgstr:
            mensagens[msgid] = msgstr

    for bruta in texto.splitlines():
        linha = bruta.strip()
        if not linha or linha.startswith("#"):
            continue
        if linha.startswith("msgid "):
            fechar()
            msgid, msgstr, campo = _texto(linha[6:]), None, "msgid"
        elif linha.startswith("msgstr "):
            msgstr, campo = _texto(linha[7:]), "msgstr"
        elif linha.startswith('"'):
            if campo == "msgid" and msgid is not None:
                msgid += _texto(linha)
            elif campo == "msgstr" and msgstr is not None:
                msgstr += _texto(linha)
        else:
            raise ValueError(f"Linha não suportada no catálogo: {bruta!r}")
    fechar()
    return mensagens


def compilar_mo(mensagens: dict[str, str]) -> bytes:
    """Gera o binário .mo (formato GNU, little-endian), como o `msgfmt` do CPython."""
    chaves = sorted(m.encode("utf-8") for m in mensagens)
    valores = {m.encode("utf-8"): t.encode("utf-8") for m, t in mensagens.items()}
    ids = strs = b""
    posicoes: list[tuple[int, int, int, int]] = []
    for chave in chaves:
        posicoes.append((len(ids), len(chave), len(strs), len(valores[chave])))
        ids += chave + b"\0"
        strs += valores[chave] + b"\0"
    inicio_chaves = 7 * 4 + 16 * len(chaves)
    inicio_valores = inicio_chaves + len(ids)
    tabela_chaves: list[int] = []
    tabela_valores: list[int] = []
    for o1, l1, o2, l2 in posicoes:
        tabela_chaves += [l1, o1 + inicio_chaves]
        tabela_valores += [l2, o2 + inicio_valores]
    cabecalho = struct.pack(
        "<Iiiiiii", 0x950412DE, 0, len(chaves), 7 * 4, 7 * 4 + len(chaves) * 8, 0, 0
    )
    tabela = array.array("i", tabela_chaves + tabela_valores)
    if tabela.itemsize != 4:  # pragma: no cover - plataformas exóticas
        raise RuntimeError("array('i') sem 4 bytes")
    return cabecalho + tabela.tobytes() + ids + strs


def compilar_ficheiro(po: Path) -> Path:
    """Compila `django.po` para `django.mo` ao lado. Devolve o caminho do .mo."""
    mo = po.with_suffix(".mo")
    mo.write_bytes(compilar_mo(ler_po(po.read_text(encoding="utf-8"))))
    return mo
