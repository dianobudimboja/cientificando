"""Produção. Falha no arranque se faltar uma variável obrigatória."""

from config.ambiente import sem_espacos

from .base import *
from .base import UNFOLD, env

DEBUG = False

# Obrigatórias: env(...) sem default levanta ImproperlyConfigured.
SECRET_KEY = env("DJANGO_SECRET_KEY")
ALLOWED_HOSTS = env.list("DJANGO_ALLOWED_HOSTS")
CSRF_TRUSTED_ORIGINS = env.list("DJANGO_CSRF_TRUSTED_ORIGINS")
# Variáveis sensíveis: sem espaços nem quebras de linha (config/ambiente.py).
DATABASES = {"default": env.db_url_config(sem_espacos("DATABASE_URL", env("DATABASE_URL")))}
# Neon Free: DATABASE_CONN_MAX_AGE=0 em produção. Ligações persistentes impedem o Neon de
# suspender o compute e gastam as 100 CU-horas mensais do plano gratuito.
DATABASES["default"]["CONN_MAX_AGE"] = env.int("DATABASE_CONN_MAX_AGE", default=60)
DATABASES["default"]["CONN_HEALTH_CHECKS"] = True
FRONTEND_URL = env("FRONTEND_URL").rstrip("/")
FRONTEND_API_KEY = sem_espacos("FRONTEND_API_KEY", env("FRONTEND_API_KEY"))
REVALIDATE_SECRET = sem_espacos("REVALIDATE_SECRET", env("REVALIDATE_SECRET"))
CONTACTO_IP_SAL = env("CONTACTO_IP_SAL")
TURNSTILE_SECRET_KEY = sem_espacos("TURNSTILE_SECRET_KEY", env("TURNSTILE_SECRET_KEY"))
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

# E-mail: só EMAIL_URL (obrigatória). Em produção: Resend por SMTP na porta 2587, com STARTTLS:
#   EMAIL_URL=smtp+tls://resend:<chave do Resend>@smtp.resend.com:2587
# Porquê não uma RESEND_API_KEY com a porta 587: o Render Free bloqueia as saídas SMTP nas
# portas 25, 465 e 587, e a ligação ficava pendurada até ao timeout. O Resend aceita SMTP
# também nas portas 2587 (STARTTLS) e 2465 (TLS implícito). Com EMAIL_URL, a porta muda só
# no painel, sem código. O remetente vem de DEFAULT_FROM_EMAIL (base.py).
globals().update(env.email_url_config(sem_espacos("EMAIL_URL", env("EMAIL_URL"))))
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
