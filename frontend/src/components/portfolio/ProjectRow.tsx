import { ArrowUpRight, Award } from "lucide-react";
import Link from "next/link";

import { Icon } from "@/components/ui/Icon";
import { NamedIcon } from "@/components/ui/NamedIcon";
import { FASES } from "@/content/textos";
import type { EscalaFase, ProjectoResumo } from "@/lib/api/tipos";
import { mesAno } from "@/lib/format";

import { PhaseTracker } from "./PhaseTracker";
import styles from "./Pipeline.module.css";

type Props = {
  projecto: ProjectoResumo;
  escala: EscalaFase[];
  /** No portfólio completo mostra-se a data da última actualização da fase. */
  comData?: boolean;
  nivel?: "h3" | "h2";
};

/** Linha do pipeline: nome, área, rastreador de 7 posições e link (07 §4). */
export function ProjectRow({ projecto, escala, comData = false, nivel = "h3" }: Props) {
  const Titulo = nivel;
  const destaque = projecto.participacao_destaque;
  return (
    <article className={styles.row}>
      <div className={styles.nome}>
        <Titulo style={{ font: "inherit", margin: 0 }}>
          <Link href={`/portfolio/${projecto.slug}/`}>{projecto.nome}</Link>
        </Titulo>
        <span>{projecto.etiqueta || projecto.tipo_rotulo}</span>
        {destaque ? (
          <span className={styles.nota}>
            <Icon as={Award} size={16} />
            {destaque.papel_rotulo} · {destaque.programa}
          </span>
        ) : null}
      </div>
      <div className={styles.area}>
        <NamedIcon nome={projecto.area.icone} size={20} />
        {projecto.area.nome}
      </div>
      <div>
        <PhaseTracker
          escala={escala}
          posicao={projecto.fase_posicao}
          faseRotulo={projecto.fase_rotulo}
        />
        {comData && projecto.fase_actualizada_em ? (
          <p className={styles.data}>
            {FASES.actualizado} {mesAno(projecto.fase_actualizada_em)}
          </p>
        ) : null}
      </div>
      <span className={styles.go} aria-hidden="true">
        <Icon as={ArrowUpRight} size={16} />
      </span>
    </article>
  );
}
