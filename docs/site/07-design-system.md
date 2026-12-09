# 07 — Design system v3

**Fonte normativa:** `referencia-visual/site.css`. É a implementação de referência: os valores abaixo têm de coincidir com ela. Base da marca: Anexo A da Documentação Oficial v2.1.

## 1. Direcção visual

**"Engenharia editorial":**
- a precisão de um documento técnico (grelha de 72 px, hairlines, índices numerados "01 /");
- a clareza de uma publicação (títulos grandes em Space Grotesk, texto longo em Inter, muito espaço em branco);
- azul só para acção e estado, navy para autoridade;
- **sem** gradientes decorativos, glassmorphism, sombras difusas, blobs, emojis, fotografias de stock ou "cartões com ícone dentro de círculo colorido" repetidos.

**Assinaturas visuais próprias (o que torna o site reconhecível):**
1. **Anel do método** (hero): o símbolo ao centro e os 8 passos à volta, em 3 arcos (Analisar #8FB4FF, Compreender #3B82F6, Transformar #FFFFFF).
2. **Rastreador de fases** (portfólio): 7 pontos ligados. As fases concluídas em azul cheio; a actual com anel.
3. **Índices editoriais** ("01 / Soluções") e títulos com `max-width: 16ch`.
4. **Grelha de engenharia de 72 px** em fundos mist e navy, a 4,5% e 5% de opacidade.

## 2. Tokens

```css
:root{
  /* cor */
  --navy-950:#0A1428; --navy-900:#0E1B33; --navy-800:#13254A; --navy-700:#1C3157;
  --blue-700:#1D4ED8; --blue-600:#2563EB; --blue-500:#3B82F6; --blue-300:#8FB4FF; --blue-50:#EEF4FF;
  --ink:#1F2A3D; --ink-2:#3A4458; --slate:#5B6577; --slate-300:#8A94A6;
  --paper:#FFFFFF; --mist:#F4F6FA; --mist-2:#EDF1F6; --line:#DCE2EA; --line-2:#E8ECF2;
  --on-dark:#C9D3E3; --line-dark:rgb(255 255 255 / .12);
  --grid-dark:rgb(255 255 255 / .05); --grid-light:rgb(14 27 51 / .045);
  --ok:#15803D;
  /* tipo */
  --display:"Space Grotesk", Arial, sans-serif; --body:"Inter", Arial, sans-serif;
  /* espaço e forma */
  --container:1240px; --gutter:clamp(20px,4.5vw,56px); --section:clamp(80px,4rem + 6vw,152px);
  --r-sm:6px; --r-md:10px; --r-lg:16px; --ease:cubic-bezier(.2,.7,.2,1);
}
```

**Contrastes verificados (AA):**

| Par | Rácio |
|---|---|
| ink / paper | 14,2:1 |
| slate / paper | 5,9:1 |
| blue-700 / paper | 6,7:1 |
| on-dark / navy-900 | 11,4:1 |
| blue-300 / navy-900 | 8,3:1 |
| branco / blue-600 | 5,2:1 |

**Proibido:** texto em `slate-300` sobre branco (só decorativo) e o dourado antigo.

**Foco:** `outline: 2px solid var(--blue-600); outline-offset: 3px`. Em fundo escuro, `--blue-300`.

## 3. Tipografia

| Estilo | Família | Tamanho | Altura | Tracking | Peso |
|---|---|---|---|---|---|
| `h-xl` (hero) | Space Grotesk | clamp(2.6rem → 4.75rem) | 1.02 | −0.032em | 700 |
| `h-l` (secção) | Space Grotesk | clamp(2rem → 3.1rem) | 1.08 | −0.024em | 700 |
| `h-m` | Space Grotesk | clamp(1.5rem → 2rem) | 1.15 | −0.016em | 600 |
| h3 cartão | Space Grotesk | 1.25rem | 1.25 | −0.01em | 600 |
| `lead` | Inter | clamp(1.125rem → 1.3125rem) | 1.55 | 0 | 400 |
| corpo | Inter | 1.0625rem | 1.65 | 0 | 400 |
| `kicker` / `idx` | Space Grotesk | 12px, maiúsculas | 1 | 0.16em | 600 |
| botão / link | Space Grotesk | 15px | — | 0 | 600 |

- Texto longo (artigos): medida de 68ch, `text-wrap: pretty`.
- Títulos: `text-wrap: balance`.
- Números tabulares nas fichas (`font-variant-numeric: tabular-nums`).

## 4. Componentes (classe de referência → componente React)

| Referência | Componente | Notas |
|---|---|---|
| `.utility` | `UtilityBar` | 38 px, navy-950; à direita (≥ 760 px) o e-mail e a assinatura |
| `.hdr`, `.nav`, `.burger` | `Header`, `MobileNav` | Sticky, 76 px, fundo branco a 97%; item activo blue-50/blue-700; menu móvel em painel de ecrã inteiro com foco preso |
| `.hero`, `.hero-in`, `.panel`, `.ringwrap` | `Hero`, `MethodRing` | Fundo navy-900 com a grelha + radial subtil; painel do método à direita (≥ 1024 px) |
| `.facts`, `.fact` | `FactsRow` | 4 factos (Sede, Áreas, Método, Idioma), só factos verificáveis |
| `.rail` | `AreasRail` | 6 áreas com ícone; *scroll* horizontal em móvel |
| `.caps`, `.cap`, `.tags` | `SolutionsList` | Título sticky à esquerda; lista editorial com IconTile e tags |
| `.pipe`, `.pipe-row`, `.track`, `.track-lbl.g7`, `.legend` | `PortfolioPipeline`, `PhaseTracker` | Linha por projecto: nome, área, rastreador de 7 posições, link |
| `.aud` | `Audiences` | 4 públicos, cada um com 2 garantias (check) e um link |
| `.stds`, `.std-top` | `EngineeringStandards` | Fundo navy; 5 padrões |
| `.know`, `.kcard`, `.topics` | `KnowledgePreview` | YouTube e investigação |
| `.contact`, `.form`, `.fld`, `.chips`, `.consent` | `ContactInline`, `ContactForm` | Fundo navy; chips de tipo com ícone |
| `.ftr` | `Footer` | 4 colunas, redes, legais e assinatura de propósito |
| `.phero`, `.stage`, `.tabs`, `.block`, `.vision`, `.mls`, `.fact`, `.note` | Página de projecto | PhaseStage, ProjectTabs, Milestones, ProjectFacts (ficha sticky), SensitiveNotice |
| `.pvm`, `.princ`, `.team`, `.member`, `.gov`, `.ident` | Página Organização | PurposeTriad, PrinciplesGrid, MemberCard, GovernanceBlock |
| `.btn` + `.b-primary/.b-navy/.b-line/.b-white/.b-ghost` | `Button` (`variant`) | 48 px de altura, raio 10, a seta desliza 3 px no hover |
| `.lnk` | `LinkArrow` | |
| `.kicker`, `.idx` | `Kicker`, `SectionIndex` | |
| `.pill`, `.chips` | `Tag`, `Chip` | |

**Estados obrigatórios** em todos os interactivos: hover, focus-visible, active e disabled. Formulário: erro (borda e texto `#B42318` com ícone `circle-alert`) e sucesso.

## 5. Iconografia

- **Família única:** Lucide, contorno. Tamanhos 16 / 20 / 24 com `strokeWidth` 1.8 / 1.6 / 1.5. Cor herdada (`currentColor`).
- O **IconTile** (quadrado de 44 px, raio 10, fundo blue-50, ícone blue-700) só aparece na lista de Soluções e nos chips do contacto. Não usar em todo o lado.
- **Whitelist** (igual no backend e no frontend):

| Uso | Ícones |
|---|---|
| Áreas | `code-xml` (Engenharia de software), `brain-circuit` (IA), `database` (Dados), `layers` (Produtos digitais), `workflow` (Transformação digital), `flask-conical` (Investigação e inovação), `megaphone` (Divulgação) |
| Públicos | `building-2`, `landmark`, `users`, `graduation-cap` |
| Padrões | `book-open-check`, `test-tube-diagonal`, `shield-check`, `activity`, `git-branch` |
| Princípios | `brain`, `ruler`, `scale`, `cpu`, `lightbulb`, `handshake`, `target`, `refresh-cw`, `compass` |
| Propósito, visão e missão | `crosshair`, `telescope`, `route` |
| Ficha de projecto | `gauge` (fase), `tag`, `user-round` (área responsável), `badge-check` (titularidade), `calendar`, `milestone`, `clipboard-list`, `info` |
| Governação | `file-clock`, `lock-keyhole`, `award` |
| Conhecimento | `circle-play`, `library`, `book-open` |
| Contacto | `send`, `mail`, `map-pin`, `languages`, `bot` (IA), `plug` (integrações), `layout-dashboard` (produto), `handshake` (parceria), `newspaper` (imprensa/programa), `message-square` (outro), `message-circle` (WhatsApp) |
| Navegação | `menu`, `x`, `arrow-right`, `arrow-up-right` (externo), `chevron-right`, `check`, `circle-dot`, `circle-alert` |

- **Marcas:** Simple Icons (YouTube, Instagram, LinkedIn, GitHub), em cor única (`currentColor`), nunca nas cores oficiais das marcas.

## 6. Movimento

- Só três: reveal ao entrar no ecrã (opacidade 0 → 1, deslocamento de 12 px, 480 ms, `--ease`, uma vez); transições de hover (160 ms); e o desenho progressivo dos arcos do anel do método no primeiro carregamento (900 ms).
- Tudo desligado com `prefers-reduced-motion: reduce`.
- Proibido: parallax, carrosséis automáticos, contadores animados, cursores personalizados, *loaders* de ecrã inteiro (o site antigo tinha um duplicado).

## 7. Grelha e responsivo

- **Breakpoints:** 560, 760, 1024 e 1240 px. *Mobile-first.*
- **Hero:** 1 coluna até 1024 px; depois 7/5, com o painel do método.
- **Soluções:** título sticky (≥ 1024 px) e lista à direita.
- **Pipeline:** em móvel, cada projecto vira um cartão com o rastreador abaixo do nome.
- **Ficha de projecto:** sticky à direita a partir de 1024 px; abaixo, segue o conteúdo.
- Capturas de referência em `referencia-visual/captura-*-{desktop,mobile}.png`.

## 8. Imagens

- **Equipa:** retrato 4:5, tratamento uniforme (fundo neutro, sem filtros). Sem autorização, mostra-se o monograma (iniciais em Space Grotesk sobre mist) e não uma silhueta genérica.
- **Projectos:** logótipo próprio (se existir) sobre mist; capa opcional 16:9. Sem capa, usar a capa tipográfica (nome + fase sobre a grelha navy), gerada pelo componente e não por imagem.
- **OG:** 1200×630, gerada com `next/og` a partir dos tokens.
