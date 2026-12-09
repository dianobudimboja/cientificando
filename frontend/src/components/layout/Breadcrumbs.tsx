import { ChevronRight } from "lucide-react";
import Link from "next/link";

import { Icon } from "@/components/ui/Icon";
import { ACESSIBILIDADE } from "@/content/textos";
import { JsonLd, migalhasJsonLd } from "@/lib/seo";

import styles from "./Breadcrumbs.module.css";

export type Migalha = { href: string; rotulo: string };

/** Migalhas (Início › … › página actual) com JSON-LD BreadcrumbList (02 §6). */
export function Breadcrumbs({ itens }: { itens: Migalha[] }) {
  const todas: Migalha[] = [{ href: "/", rotulo: "Início" }, ...itens];
  return (
    <nav className={styles.crumbs} aria-label={ACESSIBILIDADE.navMigalhas}>
      <ol>
        {todas.map((m, i) => {
          const ultima = i === todas.length - 1;
          return (
            <li key={m.href}>
              {i > 0 ? <Icon as={ChevronRight} size={16} /> : null}
              {ultima ? (
                <span aria-current="page">{m.rotulo}</span>
              ) : (
                <Link href={m.href}>{m.rotulo}</Link>
              )}
            </li>
          );
        })}
      </ol>
      <JsonLd dados={migalhasJsonLd(todas)} />
    </nav>
  );
}
