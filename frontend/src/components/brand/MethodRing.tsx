import type { PassoMetodo } from "@/lib/api/tipos";

import styles from "./MethodRing.module.css";
import { SymbolPaths } from "./Symbol";

const CENTRO = 50;
const RAIO = 38;
const GRUPOS = ["analisar", "compreender", "transformar"] as const;
type Grupo = (typeof GRUPOS)[number];

const CORES: Record<"escuro" | "claro", Record<Grupo, string>> = {
  escuro: { analisar: "#8FB4FF", compreender: "#3B82F6", transformar: "#FFFFFF" },
  claro: { analisar: "#8FB4FF", compreender: "#2563EB", transformar: "#0E1B33" },
};

/** Posição dos rótulos (fora do anel) para as 8 posições, como na referência visual. */
const ROTULOS: { x: number; y: number; ancora: "start" | "middle" | "end" }[] = [
  { x: 50, y: 3.3, ancora: "middle" },
  { x: 82.17, y: 16.63, ancora: "start" },
  { x: 95.5, y: 51.1, ancora: "start" },
  { x: 82.17, y: 85.57, ancora: "start" },
  { x: 50, y: 98.9, ancora: "middle" },
  { x: 17.83, y: 85.57, ancora: "end" },
  { x: 4.5, y: 51.1, ancora: "end" },
  { x: 17.83, y: 16.63, ancora: "end" },
];

function ponto(graus: number, raio = RAIO) {
  const rad = (graus * Math.PI) / 180;
  return { x: CENTRO + raio * Math.cos(rad), y: CENTRO + raio * Math.sin(rad) };
}

const fmt = (n: number) => n.toFixed(2);

function arco(inicio: number, fim: number) {
  const a = ponto(inicio);
  const b = ponto(fim);
  const grande = fim - inicio > 180 ? 1 : 0;
  return `M ${fmt(a.x)} ${fmt(a.y)} A ${RAIO} ${RAIO} 0 ${grande} 1 ${fmt(b.x)} ${fmt(b.y)}`;
}

/** Ângulo do passo i (0–7): começa no topo e segue no sentido dos ponteiros do relógio. */
const angulo = (i: number) => -90 + i * 45;

type Props = {
  passos: PassoMetodo[];
  tema?: "escuro" | "claro";
  /** Anima os arcos (só no hero; desligado com reduced motion). */
  animar?: boolean;
};

/**
 * Anel do método (assinatura visual): o símbolo ao centro e os 8 passos em 3 arcos.
 * role="img" com aria-label, mais uma lista visualmente oculta (06 §8).
 */
export function MethodRing({ passos, tema = "escuro", animar = false }: Props) {
  const ordenados = [...passos].sort((a, b) => a.numero - b.numero).slice(0, 8);
  const cores = CORES[tema];
  const porGrupo = GRUPOS.map((g) => ({
    grupo: g,
    rotulo: ordenados.find((p) => p.fase === g)?.fase_rotulo ?? g,
    indices: ordenados.flatMap((p, i) => (p.fase === g ? [i] : [])),
  })).filter((g) => g.indices.length > 0);

  const descricao =
    `Ciclo de execução em ${ordenados.length} passos: ` +
    porGrupo
      .map(
        (g) => `${g.rotulo} (${g.indices.map((i) => ordenados[i]?.nome.toLowerCase()).join(", ")})`,
      )
      .join(", ");

  const linhaFundo = tema === "escuro" ? "rgb(255 255 255 / .12)" : "rgb(14 27 51 / .12)";
  const preenchimentoNo = tema === "escuro" ? "#0E1B33" : "#FFFFFF";

  return (
    <figure style={{ margin: 0 }}>
      <svg
        className={[styles.svg, tema === "claro" ? styles.claro : ""].join(" ")}
        viewBox="-22 -4 144 108"
        role="img"
        aria-label={descricao}
      >
        <circle
          cx="50"
          cy="50"
          r="47"
          fill="none"
          stroke={linhaFundo}
          strokeWidth=".25"
          strokeDasharray=".8 1.6"
        />
        <circle cx="50" cy="50" r="38" fill="none" stroke={linhaFundo} strokeWidth=".7" />
        <line x1="50" y1="0" x2="50" y2="100" stroke={linhaFundo} strokeWidth=".25" />
        {porGrupo.map((g, n) => {
          const primeiro = g.indices[0] ?? 0;
          const ultimo = g.indices[g.indices.length - 1] ?? primeiro;
          return (
            <path
              key={g.grupo}
              className={[styles.arco, animar ? styles.desenhar : ""].join(" ")}
              style={animar ? { animationDelay: `${0.1 + n * 0.25}s` } : undefined}
              stroke={cores[g.grupo]}
              d={arco(angulo(primeiro) - 9, angulo(ultimo) + 9)}
            />
          );
        })}
        <SymbolPaths negativo={tema === "escuro"} transform="translate(33 33) scale(.34)" />
        {ordenados.map((p, i) => {
          const c = ponto(angulo(i));
          const r = ROTULOS[i] ?? ROTULOS[0]!;
          return (
            <g
              key={p.numero}
              className={animar ? styles.no : undefined}
              style={animar ? { animationDelay: `${0.6 + i * 0.05}s` } : undefined}
            >
              <circle
                cx={fmt(c.x)}
                cy={fmt(c.y)}
                r="3.3"
                fill={preenchimentoNo}
                stroke={cores[p.fase as Grupo] ?? cores.transformar}
                strokeWidth=".6"
              />
              <text x={fmt(c.x)} y={fmt(c.y + 0.95)} textAnchor="middle" className={styles.num}>
                {String(p.numero).padStart(2, "0")}
              </text>
              <text x={r.x} y={r.y} textAnchor={r.ancora} className={styles.lbl}>
                {p.nome}
              </text>
            </g>
          );
        })}
      </svg>
      <figcaption className="sr-only">
        <ol>
          {ordenados.map((p) => (
            <li key={p.numero}>
              {String(p.numero).padStart(2, "0")} — {p.nome} ({p.fase_rotulo}): {p.descricao}
            </li>
          ))}
        </ol>
      </figcaption>
    </figure>
  );
}
