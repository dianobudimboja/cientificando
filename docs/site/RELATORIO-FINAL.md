# Relatório final: Plataforma v3, Fases 0 a 8

> Ramo `plataforma-v3`, de 06/12/2026 a 07/12/2026. Execução contínua, como pede `09`.
> **Fase 9 (09/12/2026):** produção no plano gratuito, configurada pelo Diano e corrigida no código (§8). **O merge para `main` e a promoção para produção esperam pela autorização da Direcção.**
> Nenhum conteúdo foi inventado. Os dados vêm de `docs/site/dados-iniciais/` e da Documentação Oficial. Quando houve dúvida, escolheu-se a opção mais conservadora, registada na §4.

## 1. Resumo

- **Backend:** Django 6 + DRF com a API pública `/api/v1` (17 rotas, OpenAPI 3.1) e o admin editorial em `/gestao/`, com 2FA obrigatório. As regras de credibilidade são impostas nos modelos, nos serviços e nos testes.
- **Frontend:** Next.js 16 com as 13 rotas públicas de `02` §4, mais a lista de artigos e as páginas legais. Os dados vêm sempre do cliente tipado gerado a partir do schema. A revalidação é feita por tags.
- **Estado dos testes:**
  - backend: 159 testes, cobertura de 97,1 %;
  - frontend: 24 testes unitários;
  - e2e: 28 casos em 8 specs, a 1440 e a 390 px (no CI em Linux: 74 passam e 38 saltam por desenho, por exemplo os que são só de desktop ou só de móvel);
  - axe sem violações sérias em 14 páginas;
  - Lighthouse CI: Performance com mediana de 99 a 100, A11y, BP e SEO a 100 nas três páginas medidas, com LCP ≤ 1,21 s e CLS 0 (§3.3);
  - JS da home: 149,0 KB gzip no total e 18,3 KB próprios, dentro do orçamento revisto (§3.4).
- **Imagem Docker:** construída e verificada no CI (§3.5).
- **CI do PR #2:** GitHub Actions todo verde (backend, imagem, frontend, e2e e Lighthouse). Só o preview da Vercel falha, como esperado antes da Fase 9 (§6).
- **Bloqueadores da Fase 9:** ver §6. Os principais são:
  - validar as páginas legais com um jurista;
  - rodar as credenciais antigas;
  - definir as variáveis de produção e ligar a Vercel à pasta `frontend/`.

## 2. O que foi feito, por fase

