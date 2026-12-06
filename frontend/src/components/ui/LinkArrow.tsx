import { ArrowRight, ArrowUpRight } from "lucide-react";
import Link from "next/link";
import type { ReactNode } from "react";

import { ACESSIBILIDADE } from "@/content/textos";

import { Icon } from "./Icon";
import styles from "./LinkArrow.module.css";

type Props = {
  href: string;
  children: ReactNode;
  /** Link externo: abre noutro separador e usa a seta ↗. */
  externo?: boolean;
  pequeno?: boolean;
  className?: string;
};

export function LinkArrow({ href, children, externo = false, pequeno = false, className }: Props) {
  const classes = [styles.lnk, pequeno ? styles.pequeno : "", className].filter(Boolean).join(" ");
  if (externo) {
    return (
      <a href={href} className={classes} target="_blank" rel="noopener noreferrer">
        {children}
        <span className="sr-only">{ACESSIBILIDADE.externo}</span>
        <Icon as={ArrowUpRight} size={16} />
      </a>
    );
  }
  return (
    <Link href={href} className={classes}>
      {children}
      <Icon as={ArrowRight} size={16} />
    </Link>
  );
}
