"""Configuração comum a todos os ambientes.

Cada ambiente (dev, test, prod) importa este módulo e acrescenta o que lhe é próprio.
A configuração vem de variáveis de ambiente (django-environ). Não há lógica de
"detectar o ambiente": o ambiente é escolhido por DJANGO_SETTINGS_MODULE.
"""

from pathlib import Path

import environ
from django.templatetags.static import static
from django.urls import reverse_lazy
from django.utils.csp import CSP  # type: ignore[import-not-found,unused-ignore]

BASE_DIR = Path(__file__).resolve().parent.parent.parent  # backend/
REPO_DIR = BASE_DIR.parent

env = environ.Env()
# O ficheiro .env local é opcional; em produção as variáveis vêm do fornecedor.
if (BASE_DIR / ".env").exists():
    environ.Env.read_env(BASE_DIR / ".env")

DEBUG = False
AMBIENTE = env("AMBIENTE", default="")

# ---------------------------------------------------------------------------
# Aplicações
# ---------------------------------------------------------------------------
INSTALLED_APPS = [
    # Tema do admin (tem de vir antes de django.contrib.admin)
    "unfold.apps.BasicAppConfig",
    "unfold.contrib.filters",
    "unfold.contrib.forms",
    "unfold.contrib.simple_history",
    # Django (o admin usa o site de gestão com 2FA)
    "apps.nucleo.apps.GestaoAdminConfig",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    # Terceiros
    "rest_framework",
    "drf_spectacular",
    "drf_spectacular_sidecar",
    "django_filters",
    "corsheaders",
    "simple_history",
    "django_otp",
    "django_otp.plugins.otp_totp",
    "django_otp.plugins.otp_static",
    "apps.nucleo.apps.AxesConfig",  # django-axes com nome em PT-PT
    # Domínio
    "apps.nucleo",
    "apps.institucional",
    "apps.portfolio",
    "apps.pessoas",
    "apps.participacoes",
    "apps.conhecimento",
    "apps.contactos",
    "apps.publicacao",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "whitenoise.middleware.WhiteNoiseMiddleware",
    "django.middleware.http.ConditionalGetMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "corsheaders.middleware.CorsMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django_otp.middleware.OTPMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
    "django.middleware.csp.ContentSecurityPolicyMiddleware",
    "simple_history.middleware.HistoryRequestMiddleware",
    # O django-axes tem de ser o último
    "axes.middleware.AxesMiddleware",
]

ROOT_URLCONF = "config.urls"
WSGI_APPLICATION = "config.wsgi.application"
ASGI_APPLICATION = "config.asgi.application"
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
                "django.template.context_processors.csp",
            ],
        },
    },
]

# ---------------------------------------------------------------------------
# Base de dados
# ---------------------------------------------------------------------------
DATABASES = {
    "default": env.db(
        "DATABASE_URL",
        default="postgres://cientificando:cientificando@localhost:5433/cientificando",
    )
}
DATABASES["default"]["CONN_MAX_AGE"] = env.int("DATABASE_CONN_MAX_AGE", default=60)
DATABASES["default"]["CONN_HEALTH_CHECKS"] = True

# ---------------------------------------------------------------------------
# Autenticação e segurança do admin
# ---------------------------------------------------------------------------
AUTHENTICATION_BACKENDS = [
    "axes.backends.AxesStandaloneBackend",
    "django.contrib.auth.backends.ModelBackend",
]
AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {
        "NAME": "django.contrib.auth.password_validation.MinimumLengthValidator",
        "OPTIONS": {"min_length": 12},
    },
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]

# 2FA obrigatório em /gestao/ (django-otp). Só se desliga com GESTAO_EXIGE_2FA=False explícito.
GESTAO_EXIGE_2FA = env.bool("GESTAO_EXIGE_2FA", default=True)
OTP_TOTP_ISSUER = "Cientificando — Gestão"

# Limite de tentativas de entrada (django-axes)
AXES_FAILURE_LIMIT = 5
AXES_COOLOFF_TIME = 1  # horas
AXES_LOCKOUT_PARAMETERS = [["username", "ip_address"]]
AXES_RESET_ON_SUCCESS = True
AXES_LOCKOUT_TEMPLATE = "admin/bloqueado.html"

# Sessões curtas no admin
SESSION_COOKIE_AGE = 60 * 60 * 8
SESSION_EXPIRE_AT_BROWSER_CLOSE = True
SESSION_COOKIE_HTTPONLY = True
SESSION_COOKIE_SAMESITE = "Lax"
CSRF_COOKIE_SAMESITE = "Lax"
X_FRAME_OPTIONS = "DENY"
SECURE_CONTENT_TYPE_NOSNIFF = True
SECURE_REFERRER_POLICY = "strict-origin-when-cross-origin"
SECURE_CROSS_ORIGIN_OPENER_POLICY = "same-origin"

