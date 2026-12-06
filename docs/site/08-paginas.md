# 08 — Especificação de páginas e textos

**Regras para todas as páginas:**
- Texto em PT-PT, com a ortografia usada pela Documentação Oficial ("projecto", "actuação", "direcção").
- Cada secção tem índice editorial ("01 / …"), título `h-l` e um *lead*.
- Os textos abaixo são **finais**, salvo os marcados [A CONFIRMAR].
- O conteúdo dinâmico vem da API; o texto fixo de interface fica no frontend (`src/content/textos.ts`), para revisão num só ficheiro.

---

## 1. Início `/` — referência: `referencia-visual/index.html`

1. **Hero** (navy, grelha)
   - Kicker: "Organização tecnológica angolana".
   - H1: **"Pensamos o problema. Construímos a solução."**
   - Lead: "Engenharia de software, inteligência artificial, dados e investigação aplicada — com método, rigor e documentação, para transformar problemas concretos em soluções úteis."
   - Botões: "Iniciar conversa" (primary → `/contacto/`) e "Ver portfólio" (ghost → `/portfolio/`).
   - Painel à direita: **MethodRing**, com cabeçalho "Ciclo de execução · 8 passos" e rodapé Analisar 01–02 · Compreender 03–04 · Transformar 05–08.
2. **FactsRow:** Sede — Luanda, Angola · Áreas — 6 domínios · Método — 8 passos · Idioma — Português.
3. **AreasRail:** as 6 áreas da API, com links para `/solucoes/<area>/`.
4. **01 / Soluções**
   - Título: "Seis áreas. Uma abordagem a partir do problema."
   - Lead: "As áreas são complementares e um projecto pode combinar várias. Escolhemos a tecnologia pelos requisitos — não por tendência."
   - Lista: IconTile, nome, resumo e entregáveis em tags.
5. **02 / Portfólio**
   - Título: "Projectos, com a fase real de cada um."
   - Lead: "Distinguimos ideia, protótipo, MVP, piloto e produção. Protótipo não é produto lançado — e dizemo-lo."
   - Pipeline com os projectos `destaque` (máx. 5), legenda das fases e o link "Ver portfólio completo".
   - **Estado vazio** (nenhum projecto publicado): "O portfólio está a ser actualizado com as fases confirmadas de cada projecto." A secção não desaparece.
6. **03 / Para quem**
   - Título: "Trabalhamos com quem tem um problema real."
   - Lead: "Organizações, comunidades e pessoas que precisam de tecnologia útil, bem construída e bem explicada."
   - 4 públicos:
     - Empresas e empreendedores → "Falar sobre um projecto";
     - Instituições → "Propor uma parceria";
     - Comunidades e utilizadores → "Ver o portfólio";
     - Estudantes e profissionais → "Explorar conhecimento".
7. **04 / Padrões de engenharia** (navy)
   - Título: "Uma solução só está pronta quando pode ser usada, mantida e confiada."
   - Lead: "Tem de cumprir requisitos, testes, critérios de aceitação, documentação mínima e condições de operação definidas para o seu contexto."
   - 5 padrões: Compreensível, Testável, Seguro, Observável, Manutenível.
8. **05 / Conhecimento**
   - Título: "Ciência e tecnologia, explicadas com rigor."
   - Lead: "Promovemos literacia científica, pensamento crítico e compreensão tecnológica — e documentamos o que investigamos."
   - Cartão YouTube (@cientificando17, "Ver canal" ↗); áreas de investigação activas; os 3 artigos mais recentes (só se houver).
9. **06 / Contacto** (navy)
   - Título: "Comece por nos descrever o problema."
   - Lead: "O primeiro contacto serve para compreender — não para vender. Respondemos por e-mail."
   - ContactForm completo; à esquerda, o e-mail, a localização e o idioma.

## 2. Soluções `/solucoes/`

- **Hero curto** (mist, grelha):
  - Kicker "Soluções";
  - H1: "Tecnologia escolhida pelo problema, não pela tendência.";
  - Lead: "Seis áreas complementares de actuação, aplicadas com o mesmo ciclo de execução."
