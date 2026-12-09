# 09 — Plano de implementação (Claude Code)

Cada fase termina com **commit, testes verdes e critérios verificados**.
- Trabalhar num ramo `plataforma-v3`. Não apagar o site antigo até à Fase 9: movê-lo para `legacy/` na Fase 0.
- **Execução contínua (decisão da Direcção, 06/12/2026):** o Claude Code implementa as Fases 0 a 8 **de uma só vez, sem parar para confirmação**. Em cada fase: testes verdes, critérios verificados e um commit próprio, antes de avançar. Se um critério falhar, corrige e só então avança. A Fase 9 (produção) é a única que espera pela Direcção.
- No fim, escreve `docs/site/RELATORIO-FINAL.md`: o que foi feito por fase, os resultados dos testes, Lighthouse e axe, as capturas comparadas com a referência, os desvios e as pendências.

**Prompt de execução** (colar no Claude Code, na raiz do repositório; é o único prompt necessário):
> Lê `CLAUDE.md` e todos os ficheiros em `docs/site/` por ordem (00 a 10) e abre as capturas de `docs/site/referencia-visual/`. Implementa a Plataforma v3 **completa, de uma só vez**, das Fases 0 a 8 de `09-plano-de-implementacao.md`, sem parar para pedir confirmação. Em cada fase: corre os testes, verifica os critérios de aceitação, corrige o que falhar e faz um commit próprio antes de avançar. Nunca inventes conteúdo: usa só `docs/site/dados-iniciais/` e a Documentação Oficial. Não leias, imprimas nem faças commit de ficheiros `.env`, e não reescrevas o histórico do git. No fim, escreve `docs/site/RELATORIO-FINAL.md` e pára antes da Fase 9 (produção).

---

### Fase 0 — Preparação do repositório
- Mover o projecto Django actual para `legacy/` (preservar o histórico com `git mv`).
- Remover do índice `node_modules/`, `staticfiles/`, `media/` e qualquer `.env`. Criar o `.gitignore` raiz.
- Criar `backend/` e `frontend/` vazios, `.editorconfig`, `README.md` raiz (a apontar para `docs/site/00-LEIA-ME.md`) e `CLAUDE.md`.
- **Aceitação:** `git ls-files | grep -E "node_modules|staticfiles|\.env$"` vazio.

### Fase 1 — Backend: fundação
- Projecto `config`, settings divididos, `django-environ`, Postgres via Docker Compose, Ruff, mypy, pytest.
- App `nucleo` (abstractos, enums, validadores).
- DRF + drf-spectacular configurados; `/api/schema/` e `/saude/`.
- Unfold com a marca (logótipo, cores, `SITE_TITLE="Cientificando — Gestão"`), em `/gestao/`; django-otp e django-axes.
- CI `backend.yml`: ruff, mypy, pytest, `spectacular --validate`, `check --deploy` com settings de prod.
- **Aceitação:** `docker compose up` sobe a API; `/gestao/` exige 2FA; `manage.py check --deploy` sem avisos com `prod.py`.

### Fase 2 — Backend: domínio e regras
- Apps `institucional`, `portfolio`, `pessoas`, `participacoes`, `conhecimento`, `contactos` e `publicacao`, com os modelos de `04` §4.
- Regras de publicação (`04` §5) com testes, um válido e um inválido para cada uma.
- simple-history nos modelos editoriais; grupos e permissões **Direcção** e **Editores** (migração de dados).
- O comando `carregar_dados_oficiais` carrega `docs/site/dados-iniciais/dados-oficiais.json`.
- **Aceitação:**
  - tentar publicar a participação "PMI Hackathon / vencedor" sem evidência falha com a mensagem certa;
  - publicar um membro com o contributo "CEO da organização" falha;
  - o comando corre duas vezes sem duplicar nada.

### Fase 3 — Backend: API e admin editorial
- Serializers e viewsets só de leitura (`05`), filtros, paginação, `Cache-Control`/ETag, `escala_fases` e `fase_posicao`.
- `POST /contactos/` com chave do frontend, Turnstile, honeypot, *throttle* por `X-Visitor-IP` e e-mail após commit.
- Sinais de revalidação. O admin completo de `04` §6: separadores, contadores, selector de ícones, acções e painel inicial.
- **Aceitação:** os testes de API e de contactos de `04` §8 passam; o schema exportado valida; o número de queries por endpoint ≤ 6.

### Fase 4 — Frontend: fundação e design system
- Next.js 16 (TS strict, App Router, `trailingSlash`), ESLint, Prettier, Vitest e Playwright.
- `tokens.css`/`base.css` **copiados dos valores de `referencia-visual/site.css`**. Fontes e favicons de `brand-assets/`.
- Cliente tipado gerado a partir do schema; `lib/icons.ts` com a whitelist.
- Componentes `ui/`, `brand/` (Logo, Symbol com os paths oficiais, MethodRing) e `layout/` (UtilityBar, Header + MobileNav, Footer).
- Uma página `/_estilo/` (só em dev) com todos os componentes e estados.
- **Aceitação:** a página de estilo coincide visualmente com a referência; axe sem violações; o CI `frontend.yml` verde (lint, tipos, testes, schema sincronizado).

### Fase 5 — Frontend: Início
- Todas as secções de `08` §1, com dados reais da API (local).
- **Aceitação:** a comparação com `captura-index-desktop.png` e `captura-index-mobile.png` é feita pelo próprio Claude Code (capturas Playwright a 1440 e 390 px, guardadas em `docs/site/qa/`, com as diferenças corrigidas ou justificadas no relatório); o Lighthouse local cumpre os orçamentos.

### Fase 6 — Frontend: Soluções, Portfólio e Projecto
- `/solucoes/`, `/solucoes/[area]/`, `/portfolio/` (filtros no URL) e `/portfolio/[slug]/` (separadores, ficha sticky, aviso sensível, OG dinâmica).
- **Aceitação:** a ficha da Nexa (com fase de teste) coincide com `captura-projecto-*`; os separadores vazios escondem-se; o aviso aparece no KIVA, no Conta Certa e no MedIntel.

### Fase 7 — Frontend: Organização, Equipa, Conhecimento, Contacto e Legais
- As restantes páginas de `08`; a Server Action do contacto; a rota `/api/revalidate`; `sitemap.ts`, `robots.ts`, JSON-LD e redirects.
- **Aceitação:**
  - o envio de contacto ponta-a-ponta grava no admin e envia o e-mail (consola em dev);
  - editar um projecto no admin actualiza o site local em menos de 5 s;
  - todos os redirects de `02` §5 devolvem 301.

### Fase 8 — Qualidade e endurecimento
- E2E completos, axe, regressão visual e Lighthouse CI (orçamentos de `06` §9).
- Cabeçalhos de segurança dos dois lados; teste de *rate limit*; revisão de `05` contra a implementação; o comando `verificar_conteudo` no CI.
- Resultados, capturas e pendências registados no `docs/site/RELATORIO-FINAL.md`.
- **Aceitação:** tudo verde; o relatório integra o `RELATORIO-FINAL.md`.

### Fase 9 — Produção e corte
- Seguir `10-deploy-e-operacao.md` §4 (corte) e §5 (rollback).
- Depois de 14 dias estável, remover `legacy/` num commit próprio (o histórico preserva tudo).
