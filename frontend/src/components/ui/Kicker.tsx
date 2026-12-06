import type { ReactNode } from "react";

import styles from "./Kicker.module.css";

/** Rótulo com ponto azul (hero e secções navy). */
export function Kicker({ children }: { children: ReactNode }) {
  return <span className={styles.kicker}>{children}</span>;
}

/** Índice editorial "01 / Secção" com hairline (assinatura visual, 07 §1). */
export function SectionIndex({ children }: { children: ReactNode }) {
  return <span className={styles.idx}>{children}</span>;
}