- **Áreas:** uma secção por área, com âncora = slug. Cada uma tem ícone, nome, descrição (Markdown), entregáveis, os projectos da área (se publicados) e "Ver área" → `/solucoes/<area>/`.
- **Como trabalhamos:** os 8 passos em lista horizontal (3 grupos), cada um com a sua descrição.
- **Como começamos:** passos 01–03 (Identificar, Investigar, Definir) e a frase "O primeiro contacto serve para compreender o problema — não para vender uma solução." Botão "Iniciar conversa".

## 3. Área `/solucoes/<area>/`

- **Breadcrumbs:** Soluções › Área.
- **Hero:** ícone 24 em IconTile, H1 = nome, lead = resumo.
- **Corpo:** descrição; "O que entregamos" (entregáveis com check); "Projectos nesta área" (ProjectRow) ou, se não houver, "Ainda sem projectos publicados nesta área."
- **CTA final**, com o tipo de contacto pré-seleccionado (`/contacto/?tipo=ia`).
- **Divulgação e educação científica** não tem página de área; o link vai para `/conhecimento/`.

## 4. Portfólio `/portfolio/` — referência: secção 02 da home

- **Hero:**
  - H1: "Portfólio";
  - Lead: "Produtos próprios e iniciativas da Cientificando. Cada projecto mostra a fase confirmada e a data da última actualização."
- **Filtros** (client, sem recarregar; estado no URL `?area=`): Todas e as 6 áreas.
- **Pipeline completo:** cada linha tem nome, etiqueta, área, PhaseTracker, "Actualizado em <mês ano>", participação de destaque (se houver) e o link.
- **Nota de método:** a escala de fases (Ideia → Em manutenção) com uma linha de definição cada, mais: "Projectos suspensos ou encerrados mantêm o registo histórico."

## 5. Projecto `/portfolio/<slug>/` — referência: `referencia-visual/projecto.html`

- **Hero navy:**
  - linha "Tipo · Área";
  - H1 = nome; lead = resumo;
  - **PhaseStage** (cartão com o rastreador grande, a fase actual e a data).
- **ProjectTabs** (âncoras com scroll-spy): Visão geral · Problema · Visão · Marcos · Participações. Esconder os separadores sem conteúdo.
- **Coluna principal:**
  - **Problema** (`problema` + `publico`);
  - **Visão** (Markdown + pilares com ícone);
  - **Marcos** (lista temporal: concluído com check verde e data; previsto com círculo e "Previsto");
  - **Participações** (papel com Badge, programa, edição, link para a evidência ↗).
- **Ficha sticky (ProjectFacts):**
  - Fase;
  - Área (link);
  - Tipo;
  - Área responsável (área funcional, **nunca o nome de uma pessoa com cargo**);
  - Titularidade;
  - Tecnologias;
  - Parceiros confirmados;
  - Links públicos;
  - "Actualizado em".
- **SensitiveNotice:** se `sensivel`, um bloco `info` com o aviso, logo abaixo do hero (não no fim).
- **Relacionados:** 2 projectos. **CTA:** "Tem um problema parecido? Iniciar conversa".

## 6. Conhecimento `/conhecimento/`

- **Hero:**
  - H1: "Conhecimento";
  - Lead: "Divulgação científica, artigos técnicos e investigação aplicada. Explicamos com rigor e sem exagero."
- **Secções:**
  - **Vídeos:** cartão do canal YouTube e a lista de vídeos registados no admin, como links (sem embed, por privacidade e desempenho);
  - **Artigos:** grelha com filtro por categoria e paginação;
  - **Investigação** (`#investigacao`): áreas activas com ícone e descrição, mais a regra "Cada investigação tem pergunta, método, fontes, resultado e limitações documentadas."
- **Estados vazios:**
  - "Os primeiros artigos estão em preparação." e o link para o YouTube;
  - nunca usar "Em breve!" nem *placeholders*.

## 7. Artigo `/conhecimento/artigos/<slug>/`

- **Cabeçalho:** categoria, título `h-l`, resumo, autor (link para a equipa), data e tempo de leitura.
- **Corpo:** 68ch, com títulos, listas, citações, código (com realce mínimo, tema claro), imagens com legenda e tabelas com *scroll* horizontal.
- **Rodapé:** "Corrigimos erros publicamente. Encontrou algum? Escreva-nos." (mailto), 2 artigos relacionados e os botões de partilha (links simples, sem SDKs).

