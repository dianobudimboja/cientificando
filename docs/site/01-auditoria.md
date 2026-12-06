# 01 — Auditoria do website actual

> Nota: esta auditoria descreve o site Django actual. As correcções são implementadas pela nova arquitectura (Django/DRF reestruturado + frontend React), descrita em `03` a `06`. Os problemas identificados continuam válidos e são todos resolvidos no novo site.

Âmbito: código em `main@caa80bb` (idêntico à cópia local enviada), execução local com `seed_all`, e capturas de
ecrã de produção (`cientificando.vercel.app`, 5 Dez 2026).
Severidade: **Crítica** (risco de segurança/dados ou falha grave), **Alta** (prejudica marca, SEO ou UX de forma visível),
**Média** (qualidade/manutenção), **Baixa** (polimento).

## A. Segurança e configuração

| # | Sev. | Problema | Evidência | Correcção |
|---|---|---|---|---|
| A1 | Crítica | `DEBUG` assume `True` se a variável faltar | `settings.py`: `DEBUG = os.environ.get('DJANGO_DEBUG', 'True') == 'True'` | Por omissão `False`; `True` só com `DJANGO_DEBUG=True` explícito |
| A2 | Crítica | `SECRET_KEY` tem valor por omissão inseguro | `settings.py`: `'django-insecure-…'` como fallback | Em produção (`VERCEL` definido) falhar no arranque se faltar |
| A3 | Alta | `ALLOWED_HOSTS` por omissão `*` | `settings.py` | Lista explícita via env; sem `*` |
| A4 | Alta | Formulário de contacto sem protecção anti-spam | `contact/forms.py`, `contact/views.py` | Honeypot + tempo mínimo + throttling por IP na API |
| A5 | Média | `send_mail(..., fail_silently=True)` dentro de `try/except Exception: pass` | `contact/views.py` | Registar o erro (logging); a mensagem fica guardada na BD de qualquer forma |
| A6 | Média | `.env` com credenciais reais circula em zip | cópia local | Rodar credenciais se o zip foi partilhado; manter `.env.example` sem valores |

## B. SEO e indexação

| # | Sev. | Problema | Evidência | Correcção |
|---|---|---|---|---|
| B1 | Alta | Canonical aponta para `https://cientificando.com` e o site está em `cientificando.vercel.app` | `templates/base.html`, bloco `canonical` | Canonical a partir de uma única variável `SITE_URL` |
| B2 | Alta | `/robots.txt` e `/sitemap.xml` devolvem **404** | `core/views.py` define `robots_txt`/`sitemap_xml` (duas vezes), mas `core/urls.py` não os liga | No Next.js: `app/robots.ts` e `app/sitemap.ts` |
| B3 | Alta | Sem `og:image`, `og:url` nem `twitter:card`; links partilhados no WhatsApp/LinkedIn ficam sem imagem | `base.html` | Metadata API do Next.js mais `brand-assets/images/og-image.png` |
| B4 | Média | Sem dados estruturados (JSON-LD `Organization`/`WebSite`) | — | Adicionar no layout raiz |
| B5 | Média | `lang="pt"` genérico | `base.html` | `lang="pt-PT"` (e `pt_PT` no Open Graph) |
| B6 | Média | Página 404 personalizada inexistente | não há `templates/404.html` | `app/not-found.tsx` com a marca |
| B7 | Baixa | Favicon é o selo antigo em PNG; sem `manifest`, sem `apple-touch-icon`, sem `theme-color` | `base.html` | Usar `brand-assets/favicons` |

## C. Identidade visual (contra o Anexo A)

| # | Sev. | Problema | Evidência |
|---|---|---|---|
| C1 | Alta | Paleta preto/dourado/prateado (`--gold #c9a227`, `--silver`, `--black #0a0a0a`) | `static/css/styles.css` `:root` |
| C2 | Alta | Logótipo e favicon são o selo antigo (`logo-symbol.png`, `logo-completo.png`) | `nav.html`, `footer.html`, `sobre.html` |
| C3 | Alta | Fonte Manrope e JetBrains Mono; o manual define **Space Grotesk + Inter** | `styles.css` `@import` |
| C4 | Alta | Hero com código falso animado, engrenagem e órbitas em loop contínuo | `home.html` (`hero-code`, `hero-gear`, `animateMotion`) |
| C5 | Média | Capa do projecto "Cientificando AI" em produção é o selo dourado antigo | captura de produção, secção Projectos |
| C6 | Média | Nome escrito em texto ("Cientificando") ao lado do símbolo em vez do logótipo oficial | `nav.html`, `footer.html` |

## D. Experiência, conteúdo e acessibilidade

