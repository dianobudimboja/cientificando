import type { Metadata } from "next";

import { PortfolioPipeline } from "@/components/portfolio/PortfolioPipeline";
import { AreasRail } from "@/components/sections/AreasRail";
import { Audiences } from "@/components/sections/Audiences";
import { ContactInline } from "@/components/sections/ContactInline";
import { EngineeringStandards } from "@/components/sections/EngineeringStandards";
import { Hero } from "@/components/sections/Hero";
import { KnowledgePreview } from "@/components/sections/KnowledgePreview";
import { SolutionsList } from "@/components/sections/SolutionsList";
import { LinkArrow } from "@/components/ui/LinkArrow";
import { SectionHeader } from "@/components/ui/SectionHeader";
import { INICIO, SITE } from "@/content/textos";
import {
  getAreas,
  getArtigos,
  getInstitucional,
  getInvestigacao,
  getMapaDoSite,
  getOrganizacao,
  getProjectos,
  getTiposPedido,
} from "@/lib/api/queries";
import { buildMetadata } from "@/lib/seo";

/**
 * A Server Action do contacto corre na função desta página. O envio espera até 85 s pelo backend
 * (arranque a frio do Render Free): a função tem de durar mais do que isso (Vercel).
 */
export const maxDuration = 100;

export const metadata: Metadata = buildMetadata({ description: SITE.descricaoInicio, path: "/" });

export default async function Inicio() {
  const [organizacao, institucional, areas, projectos, investigacao, artigos, tipos, mapa] =
    await Promise.all([
      getOrganizacao(),
      getInstitucional(),
      getAreas(),
      getProjectos({ destaque: true }),
      getInvestigacao(),
      getArtigos(),
      getTiposPedido(),
      getMapaDoSite(),
    ]);
  const areasComPagina = areas.filter((a) => a.pagina_propria);
  // Só factos verificáveis (07 §4): calculados a partir dos dados publicados.
  const factos = [
    { rotulo: "Sede", valor: organizacao.localizacao },
    ...(areasComPagina.length
      ? [{ rotulo: "Áreas", valor: `${areasComPagina.length} domínios` }]
      : []),
    ...(institucional.metodo.length
      ? [{ rotulo: "Método", valor: `${institucional.metodo.length} passos` }]
      : []),
    { rotulo: "Idioma", valor: SITE.idioma },
  ];
  const youtube = organizacao.canais.find((c) => c.tipo === "youtube");
  const privacidadePublicada = mapa.paginas_legais.some((p) => p.slug === "privacidade");

  return (
    <>
      <Hero
        passos={institucional.metodo}
        factos={factos}
        rail={<AreasRail areas={areasComPagina} />}
      />
      <SolutionsList areas={areasComPagina} />

      <section className="sec mist" id="portfolio" aria-labelledby="portfolio-titulo">
        <div className="wrap">
          <SectionHeader
            indice={INICIO.portfolio.indice}
            titulo={INICIO.portfolio.titulo}
            lead={INICIO.portfolio.lead}
            id="portfolio-titulo"
          />
          <div data-reveal>
            <PortfolioPipeline
              projectos={projectos.results.slice(0, 5)}
              escala={projectos.escala_fases}
              vazio={INICIO.portfolio.vazio}
              accao={<LinkArrow href="/portfolio/">{INICIO.portfolio.link}</LinkArrow>}
            />
          </div>
        </div>
      </section>

      <Audiences />
      <EngineeringStandards
        padroes={institucional.padroes}
        indice={INICIO.padroes.indice}
        tituloA={INICIO.padroes.tituloA}
        tituloB={INICIO.padroes.tituloB}
        lead={INICIO.padroes.lead}
      />
      <KnowledgePreview
        youtube={youtube}
        investigacao={investigacao}
        artigos={artigos?.results ?? []}
      />
      <ContactInline
        organizacao={organizacao}
        tipos={tipos}
        privacidadePublicada={privacidadePublicada}
      />
    </>
  );
}
