import { FASES, PROJECTO } from "@/content/textos";
import type { EscalaFase } from "@/lib/api/tipos";
import { mesAno } from "@/lib/format";

import styles from "./PhaseStage.module.css";
import { PhaseTracker } from "./PhaseTracker";

type Props = {
  escala: EscalaFase[];
  posicao: number | null;
  faseRotulo: string;
  actualizadaEm: string | null;
};

/** Cartão do cabeçalho do projecto: rastreador grande, fase actual e data (.stage). */
export function PhaseStage({ escala, posicao, faseRotulo, actualizadaEm }: Props) {
  return (
    <div className={styles.stage}>
      <p className={styles.h}>
        <b>{PROJECTO.fase}</b>
        <span>{faseRotulo}</span>
      </p>
      <PhaseTracker
        escala={escala}
        posicao={posicao}
        faseRotulo={faseRotulo}
        rotulos="escala"
        grande
      />
      {actualizadaEm ? (
        <p className={styles.data}>
          {FASES.actualizado} <time dateTime={actualizadaEm}>{mesAno(actualizadaEm)}</time>
        </p>
      ) : null}
    </div>
  );
}
