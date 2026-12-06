import type { PassoMetodo } from "./api/tipos";

export const doisDigitos = (n: number) => String(n).padStart(2, "0");

export type GrupoMetodo = {
  fase: string;
  rotulo: string;
  numeros: number[];
  passos: PassoMetodo[];
};

/** Grupos do método (Analisar 01–02, Compreender 03–04, Transformar 05–08), a partir da API. */
export function gruposDoMetodo(passos: PassoMetodo[]): GrupoMetodo[] {
  const grupos: GrupoMetodo[] = [];
  for (const p of [...passos].sort((a, b) => a.numero - b.numero)) {
    const ultimo = grupos[grupos.length - 1];
    if (ultimo && ultimo.fase === p.fase) {
      ultimo.numeros.push(p.numero);
      ultimo.passos.push(p);
    } else {
      grupos.push({ fase: p.fase, rotulo: p.fase_rotulo, numeros: [p.numero], passos: [p] });
    }
  }
  return grupos;
}

/** "01–02" ou "05" */
export function intervalo(numeros: number[]): string {
  const primeiro = numeros[0];
  const ultimo = numeros[numeros.length - 1];
  if (primeiro === undefined || ultimo === undefined) return "";
  return primeiro === ultimo
    ? doisDigitos(primeiro)
    : `${doisDigitos(primeiro)}–${doisDigitos(ultimo)}`;
}