| Fase | Commit | Conteúdo | Aceitação |
|---|---|---|---|
| 0. Repositório | `e853e76` | Site antigo movido para `legacy/` com `git mv`. Removidos do índice `node_modules/`, `staticfiles/` e `media/`. `.gitignore`, `.editorconfig`, `.gitattributes` e README. | `git ls-files \| grep -E "node_modules\|staticfiles\|\.env$"` vazio (verificado de novo no fim). |
| 1. Fundação do backend | `d09676b` | Settings base/dev/test/prod: prod falha se faltar uma variável obrigatória. App `nucleo` com Publicavel, enums oficiais, whitelist de ícones e validador de texto institucional. DRF + drf-spectacular. `/saude/`. Admin Unfold com 2FA (django-otp), django-axes e CSP. Docker Compose (Postgres na porta 5433), CI e Dependabot. | 30 testes, cobertura de 86 %. `check --deploy` sem avisos. |
| 2. Domínio e dados oficiais | `299a2e7` | 7 apps de domínio (modelos de `04` §4, sem campo «cargo», um único Fundador garantido por constraint). Regras de publicação de `04` §5 em `clean()`. simple-history. Grupos Direcção e Editores. Serviços submeter, publicar e arquivar. Comandos `carregar_dados_oficiais` e `verificar_conteudo`. | 102 testes, cobertura de 96,6 %. `verificar_conteudo` OK. |
| 3. API pública | `5a117a7` | Serializers só de leitura. Filtros `?area`, `?destaque`, `?projecto` e `?categoria`. Cache-Control e ETag. No máximo 6 queries por endpoint. `POST /contactos/` com chave do frontend, honeypot, Turnstile e limite de 5 por hora. Revalidação por sinais, com um único POST depois do commit. | 149 testes, cobertura de 97 %. Schema validado e exportado para o frontend. |
| 4. Fundação do frontend | `a3c0fa6` | Next 16 com TS strict, ESLint (jsx-a11y), Prettier, Vitest e Playwright. CSP e cabeçalhos. Redirects. Tokens de `referencia-visual/site.css`. Fontes locais. Cliente tipado. Componentes de base e de marca: Logo, MethodRing e PhaseTracker. Header, MobileNav e Footer. | lint, typecheck, test e build verdes. `/_estilo/` só em desenvolvimento. |
| 5. Página inicial | `954d100` | Hero com o anel do método. Factos calculados a partir dos dados. Secções 01 a 06. Formulário de contacto com Server Action, Zod, honeypot e Turnstile carregado tarde. | Capturas a 1440 e 390 px em `docs/site/qa/` comparadas com `captura-index-*` (§5). |
| 6. Soluções, Portfólio e Projecto | `edab8b1` | `/solucoes/`, `/solucoes/[area]/`, `/portfolio/` (filtro em `?area=` sem recarregar) e `/portfolio/[slug]/`: PhaseStage, aviso de domínio sensível, separadores com scroll-spy, ficha sticky, marcos, participações, JSON-LD e OG dinâmica. | A ficha da Nexa coincide com `captura-projecto-*`. Os separadores vazios escondem-se. O aviso no KIVA, no Conta Certa e no MedIntel está testado com os textos oficiais. |
| 7. Restantes páginas | `723035c` | `/organizacao/`, `/organizacao/equipa/`, `/organizacao/colaborar/`, `/conhecimento/`, a lista e a página de artigos, `/contacto/`, `/contacto/enviado/`, `/privacidade/` e `/termos/`. `/api/revalidate`. Sitemap e robots. JSON-LD. Redirects 301. | Contacto real gravado e e-mail na consola. Uma edição no backend aparece no site em **2,4 s** (critério: menos de 1 min). |
| 8. Qualidade | `2c27eb7` | E2E completos, axe, consola e reduced motion. Regressão visual. Comandos `limpar_contactos_antigos` e `importar_legado`. Testes de segurança do backend. | Tudo verde (§3). |
| Fecho | `1815486` | Este relatório. Job de CI que constrói a imagem Docker (§3.5). | — |
| Orçamento | `c340fe4` | Orçamento de JS revisto pela Direcção (`CLAUDE.md` §5, `03` §8, `06`). `npm run orcamento:js` mede o total e o JS próprio no build e falha o CI se algum limite for excedido. Referência corrigida em `10` §4. | Total 149,0 KB ≤ 160 KB; próprio 18,3 KB ≤ 30 KB. |
| CI do PR | `5ac4e56` | Rótulos da escala de fases alinhados com os pontos (§4.2). Referências visuais em Linux. Relatórios do Lighthouse incluídos no artefacto do CI. Total de JS do Lighthouse passa a aviso (§3.4). | 24 testes unitários; e2e do portfólio, da acessibilidade e visual verdes. |
| Referências Linux | `02a3c4c` | Referências visuais em Linux do projecto (geradas pelo CI depois da correcção da escala). Resultados finais do CI e do Lighthouse no relatório. | GitHub Actions verde; Lighthouse 100 nas três páginas. |
| Cabeçalhos | `3cdd95f` | CSP e Permissions-Policy só nos documentos HTML; `nosniff` e Referrer-Policy em todas as respostas. Asserção do total de JS do Lighthouse de volta a `error`. | CI verde: JS total da home no Lighthouse com 160 385 bytes, abaixo de 163 840; 74 e2e a passar. |
| Fase 9 | `f12ae26` | Produção no plano gratuito: estáticos de produção no build Docker, `/_estilo` só em desenvolvimento, Node 22, despertador do Render, tempo limite do contacto, protecção do `carregar_dados_oficiais`, páginas legais provisórias, admin em PT-PT, Turnstile renovável e validação da configuração. | 191 testes no backend, 44 unitários, 75 e2e; orçamento de JS cumprido (§8.3). |

## 3. Resultados dos testes e da qualidade

### 3.1 Backend
- `pytest`: **159 testes a passar, cobertura de 97,1 %** (o CI exige 85 % ou mais).
- `ruff check`, `ruff format --check`, `mypy` (django-stubs) e `makemigrations --check`: sem problemas.
- `spectacular --validate --fail-on-warn`: o schema é idêntico a `frontend/src/lib/api/schema.yaml`.
- `verificar_conteudo`: OK, 51 registos.
  - **Publicados:** Nexa e AgroIntel.
  - **Em rascunho:** KIVA, MedIntel e Conta Certa (`00` §3).
