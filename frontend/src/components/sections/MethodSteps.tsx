import type { CSSProperties } from "react";

import type { PassoMetodo } from "@/lib/api/tipos";
import { doisDigitos, gruposDoMetodo, intervalo } from "@/lib/metodo";

import styles from "./MethodSteps.module.css";

/** Os 8 passos em lista horizontal, em 3 grupos, cada um com a sua descrição (08 §2 e §8). */
export function MethodSteps({
  passos,
  nivel = "h3",
}: {
  passos: PassoMetodo[];
  nivel?: "h3" | "h4";
}) {
  const Titulo = nivel;
  const grupos = gruposDoMetodo(passos);
  return (
    <div className={styles.grupos}>
      {grupos.map((g) => (
        <section
          key={g.fase}
          className={styles.grupo}
          style={{ flexGrow: g.passos.length }}
          aria-label={`${g.rotulo}, passos ${intervalo(g.numeros)}`}
        >
          <p className={styles.cab}>
            <b>{g.rotulo}</b>
            <span>{intervalo(g.numeros)}</span>
          </p>
          <ol className={styles.passos} style={{ "--n": g.passos.length } as CSSProperties}>
            {g.passos.map((p) => (
              <li key={p.numero}>
                <span className={styles.num}>{doisDigitos(p.numero)}</span>
                <Titulo>{p.nome}</Titulo>
                {p.descricao ? <p>{p.descricao}</p> : null}
              </li>
            ))}
          </ol>
        </section>
      ))}
    </div>
  );
}
