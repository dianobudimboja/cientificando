import Link from "next/link";

import { NamedIcon } from "@/components/ui/NamedIcon";
import type { Area } from "@/lib/api/tipos";

import styles from "./AreasRail.module.css";

/** Faixa das 6 áreas com página própria (08 §1.3). */
export function AreasRail({ areas }: { areas: Area[] }) {
  if (areas.length === 0) return null;
  return (
    <div className="wrap">
      <nav className={styles.rail} aria-label="Áreas de actuação">
        {areas.map((area) => (
          <Link key={area.slug} href={`/solucoes/${area.slug}/`}>
            <NamedIcon nome={area.icone} size={20} />
            {area.nome}
          </Link>
        ))}
      </nav>
    </div>
  );
}