# CSP nativa do Django 6 (aplica-se sobretudo ao admin; a API responde JSON).
# O tema Unfold usa Alpine.js e estilos inline: por isso 'unsafe-eval' e 'unsafe-inline'
# ficam limitados a script/style, sem origens externas.
SECURE_CSP = {
    "default-src": [CSP.SELF],
    "script-src": [CSP.SELF, CSP.UNSAFE_INLINE, CSP.UNSAFE_EVAL],
    "style-src": [CSP.SELF, CSP.UNSAFE_INLINE],
    "img-src": [CSP.SELF, "data:", "https://res.cloudinary.com"],
    "font-src": [CSP.SELF, "data:"],
    "connect-src": [CSP.SELF],
    "frame-ancestors": [CSP.NONE],
    "form-action": [CSP.SELF],
    "base-uri": [CSP.SELF],
    "object-src": [CSP.NONE],
}

# ---------------------------------------------------------------------------
# Internacionalização
# ---------------------------------------------------------------------------
LANGUAGE_CODE = "pt-pt"
TIME_ZONE = "Africa/Luanda"
USE_I18N = True
# Catálogo próprio (prioritário): textos do admin que os pacotes não traduzem para PT-PT.
LOCALE_PATHS = [BASE_DIR / "locale"]
USE_TZ = True

# ---------------------------------------------------------------------------
# Ficheiros estáticos e media
# ---------------------------------------------------------------------------
STATIC_URL = "/static/"
STATIC_ROOT = BASE_DIR / "static_collected"
MEDIA_URL = "/media/"
MEDIA_ROOT = BASE_DIR / "media"
STORAGES = {
    "default": {"BACKEND": "django.core.files.storage.FileSystemStorage"},
    "staticfiles": {"BACKEND": "django.contrib.staticfiles.storage.StaticFilesStorage"},
}
DATA_UPLOAD_MAX_MEMORY_SIZE = 5 * 1024 * 1024
FILE_UPLOAD_MAX_MEMORY_SIZE = 5 * 1024 * 1024

# ---------------------------------------------------------------------------
# Domínio: frontend, contactos, revalidação
# ---------------------------------------------------------------------------
FRONTEND_URL = env("FRONTEND_URL", default="http://localhost:3000").rstrip("/")
FRONTEND_API_KEY = env("FRONTEND_API_KEY", default="")
REVALIDATE_SECRET = env("REVALIDATE_SECRET", default="")
REVALIDACAO_TIMEOUT = 3  # segundos
REVALIDACAO_ACTIVA = env.bool("REVALIDACAO_ACTIVA", default=True)
CONTACTO_EMAIL_DESTINO = env("CONTACTO_EMAIL_DESTINO", default="cientificando17@gmail.com")
CONTACTO_IP_SAL = env("CONTACTO_IP_SAL", default="")
CONTACTO_LIMITE_POR_HORA = 5
TURNSTILE_SECRET_KEY = env("TURNSTILE_SECRET_KEY", default="")
TURNSTILE_VERIFY_URL = "https://challenges.cloudflare.com/turnstile/v0/siteverify"
DADOS_OFICIAIS = REPO_DIR / "docs" / "site" / "dados-iniciais" / "dados-oficiais.json"
DEFAULT_FROM_EMAIL = env("DEFAULT_FROM_EMAIL", default="Cientificando <cientificando17@gmail.com>")
SERVER_EMAIL = DEFAULT_FROM_EMAIL

# ---------------------------------------------------------------------------
# API (DRF + drf-spectacular)
# ---------------------------------------------------------------------------
REST_FRAMEWORK = {
    "DEFAULT_SCHEMA_CLASS": "drf_spectacular.openapi.AutoSchema",
    "DEFAULT_RENDERER_CLASSES": ["rest_framework.renderers.JSONRenderer"],
    "DEFAULT_PARSER_CLASSES": ["rest_framework.parsers.JSONParser"],
    "DEFAULT_AUTHENTICATION_CLASSES": [],
    "DEFAULT_PERMISSION_CLASSES": ["rest_framework.permissions.AllowAny"],
    "UNAUTHENTICATED_USER": None,
    "DEFAULT_FILTER_BACKENDS": ["django_filters.rest_framework.DjangoFilterBackend"],
    "EXCEPTION_HANDLER": "apps.nucleo.api.tratar_excepcao",
    "DEFAULT_THROTTLE_RATES": {"contactos": "5/hour"},
    "NUM_PROXIES": env.int("NUM_PROXIES", default=1),
}

