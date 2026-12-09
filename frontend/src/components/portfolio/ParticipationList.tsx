import Link from "next/link";

import { Badge } from "@/components/ui/Tag";
import { LinkArrow } from "@/components/ui/LinkArrow";
import { ACESSIBILIDADE, PROJECTO } from "@/content/textos";
import type { Participacao } from "@/lib/api/tipos";
import { mesAno } from "@/lib/format";

import styles from "./ParticipationList.module.css";

type Props = {
  participacoes: Participacao[];
  /** Na Organização mostra-se o projecto associado. */
  comProjecto?: boolean;
  nivel?: "h3" | "h4";
};

/** Participações publicadas: papel (Badge), programa, edição e evidência (08 §5 e §8). */
export function ParticipationList({ participacoes, comProjecto = false, nivel = "h3" }: Props) {
  const Titulo = nivel;
  return (
    <ul className={styles.lista}>
      {participacoes.map((p) => {
        const detalhes = [
          p.organizador,
          p.edicao ? `${PROJECTO.participacoes.edicao} ${p.edicao}` : "",
          p.categoria,
        ].filter(Boolean);
        return (
          <li key={p.chave} className={styles.item}>
            <div className={styles.topo}>
              <Badge tom={p.papel === "vencedor" || p.papel === "finalista" ? "ok" : "azul"}>
                {p.papel_rotulo}
              </Badge>
              {p.data ? (
                <time className={styles.data} dateTime={p.data}>
                  {mesAno(p.data)}
                </time>
              ) : null}
            </div>
            <Titulo className={styles.programa}>
              {p.programa_url ? (
                <a href={p.programa_url} target="_blank" rel="noopener noreferrer">
                  {p.programa}
                  <span className="sr-only"> {ACESSIBILIDADE.externo}</span>
                </a>
              ) : (
                p.programa
              )}
            </Titulo>
            {detalhes.length ? <p className={styles.detalhes}>{detalhes.join(" · ")}</p> : null}
            {comProjecto && p.projecto ? (
              <p className={styles.detalhes}>
                <Link href={`/portfolio/${p.projecto.slug}/`}>{p.projecto.nome}</Link>
              </p>
            ) : null}
            {p.nota ? <p className={styles.nota}>{p.nota}</p> : null}
            {p.evidencia_url ? (
              <LinkArrow href={p.evidencia_url} externo pequeno>
                {PROJECTO.participacoes.evidencia}
              </LinkArrow>
            ) : null}
          </li>
        );
      })}
    </ul>
  );
}
