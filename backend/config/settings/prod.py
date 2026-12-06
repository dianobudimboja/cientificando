"""Produção. Falha no arranque se faltar uma variável obrigatória."""

from .base import *
from .base import UNFOLD, env

DEBUG = False

# Obrigatórias: env(...) sem default levanta ImproperlyConfigured.
SECRET_KEY = env("DJANGO_SECRET_KEY")
ALLOWED_HOSTS = env.list("DJANGO_ALLOWED_HOSTS")
CSRF_TRUSTED_ORIGINS = env.list("DJANGO_CSRF_TRUSTED_ORIGINS")
DATABASES = {"default": env.db("DATABASE_URL")}
DATABASES["default"]["CONN_MAX_AGE"] = env.int("DATABASE_CONN_MAX_AGE", default=60)
DATABASES["default"]["CONN_HEALTH_CHECKS"] = True
FRONTEND_URL = env("FRONTEND_URL").rstrip("/")
FRONTEND_API_KEY = env("FRONTEND_API_KEY")
REVALIDATE_SECRET = env("REVALIDATE_SECRET")
CONTACTO_IP_SAL = env("CONTACTO_IP_SAL")
TURNSTILE_SECRET_KEY = env("TURNSTILE_SECRET_KEY")
CORS_ALLOWED_ORIGINS = [FRONTEND_URL]
UNFOLD["SITE_URL"] = FRONTEND_URL

# HTTPS e cabeçalhos
SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
SECURE_SSL_REDIRECT = True
SECURE_REDIRECT_EXEMPT = [r"^saude/$"]
SECURE_HSTS_SECONDS = 60 * 60 * 24 * 365
SECURE_HSTS_INCLUDE_SUBDOMAINS = True
SECURE_HSTS_PRELOAD = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
CSRF_COOKIE_HTTPONLY = True

# Estáticos com hash e compressão (WhiteNoise); media no Cloudinary
STORAGES = {
    "default": {"BACKEND": "cloudinary_storage.storage.MediaCloudinaryStorage"},
    "staticfiles": {"BACKEND": "whitenoise.storage.CompressedManifestStaticFilesStorage"},
}
CLOUDINARY_URL = env("CLOUDINARY_URL")  # obrigatória; o SDK lê-a do ambiente

# E-mail: Resend (SMTP) se houver chave; senão EMAIL_URL (ex.: Gmail com password de aplicação)
RESEND_API_KEY = env("RESEND_API_KEY", default="")
if RESEND_API_KEY:
    EMAIL_BACKEND = "django.core.mail.backends.smtp.EmailBackend"
    EMAIL_HOST = "smtp.resend.com"
    EMAIL_PORT = 587
    EMAIL_HOST_USER = "resend"
    EMAIL_HOST_PASSWORD = RESEND_API_KEY
    EMAIL_USE_TLS = True
else:
    globals().update(env.email_url("EMAIL_URL"))
EMAIL_TIMEOUT = 10

# Documentação navegável da API só em dev e preview
API_DOCS_PUBLICOS = env.bool("API_DOCS_PUBLICOS", default=False)

# Sentry (opcional)
SENTRY_DSN = env("SENTRY_DSN", default="")
if SENTRY_DSN:
    import sentry_sdk

    sentry_sdk.init(
        dsn=SENTRY_DSN,
        environment=env("AMBIENTE", default="producao"),
        traces_sample_rate=0.0,
    )
