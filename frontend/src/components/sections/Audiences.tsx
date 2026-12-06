import { Check } from "lucide-react";

import { Icon } from "@/components/ui/Icon";
import { NamedIcon } from "@/components/ui/NamedIcon";
import { LinkArrow } from "@/components/ui/LinkArrow";
import { SectionHeader } from "@/components/ui/SectionHeader";
import { INICIO } from "@/content/textos";

import styles from "./Audiences.module.css";

/** 03 / Para quem (08 §1.6). */
export function Audiences() {
  const t = INICIO.publicos;
  return (
    <section className="sec" aria-labelledby="publicos-titulo">
      <div className="wrap">
        <SectionHeader indice={t.indice} titulo={t.titulo} lead={t.lead} id="publicos-titulo" />
        <div className={styles.aud} data-reveal>
          {t.lista.map((p) => (
            <article key={p.titulo}>
              <NamedIcon nome={p.icone} size={24} />
              <h3>{p.titulo}</h3>
              <p>{p.texto}</p>
              <ul>
                {p.garantias.map((g) => (
                  <li key={g}>
                    <Icon as={Check} size={16} />
                    {g}
                  </li>
                ))}
              </ul>
              <div className={styles.link}>
                <LinkArrow href={p.link.href} pequeno>
                  {p.link.rotulo}
                </LinkArrow>
              </div>
            </article>
          ))}
        </div>
      </div>
    </section>
  );
}
