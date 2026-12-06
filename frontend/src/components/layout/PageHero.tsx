import type { ReactNode } from "react";

import { Kicker } from "@/components/ui/Kicker";

import { Breadcrumbs, type Migalha } from "./Breadcrumbs";
import styles from "./PageHero.module.css";

type Props = {
  migalhas?: Migalha[];
  kicker?: ReactNode;
  titulo: ReactNode;
  lead?: ReactNode;
  /** Pílulas, botões… por baixo do lead. */
  children?: ReactNode;
  /** Painel à direita (≥ 1000 px), ex.: PhaseStage. */
  aside?: ReactNode;
  /** Antes do kicker (ex.: IconTile da área). */
  topo?: ReactNode;
  tamanho?: "xl" | "l";
};

/** Cabeçalho das páginas interiores: fundo mist com grelha, migalhas, título e lead (.phero). */
export function PageHero({
  migalhas,
  kicker,
  titulo,
  lead,
  children,
  aside,
  topo,
  tamanho = "xl",
}: Props) {
  return (
    <section className={`${styles.phero} mist gridbg`}>
      <div className={`wrap ${styles.in}`}>
        {migalhas ? <Breadcrumbs itens={migalhas} /> : null}
        <div className={[styles.head, aside ? styles.comAside : ""].join(" ")}>
          <div className={styles.texto}>
            {topo}
            {kicker ? <Kicker>{kicker}</Kicker> : null}
            <h1 className={tamanho === "xl" ? "h-xl" : "h-l"}>{titulo}</h1>
            {lead ? <p className="lead">{lead}</p> : null}
            {children}
          </div>
          {aside}
        </div>
      </div>
    </section>
  );
}