| # | Sev. | Problema | Evidência | Correcção |
|---|---|---|---|---|
| D1 | Alta | Ecrã de carregamento global em **todas** as navegações (piora a percepção de velocidade) | `base.html` `#global-loader` | Remover; navegação do Next.js já é instantânea |
| D2 | Alta | Lógica do loader **duplicada** (inline em `base.html` e em `main.js`), com listeners registados duas vezes | `base.html`, `static/js/main.js` | — |
| D3 | Alta | Textos de desenvolvimento visíveis ao público: "TODO — adicionar descrição…", "adicione projectos a partir do admin em `/admin/...`" (expõe o caminho do admin) | `project_detail.html`, `project_list.html`, `team_list.html`, `home.html` | Estados vazios profissionais e neutros |
| D4 | Alta | Carreiras, Privacidade e Termos com conteúdo real dentro de caixas `.todo` tracejadas | `carreiras.html`, `privacidade.html`, `termos.html` | Conteúdo normal (ver `06` §6–9) |
| D5 | Alta | Contraste insuficiente: dourado `#c9a227` sobre branco (2,42:1; mínimo AA é 4,5:1) em eyebrows e etiquetas | `styles.css` `.eyebrow`, `.tag` | Novos tokens com contraste AA |
| D6 | Alta | Rótulos em inglês: "Products", "Research", "Science + Engineering + Innovation + Impact" (`sobre.html`); departamentos "Leadership / Founding Team", "Engineering", "Research & Innovation", "Product & Design", "Business & Strategy", "Communication" (`team/models.py`); categoria de artigo "Software Engineering" (`blog/models.py`); cargos e áreas da equipa em inglês (seed) | ver coluna anterior | Enums PT-PT no modelo de conteúdo (ver `04` §1) |
| D7 | Média | Menu móvel sem `Esc`, sem bloqueio de scroll, sem gestão de foco; links sem `aria-current` | `nav.html`, `main.js` | Componente acessível |
| D8 | Média | Sem *skip link* | `base.html` | "Saltar para o conteúdo" |
| D9 | Média | Filtros de projectos são botões sem `aria-pressed` e sem estado na URL | `project_list.html` | Filtro por `?categoria=` (partilhável) e `aria-pressed` |
| D10 | Média | Centenas de `style="…"` inline nos templates | todos os templates | Componentes e CSS Modules |
| D11 | Média | Mensagem `messages.success` criada no contacto mas nunca mostrada | `contact/views.py`, `success.html` | Página de sucesso própria |
| D12 | Baixa | Link do YouTube em Divulgação aparece mesmo vazio | `divulgacao.html` | Renderizar só se existir |
| D13 | Baixa | Artigos: o modelo diz "suporta Markdown/HTML simples", mas o template usa `linebreaks` (Markdown não é interpretado) | `blog/models.py`, `article_detail.html` | Markdown seguro (`react-markdown` + `rehype-sanitize`) |

## E. Código e repositório

| # | Sev. | Problema | Evidência |
|---|---|---|---|
| E1 | Média | `core/views.py` tem imports e funções duplicados (`robots_txt`, `sitemap_xml` definidos duas vezes) | `core/views.py` |
| E2 | Média | `node_modules/` versionado (64 ficheiros) apesar de estar no `.gitignore` | `git ls-files node_modules` |
| E3 | Média | `staticfiles/` versionado (~579 ficheiros, 13 MB), necessário só porque o build da Vercel não corre `collectstatic` | `vercel.json` |
| E4 | Média | `media/` versionado com duplicados (`*_R4pxdt4.jpeg`, …) | `media/team` |
| E5 | Média | Testes vazios em todas as apps | `*/tests.py` |
| E6 | Baixa | `.gitignore` com entradas repetidas; README refere `.env.example`, que não existe | raiz |
| E7 | Baixa | `@vercel/analytics` instalado mas não usado nos templates | `package.json` |
| E8 | Baixa | `manage.py` com fins de linha CRLF na cópia local (diferença de 64 linhas no `git diff`) | cópia local |

## F. O que está bem e deve manter-se

- Modelos de dados limpos e bem comentados (`Project`, `TeamMember`, `Article`, `Recognition`, `SiteSettings`), com
  a regra de "não inventar" já embutida (métricas só aparecem quando preenchidas).
- O admin já está configurado como CMS (singleton de configurações, ordenação editável).
- URLs em português e estáveis.
- Cloudinary para media e Postgres em produção (correcto para a Vercel).
- O texto institucional é sólido e coerente com a Documentação Oficial; precisa de revisão pontual, não de reescrita.

## G. Credibilidade do conteúdo (contra a Documentação Oficial)

| # | Sev. | Problema | Evidência | Regra violada |
|---|---|---|---|---|
| G1 | Alta | O KIVA aparece com estado **"Activo"** e como "Produto" | `seed_projects.py` (`ProjectStatus.ACTIVO`) | §6: a relação KIVA/Imbono e a propriedade estão por formalizar; §3: não anunciar como concluído o que está em desenvolvimento |
| G2 | Alta | Reconhecimento "LISPA Hackathon — Vencedores / 1.º lugar" sem confirmação | `seed_recognition.py` | §6 e §13: participação, finalista e vencedor são resultados diferentes e exigem evidência |
| G3 | Alta | Cargos em inglês e com formato executivo ("Founder & Software Engineer", "Software Development Coordinator", "Economics, Finance & Business Specialist") | `seed_team.py` | §7: "Um título funcional não equivale a cargo legal"; §13: português de Portugal |
| G4 | Alta | Membro que já não faz parte da equipa continua publicado | `seed_team.py` (Teresa N. Salandula da Cruz) | §7: "A saída de um membro deve ser reflectida… sem manter responsabilidades desactualizadas" |
| G5 | Média | "Cientificando AI" apresentado como projecto do portefólio, sem constar da Documentação Oficial | `seed_projects.py` | §6: inclusão no portefólio exige decisão explícita |
| G6 | Média | "Tecnologia de ponta, orientada para resultados." e outros superlativos | `home.html` | §13: evitar exagero promocional |
| G7 | Média | Estados de projecto ("Activo", "Em investigação") diferentes dos estados oficiais | `projects/models.py` `ProjectStatus` | §6: ideia, descoberta, protótipo, MVP, piloto, produção, manutenção, suspenso, encerrado |
