const PALAVRAS = [
  "Zero",
  "Um",
  "Dois",
  "Três",
  "Quatro",
  "Cinco",
  "Seis",
  "Sete",
  "Oito",
  "Nove",
  "Dez",
  "Onze",
  "Doze",
];

/** "Nove" para 9; acima de doze, o algarismo. Calculado a partir dos dados, nunca fixo. */
export function porExtenso(n: number): string {
  return PALAVRAS[n] ?? String(n);
}
