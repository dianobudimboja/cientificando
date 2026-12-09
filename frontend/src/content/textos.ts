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
  /** Rótulos curtos só na escala visual (como na referência); o nome completo fica no texto alternativo. */
  curtos: { manutencao: "Manut." } as Partial<Record<string, string>>,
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

export const SOLUCOES = {
  kicker: "Soluções",
  titulo: "Tecnologia escolhida pelo problema, não pela tendência.",
  lead: "Seis áreas complementares de actuação, aplicadas com o mesmo ciclo de execução.",
  descricao:
    "Engenharia de software, inteligência artificial, dados, produtos digitais, transformação digital e investigação aplicada, com o mesmo método de execução.",
  entregaveis: "O que entregamos",
  projectos: "Projectos nesta área",
  semProjectos: "Ainda sem projectos publicados nesta área.",
  verArea: "Ver área",
  metodo: {
    indice: "Como trabalhamos",
    titulo: "O mesmo ciclo de execução em todas as áreas.",
    lead: "Oito passos, em três momentos: analisar, compreender e transformar.",
  },
  comecar: {
    indice: "Como começamos",
    titulo: "Começamos pelo problema.",
    frase: "O primeiro contacto serve para compreender o problema — não para vender uma solução.",
  },
  cta: {
    titulo: "Tem um problema nesta área?",
    texto: "Descreva-nos o contexto e o que já tentou. Respondemos por e-mail.",
  },
} as const;

/** Tipo de pedido pré-seleccionado no contacto a partir da área (08 §3). */
export const TIPO_POR_AREA: Record<string, string> = {
  "engenharia-de-software": "software",
  "inteligencia-artificial": "ia",
  dados: "dados",
  "produtos-digitais": "produto",
  "transformacao-digital": "software",
  investigacao: "parceria",
};

export const PORTFOLIO = {
  titulo: "Portfólio",
  lead: "Produtos próprios e iniciativas da Cientificando. Cada projecto mostra a fase confirmada e a data da última actualização.",
  descricao:
    "Produtos próprios e iniciativas da Cientificando, com a fase confirmada de cada projecto: descoberta, protótipo, MVP, piloto ou produção.",
  filtros: "Filtrar por área",
  todas: "Todas",
  resultado: { um: "1 projecto", varios: "projectos" },
  vazioFiltro: "Ainda sem projectos publicados nesta área.",
  metodo: {
    indice: "Nota de método",
    titulo: "Como lemos as fases.",
    historico: "Projectos suspensos ou encerrados mantêm o registo histórico.",
  },
  /** Uma linha por fase da escala oficial (Documentação Oficial §6). */
  definicoes: {
    ideia: "Proposta identificada, ainda sem trabalho de investigação.",
    descoberta: "Estudo do problema, do contexto e de quem o vive; ainda sem solução construída.",
    prototipo: "Versão experimental para testar hipóteses. Não é um produto lançado.",
    mvp: "Primeira versão funcional, com o mínimo necessário para validar a solução.",
    piloto: "Utilização real e controlada, com utilizadores definidos.",
    producao: "Em uso, com condições de operação definidas.",
    manutencao: "Em uso, com evolução centrada em correcções e melhorias.",
  } as Record<string, string>,
} as const;

export const PROJECTO = {
  separadores: {
    rotulo: "Secções do projecto",
    geral: "Visão geral",
    problema: "Problema",
    visao: "Visão",
    marcos: "Marcos",
    participacoes: "Participações",
  },
  fase: "Fase do projecto",
  publico: "Público",
  ficha: {
    titulo: "Ficha do projecto",
    fase: "Fase",
    area: "Área",
    tipo: "Tipo",
    responsavel: "Área responsável",
    titularidade: "Titularidade",
    tecnologias: "Tecnologias",
    parceiros: "Parceiros",
    links: "Links",
    actualizado: "Actualizado",
    falar: "Falar sobre este projecto",
  },
  marcos: { concluido: "Concluído", previsto: "Previsto", evidencia: "Evidência" },
  participacoes: { evidencia: "Ver evidência", edicao: "Edição" },
  aviso: "Aviso",
  relacionados: "Projectos relacionados",
  cta: { titulo: "Tem um problema parecido?", botao: "Iniciar conversa" },
} as const;

export const ORGANIZACAO = {
  kicker: "Organização",
  titulo: "Tecnologia e inteligência aplicada, com responsabilidade.",
  direccao: {
    indice: "01 / Direcção",
    titulo: "Propósito, visão e missão.",
    proposito: "Propósito",
    visao: "Visão",
    missao: "Missão",
    naPratica: "Na prática",
  },
  principios: {
    indice: "02 / Princípios",
    titulo: (n: string) => `${n} princípios que orientam cada decisão.`,
    lead: "Distinguimos factos, hipóteses, planos e resultados. Não anunciamos como concluído o que ainda está em desenvolvimento.",
  },
  metodo: {
    indice: "03 / Método",
    titulo: "Um ciclo de execução com oito passos.",
    lead: "Oito passos, em três momentos: analisar, compreender e transformar.",
  },
  padroes: { indice: "04 / Padrões de engenharia" },
  equipa: {
    indice: "05 / Equipa",
    titulo: "As pessoas por trás do trabalho.",
    lead: "Uma estrutura funcional e progressiva: cada actividade tem um responsável principal e um resultado verificável.",
    link: "Ver equipa",
  },
  governacao: {
    indice: "06 / Governação",
    titulo: "Decisões explícitas, fundamentadas e registadas.",
    lead: "Critérios de decisão: problema, utilidade, evidência, viabilidade, risco, escalabilidade e alinhamento com a missão.",
    blocos: [
      {
        icone: "file-clock",
        titulo: "Registo de decisões",
        texto:
          "Decisões com impacto em orçamento, arquitectura, segurança, marca ou parcerias ficam registadas com data, responsável, contexto e fundamento.",
      },
      {
        icone: "lock-keyhole",
        titulo: "Segurança e dados",
        texto:
          "Menor privilégio, segredos protegidos, cópias de segurança testadas e apenas os dados necessários.",
      },
      {
        icone: "award",
        titulo: "Critérios de reconhecimento",
        texto: "Só comunicamos participações, selecções e prémios com evidência verificável.",
      },
    ],
  },
  participacoes: {
    indice: "07 / Participações",
    titulo: "Programas em que participámos.",
    lead: "Cada participação indica o papel confirmado e, quando existe, a evidência pública.",
  },
  cta: {
    titulo: "Colaborar com a Cientificando",
    texto: "Procuramos pessoas que queiram construir tecnologia com método e responsabilidade.",
    botao: "Colaborar",
  },
  descricao:
    "Identidade, propósito, princípios, método, padrões de engenharia, equipa e governação da Cientificando, organização tecnológica angolana.",
} as const;

