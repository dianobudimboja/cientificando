import { readFileSync } from "node:fs";
import { resolve } from "node:path";

import { fireEvent, render, screen } from "@testing-library/react";

import { Milestones } from "@/components/portfolio/Milestones";
import { PortfolioFilter } from "@/components/portfolio/PortfolioFilter";
import { ProjectFacts } from "@/components/portfolio/ProjectFacts";
import { ProjectTabs } from "@/components/portfolio/ProjectTabs";
import { SensitiveNotice } from "@/components/portfolio/SensitiveNotice";
import type { ProjectoDetalhe } from "@/lib/api/tipos";
import { separadoresDoProjecto } from "@/lib/projecto";

type ProjectoOficial = {
  slug: string;
  nome: string;
  sensivel: boolean;
  aviso_dominio_sensivel: string;
};
const oficiais = JSON.parse(
  readFileSync(resolve(process.cwd(), "../docs/site/dados-iniciais/dados-oficiais.json"), "utf-8"),
) as { projectos: ProjectoOficial[] };

const BASE: ProjectoDetalhe = {
  slug: "nexa",
  nome: "Nexa",
  tipo: "produto_proprio",
  tipo_rotulo: "Produto próprio",
  etiqueta: "Plataforma de IA",
  resumo: "Resumo.",
  area: {
    slug: "inteligencia-artificial",
    nome: "Inteligência artificial",
    icone: "brain-circuit",
  },
  fase: "mvp",
  fase_rotulo: "MVP",
  fase_posicao: 3,
  fase_actualizada_em: "2026-12-06",
  participacao_destaque: null,
  logotipo: null,
  capa: null,
  destaque: true,
  sensivel: false,
  problema: "Problema.",
  publico: "Organizações.",
  visao: "Visão.",
  pilares_visao: [],
  aviso_dominio_sensivel: "",
  responsavel_area: "direccao",
  responsavel_area_rotulo: "Direcção e Estratégia",
  titularidade: "cientificando",
  titularidade_rotulo: "Cientificando",
  marcos: [],
  parceiros: [],
  tecnologias: ["LLM"],
  links: [],
  participacoes: [],
  seo_descricao: "",
  relacionados: [],
};

describe("aviso de domínio sensível (Fase 6)", () => {
  it.each(["kiva", "conta-certa", "medintel"])("aparece em %s com o texto oficial", (slug) => {
    const p = oficiais.projectos.find((x) => x.slug === slug);
    expect(p?.sensivel).toBe(true);
    render(<SensitiveNotice texto={p!.aviso_dominio_sensivel} />);
    expect(screen.getByRole("note")).toHaveTextContent(p!.aviso_dominio_sensivel);
  });

  it("o MedIntel nunca sugere diagnóstico", () => {
    const medintel = oficiais.projectos.find((x) => x.slug === "medintel");
    expect(medintel?.aviso_dominio_sensivel).toMatch(/não diagnostica/);
  });

  it("sem texto não mostra nada", () => {
    const { container } = render(<SensitiveNotice texto="  " />);
    expect(container).toBeEmptyDOMElement();
  });
});

describe("separadores da ficha", () => {
  it("escondem os separadores sem conteúdo (Nexa sem marcos nem participações)", () => {
    expect(separadoresDoProjecto(BASE).map((s) => s.id)).toEqual([
      "visao-geral",
      "problema",
      "visao",
    ]);
  });

  it("mostram Marcos e Participações quando existem", () => {
    const p = {
      ...BASE,
      marcos: [
        {
          titulo: "Protótipo",
          estado: "concluido" as const,
          estado_rotulo: "Concluído",
          data: "2026-05-01",
          evidencia_url: "",
        },
      ],
      participacoes: [
        {
          chave: "x",
          programa: "Programa",
          organizador: "",
          programa_url: "",
          edicao: "2026",
          data: null,
          papel: "participacao" as const,
          papel_rotulo: "Participação",
          quem: "organizacao" as const,
          quem_rotulo: "Organização",
          projecto: null,
          categoria: "",
          evidencia_url: "https://exemplo.org/",
          nota: "",
        },
      ],
    };
    expect(separadoresDoProjecto(p).map((s) => s.id)).toContain("participacoes");
    expect(separadoresDoProjecto(p).map((s) => s.id)).toContain("marcos");
  });

  it("com um só separador não há barra", () => {
    const vazio = { ...BASE, problema: "", publico: "", visao: "" };
    const { container } = render(
      <ProjectTabs separadores={separadoresDoProjecto(vazio)} rotulo="Secções" />,
    );
    expect(container).toBeEmptyDOMElement();
  });

  it("marca o separador activo", () => {
    render(<ProjectTabs separadores={separadoresDoProjecto(BASE)} rotulo="Secções" />);
    expect(screen.getByRole("link", { name: "Visão geral" })).toHaveAttribute(
      "aria-current",
      "true",
    );
  });
});

describe("marcos", () => {
  it("distinguem concluído (com data) de previsto, sem depender só da cor", () => {
    render(
      <Milestones
        marcos={[
          {
            titulo: "A",
            estado: "concluido",
            estado_rotulo: "Concluído",
            data: "2026-05-01",
            evidencia_url: "",
          },
          {
            titulo: "B",
            estado: "previsto",
            estado_rotulo: "Previsto",
            data: null,
            evidencia_url: "",
          },
        ]}
      />,
    );
    expect(screen.getByText(/Concluído/)).toHaveTextContent("1 de maio de 2026");
    expect(screen.getByText("Previsto")).toBeInTheDocument();
  });
});

describe("ficha do projecto", () => {
  it("mostra a área funcional e nunca cargos", () => {
    const { container } = render(<ProjectFacts projecto={BASE} contacto="/contacto/?tipo=ia" />);
    expect(screen.getByText("Direcção e Estratégia")).toBeInTheDocument();
    expect(container.textContent).not.toMatch(/\b(CEO|CTO|Head of|Lead|Chief|Founder)\b/);
    expect(screen.queryByText("Parceiros")).not.toBeInTheDocument();
  });
});

describe("filtros do portfólio", () => {
  it("filtram por área e guardam o estado no URL", () => {
    window.history.replaceState(null, "", "/portfolio/");
    render(
      <PortfolioFilter
        areas={[
          { slug: "dados", nome: "Dados" },
          { slug: "inteligencia-artificial", nome: "IA" },
        ]}
        cabecalho={null}
        itens={[
          { slug: "nexa", area: "inteligencia-artificial", linha: <span>Nexa</span> },
          { slug: "agrointel", area: "dados", linha: <span>AgroIntel</span> },
        ]}
        rotulos={{
          grupo: "Filtrar",
          todas: "Todas",
          vazio: "Vazio",
          um: "1 projecto",
          varios: "projectos",
        }}
      />,
    );
    expect(screen.getByText("2 projectos")).toBeInTheDocument();
    fireEvent.click(screen.getByRole("button", { name: "Dados" }));
    expect(window.location.search).toBe("?area=dados");
    expect(screen.getByText("AgroIntel")).toBeInTheDocument();
    expect(screen.queryByText("Nexa")).not.toBeInTheDocument();
    expect(screen.getByRole("button", { name: "Dados" })).toHaveAttribute("aria-pressed", "true");
    fireEvent.click(screen.getByRole("button", { name: "Todas" }));
    expect(window.location.search).toBe("");
    expect(screen.getByText("2 projectos")).toBeInTheDocument();
  });
});
