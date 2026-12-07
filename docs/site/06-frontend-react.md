# 06 — Frontend React (Next.js)

## 1. Stack

| Peça | Escolha | Porquê |
|---|---|---|
| Framework | **Next.js 16** (App Router, React 19), TypeScript `strict` | HTML no servidor, SSG + ISR com tags, Server Actions para o contacto |
| Estilos | **CSS Modules + tokens CSS** (`src/styles/tokens.css`) | Controlo total do desenho; nada de Tailwind nem de kits de UI, que levam ao "aspecto genérico" |
| Ícones | **lucide-react** (contorno, `strokeWidth` 1.6) e **Simple Icons** (só marcas: YouTube, Instagram, LinkedIn, GitHub) | Família única, consistente, profissional e com tree-shaking |
| Cliente API | **openapi-typescript + openapi-fetch** | Tipos gerados do schema do Django; erros de contrato no build |
| Validação | **Zod** (formulário) | A mesma regra no cliente e na Server Action |
| Markdown | `react-markdown` + `remark-gfm` + `rehype-sanitize`, com componentes próprios | Corpo dos artigos e descrições, com o estilo do site |
| Fontes | `next/font/local` (Space Grotesk e Inter, variáveis) | Sem pedidos a terceiros e sem *layout shift* |
| Testes | Vitest + Testing Library; **Playwright + @axe-core/playwright**; Lighthouse CI | |
| Qualidade | ESLint (next, jsx-a11y), Prettier, `tsc --noEmit` | |

**Proibido:** bibliotecas de componentes (MUI, Chakra, shadcn), bibliotecas de animação pesadas (framer-motion), outros conjuntos de ícones, emojis como ícones, imagens de stock e ilustrações 3D genéricas.

## 2. Estrutura

```
frontend/src/
├── app/
│   ├── layout.tsx                 # fontes, metadata global, JSON-LD Organization, UtilityBar, Header, Footer
│   ├── page.tsx                   # Início
│   ├── solucoes/page.tsx  solucoes/[area]/page.tsx
│   ├── portfolio/page.tsx  portfolio/[slug]/page.tsx  portfolio/[slug]/opengraph-image.tsx
│   ├── conhecimento/page.tsx  conhecimento/artigos/[slug]/page.tsx  …/opengraph-image.tsx
│   ├── organizacao/page.tsx  organizacao/equipa/page.tsx  organizacao/colaborar/page.tsx
│   ├── contacto/page.tsx  contacto/actions.ts  contacto/enviado/page.tsx
│   ├── privacidade/page.tsx  termos/page.tsx
│   ├── api/revalidate/route.ts
│   ├── sitemap.ts  robots.ts  manifest.ts  not-found.tsx  error.tsx
│   └── favicon.ico  icon.svg  apple-icon.png  opengraph-image.png
├── components/
│   ├── layout/        UtilityBar, Header (+ MobileNav), Footer, Breadcrumbs, SkipLink
│   ├── brand/         Logo, Symbol (paths oficiais), MethodRing
│   ├── ui/            Button, LinkArrow, Kicker, SectionIndex, SectionHeader, Tag, Chip, Badge, IconTile, Icon
│   ├── sections/      Hero, FactsRow, AreasRail, SolutionsList, PortfolioPipeline, Audiences,
│   │                  EngineeringStandards, KnowledgePreview, ContactInline, PrinciplesGrid, PurposeTriad, GovernanceBlock
│   ├── portfolio/     PhaseTracker, ProjectRow, ProjectFacts (ficha), Milestones, PhaseStage, ProjectTabs, SensitiveNotice
│   ├── pessoas/       MemberCard, FunctionalAreas
│   ├── conhecimento/  ArticleCard, ArticleBody (markdown), VideoList
│   └── forms/         ContactForm, Field, ChoiceChips, Consent, Turnstile
├── lib/
│   ├── api/           schema.yaml, schema.d.ts (gerados), client.ts, queries.ts (funções por recurso com tags)
│   ├── icons.ts       mapa nome → componente Lucide (whitelist igual à do backend)
│   ├── seo.ts         buildMetadata(), jsonLd helpers
│   └── format.ts      datas PT-PT (Intl, "Africa/Luanda")
├── styles/            tokens.css, base.css (reset, tipografia, grelha), utilities.css (mínimo)
└── fonts/             *.woff2
```

## 3. Dados

```ts
// lib/api/client.ts
import createClient from "openapi-fetch";
import type { paths } from "./schema";
export const api = createClient<paths>({ baseUrl: process.env.API_URL });   // só no servidor

// lib/api/queries.ts
export async function getProjecto(slug: string) {
  const { data, error, response } = await api.GET("/api/v1/projectos/{slug}/", {
    params: { path: { slug } },
    next: { tags: ["projectos", `projecto:${slug}`], revalidate: 86400 },
  });
  if (response.status === 404) return null;
  if (error) throw new Error(`API ${response.status}`);
  return data;
}
```
- Só Server Components fazem fetch. `"use client"` apenas em: MobileNav, filtros do portfólio, ContactForm, ProjectTabs (scroll-spy) e reveal.
- `generateStaticParams` em `[slug]` e `[area]`. `dynamicParams = true`, para conteúdo novo aparecer via ISR.
- **Build resiliente:** se a API falhar no build, falhar o build. Nunca publicar páginas vazias.

