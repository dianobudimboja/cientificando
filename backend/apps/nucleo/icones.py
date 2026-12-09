"""Whitelist de ícones Lucide (07 §5). Tem de coincidir com frontend/src/lib/icons.ts."""

from django.core.exceptions import ValidationError

ICONES_PERMITIDOS: tuple[str, ...] = (
    # Áreas
    "code-xml",
    "brain-circuit",
    "database",
    "layers",
    "workflow",
    "flask-conical",
    "megaphone",
    # Públicos
    "building-2",
    "landmark",
    "users",
    "graduation-cap",
    # Padrões
    "book-open-check",
    "test-tube-diagonal",
    "shield-check",
    "activity",
    "git-branch",
    # Princípios
    "brain",
    "ruler",
    "scale",
    "cpu",
    "lightbulb",
    "handshake",
    "target",
    "refresh-cw",
    "compass",
    # Propósito, visão e missão
    "crosshair",
    "telescope",
    "route",
    # Ficha de projecto
    "gauge",
    "tag",
    "user-round",
    "badge-check",
    "calendar",
    "milestone",
    "clipboard-list",
    "info",
    # Governação
    "file-clock",
    "lock-keyhole",
    "award",
    # Conhecimento
    "circle-play",
    "library",
    "book-open",
    # Contacto
    "send",
    "mail",
    "map-pin",
    "languages",
    "bot",
    "plug",
    "layout-dashboard",
    "newspaper",
    "message-square",
    "message-circle",
    # Navegação
    "menu",
    "x",
    "arrow-right",
    "arrow-up-right",
    "chevron-right",
    "check",
    "circle-dot",
    "circle-alert",
)

ESCOLHAS_ICONE = [(nome, nome) for nome in ICONES_PERMITIDOS]


def validar_icone(valor: str) -> None:
    if valor and valor not in ICONES_PERMITIDOS:
        raise ValidationError(
            "Ícone «%(valor)s» fora da lista permitida (07 §5).",
            params={"valor": valor},
            code="icone_invalido",
        )