## 8. Organização `/organizacao/` — referência: `referencia-visual/organizacao.html`

- **Hero:**
  - Kicker "Organização";
  - H1: "Tecnologia e inteligência aplicada, com responsabilidade.";
  - Lead = declaração de identidade.
- **01 / Direcção:** Propósito · Visão · Missão (PurposeTriad), com a lista "Na prática" na Missão.
- **02 / Princípios:** os 9 princípios com ícone (PrinciplesGrid).
- **03 / Método:** MethodRing em versão clara + os 8 passos com descrição.
- **04 / Padrões de engenharia:** os 5, com a declaração de qualidade.
- **05 / Equipa** (resumo): 4–6 MemberCards e "Ver equipa" → `/organizacao/equipa/`.
- **06 / Governação:**
  - critérios de decisão;
  - registo de decisões;
  - segurança e dados;
  - critérios de reconhecimento: "Só comunicamos participações, selecções e prémios com evidência verificável."
- **07 / Participações:** a lista das publicadas (papel, programa, edição, evidência). **Se não houver nenhuma, a secção não aparece.**
- **CTA:** "Colaborar com a Cientificando" → `/organizacao/colaborar/`.

## 9. Equipa `/organizacao/equipa/`

- **Hero:**
  - H1 "Equipa";
  - Lead: "Uma estrutura funcional e progressiva: cada actividade tem um responsável principal e um resultado verificável."
- **Grelha de MemberCards:**
  - foto ou monograma;
  - selo "Fundador" (apenas Diano);
  - nome;
  - áreas funcionais como tags;
  - contributo;
  - LinkedIn e GitHub se existirem.
- **Nota final** (em `slate`): "As áreas indicam responsabilidade funcional, não cargos. A atribuição de funções segue a Documentação Oficial da Cientificando (§7)."

## 10. Colaborar `/organizacao/colaborar/`

- H1: "Colaborar".
- Lead: "Procuramos pessoas que queiram construir tecnologia com método e responsabilidade."
- **Como funciona:** envio espontâneo por e-mail, com área de interesse e portefólio; análise pela Direcção; resposta por e-mail.
- **Áreas onde precisamos de apoio:** lista editável no admin, ou o texto "Neste momento não temos vagas abertas; recebemos candidaturas espontâneas."
- **Sem** formulário de upload de CV na v1.

## 11. Contacto `/contacto/` e `/contacto/enviado/`

- **Contacto:**
  - H1: "Iniciar conversa";
  - Lead: "Descreva o problema, o contexto e o que já tentou. Respondemos por e-mail.";
  - ContactForm, que aceita `?tipo=` para pré-seleccionar;
  - coluna com o e-mail, "Luanda, Angola", o idioma, "Tempo de resposta: até 3 dias úteis" (campo `tempo_resposta` da Organização) e o WhatsApp (+244 936 069 611, confirmado), com o ícone `message-circle` e link `wa.me`.
- **Enviado** (noindex): ícone `check`, "Recebemos a sua mensagem.", "Vamos analisar e responder por e-mail." e links para o Portfólio e o Conhecimento.

## 12. Legais

- Conteúdo vindo de `PaginaLegal` (Markdown).
- A privacidade refere a Lei n.º 22/11 (Protecção de Dados Pessoais), os dados recolhidos no formulário, a finalidade, o prazo (24 meses) e os direitos.
- **Validar com um jurista antes de publicar** (Documentação Oficial §15).

## 13. 404 e erro

- **404:** "Página não encontrada." e links para Início, Portfólio e Contacto.
- **Erro:** "Ocorreu um erro. Tente novamente." com o botão "Recarregar".
- Ambas usam o *layout* completo.

## 14. Rodapé (todas as páginas)

- **Colunas:** Cientificando (símbolo, a declaração curta e "Analisar • Compreender • Transformar"), Soluções (6), Organização (Organização, Equipa, Colaborar, Governação), Conhecimento (Artigos, Vídeos, Investigação).
- **Base:** "© <ano> Cientificando · Luanda, Angola", Privacidade, Termos e as redes confirmadas.
