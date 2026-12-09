import { Check } from "lucide-react";

import { Icon } from "@/components/ui/Icon";
import { LinkArrow } from "@/components/ui/LinkArrow";
import { PROJECTO } from "@/content/textos";
import type { Marco } from "@/lib/api/tipos";
import { dataLonga, mesAno } from "@/lib/format";

import styles from "./Milestones.module.css";

/** Lista temporal: concluído com check verde e data; previsto com círculo e "Previsto". */
export function Milestones({ marcos }: { marcos: Marco[] }) {
  return (
    <ol className={styles.mls}>
      {marcos.map((m) => {
        const concluido = m.estado === "concluido";
        return (
          <li key={`${m.titulo}-${m.data ?? ""}`} className={concluido ? styles.done : styles.next}>
            <span className={styles.marca} aria-hidden="true">
              {concluido ? <Icon as={Check} size={16} /> : null}
            </span>
            <b>{m.titulo}</b>
            <span className={styles.meta}>
              {concluido ? PROJECTO.marcos.concluido : PROJECTO.marcos.previsto}
              {m.data ? (
                <>
                  {" · "}
                  <time dateTime={m.data}>{concluido ? dataLonga(m.data) : mesAno(m.data)}</time>
                </>
              ) : null}
            </span>
            {m.evidencia_url ? (
              <LinkArrow href={m.evidencia_url} externo pequeno>
                {PROJECTO.marcos.evidencia}
              </LinkArrow>
            ) : null}
          </li>
        );
      })}
    </ol>
  );
}
