"""Testes: BD de teste, hasher rápido, e-mail em memória, segredos fixos."""

from .base import *
from .base import env

DEBUG = False
SECRET_KEY = "teste-nao-secreto"
ALLOWED_HOSTS = ["testserver", "localhost"]
PASSWORD_HASHERS = ["django.contrib.auth.hashers.MD5PasswordHasher"]
EMAIL_BACKEND = "django.core.mail.backends.locmem.EmailBackend"

DATABASES = {
    "default": env.db(
        "DATABASE_URL",
        default="postgres://cientificando:cientificando@localhost:5433/cientificando",
    )
}

FRONTEND_URL = "http://frontend.teste"
FRONTEND_API_KEY = "chave-frontend-teste"
REVALIDATE_SECRET = "segredo-revalidacao-teste"
CONTACTO_IP_SAL = "sal-teste"
TURNSTILE_SECRET_KEY = "segredo-turnstile-teste"
API_DOCS_PUBLICOS = True
GESTAO_EXIGE_2FA = True
AXES_ENABLED = False
CACHES = {"default": {"BACKEND": "django.core.cache.backends.locmem.LocMemCache"}}
STORAGES = {
    "default": {"BACKEND": "django.core.files.storage.InMemoryStorage"},
    "staticfiles": {"BACKEND": "django.contrib.staticfiles.storage.StaticFilesStorage"},
}
LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "handlers": {"nulo": {"class": "logging.NullHandler"}},
    "root": {"handlers": ["nulo"], "level": "WARNING"},
}
REVALIDACAO_ACTIVA = False  # os testes de revalidação activam-na explicitamente
