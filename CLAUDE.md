# CLAUDE.md — Plataforma web oficial da Cientificando

> Instruções permanentes para o Claude Code. Ler este ficheiro e `docs/site/00-LEIA-ME.md` **antes de qualquer tarefa**.
> Em caso de divergência, prevalece o documento mais específico de `docs/site/`.

## 1. Missão do projecto

Construir **de raiz** a plataforma web oficial da **Cientificando**, organização tecnológica angolana de tecnologia e inteligência aplicada (Luanda).

- Fontes de verdade:
  - **Documentação Oficial v2.1**, que inclui o Anexo A, o manual de marca;
  - a **referência visual** em `docs/site/referencia-visual/`.
- O site Django actual serve **apenas como fonte de dados e textos a consultar**. Não reutilizar a estrutura, os templates, o CSS nem o modelo de dados.
- Assinaturas oficiais: **Tecnologia • Inteligência • Impacto** e **Analisar • Compreender • Transformar**.

## 2. Arquitectura (detalhe em `docs/site/03-arquitectura.md`)

```
backend/   Django 6 + Django REST Framework — API pública /api/v1, admin editorial (CMS), OpenAPI
frontend/  React 19 + Next.js 16 (App Router, TypeScript strict) — site público, SSG/ISR
```

- **Backend:**
  - Python 3.12+;
  - Django 6.x, DRF 3.17+, drf-spectacular (OpenAPI 3), django-filter, django-cors-headers;
  - django-unfold (tema do admin), django-simple-history (auditoria), django-environ;
  - Postgres; Cloudinary para media; WhiteNoise; Gunicorn; Docker;
  - pytest + pytest-django + factory-boy; Ruff + mypy (django-stubs).
- **Frontend:**
  - Next.js 16 (React 19), TypeScript strict;
  - **CSS Modules + design tokens** (sem Tailwind, sem kits de UI);
  - **lucide-react** (ícones), Simple Icons para marcas de terceiros;
  - `openapi-typescript` + `openapi-fetch` (cliente tipado gerado a partir do schema da API);
  - Zod; Vitest + Testing Library; Playwright + axe; Lighthouse CI.
- **Infra:**
  - frontend na Vercel (`cientificando.vercel.app`);
  - backend em container (ver `docs/site/10-deploy-e-operacao.md`);
  - Postgres gerido;
  - GitHub Actions.

## 3. Comandos

```bash
# Backend
cd backend && cp .env.example .env            # preencher valores locais
docker compose up -d db                        # Postgres local (ou DATABASE_URL de desenvolvimento)
uv sync   # ou: python -m venv .venv && pip install -r requirements/dev.txt
python manage.py migrate && python manage.py carregar_dados_oficiais
python manage.py createsuperuser && python manage.py runserver   # admin: /gestao/  API: /api/v1/  docs: /api/schema/docs/
pytest && ruff check . && mypy .
python manage.py spectacular --file ../frontend/src/lib/api/schema.yaml

# Frontend
cd frontend && npm install
npm run api:types       # gera src/lib/api/schema.d.ts a partir do schema.yaml
npm run dev             # http://localhost:3000
npm run lint && npm run typecheck && npm run test && npm run build
npm run test:e2e
```

## 4. Regras de conteúdo e credibilidade (invioláveis)

Vêm da Documentação Oficial, §3, §6, §7, §12, §13 e §14. São impostas **no backend** (validação de modelos e testes) e respeitadas no frontend.

1. **Nunca inventar** métricas, clientes, parceiros, prémios, datas, cargos, depoimentos ou citações. Se um dado não existe na API, a secção não é renderizada. Os placeholders nunca chegam a produção.
2. **Sem cargos executivos nem títulos em inglês.** Proibido "CEO", "CTO", "Head of", "Lead", "Chief", "Founder & …". A equipa é apresentada por **área funcional e contributo**. O único título é **"Fundador"**.
3. **Estados oficiais:**
   - **Projectos:** ideia, descoberta, protótipo, MVP, piloto, produção, manutenção, suspenso, encerrado.
   - **Participações:** registo, candidatura, participação, seleccionado, finalista, vencedor.
   - "Finalista" e "vencedor" **exigem evidência**.
