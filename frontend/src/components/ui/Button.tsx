import type { LucideIcon } from "lucide-react";
import { ArrowRight } from "lucide-react";
import Link from "next/link";
import type { ComponentPropsWithoutRef, ReactNode } from "react";

import styles from "./Button.module.css";
import { Icon } from "./Icon";

export type Variante = "primary" | "navy" | "line" | "white" | "ghost";

type Comum = {
  variant?: Variante;
  /** Ícone à direita; por omissão, a seta que desliza 3 px no hover. `null` para nenhum. */
  icon?: LucideIcon | null;
  children: ReactNode;
  className?: string;
};

type ComoLink = Comum & { href: string } & Omit<
    ComponentPropsWithoutRef<"a">,
    "href" | "className"
  >;
type ComoBotao = Comum & { href?: undefined } & Omit<
    ComponentPropsWithoutRef<"button">,
    "className"
  >;

/** Botão de 48 px, raio 10 (07 §4). Com `href` é um link; sem `href`, um <button>. */
export function Button(props: ComoLink | ComoBotao) {
  const { variant = "primary", icon = ArrowRight, children, className, ...resto } = props;
  const classes = [styles.btn, styles[variant], className].filter(Boolean).join(" ");
  const conteudo = (
    <>
      {children}
      {icon ? (
        <Icon as={icon} size={16} className={icon === ArrowRight ? styles.seta : undefined} />
      ) : null}
    </>
  );
  if ("href" in resto && typeof resto.href === "string") {
    const { href, ...link } = resto as ComoLink;
    const externo = /^(https?:|mailto:)/.test(href);
    if (externo) {
      return (
        <a href={href} className={classes} {...link}>
          {conteudo}
        </a>
      );
    }
    return (
      <Link href={href} className={classes} {...link}>
        {conteudo}
      </Link>
    );
  }
  const { type = "button", ...botao } = resto as Omit<ComoBotao, keyof Comum>;
  return (
    <button type={type} className={classes} {...botao}>
      {conteudo}
    </button>
  );
}
