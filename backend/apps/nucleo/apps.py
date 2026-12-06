from django.apps import AppConfig
from django.contrib.admin import apps as admin_apps


class NucleoConfig(AppConfig):
    default = True
    default_auto_field = "django.db.models.BigAutoField"
    name = "apps.nucleo"
    verbose_name = "Núcleo"


class GestaoAdminConfig(admin_apps.AdminConfig):
    """Substitui o site do admin por defeito pelo site de gestão (Unfold + 2FA)."""

    default = False
    default_site = "apps.nucleo.admin_site.GestaoAdminSite"
