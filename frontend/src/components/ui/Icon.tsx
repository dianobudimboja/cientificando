import type { LucideIcon } from "lucide-react";
import { createElement } from "react";

type Tamanho = 16 | 20 | 24;
const TRACO: Record<Tamanho, number> = { 16: 1.8, 20: 1.6, 24: 1.5 };

type Props = {
  as: LucideIcon;
  size?: Tamanho;
  /** Só para ícones com significado próprio; sem label, o ícone é decorativo. */
  label?: string;
  className?: string;
};

/**
 * Ícone Lucide de contorno, 16/20/24 com traço 1.8/1.6/1.5 (07 §5).
 * Recebe o componente (import directo, com tree-shaking). Para nomes vindos da API usa-se
 * NamedIcon, que só corre no servidor e não leva o mapa de ícones para o bundle do cliente.
 */
export function Icon({ as, size = 20, label, className }: Props) {
  // createElement evita o falso positivo da regra "components created during render".
  return createElement(as, {
    size,
    strokeWidth: TRACO[size],
    "aria-hidden": label ? undefined : true,
    "aria-label": label,
    role: label ? "img" : undefined,
    focusable: "false",
    className,
  });
}
