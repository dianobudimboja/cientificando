# Cientificando — Plataforma web oficial (v3)

Organização tecnológica angolana de tecnologia e inteligência aplicada (Luanda).
**Tecnologia • Inteligência • Impacto** · **Analisar • Compreender • Transformar**

Comece por [`docs/site/00-LEIA-ME.md`](docs/site/00-LEIA-ME.md) e pelo [`CLAUDE.md`](CLAUDE.md).

## Estrutura

```
backend/    Django 6 + DRF — API pública /api/v1, admin editorial (/gestao/), OpenAPI
frontend/   Next.js 16 (React 19, TypeScript strict) — site público, SSG/ISR
docs/site/  documentação do projecto, referência visual, dados oficiais e activos de marca
legacy/     site Django antigo, só para consulta (removido após a Fase 9)
```

## Arranque rápido

```bash
# Backend (http://localhost:8000 — admin /gestao/, API /api/v1/, docs /api/schema/docs/)
cd backend
cp .env.example .env              # preencher valores locais
docker compose up -d db
uv sync
uv run python manage.py migrate
uv run python manage.py carregar_dados_oficiais
uv run python manage.py runserver

# Frontend (http://localhost:3000)
cd frontend
cp .env.example .env.local        # API_URL=http://localhost:8000
npm install
npm run dev
```

Detalhes de deploy e operação: [`docs/site/10-deploy-e-operacao.md`](docs/site/10-deploy-e-operacao.md).