- Segurança:
  - cabeçalhos e CSP do admin testados;
  - a API pública responde 405 a qualquer escrita, excepto no contacto;
  - `/admin/` responde 404;
  - `/api/schema/docs/` só aparece com `API_DOCS_PUBLICOS`.

### 3.2 Frontend
- `npm run lint`, `typecheck`, `format:check`, `test` (24 testes unitários) e `build`: verdes.
- **E2E** (Playwright, contra `next start` e o backend com os dados oficiais, a 1440 e a 390 px):

| Spec | O que cobre | Resultado |
|---|---|---|
| `navegacao` | Menu principal, menu móvel (foco preso, Esc, foco devolvido), saltar para o conteúdo | ✓ |
| `portfolio` | Filtros no URL, ficha da Nexa (fase, separadores, sem cargos, sem aviso), rascunhos com 404 | ✓ |
| `redirects` | Os 13 redirects de `02` §5 com **301** | ✓ |
| `erros-e-seguranca` | 404 com layout, cabeçalhos (CSP e Permissions-Policy só nos documentos; `nosniff` e Referrer-Policy em tudo), robots e sitemap, noindex da confirmação | ✓ |
| `acessibilidade` | **axe (WCAG 2.2 AA) sem violações sérias e consola sem erros em 14 páginas**; reduced motion sem conteúdo escondido | ✓ |
| `contacto` | Validação, `?tipo=` e envio real com `E2E_CONTACTO=1` | ✓ 6/6. Os pedidos de teste foram apagados no fim. |
| `visual` | Primeiro ecrã de Início, Projecto e Organização | ✓ (referências win32 e Linux guardadas) |
| `capturas` | Capturas a 1440 e 390 px para `docs/site/qa/` | ✓ |

- **Teclado e reduced motion:** cobertos pelos e2e acima (`navegacao` e `acessibilidade`).

### 3.3 Lighthouse CI (mobile, `next start`, 3 runs por página)

| URL | Performance | A11y | BP | SEO | LCP | CLS |
|---|---|---|---|---|---|---|
| `/` | 99 (84 · 99 · 100) | 100 | 100 | 100 | 1,07 s | 0 |
| `/portfolio/nexa/` | 100 | 100 | 100 | 100 | 1,21 s | 0 |
| `/organizacao/` | 100 | 100 | 100 | 100 | 1,06 s | 0 |

- Run `47808850107` do PR #2 (commit `3cdd95f`). Os valores são medianas dos 3 runs de cada página. No run anterior (`47800106943`) a home deu 100 nos três.
- Um dos três runs da home deu 84 em Performance, com um pico de TBT. O LCP e o CLS não mudaram, por isso parece variação do runner do CI. A asserção do LHCI passou com a agregação por omissão; se voltar a acontecer, convém analisar esse run.
- **Todas as asserções passaram, incluindo o total de JS da home (`error`, ≤ 160 KB): 160 385 bytes** (§3.4).
- Os relatórios completos estão no artefacto `relatorios-frontend` (pasta `.lighthouseci`). Antes não eram enviados, porque o `upload-artifact@v4` exclui pastas escondidas; foi corrigido com `include-hidden-files: true`.

### 3.4 Desvios de desempenho
- **Performance: 100 no CI** nas três páginas (§3.3). Localmente o Lighthouse não é fiável nesta máquina (pressão de memória: erros `NO_NAVSTART` e Speed Index absurdo).
- **JS da home: cumpre o orçamento revisto.** O orçamento inicial de 110 KB não era atingível sem abdicar do App Router, porque só a base do framework pesa 130,6 KB. A Direcção reviu-o para: **JS total da home ≤ 160 KB gzip; JS próprio (sem a base do Next.js/React) ≤ 30 KB gzip**.

  | Medição (gzip, `npm run orcamento:js`) | Valor | Limite |
  |---|---|---|
  | Base do framework (`rootMainFiles`: React 19, React DOM, runtime e router do Next 16) | 130,6 KB | — |
  | JS próprio (componentes cliente da página e o código que partilham) | 18,3 KB | ≤ 30 KB |
  | **Total** | **149,0 KB** | ≤ 160 KB |

  - O código da aplicação já foi reduzido: o mapa de ícones e o Zod saíram do bundle do cliente, e o Turnstile carrega só perto do ecrã.
  - O CI falha se algum dos dois limites for excedido.
  - **O total do Lighthouse também é imposto (`error`, ≤ 160 KB = 163 840 bytes).** O Lighthouse conta os bytes transferidos, com os cabeçalhos HTTP de cada script. No primeiro run deu 165 686 bytes, acima do limite. Reproduzi o valor localmente e decompu-lo:

    | Parcela | Bytes |
    |---|---|
    | Corpo dos scripts (gzip nível 6 do `next start`) | 154 426 |
    | Cabeçalhos HTTP dos 10 scripts (~1,1 KB cada: CSP e restantes cabeçalhos de segurança) | 11 259 |
    | **Total do Lighthouse** | **165 685** |

    A CSP e a Permissions-Policy iam com cada ficheiro estático, onde não têm efeito. **Correcção (`3cdd95f`):** passaram a ir só nos documentos HTML (§4.3). No CI, o total desceu para **160 385 bytes** (−5 302 bytes, ≈ 0,53 KB por script) e a asserção voltou a `error` e passa.
    - **Folga pequena: 3 455 bytes.** Um chunk novo ou cabeçalhos a mais podem fazê-la falhar antes do `npm run orcamento:js` (folga de 11 KB). Nesse caso, o relatório do Lighthouse no artefacto mostra o detalhe por pedido.

