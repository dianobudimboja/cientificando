import { NamedIcon } from "@/components/ui/NamedIcon";
import type { Principio } from "@/lib/api/tipos";

import styles from "./Organizacao.module.css";

/** Os princípios com ícone, em 3 colunas com hairlines (.princ). */
export function PrinciplesGrid({ principios }: { principios: Principio[] }) {
  return (
    <ul className={styles.princ}>
      {principios.map((p) => (
        <li key={p.nome}>
          <NamedIcon nome={p.icone} size={20} />
          <h3>{p.nome}</h3>
          <p>{p.descricao}</p>
        </li>
      ))}
    </ul>
  );
}
