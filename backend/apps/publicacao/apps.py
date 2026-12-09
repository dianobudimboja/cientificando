from django.apps import AppConfig


class PublicacaoConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "apps.publicacao"
    verbose_name = "Publicação"

    def ready(self) -> None:
        from . import signals  # noqa: F401