4. **Protótipo ≠ produto lançado.** "Disponível" ou "em uso" só a partir da fase piloto e com link real.
5. **Domínios sensíveis** (saúde, finanças): o aviso é obrigatório. A MedIntel nunca sugere diagnóstico.
6. **Só entra no portefólio o que for institucional.** Talvion, Lusona e Imbono não entram. O "Cientificando AI" não entra (decisão por defeito, `00` §3).
7. **Português de Portugal** em toda a interface. Siglas técnicas (API, IA, RAG, MVP) são aceites.

## 5. Regras de engenharia

- **Backend:**
  - uma app Django por domínio;
  - regras de negócio em `models.clean()`, constraints da BD e serviços (`services.py`); **nunca** só no admin ou no frontend;
  - serializers só de leitura no público; endpoints de escrita só o de contacto;
  - toda a API documentada no OpenAPI e coberta por testes.
- **Frontend:**
  - Server Components por omissão; `"use client"` só onde há interacção;
  - os dados vêm **sempre** do cliente tipado gerado (sem `fetch` solto nem tipos escritos à mão para respostas da API);
  - sem `any`.
- **Ícones:** só `lucide-react`, `strokeWidth={1.6}`, tamanhos 16/20/24. Decorativos com `aria-hidden`. Botões só com ícone levam `aria-label`. Nunca emojis.
- **Acessibilidade:** WCAG 2.2 AA.
- **Desempenho** (Lighthouse mobile): Performance ≥ 95, A11y 100, BP 100, SEO 100. LCP < 2,0 s, CLS < 0,05, JS total da home ≤ 160 KB gzip; JS próprio (sem a base do Next.js/React) ≤ 30 KB gzip.
- **Segredos:** só em variáveis de ambiente. Nunca ler, imprimir ou fazer commit de `.env`.
- **Git:** um único ramo `plataforma-v3`; pelo menos um commit por fase, em português (`tipo(âmbito): descrição`). Nunca reescrever o histórico. No fim, `push` do ramo e **um** PR para `main`, com o `RELATORIO-FINAL.md` como descrição. Sem merge nem deploy de produção sem autorização do Diano.

## 6. Design (detalhe em `docs/site/07-design-system.md`)

**Direcção visual: "engenharia editorial".** Fundo claro com grelha de construção, painéis azul-noite, hairlines de 1 px, e três assinaturas visuais:
- o **anel do método**: o símbolo rodeado pelos 8 passos do ciclo de execução;
- o **pipeline de fases** do portfólio;
- os **rótulos numerados** "01 / Secção".

**Cores:** Azul-noite `#0E1B33`, Azul `#2563EB`, Névoa `#F4F6FA`, Ardósia `#5B6577`. **Tipografia:** Space Grotesk (títulos) e Inter (texto).

**Proibido:** dourado, metalizados, gradientes chamativos, glassmorphism, roxo, emojis, ícones em círculos coloridos, cartões com borda colorida à esquerda, sombras pesadas, código falso animado, contadores animados, imagens de stock de "IA", animações em loop, ecrã de carregamento global.

**Logótipo:** sempre os SVG de `docs/site/brand-assets/logos`.

## 7. Definição de "feito"

1. Critérios de aceitação da tarefa (`09`) cumpridos.
2. **Backend:** `pytest`, `ruff`, `mypy`, `makemigrations --check`. **Frontend:** `lint`, `typecheck`, `test`, `build`.
3. Comparado com `referencia-visual/` em 390 px e 1440 px; testado só com teclado e com reduced motion.
4. `axe` sem violações sérias; consola sem erros.
5. O schema OpenAPI e os tipos do frontend estão actualizados no mesmo commit, se a API mudou.

## 8. Modo de execução

**Implementar tudo de uma só vez** (Fases 0–8 de `docs/site/09-plano-de-implementacao.md`), sem parar para pedir confirmação. Em caso de dúvida, escolher a opção mais conservadora, que não invente conteúdo, e registá-la no `docs/site/RELATORIO-FINAL.md`. Parar apenas antes da Fase 9 (produção).
