from axes import apps as axes_apps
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


class AxesConfig(axes_apps.AppConfig):
    """django-axes com nome em português na gestão (o pacote não define `verbose_name`)."""

    default = False
    verbose_name = "Bloqueio de tentativas de entrada"