SPECTACULAR_SETTINGS = {
    "TITLE": "API Cientificando",
    "DESCRIPTION": (
        "API pública (só leitura) da plataforma web oficial da Cientificando. "
        "Só devolve conteúdo publicado. A única escrita é o pedido de contacto, "
        "reservado ao frontend (cabeçalho X-Frontend-Key)."
    ),
    "VERSION": "1.0.0",
    "OAS_VERSION": "3.1.0",
    "SERVE_INCLUDE_SCHEMA": False,
    "COMPONENT_SPLIT_REQUEST": True,
    "SCHEMA_PATH_PREFIX": r"/api/v1",
    "SWAGGER_UI_DIST": "SIDECAR",
    "SWAGGER_UI_FAVICON_HREF": "SIDECAR",
    "REDOC_DIST": "SIDECAR",
    "ENUM_GENERATE_CHOICE_DESCRIPTION": False,
    "ENUM_NAME_OVERRIDES": {
        "FaseEnum": "apps.nucleo.enums.Fase",
        "FaseMetodoEnum": "apps.nucleo.enums.FaseMetodo",
        "TipoProjectoEnum": "apps.nucleo.enums.TipoProjecto",
        "TipoLinkEnum": "apps.nucleo.enums.TipoLink",
        "TipoCanalEnum": "apps.nucleo.enums.TipoCanal",
        "TipoPedidoEnum": "apps.nucleo.enums.TipoPedido",
        "PapelEnum": "apps.nucleo.enums.Papel",
        "EstadoMarcoEnum": "apps.nucleo.enums.EstadoMarco",
        "AreaFuncionalEnum": "apps.nucleo.enums.AreaFuncional",
        "TitularidadeEnum": "apps.nucleo.enums.Titularidade",
        "QuemParticipaEnum": "apps.nucleo.enums.QuemParticipa",
    },
    "POSTPROCESSING_HOOKS": [
        "drf_spectacular.hooks.postprocess_schema_enums",
        "apps.nucleo.schema.respostas_completas",
    ],
}
API_DOCS_PUBLICOS = False

# CORS: o browser não consome a API (03 §5). Só o próprio frontend, se necessário.
CORS_ALLOWED_ORIGINS = [FRONTEND_URL]
CORS_URLS_REGEX = r"^/api/.*$"
CORS_ALLOW_METHODS = ["GET", "OPTIONS"]

# ---------------------------------------------------------------------------
# Admin editorial (Unfold)
# ---------------------------------------------------------------------------
UNFOLD = {
    "SITE_TITLE": "Cientificando — Gestão",
    "SITE_HEADER": "Cientificando",
    "SITE_SUBHEADER": "Gestão editorial",
    "SITE_URL": FRONTEND_URL,
    "SITE_SYMBOL": "edit_note",
    "SITE_LOGO": {
        "light": lambda request: static("gestao/horizontal-cor.svg"),
        "dark": lambda request: static("gestao/horizontal-negativo.svg"),
    },
    "SITE_ICON": lambda request: static("gestao/simbolo-cor.svg"),
    "SITE_FAVICONS": [
        {
            "rel": "icon",
            "type": "image/svg+xml",
            "href": lambda request: static("gestao/favicon.svg"),
        },
        {
            "rel": "icon",
            "sizes": "32x32",
            "type": "image/png",
            "href": lambda request: static("gestao/favicon-32.png"),
        },
    ],
    "SHOW_HISTORY": True,
    "SHOW_VIEW_ON_SITE": True,
    "SHOW_BACK_BUTTON": True,
    "BORDER_RADIUS": "10px",
    "ENVIRONMENT": "apps.nucleo.admin_site.etiqueta_ambiente",
    "ENVIRONMENT_TITLE_PREFIX": "apps.nucleo.admin_site.prefixo_ambiente",
    "DASHBOARD_CALLBACK": "apps.nucleo.admin_site.painel_inicial",
    "LOGIN": {"redirect_after": lambda request: reverse_lazy("admin:index")},
    "COLORS": {
        "base": {
            "50": "#F4F6FA",
            "100": "#EDF1F6",
            "200": "#DCE2EA",
            "300": "#C9D3E3",
            "400": "#8A94A6",
            "500": "#5B6577",
            "600": "#3A4458",
            "700": "#1F2A3D",
            "800": "#13254A",
            "900": "#0E1B33",
            "950": "#0A1428",
        },
        "primary": {
            "50": "#EEF4FF",
            "100": "#DCE8FF",
            "200": "#BFD4FF",
            "300": "#8FB4FF",
            "400": "#5E92FA",
            "500": "#3B82F6",
            "600": "#2563EB",
            "700": "#1D4ED8",
            "800": "#1E40AF",
            "900": "#1E3A8A",
            "950": "#172554",
        },
        "font": {
            "subtle-light": "var(--color-base-500)",
            "subtle-dark": "var(--color-base-400)",
            "default-light": "var(--color-base-700)",
            "default-dark": "var(--color-base-200)",
            "important-light": "var(--color-base-900)",
            "important-dark": "var(--color-base-100)",
        },
    },
    "SIDEBAR": {
        "show_search": True,
        "show_all_applications": False,
        "navigation": "apps.nucleo.admin_site.navegacao",
    },
}

# ---------------------------------------------------------------------------
# Registos (JSON estruturado em stdout)
# ---------------------------------------------------------------------------
LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {
        "json": {"()": "apps.nucleo.registos.FormatadorJSON"},
        "simples": {"format": "%(levelname)s %(name)s: %(message)s"},
    },
    "handlers": {
        "consola": {"class": "logging.StreamHandler", "formatter": "json"},
    },
    "root": {"handlers": ["consola"], "level": "INFO"},
    "loggers": {
        "django.request": {"handlers": ["consola"], "level": "WARNING", "propagate": False},
        "apps": {"handlers": ["consola"], "level": "INFO", "propagate": False},
    },
}