### 3.5 Imagem Docker
- O build local (`docker build -f backend/Dockerfile .`, a partir da raiz) falhou duas vezes por timeout ao contactar `registry-1.docker.io`. É uma falha de rede da máquina, não do Dockerfile.
- `backend/Dockerfile.dockerignore` exclui todos os `.env`, `frontend/`, `legacy/` e `.git` do contexto.
- **Acrescentado ao CI** (`backend.yml`, job `imagem`), em três passos:
  1. constrói a imagem;
  2. falha se a imagem contiver algum `.env`;
  3. corre `manage.py check` com os settings de produção.
- **Verificado no CI** (run `47786803362`): a imagem constrói, não contém nenhum `.env`, e `manage.py check` com os settings de produção não encontra problemas.

## 4. Decisões conservadoras e desvios

### 4.1 Conteúdo (nada foi inventado)
- **Secções sem dados não aparecem:**
  - investigação, artigos, participações na Organização, vagas e parceiros na ficha;
  - logótipo dos projectos e pill «Público».
- **Os factos da home** (número de projectos, áreas, princípios, etc.) são calculados a partir dos dados publicados. Não há números escritos à mão.
- **No pipeline da home** aparecem só os projectos marcados como destaque.
- **Equipa:**
  - apresentada por área funcional e contributo;
  - o único selo é «Fundador»;
  - sem foto, aparece um monograma (é o caso do Rúben, `00` §3).
- **Participações:**
  - LISPA e ANGOTIC estão publicadas como «Participação»;
  - «Finalista» e «Vencedor» exigem evidência no backend.
- **Na Direcção (Organização),** o lead usa `proposta_valor` da API, porque a frase da referência não está nos dados.
- **Governação:** três blocos, conforme `08`:
  - registo de decisões;
  - segurança e dados;
  - critérios de reconhecimento.
  - O bloco «Parcerias» da referência foi omitido, por não haver parcerias confirmadas.
- **[A CONFIRMAR] Definições de uma linha das fases** (nota de método do Portfólio, em `src/content/textos.ts`, `PORTFOLIO.definicoes`). Foram redigidas por mim a partir dos nomes oficiais das fases e dos critérios de `CLAUDE.md` §4. A Direcção deve validá-las ou substituí-las.
- **Textos de estado vazio redigidos por mim** (investigação e artigos sem publicações, vagas), sem afirmar factos. Estão em `textos.ts` e podem ser revistos.
- **Formulações dos CTAs:**
  - «Falar sobre este projecto», sem artigo com género;
  - os restantes títulos fixos estão em `textos.ts`.
- **Páginas legais** (`/privacidade/` e `/termos/`):
  - foram carregadas em revisão e respondem **404 até serem publicadas**;
  - a ligação no formulário e no rodapé só aparece quando forem publicadas;
  - **têm de ser validadas por um jurista.**
- **Fora do portefólio:** «Cientificando AI», Talvion, Lusona e Imbono.
- **Datas:** as datas de «Actualizado» (06/12/2026) vêm dos dados oficiais.

