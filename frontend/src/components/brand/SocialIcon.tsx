import { siGithub, siInstagram, siYoutube } from "simple-icons";

/**
 * Ícones de marca (Simple Icons) em cor única, `currentColor` — nunca nas cores oficiais (07 §5).
 * O LinkedIn não existe no Simple Icons (retirado a pedido da marca): usa-se um link de texto.
 */
const MARCAS = { youtube: siYoutube, github: siGithub, instagram: siInstagram } as const;

export type Marca = keyof typeof MARCAS;

export function temIconeDeMarca(tipo: string): tipo is Marca {
  return tipo in MARCAS;
}

export function SocialIcon({ marca, size = 18 }: { marca: Marca; size?: number }) {
  return (
    <svg
      viewBox="0 0 24 24"
      width={size}
      height={size}
      fill="currentColor"
      aria-hidden="true"
      focusable="false"
    >
      <path d={MARCAS[marca].path} />
    </svg>
  );
}

export const NOME_DA_REDE: Record<string, string> = {
  youtube: "YouTube",
  instagram: "Instagram",
  linkedin: "LinkedIn",
  github: "GitHub",
  outro: "Rede",
};
