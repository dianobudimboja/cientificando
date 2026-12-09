import type { Metadata } from "next";

import { PageHero } from "@/components/layout/PageHero";
import { PhaseTracker } from "@/components/portfolio/PhaseTracker";
import { PortfolioFilter } from "@/components/portfolio/PortfolioFilter";
import { CabecalhoPipeline, LegendaPipeline } from "@/components/portfolio/PortfolioPipeline";
import { ProjectRow } from "@/components/portfolio/ProjectRow";
import { SectionIndex } from "@/components/ui/Kicker";
import { INICIO, PORTFOLIO } from "@/content/textos";
import { getAreas, getProjectos } from "@/lib/api/queries";
import { buildMetadata } from "@/lib/seo";

import styles from "./portfolio.module.css";

export const metadata: Metadata = buildMetadata({
  title: PORTFOLIO.titulo,
  description: PORTFOLIO.descricao,
  path: "/portfolio/",
});

export default async function Portfolio() {
  const [lista, areas] = await Promise.all([getProjectos(), getAreas()]);
  const escala = lista.escala_fases;
  const areasFiltro = areas
    .filter((a) => a.pagina_propria)
    .map((a) => ({ slug: a.slug, nome: a.nome }));

  return (
    <>
      <PageHero
        migalhas={[{ href: "/portfolio/", rotulo: PORTFOLIO.titulo }]}
        titulo={PORTFOLIO.titulo}
        lead={PORTFOLIO.lead}
      />
      <section className="sec" aria-label={PORTFOLIO.titulo}>
        <div className="wrap">
          {lista.results.length ? (
            <>
              <PortfolioFilter
                areas={areasFiltro}
                cabecalho={<CabecalhoPipeline escala={escala} />}
                itens={lista.results.map((p) => ({
                  slug: p.slug,
                  area: p.area.slug,
                  linha: <ProjectRow projecto={p} escala={escala} comData nivel="h2" />,
                }))}
                rotulos={{
                  grupo: PORTFOLIO.filtros,
                  todas: PORTFOLIO.todas,
                  vazio: PORTFOLIO.vazioFiltro,
                  um: PORTFOLIO.resultado.um,
                  varios: PORTFOLIO.resultado.varios,
                }}
              />
              <LegendaPipeline escala={escala} />
            </>
          ) : (
            <p className={styles.vazio}>{INICIO.portfolio.vazio}</p>
          )}
        </div>
      </section>
      <section className="sec mist" aria-labelledby="metodo-fases">
        <div className={`wrap ${styles.metodo}`}>
          <div className={styles.metodoTopo}>
            <SectionIndex>{PORTFOLIO.metodo.indice}</SectionIndex>
            <h2 id="metodo-fases" className="h-l">
              {PORTFOLIO.metodo.titulo}
            </h2>
            <p className="lead">{INICIO.portfolio.lead}</p>
          </div>
          <div>
            <ol className={styles.escala}>
              {escala.map((f, i) => (
                <li key={f.valor}>
                  <span className={styles.num} aria-hidden="true">
                    {String(i + 1).padStart(2, "0")}
                  </span>
                  <div>
                    <h3>{f.rotulo}</h3>
                    {PORTFOLIO.definicoes[f.valor] ? <p>{PORTFOLIO.definicoes[f.valor]}</p> : null}
                  </div>
                  <div className={styles.mini} aria-hidden="true">
                    <PhaseTracker
                      escala={escala}
                      posicao={i}
                      faseRotulo={f.rotulo}
                      rotulos="nenhum"
                    />
                  </div>
                </li>
              ))}
            </ol>
            <p className={styles.historico}>{PORTFOLIO.metodo.historico}</p>
          </div>
        </div>
      </section>
    </>
  );
}