### 4.2 Desenho (comparação com a referência e com `08`)
- **Hero claro** na home e no projecto, como na referência. O `08` fala em «navy»; prevaleceu a referência visual, que é fonte de verdade (`CLAUDE.md` §1).
- **Separador «Visão»** (de `08`) em vez de «Arquitectura» (da referência): não há conteúdo de arquitectura nos dados.
- **Título da secção de padrões:** o de `08`.
- **Rodapé** com coluna «Portfólio».
- **LinkedIn** como ligação de texto. A marca LinkedIn não existe no Simple Icons por razões de licença.
- **Escala de fases da ficha de projecto:**
  - os rótulos («Ideia», «Protótipo», «Piloto», «Manut.») ficam centrados no seu ponto, com a mesma geometria dos pontos;
  - antes, a grelha de 7 colunas alargava a última coluna por causa de «Em manutenção», e em móvel o anel do MVP aparecia por cima do rótulo «Piloto», o que podia sugerir uma fase mais avançada;
  - o último rótulo usa a abreviatura «Manut.», como em `referencia-visual/projecto.html`;
  - o nome completo continua no cabeçalho do cartão e no texto alternativo.
- **Imagem OG:**
  - usa a fonte por omissão do `next/og`, porque as fontes da marca só existem em woff2, que o `next/og` não lê;
  - as cores, o logótipo negativo e o PhaseTracker são os oficiais.

### 4.3 Engenharia
- **Rotas e endpoints a mais:**
  - `/conhecimento/artigos/`, uma lista com categoria e paginação, e o endpoint `GET /api/v1/categorias/`; não estão em `05`, mas o filtro de artigos precisa deles;
  - `/contacto/` e `/conhecimento/artigos/` são dinâmicas por causa dos parâmetros `?tipo=`, `?categoria=` e `?pagina=`; as restantes são SSG/ISR.
- **CSP** com `'unsafe-inline'` em `style-src` e `script-src`. É necessário para os scripts inline do Next e do Turnstile sem nonce por pedido, que tornaria as páginas dinâmicas.
- **Cabeçalhos por tipo de resposta** (`next.config.ts`):
  - a CSP e a Permissions-Policy só vão nos documentos: todas as rotas excepto `/_next/static/` e ficheiros `.js`, `.css`, `.woff2`, `.png`, `.svg`, `.ico` e `.webmanifest`. Não têm efeito nesses recursos;
  - `X-Content-Type-Options: nosniff`, `X-Frame-Options`, `Referrer-Policy`, HSTS e COOP continuam em todas as respostas;
  - o padrão de rotas foi testado com o `path-to-regexp` do Next (16 casos) e o e2e confirma os cabeçalhos num documento, numa página 404, num chunk, num PNG e no manifest.
- **Contacto e openapi-fetch:** o POST seguia com `Transfer-Encoding: chunked` e o Django recebia o corpo vazio. `fetchComCorpo` materializa o corpo.
- **Redirects:** `statusCode: 301` explícito, porque `permanent: true` devolve 308.
- **`importar_legado`:**
  - importa só contactos, com o estado «arquivado»;
  - não traz telefone nem orçamento;
  - o consentimento fica `False`, porque o site antigo não o registava;
  - é idempotente: chave e-mail + data.
- **Histórico (simple-history):** ficou um registo de teste de uma edição à etiqueta da Nexa; o valor original foi reposto.
- **`@lhci/cli`** tem vulnerabilidades moderadas em dependências de desenvolvimento. Não chegam ao bundle nem à imagem.
- **Ambiente local:**
  - a máquina tem pouca memória livre;
  - os e2e correram spec a spec com `--workers=1`;
  - o Lighthouse local não é fiável (§3.4).

## 5. Capturas comparadas com a referência

- As capturas Playwright a 1440 e 390 px estão em `docs/site/qa/`. São 9 páginas: início, soluções, área, portfólio, projecto, organização, equipa, conhecimento e contacto.
- Foram comparadas com `docs/site/referencia-visual/`.
- Coincidem na grelha de construção, nos painéis azul-noite, nas hairlines, nos rótulos «01 / Secção», no anel do método, no pipeline de fases e na tipografia (Space Grotesk e Inter).

**Diferenças, todas justificadas:**

