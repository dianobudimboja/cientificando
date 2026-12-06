/**
 * Texto fixo de interface (08-paginas.md), num só ficheiro para revisão.
 * O conteúdo dinâmico (organização, áreas, projectos, equipa…) vem sempre da API.
 */

export const SITE = {
  nome: "Cientificando",
  tituloInicio: "Cientificando — Tecnologia • Inteligência • Impacto",
  descricaoInicio:
    "Organização tecnológica angolana: engenharia de software, inteligência artificial, dados e investigação aplicada, com método, rigor e documentação.",
  declaracaoCurta: "Organização tecnológica angolana de tecnologia e inteligência aplicada.",
  idioma: "Português",
} as const;

export const NAVEGACAO = [
  { href: "/solucoes/", rotulo: "Soluções" },
  { href: "/portfolio/", rotulo: "Portfólio" },
  { href: "/conhecimento/", rotulo: "Conhecimento" },
  { href: "/organizacao/", rotulo: "Organização" },
] as const;

export const CTA_PRINCIPAL = { href: "/contacto/", rotulo: "Iniciar conversa" } as const;

export const INICIO = {
  hero: {
    kicker: "Organização tecnológica angolana",
    tituloA: "Pensamos o problema.",
    tituloB: "Construímos a solução.",
    lead: "Engenharia de software, inteligência artificial, dados e investigação aplicada — com método, rigor e documentação, para transformar problemas concretos em soluções úteis.",
    botaoPortfolio: "Ver portfólio",
  },
  painel: { titulo: "Método Cientificando", subtitulo: "Ciclo de execução · 8 passos" },
  solucoes: {
    indice: "01 / Soluções",
    titulo: "Seis áreas. Uma abordagem a partir do problema.",
    lead: "As áreas são complementares e um projecto pode combinar várias. Escolhemos a tecnologia pelos requisitos — não por tendência.",
    link: "Todas as soluções",
  },
  portfolio: {
    indice: "02 / Portfólio",
    titulo: "Projectos, com a fase real de cada um.",
    lead: "Distinguimos ideia, protótipo, MVP, piloto e produção. Protótipo não é produto lançado — e dizemo-lo.",
    vazio: "O portfólio está a ser actualizado com as fases confirmadas de cada projecto.",
    link: "Ver portfólio completo",
  },
  publicos: {
    indice: "03 / Para quem",
    titulo: "Trabalhamos com quem tem um problema real.",
    lead: "Organizações, comunidades e pessoas que precisam de tecnologia útil, bem construída e bem explicada.",
    lista: [
      {
        icone: "building-2",
        titulo: "Empresas e empreendedores",
        texto: "Digitalização, software à medida e automação de processos.",
        garantias: ["Diagnóstico do problema", "Protótipo antes do investimento total"],
        link: { href: "/contacto/?tipo=software", rotulo: "Falar sobre um projecto" },
      },
      {
        icone: "landmark",
        titulo: "Instituições",
        texto: "Melhoria de processos e serviços, com documentação e segurança.",
        garantias: ["Arquitectura documentada", "Dados tratados com critério"],
        link: { href: "/contacto/?tipo=parceria", rotulo: "Propor uma parceria" },
      },
      {
        icone: "users",
        titulo: "Comunidades e utilizadores",
        texto: "Produtos tecnológicos aplicados a necessidades concretas.",
        garantias: ["Validação com quem usa", "Linguagem acessível"],
        link: { href: "/portfolio/", rotulo: "Ver o portfólio" },
      },
      {
        icone: "graduation-cap",
        titulo: "Estudantes e profissionais",
        texto: "Conteúdos de ciência e tecnologia e oportunidades de colaboração.",
        garantias: ["Divulgação científica", "Investigação aplicada"],
        link: { href: "/conhecimento/", rotulo: "Explorar conhecimento" },
      },
    ],
  },
  padroes: {
    indice: "04 / Padrões de engenharia",
    tituloA: "Uma solução só está pronta quando pode ser",
    tituloB: "usada, mantida e confiada.",
    lead: "Tem de cumprir requisitos, testes, critérios de aceitação, documentação mínima e condições de operação definidas para o seu contexto.",
  },
  conhecimento: {
    indice: "05 / Conhecimento",
    titulo: "Ciência e tecnologia, explicadas com rigor.",
    lead: "Promovemos literacia científica, pensamento crítico e compreensão tecnológica — e documentamos o que investigamos.",
    video: {
      etiqueta: "Vídeo",
      texto:
        "Divulgação científica em vídeo: conceitos de ciência, engenharia e inteligência artificial explicados com clareza.",
      link: "Ver canal",
    },
    investigacao: {
      etiqueta: "Investigação",
      titulo: "Investigação aplicada e notas técnicas",
      texto: "As áreas que exploramos e o que aprendemos ao construir.",
    },
    artigos: "Artigos recentes",
  },
  contacto: {
    indice: "06 / Contacto",
    titulo: "Comece por nos descrever o problema.",
    lead: "O primeiro contacto serve para compreender — não para vender. Respondemos por e-mail.",
  },
} as const;

export const FACTOS = [
  { rotulo: "Sede", chave: "sede" },
  { rotulo: "Áreas", chave: "areas" },
  { rotulo: "Método", chave: "metodo" },
  { rotulo: "Idioma", chave: "idioma" },
] as const;

export const FASES = {
  legenda: "Fase actual",
  escala: "Escala oficial",
  actualizado: "Actualizado em",
  semData: "Data por confirmar",
  suspenso: "Projecto suspenso",
  encerrado: "Projecto encerrado",
} as const;

export const RODAPE = {
  colunas: {
    solucoes: "Soluções",
    organizacao: "Organização",
    conhecimento: "Conhecimento",
  },
  organizacao: [
    { href: "/organizacao/", rotulo: "Organização" },
    { href: "/organizacao/equipa/", rotulo: "Equipa" },
    { href: "/organizacao/colaborar/", rotulo: "Colaborar" },
    { href: "/organizacao/#governacao", rotulo: "Governação" },
  ],
  conhecimento: [
    { href: "/conhecimento/#artigos", rotulo: "Artigos" },
    { href: "/conhecimento/#videos", rotulo: "Vídeos" },
    { href: "/conhecimento/#investigacao", rotulo: "Investigação" },
  ],
  privacidade: "Privacidade",
  termos: "Termos",
} as const;

export const ACESSIBILIDADE = {
  saltar: "Saltar para o conteúdo",
  menuAbrir: "Menu",
  menuFechar: "Fechar menu",
  navPrincipal: "Principal",
  navLegal: "Legal",
  navMigalhas: "Localização",
  externo: "(abre noutro separador)",
} as const;

export const ERROS = {
  naoEncontrada: "Página não encontrada.",
  naoEncontradaTexto: "O endereço pode ter mudado. Estes caminhos ajudam a continuar:",
  erro: "Ocorreu um erro. Tente novamente.",
  recarregar: "Recarregar",
} as const;
