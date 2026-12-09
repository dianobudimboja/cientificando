# Imagem do backend (contexto de build: raiz do repositório).
#   docker build -f backend/Dockerfile -t cientificando-api .
FROM python:3.12-slim AS base

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    UV_COMPILE_BYTECODE=1 \
    UV_LINK_MODE=copy \
    UV_PROJECT_ENVIRONMENT=/opt/venv \
    PATH="/opt/venv/bin:$PATH"

COPY --from=ghcr.io/astral-sh/uv:0.12 /uv /usr/local/bin/uv

WORKDIR /app/backend
COPY backend/pyproject.toml backend/uv.lock ./
RUN uv sync --frozen --no-dev --no-install-project

COPY backend/ ./
# Dados oficiais e fotos autorizadas para `carregar_dados_oficiais`
COPY docs/site/dados-iniciais/ /app/docs/site/dados-iniciais/
COPY docs/site/brand-assets/images/ /app/docs/site/brand-assets/images/
COPY docs/site/referencia-visual/assets/*.jp*g /app/docs/site/referencia-visual/assets/

# Estáticos com o MESMO armazenamento de produção (WhiteNoise CompressedManifestStaticFilesStorage,
# que gera o staticfiles.json). Os settings de build herdam de prod sem exigir segredos.
RUN DJANGO_SETTINGS_MODULE=config.settings.build python manage.py collectstatic --noinput \
 && test -s static_collected/staticfiles.json \
 && useradd --system --uid 10001 --home /app app \
 && chown -R app /app
USER app

EXPOSE 8000
# O Render usa o seu próprio Docker Command (com `migrate`); este CMD é o arranque mínimo.
# Render Free (512 MB): 2 workers; timeout de 60 s para o arranque a frio do Neon.
CMD ["gunicorn", "config.wsgi:application", "--bind", "0.0.0.0:8000", "--workers", "2", "--timeout", "60", "--access-logfile", "-"]