| Página | Diferença | Motivo |
|---|---|---|
| Início | Sem cartão de investigação nem artigos | Não há dados (§4.1) |
| Início | Factos com outros números | Calculados a partir dos dados publicados |
| Projecto (Nexa) | Problema com o texto oficial em vez do placeholder da referência; separador «Visão»; sem logótipo nem pill «Público» | §4.1 e §4.2 |
| Organização | Governação com 3 blocos; lead da Direcção diferente | §4.1 |
| Equipa | Rúben com monograma | Não há foto dele nos dados (`00` §3) |
| Conhecimento | Só o canal YouTube e os estados vazios | Sem artigos no lançamento (`00` §3) |
| Portfólio | Só Nexa e AgroIntel | Os outros estão em rascunho (`00` §3) |

## 6. Pendências e bloqueadores da Fase 9

**Bloqueadores (antes do corte, `10` §4):**
1. **Rodar as credenciais antigas** (`00` §6): password do Postgres, API secret do Cloudinary, password de aplicação do e-mail e `DJANGO_SECRET_KEY`. Não pode ser feito nem verificado a partir do repositório.
2. **Páginas legais:** validação por um jurista e depois publicação no admin. Até lá, o formulário funciona sem a ligação à política.
3. **Variáveis de produção** (`10` §3):
   - backend no Render ou Railway;
   - frontend na Vercel, com *Root Directory* `frontend/`;
   - em particular: `FRONTEND_API_KEY`, `REVALIDATE_SECRET` (o mesmo valor nos dois lados), as chaves do Turnstile, `CLOUDINARY_URL` e `EMAIL_URL`.
4. ~~**CI verde no PR.**~~ **Resolvido:**
   - backend (`qualidade` e `imagem`): verde;
   - frontend (run `47800106943`): lint, typecheck, unitários, orçamento de JS, e2e em Linux e Lighthouse, todos verdes.
   - **Fica para a Fase 9:** o preview da Vercel falha, como esperado. O projecto Vercel ainda não aponta para `frontend/` e o build precisa de uma API acessível (ponto 3 e `10` §4, passo 3). Os logs da Vercel não são visíveis a partir daqui.
5. ~~**Referências visuais em Linux.**~~ **Resolvido:** as 6 imagens (Início, Projecto e Organização, a 1440 e a 390 px) foram tiradas dos artefactos do CI, revistas e guardadas no repositório. A partir de agora, o CI compara com elas.
6. ~~**Orçamento de JS.**~~ **Resolvido:** a Direcção reviu o orçamento (total ≤ 160 KB e próprio ≤ 30 KB, gzip). A home cumpre-o e o CI verifica-o (§3.4).
7. ~~**Referência a «perguntas em aberto» em `10` §4.**~~ **Resolvido:** o pré-requisito passa a ser «decisões da tabela de `00` §3 aplicadas e validadas no admin (fases, problema da Nexa, evidência da LISPA)».

**A fazer no admin pela Direcção (não bloqueia o código):**
- validar o texto do Problema da Nexa (`00` §3, n.º 2);
- validar as definições das fases [A CONFIRMAR] (§4.1);
- anexar a evidência da LISPA e mudar o estado para «Seleccionado»;
- MedIntel: o problema e o público continuam [A CONFIRMAR] nos dados oficiais (o projecto fica em rascunho, e o validador bloqueia a publicação de placeholders).

**No corte (`10` §4 e §6):**
- correr `importar_legado --dsn <BD antiga>` e confirmar a contagem;
- criar os utilizadores com 2FA;
- verificar a lista de `10` §6, incluindo o envio real de e-mail, o 6.º envio bloqueado, a imagem de partilha nos depuradores do LinkedIn e do Facebook, backups e um restauro testado;
- submeter o `sitemap.xml` na Search Console;
- 14 dias depois de o site estar estável, remover `legacy/` num commit próprio.

## 7. Como verificar

```bash
cd backend && uv run pytest && uv run ruff check . && uv run mypy . && uv run python manage.py makemigrations --check
cd frontend && npm run lint && npm run typecheck && npm run test && npm run build && npm run orcamento:js && npm run test:e2e
```

Contexto do build Docker: a raiz do repositório (`docker build -f backend/Dockerfile -t cientificando-api .`).

## 8. Fase 9: produção no plano gratuito

### 8.1 Ponto de partida (configurado e testado pelo Diano)
- **Backend:** Render Free em `https://cientificando-api.onrender.com`, ainda no ramo `plataforma-v3`. O Health Check está em `/static/admin/css/base.css` (não toca na BD) e `DATABASE_CONN_MAX_AGE=0`.
- **Base de dados:** Neon Free (Frankfurt).
- **E-mail:** Resend através de `EMAIL_URL`, na porta 2587, com o remetente `onboarding@resend.dev`.
- **Dados:** carregados uma vez a partir do PC (uv). Superutilizador com 2FA (`configurar_2fa`). Contactos antigos importados.
- **Frontend:** Vercel com *Root Directory* `frontend`. O preview do PR #2 está em Ready, e o formulário de contacto foi testado com sucesso (Turnstile, gravação e página de confirmação).

