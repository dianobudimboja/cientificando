import { iconePorNome } from "@/lib/icons";

import { Icon } from "./Icon";

type Props = { nome: string; size?: 16 | 20 | 24; label?: string; className?: string };

/** Ícone por nome da whitelist (vindo da API). Só em Server Components. */
export function NamedIcon({ nome, ...resto }: Props) {
  return <Icon as={iconePorNome(nome)} {...resto} />;
}
