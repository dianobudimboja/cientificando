"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";

import { NAVEGACAO } from "@/content/textos";

/** Links principais com aria-current na secção activa (inclui páginas filhas). */
export function NavLinks({ aoNavegar }: { aoNavegar?: () => void }) {
  const caminho = usePathname() ?? "/";
  return (
    <>
      {NAVEGACAO.map((item) => {
        const activo = caminho === item.href || caminho.startsWith(item.href);
        return (
          <Link
            key={item.href}
            href={item.href}
            aria-current={activo ? "page" : undefined}
            onClick={aoNavegar}
          >
            {item.rotulo}
          </Link>
        );
      })}
    </>
  );
}
