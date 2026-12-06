# 00 — Leia-me: plataforma web oficial

**Data:** 6 de Dezembro de 2026 · **Estado:** proposta para aprovação da Direcção
**Base:**
- Documentação Oficial v2.1 (incluindo o Anexo A);
- auditoria do repositório `dianobudimboja/cientificando@caa80bb`;
- desenho de raiz, que não reaproveita a estrutura nem o visual do site actual.

## 1. O que muda, numa página

| Dimensão | Site actual | Nova plataforma |
|---|---|---|
| **Arquitectura** | Django monolítico com templates, `staticfiles` no git e lógica duplicada | Django/DRF como **API + admin editorial** (backend/) e **React/Next.js** como site público (frontend/), ligados por um **contrato OpenAPI** com tipos gerados |
| **Mapa do site** | 8 entradas no menu, várias páginas finas | **4 destinos fortes**: Soluções, Portfólio, Conhecimento, Organização, mais o Contacto em todas as páginas |
| **Home** | Hero com código falso, listas genéricas | Painel do **Método Cientificando** (anel de 8 passos), faixa de 6 áreas, **pipeline de fases** do portfólio, públicos, padrões de engenharia, conhecimento e formulário integrado |
| **Portfólio** | Cartões com estados inventados ("Activo") | **Fichas de projecto** com problema, público, fase oficial, marcos, titularidade e participações com evidência |
| **Equipa** | Cargos em inglês, membro que saiu | **Áreas funcionais e contributo**, como na Documentação Oficial §7, com nota jurídica |
| **Admin** | Admin Django por defeito | **Painel editorial** (tema Unfold) com fluxo de revisão, histórico de alterações e validações que impedem publicar o que não se pode provar |
| **Qualidade** | Sem testes | Testes no backend e no frontend, CI, OpenAPI, Lighthouse e axe |
| **Identidade** | Preto, dourado, selo antigo | Identidade oficial (Anexo A), ícones profissionais (Lucide) |

**Referência visual:** abrir `referencia-visual/index.html`, `organizacao.html` e `projecto.html` no navegador, ou ver as capturas `captura-*.png`. É o alvo que o Claude Code deve igualar.

## 2. Decisões já tomadas (as tuas respostas)

- **Stack:** Django + DRF no backend; React (Next.js) no frontend.
- **Teresa:** não faz parte da equipa e não é migrada.
- **LISPA:** o "1.º lugar" não está confirmado e não se publica. As participações ficam em rascunho até haver confirmação.
- **Domínio:** `cientificando.com` não é vosso. O site oficial é `https://cientificando.vercel.app`.
- **Cargos:** nenhum título executivo nem em inglês. Áreas funcionais conforme a Documentação Oficial §7; só "Fundador".

## 3. Respostas da Direcção (06/12/2026)

| # | Tema | Decisão | Efeito nos dados |
|---|---|---|---|
| 1 | Fases | **Nexa: MVP** (em construção). **AgroIntel: Protótipo**. KIVA, MedIntel e Conta Certa: desenvolvimento real ainda não iniciado → **Descoberta** | Nexa e AgroIntel publicados; KIVA, MedIntel e Conta Certa em rascunho |
| 2 | Problema da Nexa | Redigido a partir da descrição oficial | Validar o texto no admin (Portfólio → Nexa → Problema) |
| 3 | Equipa | Funções validadas (incluindo o Rúben); fotos autorizadas; Ifanda apresentado como **Dias F. Cavanga** | Todos publicados; o Rúben aparece com monograma (sem foto) |
| 4 | Participações | **LISPA JumpStart (4.ª ed.)**: o AgroIntel foi seleccionado. **ANGOTIC 2026**: participação | Publicadas como "Participação". Ao anexar a evidência da selecção, mudar a LISPA para "Seleccionado" no admin |
| 5 | Alojamento | Container gerido (Render ou Railway) | `10` §1 |
| 6 | Contacto | WhatsApp **+244 936 069 611**; tempo de resposta **até 3 dias úteis** | Contacto e rodapé |

**Por defeito, até decisão em contrário:** o "Cientificando AI" não entra no portefólio; os pedidos de contacto vão para `cientificando17@gmail.com`; sem artigos no lançamento.

**Tudo isto é editável no admin (`/gestao/`)**, sem tocar em código: organização (contactos, WhatsApp, tempo de resposta, propósito, visão, missão), projectos (fase, problema, marcos, links), equipa (nomes, áreas, contributo, fotos), participações (papel, evidência), áreas, princípios, método, padrões, canais, páginas legais, artigos e vídeos. Os títulos fixos das secções ficam no código (`src/content/textos.ts`), de propósito, para proteger o desenho.

## 4. Como executar com o Claude Code

1. Copiar `CLAUDE.md` para a raiz do repositório e `docs/site/` para `docs/site/`.
2. Preencher §3.
3. Colar no Claude Code o **prompt de execução** de `09-plano-de-implementacao.md`. Implementa tudo de uma só vez (Fases 0–8), com commit e testes por fase.
4. Ler o `docs/site/RELATORIO-FINAL.md`, rever o site local e só então autorizar a Fase 9 (produção).

## 5. Índice

| # | Documento |
|---|---|
| 01 | Auditoria do site actual (evidências e severidades) |
| 02 | Estratégia, públicos e arquitectura de informação |
| 03 | Arquitectura da plataforma (ADR) |
| 04 | Backend Django: estrutura, modelos, regras, admin, testes |
| 05 | Contrato da API v1 |
| 06 | Frontend React: estrutura, dados, componentes, formulários |
| 07 | Design system e ícones |
| 08 | Páginas: estrutura, textos e SEO |
| 09 | Plano de implementação por fases, com prompts |
| 10 | Deploy, migração, lançamento e operação |
| `referencia-visual/` | Protótipo HTML/CSS (3 páginas) e capturas desktop e mobile |
| `dados-iniciais/` | Dados oficiais para o comando `carregar_dados_oficiais` |
| `brand-assets/` | Fontes, logótipos, favicons e OG oficiais |

## 6. Segurança (urgente)

O zip do projecto com o `.env` circulou. **Rodar já:** a password do Postgres, a API secret do Cloudinary, a password de aplicação do e-mail e a `DJANGO_SECRET_KEY`. Confirmar `DJANGO_DEBUG=False` em produção.
