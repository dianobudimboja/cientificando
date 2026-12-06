import { CircleDot } from "lucide-react";
import type { ReactNode } from "react";

import { Icon } from "@/components/ui/Icon";
import { FASES } from "@/content/textos";
import type { EscalaFase, ProjectoResumo } from "@/lib/api/tipos";

import styles from "./Pipeline.module.css";
import { ProjectRow } from "./ProjectRow";

type Props = {
  projectos: ProjectoResumo[];
  escala: EscalaFase[];
  vazio: string;
  comData?: boolean;
  /** Conteúdo à direita na legenda (ex.: link para o portfólio). */
  accao?: ReactNode;
  tituloNivel?: "h2" | "h3";
};

/** Cabeçalho das colunas do pipeline (≥ 1000 px). */
export function CabecalhoPipeline({ escala }: { escala: EscalaFase[] }) {
  return (
    <div className={styles.head} aria-hidden="true">
      <span>Projecto</span>
      <span>Área</span>
      <span className={styles.fases}>
        {escala.map((f) => (
          <span key={f.valor}>{f.rotulo}</span>
        ))}
      </span>
      <span />
    </div>
  );
}

/** Legenda: fase actual e escala oficial. */
export function LegendaPipeline({ escala, accao }: { escala: EscalaFase[]; accao?: ReactNode }) {
  return (
    <div className={styles.legenda}>
      <span>
        <Icon as={CircleDot} size={16} />
        {FASES.legenda}
      </span>
      <span>
        {FASES.escala}:{" "}
        {escala
          .map((f) => (f.rotulo === f.rotulo.toUpperCase() ? f.rotulo : f.rotulo.toLowerCase()))
          .join(" → ")}
      </span>
      {accao}
    </div>
  );
}

/** Pipeline de fases (assinatura visual do portfólio). */
export function PortfolioPipeline({
  projectos,
  escala,
  vazio,
  comData = false,
  accao,
  tituloNivel = "h3",
}: Props) {
  if (projectos.length === 0) {
    return <p className={styles.vazio}>{vazio}</p>;
  }
  return (
    <>
      <div className={styles.pipe}>
        <CabecalhoPipeline escala={escala} />
        <ul className={styles.lista}>
          {projectos.map((p) => (
            <li key={p.slug}>
              <ProjectRow projecto={p} escala={escala} comData={comData} nivel={tituloNivel} />
            </li>
          ))}
        </ul>
      </div>
      <LegendaPipeline escala={escala} accao={accao} />
    </>
  );
}