### 8.2 O que mudou no código

| # | Pedido | Feito |
|---|---|---|
| 0 | Estáticos de produção no build | `config/settings/build.py` herda de `prod` com valores fictícios, só para o `collectstatic`, e não guarda segredos na imagem. O Dockerfile corre o `collectstatic` com essas settings e falha se faltar `staticfiles.json`. O job `imagem` do CI arranca o contentor como no Render (Postgres do CI, `migrate` e Gunicorn) e exige 200 em `/static/admin/css/base.css` e em `/gestao/login/`, com «Voltar ao site» na página. |
| 1 | `/_estilo` só em desenvolvimento | A página passou a `page.dev.tsx`. O `pageExtensions` só inclui `dev.tsx` em `next dev`, por isso a rota nem existe no build de produção. Um e2e confirma o 404 e a ausência no sitemap. |
| 2 | Node 22 | `engines.node` está em `22.x`, com `.nvmrc` e o CI em Node 22. |
| 3 | Despertador | `.github/workflows/manter-api-acordada.yml`: corre de 10 em 10 minutos e também à mão. Faz `curl -fsS --max-time 90` ao CSS estático do admin; nunca chama `/saude/` nem a API. Não usa segredos e tem `permissions: {}`. |
| 4 | Tempo limite do contacto | Em `client.ts`, `TEMPO_LIMITE_CONTACTO_MS` é de 85 s (o arranque a frio medido foi de 74 s). `maxDuration = 100` em `/` e `/contacto`. Sem resposta, ou com 502, 503 ou 504, o visitante vê: «O nosso servidor não respondeu a tempo. Aguarde um minuto e envie outra vez, ou escreva-nos por e-mail.» |
| 5 | `carregar_dados_oficiais` | Recusa correr se a BD já tiver projectos, a menos que se passe `--forcar`. Tem dois testes novos. |
| 6 | Páginas legais | Versões provisórias em `docs/site/legais/` (privacidade e termos, mais um README que explica como colar no admin e o que o jurista deve confirmar), com a nota «Versão de 07/12/2026 — em revisão jurídica.» no topo. O JSON da carga foi gerado a partir destes ficheiros, e um teste garante que coincidem. |
| 7 | Documentação | `10` §1, §3 e §4 reescritos para o plano gratuito real; o §2 e o §5 também foram ajustados (preview contra o backend de produção e rollback no Render). Em `prod.py` há um comentário sobre `EMAIL_URL` e `RESEND_API_KEY`. |
| 8 | Admin em PT-PT | `backend/locale/pt_PT/` com cerca de 190 traduções (Unfold, django-axes e simple-history), incluindo «Voltar ao site» e «Bloqueio de tentativas de entrada». O `.mo` é compilado por `manage.py compilar_traducoes`, em Python puro, porque o `msgfmt` não é necessário. Um teste garante que o `.mo` está em dia com o `.po`. |
| 9 | Turnstile | (a) `useTurnstile` faz `turnstile.render` explícito, com callbacks. Chama `reset()` depois de cada resposta da Server Action e na expiração. O botão fica desactivado, com «A verificar…», até haver token. (b) `verificar_turnstile` regista em WARNING os `error-codes`, nunca o token nem o segredo. (c) A mensagem ao visitante é a pedida. Há testes para os três pontos. |
| 10 | Validação da configuração | **Frontend:** `src/lib/validar-ambiente.ts`, chamado pelo `next.config.ts`, faz falhar o build com uma chave do Turnstile mal formada ou com qualquer `NEXT_PUBLIC_*` cujo nome contenha SECRET, PRIVATE ou PASSWORD. **Backend:** `config/ambiente.py` faz falhar o arranque em produção se uma das 5 variáveis tiver espaços ou quebras de linha. A mensagem nunca mostra o valor. Há testes nos dois lados. |

### 8.3 Resultados (09/12/2026, local)
- **Backend:**
  - `pytest`: 191 testes a passar, cobertura de 96 %;
  - `ruff check`, `ruff format --check`, `mypy` e `makemigrations --check`: sem problemas.