## 4. Ícones

```tsx
// components/ui/Icon.tsx
import type { LucideIcon } from "lucide-react";
export function Icon({ as: C, size = 20, label }: { as: LucideIcon; size?: 16|20|24; label?: string }) {
  const sw = size === 24 ? 1.5 : size === 16 ? 1.8 : 1.6;
  return <C size={size} strokeWidth={sw} aria-hidden={label ? undefined : true} aria-label={label} focusable="false" />;
}
```
- `lib/icons.ts` exporta `ICONES: Record<NomeIcone, LucideIcon>` com **apenas** os ícones listados em `07` §5. Assim, um nome que venha da API e não esteja no mapa cai num fallback (`Circle`) e regista um aviso.
- Os ícones de marca (Simple Icons) vivem em `components/brand/SocialIcon.tsx` como paths inline.

## 5. Formulário de contacto

- `ContactForm` (client): campos nome, e-mail, organização (opcional), **tipo** (ChoiceChips com ícone, de `GET /contactos/tipos/`), mensagem (contador 20–5000), consentimento e honeypot `website` (visualmente oculto e `tabIndex=-1`), mais o Turnstile.
- `useActionState(enviarContacto)`, com erros por campo vindos da Server Action. Erros em `aria-describedby` e um resumo no topo com foco.
- `contacto/actions.ts` (`"use server"`): valida com Zod, lê o IP de `headers()`, chama `POST /contactos/` com `X-Frontend-Key`, mapeia 400/429 para mensagens e faz `redirect("/contacto/enviado/")` em caso de sucesso.
- Sem JavaScript, o `<form action>` continua a funcionar (Server Actions são progressivas).

## 6. Revalidação

```ts
// app/api/revalidate/route.ts
export async function POST(req: Request) {
  const secret = req.headers.get("x-revalidate-secret") ?? "";
  if (!timingSafeEqualStr(secret, process.env.REVALIDATE_SECRET!)) return new Response(null, { status: 401 });
  const { tags } = z.object({ tags: z.array(z.string().max(80)).max(20) }).parse(await req.json());
  tags.forEach((t) => revalidateTag(t));
  return Response.json({ ok: true, tags });
}
```

## 7. SEO e cabeçalhos

- `buildMetadata({ title, description, path, image })` em cada página. Canonical com barra final (`trailingSlash: true`).
- `sitemap.ts` a partir de `GET /mapa-do-site/`; `robots.ts` com o sitemap e *disallow* de `/contacto/enviado/`.
- `next.config.ts`:
  - `redirects()` (`02` §5);
  - `headers()` com CSP, que inclui `challenges.cloudflare.com` para o Turnstile e `res.cloudinary.com` para imagens;
  - `images.remotePatterns` para o Cloudinary;
  - `poweredByHeader: false`.

## 8. Acessibilidade (critério de aceitação)

- WCAG 2.2 AA, com 0 violações axe em todas as rotas (Playwright).
- Ordem dos títulos sem saltos; *skip link*; foco visível (`07` §2); alvos ≥ 44 px.
- `prefers-reduced-motion` desliga o reveal e as transições.
- O anel do método tem `role="img"` e uma `aria-label` com os 8 passos, mais uma lista visualmente oculta.
- O `PhaseTracker` tem um texto alternativo ("Fase actual: Protótipo, 3 de 7") e não depende só da cor.

## 9. Testes

- **Unitários:** `PhaseTracker` (posições, rótulos), `buildMetadata`, mapa de ícones, esquema Zod do contacto.
- **E2E (Playwright, contra o backend com `carregar_dados_oficiais` + fixtures publicadas):**
  - navegação principal e móvel;
  - filtros do portfólio;
  - a ficha de um projecto mostra a fase e o aviso sensível;
  - envio de contacto (Turnstile em modo de teste);
  - os redirects 301;
  - 404;
  - axe em todas as páginas;
  - screenshots de regressão de Início, Projecto e Organização, a 1440 e a 390.
- **Lighthouse CI** na home, numa ficha e num artigo: Performance ≥ 95, Accessibility = 100, Best Practices ≥ 95, SEO = 100.
- **Orçamento de JS:** JS total da home ≤ 160 KB gzip; JS próprio (sem a base do Next.js/React) ≤ 30 KB gzip. Medido no build por `npm run orcamento:js` (a base são os `rootMainFiles` do `build-manifest.json`); o CI falha se algum dos dois for excedido, e o Lighthouse CI verifica também o total na home.
