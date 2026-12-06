import Link from "next/link";

import { IconTile } from "@/components/ui/IconTile";
import { SectionIndex } from "@/components/ui/Kicker";
import { LinkArrow } from "@/components/ui/LinkArrow";
import { Tags } from "@/components/ui/Tag";
import { INICIO } from "@/content/textos";
import type { Area } from "@/lib/api/tipos";

import styles from "./SolutionsList.module.css";

/** 01 / Soluções: título sticky e lista editorial (08 §1.4). */
export function SolutionsList({ areas }: { areas: Area[] }) {
  if (areas.length === 0) return null;
  return (
    <section className="sec" id="solucoes" aria-labelledby="solucoes-titulo">
      <div className="wrap">
        <div className={styles.caps}>
          <div className={styles.stick}>
            <SectionIndex>{INICIO.solucoes.indice}</SectionIndex>
            <h2 className="h-l" id="solucoes-titulo">
              {INICIO.solucoes.titulo}
            </h2>
            <p className="lead">{INICIO.solucoes.lead}</p>
            <LinkArrow href="/solucoes/">{INICIO.solucoes.link}</LinkArrow>
          </div>
          <div data-reveal>
            {areas.map((area, i) => (
              <article key={area.slug} className={styles.cap} id={area.slug}>
                <IconTile icon={area.icone} className={styles.tile} />
                <h3>
                  <Link href={`/solucoes/${area.slug}/`}>{area.nome}</Link>
                  <small aria-hidden="true">{String(i + 1).padStart(2, "0")}</small>
                </h3>
                <p>{area.resumo}</p>
                <div className={styles.tags}>
                  <Tags itens={area.entregaveis} rotulo={`Entregáveis — ${area.nome}`} />
                </div>
              </article>
            ))}
          </div>
        </div>
      </div>
    </section>
  );
}
