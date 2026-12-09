"""Settings só para construir a imagem Docker (`collectstatic` no build).

Herda de `prod` para usar exactamente o mesmo armazenamento de estáticos
(WhiteNoise `CompressedManifestStaticFilesStorage`, que gera o `staticfiles.json`).
O `prod` exige variáveis que não existem no build; aqui recebem valores fictícios,
sem segredos, que só servem para importar os settings. Nunca arrancar a aplicação com
este módulo: o contentor corre com `config.settings.prod` e as variáveis reais.
"""

import os

_FICTICIOS = {
    "DJANGO_SECRET_KEY": "build-sem-segredo-apenas-para-collectstatic",
    "DJANGO_ALLOWED_HOSTS": "localhost",
    "DJANGO_CSRF_TRUSTED_ORIGINS": "https://localhost",
    "DATABASE_URL": "postgres://build:build@localhost:5432/build",
    "FRONTEND_URL": "https://localhost",
    "FRONTEND_API_KEY": "build",
    "REVALIDATE_SECRET": "build",
    "CONTACTO_IP_SAL": "build",
    "TURNSTILE_SECRET_KEY": "build",
    "CLOUDINARY_URL": "cloudinary://build:build@build",
    "EMAIL_URL": "consolemail://",
}
for _nome, _valor in _FICTICIOS.items():
    os.environ.setdefault(_nome, _valor)

from .prod import *  # noqa: E402
