import type { ReactNode } from "react";

import { Kicker, SectionIndex } from "./Kicker";
import styles from "./SectionHeader.module.css";

type Props = {
  indice: string;
  titulo: ReactNode;
  lead?: ReactNode;
  /** Título à esquerda e lead à direita (≥ 1000 px). */
  split?: boolean;
  /** Em secções navy o índice usa o estilo kicker. */
  escuro?: boolean;
  id?: string;
  nivel?: "h1" | "h2";
  children?: ReactNode;
};

export function SectionHeader({
  indice,
  titulo,
  lead,
  split = true,
  escuro = false,
  id,
  nivel = "h2",
  children,
}: Props) {
  const Titulo = nivel;
  return (
    <div className={[styles.top, split ? styles.split : ""].join(" ")}>
      <div className={styles.titulo}>
        {escuro ? <Kicker>{indice}</Kicker> : <SectionIndex>{indice}</SectionIndex>}
        <Titulo className="h-l" id={id}>
          {titulo}
        </Titulo>
      </div>
      {lead || children ? (
        <div className={styles.titulo}>
          {lead ? <p className="lead">{lead}</p> : null}
          {children}
        </div>
      ) : null}
    </div>
  );
}
