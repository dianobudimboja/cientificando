import { Award, Compass, Milestone, Tag as TagIcon, Target, BadgeCheck } from "lucide-react";
import type { Metadata } from "next";
import { notFound } from "next/navigation";
import type { ReactNode } from "react";

import { Markdown } from "@/components/conteudo/Markdown";
import { PageHero } from "@/components/layout/PageHero";
import { Milestones } from "@/components/portfolio/Milestones";
import { ParticipationList } from "@/components/portfolio/ParticipationList";
import { PhaseStage } from "@/components/portfolio/PhaseStage";
import { PortfolioPipeline } from "@/components/portfolio/PortfolioPipeline";
import { ProjectFacts } from "@/components/portfolio/ProjectFacts";
import { ProjectTabs } from "@/components/portfolio/ProjectTabs";
import { SensitiveNotice } from "@/components/portfolio/SensitiveNotice";
import { CtaBand } from "@/components/sections/CtaBand";
import { Icon } from "@/components/ui/Icon";
import { NamedIcon } from "@/components/ui/NamedIcon";
import { Pill } from "@/components/ui/Tag";
import { INICIO, PORTFOLIO, PROJECTO, TIPO_POR_AREA } from "@/content/textos";
import { getProjecto, getProjectos } from "@/lib/api/queries";
import type { ProjectoDetalhe } from "@/lib/api/tipos";
import { seccoesDoProjecto, separadoresDoProjecto } from "@/lib/projecto";
import { buildMetadata, JsonLd, urlAbsoluto } from "@/lib/seo";

import styles from "./projecto.module.css";

type Params = { params: Promise<{ slug: string }> };

export async function generateStaticParams() {
  const { results } = await getProjectos();
  return results.map((p) => ({ slug: p.slug }));
}

export async function generateMetadata({ params }: Params): Promise<Metadata> {
  const { slug } = await params;
  const projecto = await getProjecto(slug);
  if (!projecto) return {};
  return buildMetadata({
    title: `${projecto.nome} — ${PORTFOLIO.titulo}`,
    description: projecto.seo_descricao || projecto.resumo,
    path: `/portfolio/${projecto.slug}/`,
  });
}

function creativeWork(p: ProjectoDetalhe) {
  return {
    "@context": "https://schema.org",
    "@type": "CreativeWork",
    name: p.nome,
    description: p.resumo,
    url: urlAbsoluto(`/portfolio/${p.slug}/`),
    inLanguage: "pt-PT",
    genre: p.tipo_rotulo,
    about: p.area.nome,
    creativeWorkStatus: p.fase_rotulo,
    ...(p.fase_actualizada_em ? { dateModified: p.fase_actualizada_em } : {}),
    ...(p.tecnologias.length ? { keywords: p.tecnologias.join(", ") } : {}),
    creator: { "@type": "Organization", name: "Cientificando", url: urlAbsoluto("/") },
  };
}

function Bloco({
  id,
  icone,
  titulo,
  children,
}: {
  id: string;
  icone: ReactNode;
  titulo: string;
  children: ReactNode;
}) {
  return (
    <section id={id} className={styles.block} aria-labelledby={`${id}-titulo`}>
      <h2 id={`${id}-titulo`}>
        {icone}
        {titulo}
      </h2>
      {children}
    </section>
  );
}

export default async function Projecto({ params }: Params) {
  const { slug } = await params;
  const [projecto, lista] = await Promise.all([getProjecto(slug), getProjectos()]);
  if (!projecto) notFound();
  const escala = lista.escala_fases;
  const s = PROJECTO.separadores;
  const contacto = `/contacto/?tipo=${TIPO_POR_AREA[projecto.area.slug] ?? "outro"}`;

  const tem = seccoesDoProjecto(projecto);
  const separadores = separadoresDoProjecto(projecto);

  return (
    <>
      <PageHero
        migalhas={[
          { href: "/portfolio/", rotulo: PORTFOLIO.titulo },
          { href: `/portfolio/${projecto.slug}/`, rotulo: projecto.nome },
        ]}
        kicker={`${projecto.tipo_rotulo} · ${projecto.area.nome}`}
        titulo={projecto.nome}
        lead={projecto.resumo}
        aside={
          <PhaseStage
            escala={escala}
            posicao={projecto.fase_posicao}
            faseRotulo={projecto.fase_rotulo}
            actualizadaEm={projecto.fase_actualizada_em}
          />
        }
      >
        <div className={styles.pills}>
          <Pill icon={projecto.area.icone}>{projecto.area.nome}</Pill>
          {projecto.etiqueta ? <Pill icon={TagIcon}>{projecto.etiqueta}</Pill> : null}
          {projecto.titularidade_rotulo ? (
            <Pill icon={BadgeCheck}>
              {PROJECTO.ficha.titularidade}: {projecto.titularidade_rotulo}
            </Pill>
          ) : null}
        </div>
      </PageHero>

      {projecto.sensivel ? (
        <div className={`wrap ${styles.aviso}`}>
          <SensitiveNotice texto={projecto.aviso_dominio_sensivel} />
        </div>
      ) : null}

      <ProjectTabs separadores={separadores} rotulo={s.rotulo} />

      <section id="visao-geral" className={styles.corpo} aria-label={s.geral}>
        <div className={`wrap ${styles.body2}`}>
          <div>
            {tem.problema ? (
              <Bloco id="problema" icone={<Icon as={Target} size={24} />} titulo={s.problema}>
                {projecto.problema ? <p>{projecto.problema}</p> : null}
                {projecto.publico ? (
                  <p>
                    <b>{PROJECTO.publico}:</b> {projecto.publico}
                  </p>
                ) : null}
              </Bloco>
            ) : null}
            {tem.visao ? (
              <Bloco id="visao" icone={<Icon as={Compass} size={24} />} titulo={s.visao}>
                <Markdown texto={projecto.visao} />
                {projecto.pilares_visao.length ? (
                  <ul className={styles.vision}>
                    {projecto.pilares_visao.map((p) => (
                      <li key={p.titulo}>
                        <NamedIcon nome={p.icone} size={20} />
                        <div>
                          <b>{p.titulo}</b>
                          {p.descricao ? <span>{p.descricao}</span> : null}
                        </div>
                      </li>
                    ))}
                  </ul>
                ) : null}
              </Bloco>
            ) : null}
            {tem.marcos ? (
              <Bloco id="marcos" icone={<Icon as={Milestone} size={24} />} titulo={s.marcos}>
                <Milestones marcos={projecto.marcos} />
              </Bloco>
            ) : null}
            {tem.participacoes ? (
              <Bloco
                id="participacoes"
                icone={<Icon as={Award} size={24} />}
                titulo={s.participacoes}
              >
                <ParticipationList participacoes={projecto.participacoes} />
              </Bloco>
            ) : null}
          </div>
          <ProjectFacts projecto={projecto} contacto={contacto} />
        </div>
      </section>

      {projecto.relacionados.length ? (
        <section className={`sec mist ${styles.relacionados}`} aria-labelledby="relacionados">
          <div className="wrap">
            <h2 id="relacionados" className="h-m">
              {PROJECTO.relacionados}
            </h2>
            <PortfolioPipeline
              projectos={projecto.relacionados.slice(0, 2)}
              escala={escala}
              vazio={INICIO.portfolio.vazio}
            />
          </div>
        </section>
      ) : null}

      <CtaBand titulo={PROJECTO.cta.titulo} href={contacto} botao={PROJECTO.cta.botao} />
      <JsonLd dados={creativeWork(projecto)} />
    </>
  );
}
