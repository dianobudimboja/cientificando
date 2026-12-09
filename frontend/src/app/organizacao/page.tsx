import type { Metadata } from "next";

import { MethodRing } from "@/components/brand/MethodRing";
import { PageHero } from "@/components/layout/PageHero";
import { GovernanceBlock } from "@/components/organizacao/GovernanceBlock";
import { PrinciplesGrid } from "@/components/organizacao/PrinciplesGrid";
import { PurposeTriad } from "@/components/organizacao/PurposeTriad";
import { MemberCard } from "@/components/pessoas/MemberCard";
import { ParticipationList } from "@/components/portfolio/ParticipationList";
import { CtaBand } from "@/components/sections/CtaBand";
import { EngineeringStandards } from "@/components/sections/EngineeringStandards";
import { MethodSteps } from "@/components/sections/MethodSteps";
import { LinkArrow } from "@/components/ui/LinkArrow";
import { SectionHeader } from "@/components/ui/SectionHeader";
import { EQUIPA, INICIO, ORGANIZACAO } from "@/content/textos";
import { getInstitucional, getMembros, getOrganizacao, getParticipacoes } from "@/lib/api/queries";
import { porExtenso } from "@/lib/numeros";
import { buildMetadata } from "@/lib/seo";

import styles from "./organizacao.module.css";

export const metadata: Metadata = buildMetadata({
  title: ORGANIZACAO.kicker,
  description: ORGANIZACAO.descricao,
  path: "/organizacao/",
});

export default async function OrganizacaoPagina() {
  const [organizacao, institucional, membros, participacoes] = await Promise.all([
    getOrganizacao(),
    getInstitucional(),
    getMembros(),
    getParticipacoes(),
  ]);
  const t = ORGANIZACAO;

  return (
    <>
      <PageHero
        migalhas={[{ href: "/organizacao/", rotulo: t.kicker }]}
        kicker={t.kicker}
        titulo={t.titulo}
        aside={<p className={`lead ${styles.identidade}`}>{organizacao.declaracao_identidade}</p>}
      />

      <section className="sec" id="direccao" aria-labelledby="direccao-titulo">
        <div className="wrap">
          <SectionHeader
            indice={t.direccao.indice}
            titulo={t.direccao.titulo}
            lead={organizacao.proposta_valor}
            id="direccao-titulo"
          />
          <PurposeTriad organizacao={organizacao} />
        </div>
      </section>

      {institucional.principios.length ? (
        <section className="sec mist" id="principios" aria-labelledby="principios-titulo">
          <div className="wrap">
            <SectionHeader
              indice={t.principios.indice}
              titulo={t.principios.titulo(porExtenso(institucional.principios.length))}
              lead={t.principios.lead}
              id="principios-titulo"
            />
            <PrinciplesGrid principios={institucional.principios} />
          </div>
        </section>
      ) : null}

      {institucional.metodo.length ? (
        <section className="sec" id="metodo" aria-labelledby="metodo-titulo">
          <div className="wrap">
            <div className={styles.metodo}>
              <div className={styles.metodoTexto}>
                <SectionHeader
                  indice={t.metodo.indice}
                  titulo={t.metodo.titulo}
                  lead={t.metodo.lead}
                  split={false}
                  id="metodo-titulo"
                />
              </div>
              <div className={styles.anel}>
                <MethodRing passos={institucional.metodo} tema="claro" />
              </div>
            </div>
            <MethodSteps passos={institucional.metodo} />
          </div>
        </section>
      ) : null}

      <EngineeringStandards
        padroes={institucional.padroes}
        indice={t.padroes.indice}
        tituloA={INICIO.padroes.tituloA}
        tituloB={INICIO.padroes.tituloB}
        lead={INICIO.padroes.lead}
      />

      {membros.length ? (
        <section className="sec" id="equipa" aria-labelledby="equipa-titulo">
          <div className="wrap">
            <SectionHeader
              indice={t.equipa.indice}
              titulo={t.equipa.titulo}
              lead={t.equipa.lead}
              id="equipa-titulo"
            />
            <div className={styles.team}>
              {membros.slice(0, 6).map((m) => (
                <MemberCard key={m.slug} membro={m} />
              ))}
            </div>
            <div className={styles.rodapeEquipa}>
              <p className={styles.legal}>{EQUIPA.notaCurta}</p>
              <LinkArrow href="/organizacao/equipa/">{t.equipa.link}</LinkArrow>
            </div>
          </div>
        </section>
      ) : null}

      <section className="sec dark gridbg" id="governacao" aria-labelledby="governacao-titulo">
        <div className="wrap">
          <SectionHeader
            indice={t.governacao.indice}
            titulo={t.governacao.titulo}
            lead={t.governacao.lead}
            escuro
            id="governacao-titulo"
          />
          <GovernanceBlock blocos={t.governacao.blocos} />
        </div>
      </section>

      {/* 07 / Participações: só aparece se houver participações publicadas (08 §8). */}
      {participacoes.length ? (
        <section className="sec" id="participacoes" aria-labelledby="participacoes-titulo">
          <div className="wrap">
            <SectionHeader
              indice={t.participacoes.indice}
              titulo={t.participacoes.titulo}
              lead={t.participacoes.lead}
              id="participacoes-titulo"
            />
            <div className={styles.participacoes}>
              <ParticipationList participacoes={participacoes} comProjecto />
            </div>
          </div>
        </section>
      ) : null}

      <CtaBand
        titulo={t.cta.titulo}
        texto={t.cta.texto}
        href="/organizacao/colaborar/"
        botao={t.cta.botao}
        claro={participacoes.length === 0}
      />
    </>
  );
}
