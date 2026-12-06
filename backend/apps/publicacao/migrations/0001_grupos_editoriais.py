"""Grupos Direcção e Editores com as permissões do fluxo editorial (03 §4)."""

from django.contrib.auth.management import create_permissions
from django.db import migrations

APPS_DE_CONTEUDO = ("institucional", "portfolio", "pessoas", "participacoes", "conhecimento")


def criar_grupos(apps, schema_editor):
    for app_config in apps.get_app_configs():
        app_config.models_module = True
        create_permissions(app_config, verbosity=0)
        app_config.models_module = None

    Group = apps.get_model("auth", "Group")
    Permission = apps.get_model("auth", "Permission")

    conteudo = Permission.objects.filter(content_type__app_label__in=APPS_DE_CONTEUDO)
    contactos = Permission.objects.filter(content_type__app_label="contactos")

    direccao, _ = Group.objects.get_or_create(name="Direcção")
    direccao.permissions.set(
        list(conteudo)
        + list(contactos)
        + list(Permission.objects.filter(content_type__app_label="auth", codename__startswith="view_"))
    )

    editores, _ = Group.objects.get_or_create(name="Editores")
    editores.permissions.set(
        list(conteudo.exclude(codename__startswith="delete_"))
        + list(contactos.filter(codename__in=["view_pedidocontacto", "change_pedidocontacto"]))
    )


def remover_grupos(apps, schema_editor):
    apps.get_model("auth", "Group").objects.filter(name__in=["Direcção", "Editores"]).delete()


class Migration(migrations.Migration):
    dependencies = [
        ("auth", "0012_alter_user_first_name_max_length"),
        ("contenttypes", "0002_remove_content_type_name"),
        ("institucional", "0001_initial"),
        ("portfolio", "0001_initial"),
        ("pessoas", "0001_initial"),
        ("participacoes", "0001_initial"),
        ("conhecimento", "0001_initial"),
        ("contactos", "0001_initial"),
    ]

    operations = [migrations.RunPython(criar_grupos, remover_grupos)]
