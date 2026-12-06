import type { Metadata } from "next";

import { Markdown } from "@/components/conteudo/Markdown";
import { PageHero } from "@/components/layout/PageHero";
import { PortfolioPipeline } from "@/components/portfolio/PortfolioPipeline";
import { MethodSteps } from "@/components/sections/MethodSteps";
import { Button } from "@/components/ui/Button";
import { IconTile } from "@/components/ui/IconTile";
import { SectionIndex } from "@/components/ui/Kicker";
import { LinkArrow } from "@/components/ui/LinkArrow";
import { Tags } from "@/components/ui/Tag";
import { CTA_PRINCIPAL, SOLUCOES } from "@/content/textos";
import { getArea, getAreas, getInstitucional, getProjectos } from "@/lib/api/queries";
import type { AreaDetalhe } from "@/lib/api/tipos";
import { doisDigitos } from "@/lib/metodo";
import { buildMetadata } from "@/lib/seo";

import styles from "./solucoes.module.css";

export const metadata: Metadata = buildMetadata({
  title: SOLUCOES.kicker,
  description: SOLUCOES.descricao,
  path: "/solucoes/",
});

export default async function Solucoes() {
  const [areas, institucional, lista] = await Promise.all([
    getAreas(),
    getInstitucional(),
    getProjectos(),
  ]);
  const detalhes = (
    await Promise.all(areas.filter((a) => a.pagina_propria).map((a) => getArea(a.slug)))
  ).filter((a): a is AreaDetalhe => a !== null);
  const primeiros = [...institucional.metodo].sort((a, b) => a.numero - b.numero).slice(0, 3);

  return (
    <>
      <PageHero
        migalhas={[{ href: "/solucoes/", rotulo: SOLUCOES.kicker }]}
        kicker={SOLUCOES.kicker}
        titulo={SOLUCOES.titulo}
        lead={SOLUCOES.lead}
      >
        <nav className={styles.indice} aria-label="Áreas">
          {detalhes.map((a) => (
            <a key={a.slug} href={`#${a.slug}`}>
              {a.nome}
            </a>
          ))}
        </nav>
      </PageHero>

      <div className="wrap">
        {detalhes.map((area, i) => (
          <section
            key={area.slug}
            id={area.slug}
            className={styles.area}
            aria-labelledby={`${area.slug}-titulo`}
          >
            <div className={styles.areaTopo}>
              <IconTile icon={area.icone} />
              <SectionIndex>{doisDigitos(i + 1)}</SectionIndex>
              <h2 id={`${area.slug}-titulo`} className="h-m">
                {area.nome}
              </h2>
              <p className="lead">{area.resumo}</p>
              <LinkArrow href={`/solucoes/${area.slug}/`}>
                {SOLUCOES.verArea}
                <span className="sr-only">: {area.nome}</span>
              </LinkArrow>
            </div>
            <div className={styles.areaCorpo}>
              <Markdown texto={area.descricao} />
              {area.entregaveis.length ? (
                <div className={styles.sub}>
                  <h3>{SOLUCOES.entregaveis}</h3>
                  <Tags itens={area.entregaveis} />
                </div>
              ) : null}
              {area.projectos.length ? (
                <div className={styles.sub}>
                  <h3>{SOLUCOES.projectos}</h3>
                  <PortfolioPipeline
                    projectos={area.projectos}
                    escala={lista.escala_fases}
                    vazio={SOLUCOES.semProjectos}
                    tituloNivel="h3"
                  />
                </div>
              ) : null}
            </div>
          </section>
        ))}
      </div>

      <section className="sec mist" aria-labelledby="como-trabalhamos">
        <div className="wrap">
          <div className={styles.topo}>
            <SectionIndex>{SOLUCOES.metodo.indice}</SectionIndex>
            <h2 id="como-trabalhamos" className="h-l">
              {SOLUCOES.metodo.titulo}
            </h2>
            <p className="lead">{SOLUCOES.metodo.lead}</p>
          </div>
          <MethodSteps passos={institucional.metodo} />
        </div>
      </section>

      <section className="sec" aria-labelledby="como-comecamos">
        <div className={`wrap ${styles.comecar}`}>
          <div className={styles.topo}>
            <SectionIndex>{SOLUCOES.comecar.indice}</SectionIndex>
            <h2 id="como-comecamos" className="h-l">
              {SOLUCOES.comecar.titulo}
            </h2>
            <p className="lead">{SOLUCOES.comecar.frase}</p>
            <div>
              <Button href={CTA_PRINCIPAL.href} variant="primary">
                {CTA_PRINCIPAL.rotulo}
              </Button>
            </div>
          </div>
          <ol className={styles.tres}>
            {primeiros.map((p) => (
              <li key={p.numero}>
                <span>{doisDigitos(p.numero)}</span>
                <h3>{p.nome}</h3>
                {p.descricao ? <p>{p.descricao}</p> : null}
              </li>
            ))}
          </ol>
        </div>
      </section>
    </>
  );
}
