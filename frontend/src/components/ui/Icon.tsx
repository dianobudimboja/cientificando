import type { LucideIcon } from "lucide-react";
import { createElement } from "react";

import { iconePorNome } from "@/lib/icons";

type Tamanho = 16 | 20 | 24;
const TRACO: Record<Tamanho, number> = { 16: 1.8, 20: 1.6, 24: 1.5 };

type Props = {
  /** Componente Lucide ou nome da whitelist (vindo da API). */
  as: LucideIcon | string;
  size?: Tamanho;
  /** Só para ícones com significado próprio; sem label, o ícone é decorativo. */
  label?: string;
  className?: string;
};

/** Ícone Lucide de contorno, 16/20/24 com traço 1.8/1.6/1.5 (07 §5). */
export function Icon({ as, size = 20, label, className }: Props) {
  // O componente vem de um mapa estático (whitelist): createElement evita o falso positivo
  // da regra "components created during render".
  const componente = typeof as === "string" ? iconePorNome(as) : as;
  return createElement(componente, {
    size,
    strokeWidth: TRACO[size],
    "aria-hidden": label ? undefined : true,
    "aria-label": label,
    role: label ? "img" : undefined,
    focusable: "false",
    className,
  });
}
