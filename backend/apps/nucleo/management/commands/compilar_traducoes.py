"""Compila os catálogos de LOCALE_PATHS (.po → .mo) sem precisar do GNU gettext."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from django.conf import settings
from django.core.management.base import BaseCommand

from apps.nucleo.traducoes import compilar_ficheiro


class Command(BaseCommand):
    help = "Compila os catálogos .po de LOCALE_PATHS para .mo (Python puro)."

    def handle(self, *args: Any, **opcoes: Any) -> None:
        for raiz in settings.LOCALE_PATHS:
            for po in sorted(Path(raiz).rglob("*.po")):
                mo = compilar_ficheiro(po)
                self.stdout.write(self.style.SUCCESS(f"{mo} actualizado"))
