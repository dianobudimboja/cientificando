import type { LucideIcon } from "lucide-react";

import { Icon } from "./Icon";
import { NamedIcon } from "./NamedIcon";
import styles from "./IconTile.module.css";

/** Quadrado com ícone: só na lista de Soluções e nas páginas de área (07 §5). */
export function IconTile({ icon, className }: { icon: LucideIcon | string; className?: string }) {
  return (
    <span className={[styles.tile, className].filter(Boolean).join(" ")}>
      {typeof icon === "string" ? (
        <NamedIcon nome={icon} size={24} />
      ) : (
        <Icon as={icon} size={24} />
      )}
    </span>
  );
}
