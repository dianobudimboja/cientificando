import { NamedIcon } from "@/components/ui/NamedIcon";
import { Kicker } from "@/components/ui/Kicker";
import type { Padrao } from "@/lib/api/tipos";

import styles from "./EngineeringStandards.module.css";

type Props = {
  padroes: Padrao[];
  indice: string;
  tituloA: string;
  tituloB: string;
  lead: string;
  id?: string;
};

/** Padrões de engenharia em fundo navy (08 §1.7 e §8.4). */
export function EngineeringStandards({
  padroes,
  indice,
  tituloA,
  tituloB,
  lead,
  id = "padroes",
}: Props) {
  if (padroes.length === 0) return null;
  return (
    <section className="sec dark gridbg" id={id} aria-labelledby={`${id}-titulo`}>
      <div className="wrap">
        <div className={styles.top}>
          <div className={styles.titulo}>
            <Kicker>{indice}</Kicker>
            <h2 className={styles.quote} id={`${id}-titulo`}>
              {tituloA} <em>{tituloB}</em>
            </h2>
          </div>
          <p className="lead">{lead}</p>
        </div>
        <ul className={styles.stds} data-reveal>
          {padroes.map((p) => (
            <li key={p.nome}>
              <NamedIcon nome={p.icone} size={24} />
              <h3>{p.nome}</h3>
              <p>{p.descricao}</p>
            </li>
          ))}
        </ul>
      </div>
    </section>
  );
}
