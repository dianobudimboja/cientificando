"""Corre as regras de publicação sobre todo o conteúdo publicado (CI e cron mensal)."""

from typing import Any

from django.apps import apps
from django.core.exceptions import ValidationError
from django.core.management.base import BaseCommand, CommandError

from apps.nucleo.models import Publicavel, TextoInstitucionalMixin


class Command(BaseCommand):
    help = "Verifica que todo o conteúdo publicado cumpre as regras (04 §5). Falha se não cumprir."

    def handle(self, *args: Any, **opcoes: Any) -> None:
        problemas: list[str] = []
        verificados = 0
        for modelo in apps.get_models():
            if not modelo.__module__.startswith("apps."):
                continue
            if issubclass(modelo, Publicavel):
                for obj in modelo.objects.publicados():  # type: ignore[attr-defined]
                    verificados += 1
                    for erro in obj.erros_de_publicacao():
                        problemas.append(f"{modelo._meta.verbose_name} «{obj}»: {erro}")
            elif issubclass(modelo, TextoInstitucionalMixin):
                for registo in modelo._default_manager.all():
                    verificados += 1
                    try:
                        registo.clean()
                    except ValidationError as erro:
                        problemas.extend(
                            f"{modelo._meta.verbose_name} «{registo}»: {m}" for m in erro.messages
                        )
        for p in problemas:
            self.stderr.write(p)
        if problemas:
            raise CommandError(f"{len(problemas)} problema(s) em {verificados} registos.")
        self.stdout.write(
            self.style.SUCCESS(f"Conteúdo verificado: {verificados} registos, sem problemas.")
        )
