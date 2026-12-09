import type { ReactNode } from "react";

import { MethodRing } from "@/components/brand/MethodRing";
import { Button } from "@/components/ui/Button";
import { Kicker } from "@/components/ui/Kicker";
import { CTA_PRINCIPAL, INICIO } from "@/content/textos";
import type { PassoMetodo } from "@/lib/api/tipos";
import { doisDigitos, gruposDoMetodo } from "@/lib/metodo";

import styles from "./Hero.module.css";

export type Facto = { rotulo: string; valor: string };

/** Hero da página inicial com o painel do método (08 §1.1) e a linha de factos (§1.2). */
export function Hero({
  passos,
  factos,
  rail,
}: {
  passos: PassoMetodo[];
  factos: Facto[];
  rail: ReactNode;
}) {
  const grupos = gruposDoMetodo(passos);
  return (
    <section className={`${styles.hero} gridbg`} aria-labelledby="hero-titulo">
      <div className="wrap">
        <div className={styles.in}>
          <div>
            <Kicker>{INICIO.hero.kicker}</Kicker>
            <h1 className="h-xl" id="hero-titulo">
              {INICIO.hero.tituloA} <span>{INICIO.hero.tituloB}</span>
            </h1>
            <p className="lead">{INICIO.hero.lead}</p>
            <div className={styles.cta}>
              <Button href={CTA_PRINCIPAL.href} variant="primary">
                {CTA_PRINCIPAL.rotulo}
              </Button>
              <Button href="/portfolio/" variant="line" icon={null}>
                {INICIO.hero.botaoPortfolio}
              </Button>
            </div>
            <dl className={styles.facts}>
              {factos.map((f) => (
                <div key={f.rotulo}>
                  <dt>{f.rotulo}</dt>
                  <dd>{f.valor}</dd>
                </div>
              ))}
            </dl>
          </div>
          {passos.length > 0 ? (
            <aside className={styles.panel} aria-label={INICIO.painel.titulo}>
              <div className={styles.panelH}>
                <span>{INICIO.painel.titulo}</span>
                <b>Ciclo de execução · {passos.length} passos</b>
              </div>
              <div className={styles.ring}>
                <MethodRing passos={passos} animar />
              </div>
              <div className={styles.panelF}>
                {grupos.map((g) => {
                  const primeiro = g.numeros[0] ?? 0;
                  const ultimo = g.numeros[g.numeros.length - 1] ?? primeiro;
                  return (
                    <div key={g.fase}>
                      <b>{g.rotulo}</b>
                      <span>
                        Passos {doisDigitos(primeiro)}–{doisDigitos(ultimo)}
                      </span>
                    </div>
                  );
                })}
              </div>
            </aside>
          ) : null}
        </div>
      </div>
      {rail}
    </section>
  );
}