export const EQUIPA = {
  titulo: "Equipa",
  lead: "Uma estrutura funcional e progressiva: cada actividade tem um responsável principal e um resultado verificável.",
  descricao:
    "A equipa da Cientificando, apresentada por área funcional e contributo: uma estrutura progressiva em que cada actividade tem um responsável principal.",
  fundador: "Fundador",
  areas: "Áreas funcionais",
  nota: "As áreas indicam responsabilidade funcional, não cargos. A atribuição de funções segue a Documentação Oficial da Cientificando (§7).",
  notaCurta:
    "As áreas indicadas descrevem contributos funcionais e não correspondem a cargos societários ou poderes de representação.",
} as const;

export const COLABORAR = {
  titulo: "Colaborar",
  lead: "Procuramos pessoas que queiram construir tecnologia com método e responsabilidade.",
  descricao:
    "Como colaborar com a Cientificando: candidaturas espontâneas por e-mail, com a área de interesse e o portefólio, analisadas pela Direcção.",
  comoFunciona: {
    indice: "Como funciona",
    titulo: "Uma candidatura espontânea, por e-mail.",
    passos: [
      {
        titulo: "Envie um e-mail",
        texto: "Indique a área de interesse e inclua o seu portefólio ou trabalhos anteriores.",
      },
      {
        titulo: "Análise pela Direcção",
        texto: "Cada candidatura é lida e analisada pela Direcção.",
      },
      {
        titulo: "Resposta por e-mail",
        texto: "Respondemos por e-mail ao endereço de onde escreveu.",
      },
    ],
    botao: "Enviar candidatura",
    assunto: "Candidatura espontânea",
  },
  areas: {
    indice: "Áreas onde precisamos de apoio",
    vazio: "Neste momento não temos vagas abertas; recebemos candidaturas espontâneas.",
  },
} as const;

export const CONHECIMENTO = {
  titulo: "Conhecimento",
  lead: "Divulgação científica, artigos técnicos e investigação aplicada. Explicamos com rigor e sem exagero.",
  descricao:
    "Divulgação científica, artigos técnicos e investigação aplicada da Cientificando: ciência e tecnologia explicadas com rigor e sem exagero.",
  videos: {
    indice: "Vídeos",
    titulo: "Divulgação científica em vídeo.",
    canal: "Canal no YouTube",
    texto: "Conceitos de ciência, engenharia e inteligência artificial explicados com clareza.",
    verCanal: "Ver canal",
    lista: "Vídeos em destaque",
  },
  artigos: {
    indice: "Artigos",
    titulo: "Artigos técnicos e de divulgação.",
    vazio: "Os primeiros artigos estão em preparação.",
    vazioYoutube: "Entretanto, veja os vídeos no YouTube",
    todos: "Todos os artigos",
    categorias: "Categorias",
    todas: "Todas",
    paginacao: "Paginação dos artigos",
    anterior: "Anteriores",
    seguinte: "Seguintes",
    pagina: (n: number, total: number) => `Página ${n} de ${total}`,
    descricao:
      "Artigos técnicos e de divulgação científica da Cientificando, organizados por categoria.",
  },
  investigacao: {
    indice: "Investigação",
    titulo: "Investigação aplicada.",
    regra: "Cada investigação tem pergunta, método, fontes, resultado e limitações documentadas.",
    vazio: "Ainda sem áreas de investigação publicadas.",
  },
} as const;

export const ARTIGO = {
  por: "Por",
  leitura: (min: number) => `${min} min de leitura`,
  correccao: "Corrigimos erros publicamente. Encontrou algum?",
  escreva: "Escreva-nos.",
  relacionados: "Artigos relacionados",
  partilhar: "Partilhar",
  redes: { linkedin: "LinkedIn", x: "X", whatsapp: "WhatsApp", email: "E-mail" },
} as const;

export const CONTACTO = {
  titulo: "Iniciar conversa",
  lead: "Descreva o problema, o contexto e o que já tentou. Respondemos por e-mail.",
  descricao:
    "Fale com a Cientificando: descreva o problema, o contexto e o que já tentou. Respondemos por e-mail, a partir de Luanda, Angola.",
  canais: "Outros canais",
  enviado: {
    titulo: "Recebemos a sua mensagem.",
    texto: "Vamos analisar e responder por e-mail.",
    descricao: "Confirmação do envio do pedido de contacto.",
    portfolio: "Ver o portfólio",
    conhecimento: "Explorar conhecimento",
  },
} as const;

export const LEGAL = {
  actualizada: "Última actualização:",
} as const;
