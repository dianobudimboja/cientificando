# 03 — Arquitectura da plataforma (ADR-001)

**Estado:** proposto · **Decisor:** Direcção (Produto e Tecnologia) · **Data:** 2026-12-06

## 1. Decisão

**Backend Django + Django REST Framework** (API pública versionada, admin editorial, regras de negócio) e **frontend React com Next.js** (site público gerado estaticamente com revalidação). Os dois comunicam por um **contrato OpenAPI** que gera os tipos do frontend.

**Porquê esta combinação:**
- **Django** é a stack que a equipa domina. O admin, depois de redesenhado (§4), é um CMS editorial sem custo de licença. O ORM e as validações permitem impor as regras de credibilidade da Documentação Oficial **no servidor**, onde não podem ser contornadas.
- **DRF com drf-spectacular** gera a especificação OpenAPI automaticamente. O drf-spectacular suporta oficialmente Django até à 6.0 e DRF até à 3.17. O frontend gera tipos a partir dessa especificação: se a API mudar e o frontend não, o build falha.
- **React com Next.js** porque o site institucional precisa de HTML gerado no servidor (SEO, partilhas, velocidade em redes móveis). O Next.js é React. Uma SPA pura em Vite prejudicaria a indexação e o tempo de carregamento inicial.
- **SSG + ISR com revalidação por etiquetas:** os visitantes recebem HTML estático da CDN. O backend só é consultado no build, na revalidação e no envio de contacto. Por isso a latência ou um eventual *cold start* do backend **nunca afectam o visitante**.

## 2. Diagrama

```
                         ┌───────────────────────────────────────────────┐
 Visitante ─────────────▶│ frontend/ · Next.js 16 · Vercel (CDN)         │  https://cientificando.vercel.app
                         │ HTML estático + ISR (tags) · Server Actions   │
                         └───────┬──────────────────────────┬────────────┘
             GET /api/v1/* (build/ISR)                 POST /api/v1/contactos/  (Server Action,
             cliente tipado openapi-fetch              com X-Frontend-Key e IP do visitante)
                         ┌───────▼──────────────────────────▼────────────┐
 Equipa editorial ──────▶│ backend/ · Django 6 + DRF · container         │  https://api.<host>   (ver 10 §1)
  (/gestao/, 2FA)        │ /api/v1 · /api/schema · /gestao (admin Unfold)│
                         │ sinais → POST /api/revalidate no Next         │
                         └───────┬───────────────────────┬───────────────┘
                           Postgres gerido            Cloudinary (media)          SMTP / Resend (e-mail)
```

## 3. Estrutura do repositório (monorepo)

```
cientificando/
├── CLAUDE.md  README.md  .editorconfig  .gitattributes
├── docs/site/…                       # esta documentação
├── backend/                          # ver 04
│   ├── config/                       # settings/{base,dev,prod,test}.py, urls.py, wsgi.py, asgi.py
│   ├── apps/
│   │   ├── nucleo/                   # utilitários comuns: modelos abstractos, enums, validadores, mixins, slugs
│   │   ├── institucional/            # Organização (singleton), Canal, Área de actuação, Princípio, Página legal
│   │   ├── portfolio/                # Projecto, Marco, Parceiro, Tecnologia
│   │   ├── pessoas/                  # Membro (área funcional + contributo)
│   │   ├── participacoes/            # Programa e Participação (papel + evidência)
│   │   ├── conhecimento/             # Artigo, Categoria, Vídeo, Área de investigação
│   │   ├── contactos/                # Pedido de contacto (mini-CRM com estados)
│   │   └── publicacao/               # revalidação do frontend, workflow editorial, auditoria
│   ├── requirements/{base,dev,prod}.txt   (ou pyproject.toml + uv.lock)
│   ├── Dockerfile  docker-compose.yml  .env.example  pytest.ini  pyproject.toml (ruff, mypy)
│   └── manage.py
├── frontend/                         # ver 06
│   ├── src/app  src/components  src/lib  src/styles  public/
│   ├── package.json  next.config.ts  tsconfig.json  .env.example
├── legacy/                           # site Django antigo, só para consulta durante a migração (removido na Fase 9)
└── .github/workflows/{backend.yml,frontend.yml}
```

## 4. Admin editorial (`/gestao/`)

O admin deixa de ser o admin Django por defeito:
- **Tema Unfold** com as cores da marca, logótipo, painel inicial com tarefas editoriais e etiqueta de ambiente.
- **Fluxo editorial:** cada conteúdo tem `estado_editorial` = rascunho → em revisão → publicado → arquivado. Só utilizadores do grupo **Direcção** podem publicar. O grupo **Editores** cria e submete para revisão.
- **Validações bloqueantes:** as regras de `04` §5 correm em `clean()`. O admin mostra o erro em português e não grava.
- **Histórico** (django-simple-history): cada alteração guarda autor, data e diferenças. É o "registo de decisões" da Documentação Oficial §8.
- **Segurança:** caminho `/gestao/` (não `/admin/`), 2FA obrigatório (django-otp) para os grupos Direcção e Editores, sessões curtas, e a página de login com limite de tentativas (django-axes).
- **Painel inicial:**
  - projectos com fase sem actualização há mais de 180 dias;
  - participações sem evidência;
  - pedidos de contacto por tratar.

