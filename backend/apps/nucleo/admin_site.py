"""Site de gestão editorial (/gestao/): tema Unfold, 2FA obrigatório, painel e navegação."""

from __future__ import annotations

from typing import Any

from django import forms
from django.conf import settings
from django.http import HttpRequest
from django.urls import NoReverseMatch, reverse, reverse_lazy
from django_otp.admin import OTPAdminAuthenticationForm
from unfold.sites import UnfoldAdminSite
from unfold.widgets import UnfoldAdminPasswordWidget, UnfoldAdminTextInputWidget

GRUPO_DIRECCAO = "Direcção"
GRUPO_EDITORES = "Editores"


class FormularioEntrada(OTPAdminAuthenticationForm):
    """Entrada com utilizador, palavra-passe e código de verificação (TOTP)."""

    otp_token = forms.CharField(
        label="Código de verificação",
        required=False,
        widget=UnfoldAdminTextInputWidget(
            attrs={"autocomplete": "one-time-code", "inputmode": "numeric", "maxlength": 8}
        ),
    )

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)
        self.fields["username"].widget = UnfoldAdminTextInputWidget(
            attrs={"autocomplete": "username", "autofocus": True}
        )
        self.fields["password"].widget = UnfoldAdminPasswordWidget(
            attrs={"autocomplete": "current-password"}
        )
        self.fields["username"].label = "Utilizador"
        self.fields["password"].label = "Palavra-passe"
        self.error_messages["invalid_login"] = (
            "Utilizador ou palavra-passe incorrectos. Ambos distinguem maiúsculas."
        )
        self.otp_error_messages = {
            **getattr(self, "otp_error_messages", {}),
            "token_required": "Introduza o código de verificação da aplicação de autenticação.",
            "invalid_token": "Código de verificação inválido ou expirado.",
            "n_failed_attempts": (
                "Demasiadas tentativas falhadas. Aguarde %(time_left)s segundos e tente de novo."
            ),
            "verification_not_allowed": "A verificação não é permitida neste momento.",
            "device_required": "Este utilizador não tem a verificação em dois passos configurada.",
        }

    def _chosen_device(self, user: Any) -> Any:
        """Sem escolha explícita, usa o dispositivo TOTP confirmado do utilizador.

        Só existe um tipo de segundo factor (TOTP), por isso não há outros dispositivos a
        penalizar com tentativas falhadas (ver a nota de segurança do django-otp).
        """
        escolhido = super()._chosen_device(user)
        if escolhido is None and user is not None:
            from django_otp.plugins.otp_totp.models import TOTPDevice

            escolhido = TOTPDevice.objects.filter(user=user, confirmed=True).first()
        return escolhido


class GestaoAdminSite(UnfoldAdminSite):
    site_header = "Cientificando"
    site_title = "Cientificando — Gestão"
    index_title = "Painel editorial"
    login_form = FormularioEntrada
    login_template = "gestao/entrar.html"
    index_template = "gestao/painel.html"
    enable_nav_sidebar = False

    def has_permission(self, request: HttpRequest) -> bool:
        permitido = super().has_permission(request)
        if permitido and settings.GESTAO_EXIGE_2FA:
            return bool(request.user.is_verified())  # type: ignore[union-attr]
        return permitido


def etiqueta_ambiente(request: HttpRequest) -> list[str]:
    if settings.DEBUG:
        return ["Desenvolvimento", "warning"]
    ambiente = getattr(settings, "AMBIENTE", "")
    if ambiente and ambiente != "producao":
        return [str(ambiente).capitalize(), "info"]
    return ["Produção", "success"]


def prefixo_ambiente(request: HttpRequest) -> str | None:
    return "[DEV]" if settings.DEBUG else None


def _pode(permissao: str) -> Any:
    return lambda request: request.user.has_perm(permissao)


def _so_superutilizador(request: HttpRequest) -> bool:
    return bool(request.user.is_superuser)  # type: ignore[union-attr]


def _item(titulo: str, icone: str, url: str, permissao: str | None = None) -> dict[str, Any]:
    try:
        reverse(url)
    except NoReverseMatch:
        return {}
    item: dict[str, Any] = {"title": titulo, "icon": icone, "link": reverse_lazy(url)}
    if permissao:
        item["permission"] = _pode(permissao)
    return item


