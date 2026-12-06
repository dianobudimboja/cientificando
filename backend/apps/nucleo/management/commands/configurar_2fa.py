"""Cria (ou recria) o dispositivo TOTP de um utilizador e mostra o URI para a aplicação.

Uso: python manage.py configurar_2fa <utilizador> [--substituir]
"""

from typing import Any

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand, CommandError, CommandParser
from django_otp.plugins.otp_totp.models import TOTPDevice


class Command(BaseCommand):
    help = "Configura a verificação em dois passos (TOTP) de um utilizador do admin."

    def add_arguments(self, parser: CommandParser) -> None:
        parser.add_argument("utilizador")
        parser.add_argument(
            "--substituir", action="store_true", help="Remove dispositivos existentes."
        )

    def handle(self, *args: Any, **opcoes: Any) -> None:
        User = get_user_model()
        try:
            utilizador = User.objects.get(username=opcoes["utilizador"])
        except User.DoesNotExist as erro:
            raise CommandError("Utilizador inexistente.") from erro
        existentes = TOTPDevice.objects.filter(user=utilizador)
        if existentes.exists() and not opcoes["substituir"]:
            raise CommandError("O utilizador já tem 2FA. Use --substituir para o recriar.")
        existentes.delete()
        dispositivo = TOTPDevice.objects.create(
            user=utilizador, name="Aplicação de autenticação", confirmed=True
        )
        self.stdout.write("Adicione este URI à aplicação de autenticação (ou gere um QR):")
        self.stdout.write(dispositivo.config_url)
        self.stdout.write(self.style.WARNING("Não partilhe este URI: dá acesso ao segundo factor."))
