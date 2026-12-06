# 02 — Estratégia, públicos e arquitectura de informação

## 1. Objectivos do site (por prioridade)

1. **Credibilidade verificável.** Em menos de 30 segundos, o visitante deve perceber:
   - o que a Cientificando é;
   - **como trabalha** (método);
   - **o que está a construir e em que fase está**;
   - quem está por trás.
2. **Pedidos de contacto qualificados.** O formulário pede o problema, não o orçamento. O formulário está na home e numa página própria.
3. **Casa do conhecimento.** Divulgação científica (YouTube), artigos e investigação aplicada.

**Fora de âmbito:**
- sites dos produtos (a Nexa e o KIVA terão os seus quando chegarem a piloto);
- área de cliente;
- loja;
- portefólio pessoal.

## 2. Públicos e jornadas (Documentação Oficial §4)

| Público | Chega com a pergunta | Jornada principal |
|---|---|---|
| Empresas e empreendedores | "Resolvem o meu problema? Como trabalham?" | Início → Soluções → Portfólio (ficha) → Contacto |
| Instituições | "São sérios? Têm método e governação?" | Início → Organização (princípios, governação, equipa) → Contacto |
| Programas, júris, parceiros | "Em que fase estão? O que é verificável?" | Portfólio → Ficha → Participações (com evidência) |
| Estudantes e profissionais | "O que aprendo? Posso colaborar?" | Conhecimento → Organização (Colaborar) |

## 3. Mensagem

- **Promessa:** *"Pensamos o problema. Construímos a solução."* É a síntese operacional da proposta de valor (§4): pensar profundamente o problema, construir correctamente a solução, criar tecnologia útil.
- **Provas, por ordem:**
  1. método explícito (anel de 8 passos);
  2. 6 áreas de actuação;
  3. portfólio com fases oficiais;
  4. padrões de engenharia;
  5. equipa real;
  6. governação.
- **Tom (§13):** claro, rigoroso, humano e tecnicamente credível.
- **Vocabulário proibido:** "de ponta", "líder", "revolucionário", "disruptivo", "world-class", "o melhor", "soluções 360", "inovador" como adjectivo vazio.

## 4. Mapa do site

```
/                                   Início
/solucoes/                          Soluções (6 áreas; âncoras por área)
/solucoes/<area>/                   Página de cada área (gerada a partir da BD; ver 08 §3)
/portfolio/                         Portfólio (pipeline de fases + filtros)
/portfolio/<slug>/                  Ficha de projecto
/conhecimento/                      Conhecimento (investigação, artigos, vídeos)
/conhecimento/artigos/<slug>/       Artigo
/organizacao/                       Organização: identidade, propósito, princípios, método,
                                    padrões, governação, participações
/organizacao/equipa/                Equipa
/organizacao/colaborar/             Colaborar (candidaturas espontâneas)
/contacto/                          Contacto
/contacto/enviado/                  Confirmação (noindex)
/privacidade/   /termos/            Legais
```

- **Navegação principal:** Soluções · Portfólio · Conhecimento · Organização, mais o botão "Iniciar conversa" (→ `/contacto/`).
- **Barra utilitária:** "Luanda, Angola", o e-mail institucional e a assinatura "Tecnologia • Inteligência • Impacto".
- **Rodapé:** Soluções, Portfólio, Organização, Conhecimento, redes confirmadas, legais e a assinatura de propósito.

**Porquê esta estrutura:**
- **4 destinos fortes em vez de 8 páginas finas.** A IA é uma das áreas de actuação (§5), não uma organização à parte. Investigação, divulgação e artigos são o mesmo pilar ("produção e disseminação de conhecimento").
- **"Portfólio" em vez de "Projectos".** É o termo da Documentação Oficial (§6, "portefólio institucional") e sinaliza curadoria e decisão institucional.
- **"Organização" em vez de "Sobre".** Junta identidade, governação e equipa. É o que júris e instituições procuram.
- **Páginas por área** (`/solucoes/<area>/`). Dão SEO específico (ex.: "inteligência artificial Angola") e ligam aos projectos dessa área.

## 5. Redirects 301 (URLs do site actual)

Implementados no `next.config.ts`:

| Origem | Destino |
|---|---|
| `/sobre/` | `/organizacao/` |
| `/servicos/` | `/solucoes/` |
| `/ia/` | `/solucoes/inteligencia-artificial/` |
| `/investigacao/` | `/conhecimento/#investigacao` |
| `/divulgacao/` | `/conhecimento/` |
| `/insights/` | `/conhecimento/` |
| `/insights/:slug/` | `/conhecimento/artigos/:slug/` |
| `/projectos/` | `/portfolio/` |
| `/projectos/:slug/` | `/portfolio/:slug/` |
| `/equipa/` | `/organizacao/equipa/` |
| `/equipa/:slug/` | `/organizacao/equipa/` |
| `/carreiras/` | `/organizacao/colaborar/` |
| `/contacto/obrigado/` | `/contacto/enviado/` |

O admin passa a viver no domínio do backend (ver `03`). Não há `/admin/` no domínio público.

## 6. SEO e partilha

- **Títulos:** `<Página> — Cientificando`; na home, "Cientificando — Tecnologia • Inteligência • Impacto".
- **Descrições:** escritas à mão por página, com 140 a 160 caracteres. As páginas dinâmicas usam o campo `seo_descricao` da BD.
- **Canonical:** `https://cientificando.vercel.app<path>`, com barra final.
- **JSON-LD:**
  - `Organization` (nome, logótipo, morada Luanda/AO, `sameAs` com as redes confirmadas);
  - `WebSite`;
  - `BreadcrumbList` nas páginas interiores;
  - `Article` nos artigos;
  - `CreativeWork` nas fichas de projecto.
- **Imagens de partilha:** OG global (brand-assets) e OG dinâmica por projecto e por artigo (`next/og`: grelha navy, título, fase).
- **Search Console:** manter a meta de verificação actual, `gSAajwAjVubEhIEQJK6pklvLvGY2pnjoJkdVvfxAgA0` (em `metadata.verification.google`).
