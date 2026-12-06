"""Endpoint de saúde para o monitor de uptime (03 §9)."""

import logging

from django.core.files.storage import default_storage
from django.db import connection
from django.http import HttpRequest, JsonResponse
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_GET

registo = logging.getLogger("apps.nucleo")


@never_cache
@require_GET
def saude(request: HttpRequest) -> JsonResponse:
    estado = {"bd": "ok", "armazenamento": "ok"}
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
    except Exception:  # pragma: no cover - depende de falha real
        registo.exception("Saúde: base de dados indisponível")
        estado["bd"] = "erro"
    try:
        default_storage.exists("saude/.verificacao")
    except Exception:  # pragma: no cover
        registo.exception("Saúde: armazenamento indisponível")
        estado["armazenamento"] = "erro"
    ok = all(v == "ok" for v in estado.values())
    return JsonResponse(
        {"estado": "ok" if ok else "degradado", **estado}, status=200 if ok else 503
    )
