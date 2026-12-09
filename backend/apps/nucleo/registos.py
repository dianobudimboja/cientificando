"""Formatador de registos em JSON (uma linha por evento, para stdout)."""

import json
import logging
from datetime import UTC, datetime

_CAMPOS_PADRAO = set(vars(logging.makeLogRecord({})).keys()) | {"message", "asctime"}


class FormatadorJSON(logging.Formatter):
    def format(self, record: logging.LogRecord) -> str:
        dados: dict[str, object] = {
            "momento": datetime.fromtimestamp(record.created, tz=UTC).isoformat(),
            "nivel": record.levelname,
            "registo": record.name,
            "mensagem": record.getMessage(),
        }
        for chave, valor in vars(record).items():
            if chave not in _CAMPOS_PADRAO and not chave.startswith("_"):
                dados[chave] = valor if isinstance(valor, str | int | float | bool) else str(valor)
        if record.exc_info:
            dados["excepcao"] = self.formatException(record.exc_info)
        return json.dumps(dados, ensure_ascii=False)
