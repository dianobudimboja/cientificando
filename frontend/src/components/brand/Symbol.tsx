/** Paths oficiais do símbolo (brand-assets/logos/simbolo-*.svg). Não editar. */
export const PATH_ESQUERDA = "M 47 6.1 A 44 44 0 0 0 47 93.9 L 47 75.8 A 26 26 0 0 1 47 24.2 Z";
export const PATH_DIREITA =
  "M 53 6.1 A 44 44 0 0 1 76 14.5 C 81 19, 83 27, 83 35 C 83 39, 84 42, 86 45 L 90.5 52 C 91.2 53.3, 90.2 54.6, 87.5 55 L 85.5 55.3 C 86.1 56.9, 86.1 58.5, 85.1 59.5 C 85.9 60.5, 85.7 62.1, 84.7 63.1 C 84.9 66.2, 83.8 69.3, 81 71 C 78 73.5, 73.5 74.5, 70 75.5 C 67.5 79, 66.5 85, 66.5 90.8 A 44 44 0 0 1 53 93.9 Z M 59.3 29 a 4.2 4.2 0 1 0 8.4 0 a 4.2 4.2 0 1 0 -8.4 0 Z";

/** Grupo SVG do símbolo (coordenadas 0–100) para usar dentro de outro <svg>. */
export function SymbolPaths({
  negativo = false,
  transform,
}: {
  negativo?: boolean;
  transform?: string;
}) {
  return (
    <g transform={transform}>
      <path d={PATH_ESQUERDA} fill={negativo ? "#FFFFFF" : "#0E1B33"} />
      <path d={PATH_DIREITA} fill={negativo ? "#3B82F6" : "#2563EB"} fillRule="evenodd" />
    </g>
  );
}

/** Símbolo isolado (decorativo por omissão). */
export function Symbol({
  negativo = false,
  size = 32,
  label,
}: {
  negativo?: boolean;
  size?: number;
  label?: string;
}) {
  return (
    <svg
      viewBox="4 4 92 92"
      width={size}
      height={size}
      role={label ? "img" : undefined}
      aria-label={label}
      aria-hidden={label ? undefined : true}
    >
      <SymbolPaths negativo={negativo} />
    </svg>
  );
}
