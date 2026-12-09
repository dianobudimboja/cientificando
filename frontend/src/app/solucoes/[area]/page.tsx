import { Check } from "lucide-react";
import type { Metadata } from "next";
import { notFound, permanentRedirect } from "next/navigation";

import { Markdown } from "@/components/conteudo/Markdown";
import { PageHero } from "@/components/layout/PageHero";
import { PortfolioPipeline } from "@/components/portfolio/PortfolioPipeline";
import { CtaBand } from "@/components/sections/CtaBand";
import { Icon } from "@/components/ui/Icon";
import { IconTile } from "@/components/ui/IconTile";
import { SectionIndex } from "@/components/ui/Kicker";
import { CTA_PRINCIPAL, SOLUCOES, TIPO_POR_AREA } from "@/content/textos";
import { getArea, getAreas, getProjectos } from "@/lib/api/queries";
import { buildMetadata } from "@/lib/seo";

import styles from "./area.module.css";

type Params = { params: Promise<{ area: string }> };

export async function generateStaticParams() {
  const areas = await getAreas();
  return areas.filter((a) => a.pagina_propria).map((a) => ({ area: a.slug }));
}

export async function generateMetadata({ params }: Params): Promise<Metadata> {
  const { area: slug } = await params;
  const area = await getArea(slug);
  if (!area || !area.pagina_propria) return {};
  return buildMetadata({
    title: area.nome,
    description: area.seo_descricao || area.resumo,
    path: `/solucoes/${area.slug}/`,
  });
}

export default async function AreaPagina({ params }: Params) {
  const { area: slug } = await params;
  const [area, lista] = await Promise.all([getArea(slug), getProjectos()]);
  if (!area) notFound();
  // Divulgação e educação científica não tem página de área: vive em Conhecimento (08 §3).
  if (!area.pagina_propria) permanentRedirect("/conhecimento/");
  const tipo = TIPO_POR_AREA[area.slug] ?? "outro";

  return (
    <>
      <PageHero
        migalhas={[
          { href: "/solucoes/", rotulo: SOLUCOES.kicker },
          { href: `/solucoes/${area.slug}/`, rotulo: area.nome },
        ]}
        topo={<IconTile icon={area.icone} />}
        titulo={area.nome}
        lead={area.resumo}
      />
      <section className="sec" aria-label={area.nome}>
        <div className={`wrap ${styles.corpo}`}>
          <Markdown texto={area.descricao} />
          {area.entregaveis.length ? (
            <aside className={styles.entregas} aria-labelledby="entregaveis">
              <h2 id="entregaveis">{SOLUCOES.entregaveis}</h2>
              <ul>
                {area.entregaveis.map((e) => (
                  <li key={e}>
                    <Icon as={Check} size={16} />
                    {e}
                  </li>
                ))}
              </ul>
            </aside>
          ) : null}
        </div>
      </section>
      <section className="sec mist" aria-labelledby="projectos-area">
        <div className="wrap">
          <div className={styles.topo}>
            <SectionIndex>{SOLUCOES.projectos}</SectionIndex>
            <h2 id="projectos-area" className="h-m">
              {area.nome}
            </h2>
          </div>
          <PortfolioPipeline
            projectos={area.projectos}
            escala={lista.escala_fases}
            vazio={SOLUCOES.semProjectos}
            comData
          />
        </div>
      </section>
      <CtaBand
        titulo={SOLUCOES.cta.titulo}
        texto={SOLUCOES.cta.texto}
        href={`/contacto/?tipo=${tipo}`}
        botao={CTA_PRINCIPAL.rotulo}
      />
    </>
  );
}
