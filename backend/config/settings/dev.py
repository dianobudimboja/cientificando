"""Desenvolvimento local: DEBUG, e-mail na consola, ficheiros locais."""

from .base import *
from .base import REST_FRAMEWORK, env

DEBUG = True
SECRET_KEY = env("DJANGO_SECRET_KEY", default="dev-apenas-local-nao-usar-em-producao-0f3c9a")
ALLOWED_HOSTS = env.list("DJANGO_ALLOWED_HOSTS", default=["localhost", "127.0.0.1", "[::1]"])
CSRF_TRUSTED_ORIGINS = env.list("DJANGO_CSRF_TRUSTED_ORIGINS", default=["http://localhost:8000"])

EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"

FRONTEND_API_KEY = env("FRONTEND_API_KEY", default="dev-frontend-key")
REVALIDATE_SECRET = env("REVALIDATE_SECRET", default="dev-revalidate-secret")
CONTACTO_IP_SAL = env("CONTACTO_IP_SAL", default="dev-sal")
# Chave secreta de teste oficial do Turnstile: aceita sempre (https://developers.cloudflare.com/turnstile/)
TURNSTILE_SECRET_KEY = env("TURNSTILE_SECRET_KEY", default="1x0000000000000000000000000000000AA")

API_DOCS_PUBLICOS = True
REST_FRAMEWORK["DEFAULT_RENDERER_CLASSES"] = [
    "rest_framework.renderers.JSONRenderer",
    "rest_framework.renderers.BrowsableAPIRenderer",
]

LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {"simples": {"format": "%(levelname)s %(name)s: %(message)s"}},
    "handlers": {"consola": {"class": "logging.StreamHandler", "formatter": "simples"}},
    "root": {"handlers": ["consola"], "level": "INFO"},
}
