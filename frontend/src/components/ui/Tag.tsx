import type { LucideIcon } from "lucide-react";
import type { ReactNode } from "react";

import { Icon } from "./Icon";
import { NamedIcon } from "./NamedIcon";
import styles from "./Tag.module.css";

/** Lista de etiquetas (entregáveis, tecnologias…). */
export function Tags({
  itens,
  suave = false,
  rotulo,
}: {
  itens: readonly string[];
  suave?: boolean;
  rotulo?: string;
}) {
  if (itens.length === 0) return null;
  return (
    <ul className={styles.tags} aria-label={rotulo}>
      {itens.map((item) => (
        <li key={item} className={[styles.tag, suave ? styles.suave : ""].join(" ")}>
          {item}
        </li>
      ))}
    </ul>
  );
}

/** Pílula com ícone (cabeçalho das páginas interiores). */
export function Pill({ icon, children }: { icon?: LucideIcon | string; children: ReactNode }) {
  return (
    <span className={styles.pill}>
      {typeof icon === "string" ? (
        <NamedIcon nome={icon} size={16} />
      ) : icon ? (
        <Icon as={icon} size={16} />
      ) : null}
      {children}
    </span>
  );
}

/** Selo de estado (papel numa participação, "Fundador"…). Nunca depende só da cor. */
export function Badge({
  children,
  tom = "azul",
}: {
  children: ReactNode;
  tom?: "azul" | "neutro" | "ok";
}) {
  const classe = tom === "azul" ? "" : styles[tom];
  return <span className={[styles.badge, classe].join(" ")}>{children}</span>;
}