- **Frontend:**
  - `lint`, `typecheck` e `format:check`: sem problemas;
  - `test`: 44 testes unitários a passar;
  - `build`: verde, e `/_estilo` não aparece na lista de rotas.
- **Orçamento de JS:** total de 149,2 KB, dos quais 18,6 KB próprios.
- **E2E:** 75 passam e 39 saltam por desenho, entre eles os que só correm em desktop ou só em móvel. Inclui o envio real do contacto com a chave de teste do Turnstile.
- **CI do PR #2** (commit `f12ae26`, runs `48298175662` e `48298175792`), tudo verde:
  - backend (`qualidade`): verde;
  - `imagem`: o contentor arranca com as settings de produção, e `/static/admin/css/base.css` e `/gestao/login/` respondem 200, com «Voltar ao site»;
  - frontend (`qualidade` e `build-e2e`): orçamento de JS com 149,2 KB no total e 18,6 KB próprios; 75 e2e a passar e 39 saltados em Linux; as asserções do Lighthouse nas 3 páginas (9 runs) passam;
  - o preview da Vercel passa, já com a validação do ambiente activa.

### 8.4 Incidentes da configuração (registados pelo Diano)
1. **Aspas no Docker Command do Render.**
   - **O que aconteceu:** o comando só funciona escrito sem aspas.
   - **Correcção:** a linha certa está em `10` §1, sem aspas.
2. **Password do Neon.**
   - **O que aconteceu:** houve um problema com a password no `DATABASE_URL`. O pedido não descreve o pormenor, por isso não é inventado aqui.
   - **Correcção:** o arranque em produção falha agora com uma mensagem clara se o `DATABASE_URL` tiver espaços ou quebras de linha (ponto 10).
3. **Manifesto de estáticos.**
   - **O que aconteceu:** a imagem corria o `collectstatic` com as settings de desenvolvimento, por isso não havia `staticfiles.json`. Todas as páginas HTML do admin davam 500 («Missing staticfiles manifest entry»). O Diano contornou o problema com um `collectstatic` no arranque.
   - **Correcção:** ponto 0. Depois do deploy desta versão, o `collectstatic` sai do Docker Command.
4. **Chave secreta do Turnstile numa variável `NEXT_PUBLIC_`.**
   - **O que aconteceu:** a chave ficaria embutida no JavaScript público. O Diano já a rodou.
   - **Correcção:** o build falha agora com qualquer `NEXT_PUBLIC_*` cujo nome sugira um segredo ou com uma chave de site mal formada (ponto 10).

### 8.5 Decisões e desvios
- **Chaves de teste do Turnstile:** as chaves oficiais de teste da Cloudflare (`1x…AA`, `2x…`, `3x…`) só são aceites fora de `VERCEL_ENV=production`. São necessárias para o CI e para os previews.
- **Política de privacidade:** além dos 6 subcontratantes pedidos, refere a caixa de correio para onde o Resend entrega as notificações (Gmail, Google). Fica assinalada para o jurista confirmar. As transferências internacionais estão marcadas como «em análise».
- **`RESEND_API_KEY` removida:** o envio é só por `EMAIL_URL` (SMTP na porta 2587). A API HTTP precisaria de outra dependência, e o Render Free bloqueia o SMTP nas portas 25, 465 e 587.
- **O despertador só corre no `main`.** O GitHub só executa workflows agendados no ramo por omissão. Até ao merge, o Render adormece ao fim de 15 minutos, e o primeiro pedido demora cerca de 74 s.
- **O GitHub desactiva os workflows agendados ao fim de 60 dias sem actividade no repositório.** Se isso acontecer, reactiva-se em Actions.
- **Limitações do plano gratuito:**
  - o Render Free tem 512 MB de RAM e 2 workers do Gunicorn;
  - o Neon Free tem 100 CU-horas e suspende-se ao fim de 5 minutos, por isso o despertador não toca na BD;
  - não há backups automáticos com restauro testado, e isto continua em `10` §6.
- **`limpar_contactos_antigos` não tem agendamento** no plano gratuito. Para cumprir os 24 meses da política, deve ser corrido à mão a partir do PC, pelo menos uma vez por mês.
- **Ficou de fora da Fase 9:**
  - o merge;
  - a mudança do ramo do Render para `main`;
  - a promoção para produção na Vercel;
  - a Search Console;
  - o fecho do site antigo.

  Esperam pela autorização da Direcção (`10` §4, «Falta»).
