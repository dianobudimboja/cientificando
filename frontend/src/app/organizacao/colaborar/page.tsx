import { Mail } from "lucide-react";
import type { Metadata } from "next";

import { PageHero } from "@/components/layout/PageHero";
import { Button } from "@/components/ui/Button";
import { SectionIndex } from "@/components/ui/Kicker";
import { COLABORAR, ORGANIZACAO } from "@/content/textos";
import { getInstitucional, getOrganizacao } from "@/lib/api/queries";
import { doisDigitos } from "@/lib/metodo";
import { buildMetadata } from "@/lib/seo";

import styles from "./colaborar.module.css";

export const metadata: Metadata = buildMetadata({
  title: COLABORAR.titulo,
  description: COLABORAR.descricao,
  path: "/organizacao/colaborar/",
});

export default async function Colaborar() {
  const [organizacao, institucional] = await Promise.all([getOrganizacao(), getInstitucional()]);
  const t = COLABORAR;
  const mailto = `mailto:${organizacao.email}?subject=${encodeURIComponent(t.comoFunciona.assunto)}`;
  const areas = institucional.areas_colaboracao;

  return (
    <>
      <PageHero
        migalhas={[
          { href: "/organizacao/", rotulo: ORGANIZACAO.kicker },
          { href: "/organizacao/colaborar/", rotulo: t.titulo },
        ]}
        titulo={t.titulo}
        lead={t.lead}
      />
      <section className="sec" aria-labelledby="como-funciona">
        <div className={`wrap ${styles.grelha}`}>
          <div className={styles.topo}>
            <SectionIndex>{t.comoFunciona.indice}</SectionIndex>
            <h2 id="como-funciona" className="h-m">
              {t.comoFunciona.titulo}
            </h2>
            <div>
              <Button href={mailto} variant="primary" icon={Mail}>
                {t.comoFunciona.botao}
              </Button>
            </div>
            <p className={styles.email}>{organizacao.email}</p>
          </div>
          <ol className={styles.passos}>
            {t.comoFunciona.passos.map((p, i) => (
              <li key={p.titulo}>
                <span aria-hidden="true">{doisDigitos(i + 1)}</span>
                <h3>{p.titulo}</h3>
                <p>{p.texto}</p>
              </li>
            ))}
          </ol>
        </div>
      </section>
      <section className="sec mist" aria-labelledby="areas-apoio">
        <div className="wrap">
          <div className={styles.topo}>
            <h2 id="areas-apoio" className="h-m">
              {t.areas.indice}
            </h2>
          </div>
          {areas.length ? (
            <ul className={styles.areas}>
              {areas.map((a) => (
                <li key={a.nome}>
                  <h3>{a.nome}</h3>
                  {a.descricao ? <p>{a.descricao}</p> : null}
                </li>
              ))}
            </ul>
          ) : (
            <p className={styles.vazio}>{t.areas.vazio}</p>
          )}
        </div>
      </section>
    </>
  );
}