def navegacao(request: HttpRequest) -> list[dict[str, Any]]:
    """Navegação lateral agrupada (04 §6). Só mostra o que o utilizador pode ver."""
    from django.apps import apps

    def existe(app: str) -> bool:
        return apps.is_installed(f"apps.{app}")

    grupos: list[dict[str, Any]] = [
        {
            "title": "Início",
            "items": [_item("Painel editorial", "dashboard", "admin:index")],
        }
    ]
    if existe("portfolio"):
        grupos.append(
            {
                "title": "Conteúdo",
                "collapsible": False,
                "items": [
                    _item(
                        "Projectos",
                        "deployed_code",
                        "admin:portfolio_projecto_changelist",
                        "portfolio.view_projecto",
                    ),
                    _item(
                        "Áreas de actuação",
                        "category",
                        "admin:institucional_areaactuacao_changelist",
                        "institucional.view_areaactuacao",
                    ),
                    _item(
                        "Artigos",
                        "article",
                        "admin:conhecimento_artigo_changelist",
                        "conhecimento.view_artigo",
                    ),
                    _item(
                        "Categorias de artigos",
                        "label",
                        "admin:conhecimento_categoria_changelist",
                        "conhecimento.view_categoria",
                    ),
                    _item(
                        "Vídeos",
                        "smart_display",
                        "admin:conhecimento_video_changelist",
                        "conhecimento.view_video",
                    ),
                    _item(
                        "Áreas de investigação",
                        "science",
                        "admin:conhecimento_areainvestigacao_changelist",
                        "conhecimento.view_areainvestigacao",
                    ),
                    _item(
                        "Tecnologias",
                        "memory",
                        "admin:portfolio_tecnologia_changelist",
                        "portfolio.view_tecnologia",
                    ),
                    _item(
                        "Parceiros",
                        "handshake",
                        "admin:portfolio_parceiro_changelist",
                        "portfolio.view_parceiro",
                    ),
                ],
            }
        )
        grupos.append(
            {
                "title": "Organização",
                "items": [
                    _item(
                        "Organização",
                        "apartment",
                        "admin:institucional_organizacao_changelist",
                        "institucional.view_organizacao",
                    ),
                    _item(
                        "Equipa", "groups", "admin:pessoas_membro_changelist", "pessoas.view_membro"
                    ),
                    _item(
                        "Princípios",
                        "balance",
                        "admin:institucional_principio_changelist",
                        "institucional.view_principio",
                    ),
                    _item(
                        "Método",
                        "cycle",
                        "admin:institucional_passometodo_changelist",
                        "institucional.view_passometodo",
                    ),
                    _item(
                        "Padrões de engenharia",
                        "verified",
                        "admin:institucional_padraoengenharia_changelist",
                        "institucional.view_padraoengenharia",
                    ),
                    _item(
                        "Canais",
                        "share",
                        "admin:institucional_canal_changelist",
                        "institucional.view_canal",
                    ),
                    _item(
                        "Áreas de colaboração",
                        "volunteer_activism",
                        "admin:institucional_areacolaboracao_changelist",
                        "institucional.view_areacolaboracao",
                    ),
                    _item(
                        "Páginas legais",
                        "gavel",
                        "admin:institucional_paginalegal_changelist",
                        "institucional.view_paginalegal",
                    ),
                ],
            }
        )
        grupos.append(
            {
                "title": "Participações",
                "items": [
                    _item(
                        "Participações",
                        "emoji_events",
                        "admin:participacoes_participacao_changelist",
                        "participacoes.view_participacao",
                    ),
                    _item(
                        "Programas",
                        "event",
                        "admin:participacoes_programa_changelist",
                        "participacoes.view_programa",
                    ),
                ],
            }
        )
        grupos.append(
            {
                "title": "Contactos",
                "items": [
                    _item(
                        "Pedidos de contacto",
                        "inbox",
                        "admin:contactos_pedidocontacto_changelist",
                        "contactos.view_pedidocontacto",
                    ),
                ],
            }
        )
    grupos.append(
        {
            "title": "Sistema",
            "items": [
                _item("Utilizadores", "person", "admin:auth_user_changelist", "auth.view_user"),
                _item("Grupos", "group", "admin:auth_group_changelist", "auth.view_group"),
                _item(
                    "Dispositivos 2FA",
                    "phonelink_lock",
                    "admin:otp_totp_totpdevice_changelist",
                    "otp_totp.view_totpdevice",
                ),
                {
                    "title": "Tentativas de entrada",
                    "icon": "lock_clock",
                    "link": reverse_lazy("admin:axes_accessattempt_changelist"),
                    "permission": _so_superutilizador,
                },
            ],
        }
    )
    for grupo in grupos:
        grupo["items"] = [i for i in grupo["items"] if i]
    return [g for g in grupos if g["items"]]


def painel_inicial(request: HttpRequest, context: dict[str, Any]) -> dict[str, Any]:
    """Painel inicial com as tarefas editoriais (03 §4). Preenchido por apps.publicacao."""
    from django.apps import apps

    if apps.is_installed("apps.publicacao"):
        from apps.publicacao.painel import tarefas_editoriais

        context.update(tarefas_editoriais(request))
    return context
