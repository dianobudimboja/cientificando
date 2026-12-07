import { FASES } from "@/content/textos";
import type { EscalaFase } from "@/lib/api/tipos";

import styles from "./PhaseTracker.module.css";

type Props = {
  escala: EscalaFase[];
  /** Índice na escala (0–6) ou null para suspenso/encerrado. */
  posicao: number | null;
  faseRotulo: string;
  /** "linha": "Fase actual · <fase>"; "escala": nomes alternados da escala por baixo (PhaseStage). */
  rotulos?: "linha" | "escala" | "nenhum";
  grande?: boolean;
};

/** Texto alternativo do rastreador (06 §8). */
export function descricaoFase(faseRotulo: string, posicao: number | null, total: number): string {
  if (posicao === null) return `Fase actual: ${faseRotulo}`;
  return `Fase actual: ${faseRotulo}, ${posicao + 1} de ${total}`;
}

/**
 * Rastreador de fases (assinatura visual): 7 pontos ligados; as fases concluídas em azul cheio,
 * a actual com anel. Projectos suspensos ou encerrados não têm posição na escala.
 */
export function PhaseTracker({
  escala,
  posicao,
  faseRotulo,
  rotulos = "linha",
  grande = false,
}: Props) {
  const total = escala.length;
  const descricao = descricaoFase(faseRotulo, posicao, total);
  if (posicao === null) {
    return (
      <p className={styles.parado}>
        <span className="sr-only">{FASES.legenda}: </span>
        {faseRotulo}
      </p>
    );
  }
  const largura = total > 1 ? `calc((100% - 12px) * ${posicao} / ${total - 1})` : "0";
  return (
    <div>
      <span className="sr-only">{descricao}</span>
      <div className={[styles.track, grande ? styles.grande : ""].join(" ")} aria-hidden="true">
        <span className={styles.fill} style={{ width: largura }} />
        {escala.map((fase, i) => (
          <i
            key={fase.valor}
            className={[
              styles.ponto,
              i < posicao ? styles.feito : "",
              i === posicao ? styles.actual : "",
            ].join(" ")}
          />
        ))}
      </div>
      {rotulos === "linha" ? (
        <div className={styles.lbl} aria-hidden="true">
          <span>{FASES.legenda}</span>
          <b>{faseRotulo}</b>
        </div>
      ) : null}
      {rotulos === "escala" ? (
        <div className={[styles.g7, grande ? styles.grande : ""].join(" ")} aria-hidden="true">
          {escala.map((fase, i) =>
            // Rótulos alternados (como na referência): a fase actual já está no cabeçalho.
            // Cada rótulo fica centrado no seu ponto (mesma geometria do rastreador).
            i % 2 === 0 ? (
              <span
                key={fase.valor}
                className={[
                  i === 0 ? styles.inicio : i === total - 1 ? styles.fim : "",
                  i === posicao ? styles.agora : "",
                ].join(" ")}
                style={
                  i === 0 || i === total - 1
                    ? undefined
                    : { left: `calc(var(--meio) + (100% - 2 * var(--meio)) * ${i} / ${total - 1})` }
                }
              >
                {FASES.curtos[fase.valor] ?? fase.rotulo}
              </span>
            ) : null,
          )}
        </div>
      ) : null}
    </div>
  );
}
