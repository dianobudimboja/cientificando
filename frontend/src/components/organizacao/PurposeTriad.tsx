import { Check, Crosshair, Route, Telescope } from "lucide-react";
import type { LucideIcon } from "lucide-react";

import { Icon } from "@/components/ui/Icon";
import { ORGANIZACAO } from "@/content/textos";
import type { Organizacao } from "@/lib/api/tipos";

import styles from "./Organizacao.module.css";

/** Propósito · Visão · Missão, com a lista "Na prática" na Missão (08 §8). */
export function PurposeTriad({ organizacao }: { organizacao: Organizacao }) {
  const t = ORGANIZACAO.direccao;
  const itens: { icone: LucideIcon; titulo: string; texto: string; lista?: readonly string[] }[] = [
    { icone: Crosshair, titulo: t.proposito, texto: organizacao.proposito },
    { icone: Telescope, titulo: t.visao, texto: organizacao.visao },
    {
      icone: Route,
      titulo: t.missao,
      texto: organizacao.missao,
      lista: organizacao.missao_na_pratica,
    },
  ];
  return (
    <div className={styles.pvm}>
      {itens
        .filter((i) => i.texto)
        .map((i) => (
          <article key={i.titulo}>
            <Icon as={i.icone} size={24} />
            <h3>{i.titulo}</h3>
            <p>{i.texto}</p>
            {i.lista?.length ? (
              <div className={styles.pratica}>
                <h4>{t.naPratica}</h4>
                <ul>
                  {i.lista.map((l) => (
                    <li key={l}>
                      <Icon as={Check} size={16} />
                      {l}
                    </li>
                  ))}
                </ul>
              </div>
            ) : null}
          </article>
        ))}
    </div>
  );
}