## 5. Renderização e cache

| Rota | Modo | Tags |
|---|---|---|
| Páginas institucionais | SSG + ISR | `organizacao`, `areas`, `principios` |
| `/portfolio/`, `/portfolio/[slug]/` | SSG (`generateStaticParams`) + ISR | `projectos`, `projecto:<slug>` |
| `/organizacao/equipa/` | SSG + ISR | `membros` |
| `/conhecimento/…` | SSG + ISR | `artigos`, `artigo:<slug>`, `videos` |
| `/contacto/` | SSG; formulário com Server Action | `organizacao` |

- `revalidate: 86400` como rede de segurança, mais **revalidação imediata**: o Django, em `post_save` e `post_delete` (com `transaction.on_commit`), faz `POST {FRONTEND_URL}/api/revalidate` com as tags e o segredo. Timeout de 3 s; falhas registadas, nunca bloqueiam o admin.
- O frontend **não** consome a API no browser (excepto, indirectamente, via Server Action). Assim não há CORS público a manter, o que reduz a superfície de ataque.

## 6. Contacto (fluxo seguro)

1. Formulário (Client Component) → **Server Action** no Next.
2. A Server Action valida com Zod e envia `POST /api/v1/contactos/` ao backend, com:
   - `X-Frontend-Key`: segredo partilhado; identifica o frontend como cliente legítimo;
   - `X-Visitor-IP`: o IP real do visitante, lido de `x-forwarded-for` na Vercel;
   - o token Turnstile.
3. **DRF:** autentica o frontend pela chave; aplica *throttling* por `X-Visitor-IP` (5 por hora); verifica o Turnstile no servidor; valida; grava `PedidoContacto` (estado "novo"); envia a notificação por e-mail **após o commit**; responde `201`.
4. O Next redirecciona para `/contacto/enviado/`.

Vantagens: os pedidos ficam **guardados na BD** (mini-CRM no admin, com estados: novo, em análise, respondido, arquivado), nada se perde se o e-mail falhar, e a API de escrita não fica exposta a bots sem a chave.

## 7. Segurança

- **Backend:**
  - `DEBUG=False` por omissão;
  - `SECRET_KEY` obrigatório em produção;
  - `ALLOWED_HOSTS` explícito; HTTPS, HSTS, cookies `Secure`/`HttpOnly`/`SameSite=Lax`;
  - **CSP nativa do Django 6** (`SECURE_CSP`) para o admin;
  - API pública só GET; escrita só em `contactos` e `revalidate` (interno);
  - Postgres com utilizador de privilégios mínimos;
  - backups diários do fornecedor, com teste de restauro trimestral (§10 da Documentação Oficial).
- **Frontend:** CSP, HSTS, `X-Content-Type-Options`, `Referrer-Policy`, `Permissions-Policy` e `frame-ancestors 'none'`.
- **Segredos:** variáveis de ambiente dos fornecedores. `.env.example` sem valores. Dependabot mensal e agrupado nos dois projectos, com PRs de segurança imediatos e separados (`10` §8). Acompanhar as security releases do Next.js (mensais em 2026).

## 8. Desempenho

- **Visitante:** HTML estático na CDN; JS mínimo (menu, filtros, formulário, reveal); fontes self-hosted (2 WOFF2 variáveis, cerca de 50 KB); ícones Lucide importados individualmente (tree-shaking); imagens via `next/image` a partir do Cloudinary; ilustração do hero em SVG inline.
- **Orçamento:** JS total da home ≤ 160 KB gzip; JS próprio (sem a base do Next.js/React) ≤ 30 KB gzip; LCP < 2,0 s em 4G lento; CLS < 0,05.
- **Backend:** queries com `select_related`/`prefetch_related` (testes com `django_assert_max_num_queries`), respostas paginadas, `ETag`/`Cache-Control` nas respostas GET.

## 9. Observabilidade

- **Backend:** logging estruturado (JSON) em stdout; Sentry (plano gratuito) para erros; endpoint `/saude/` (BD e storage) para o monitor de uptime.
- **Frontend:** Vercel Analytics (sem cookies) e Speed Insights.
- **Alertas:** falha de deploy, erro 5xx e falha de envio de e-mail.

## 10. Quando rever (ADR-002)

- Se surgirem contas de utilizador (área de cliente, candidaturas com anexos), avaliar autenticação no backend (django-allauth + DRF) e uma app separada.
- Se a Nexa ou o KIVA precisarem de site próprio, criar novos frontends que consumam a mesma API ou APIs próprias.
