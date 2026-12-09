import { ArrowRight, ArrowUpRight, BookOpen, CirclePlay, FlaskConical } from "lucide-react";
import Link from "next/link";

import { ArticleCard } from "@/components/conhecimento/ArticleCard";
import { SocialIcon } from "@/components/brand/SocialIcon";
import { Icon } from "@/components/ui/Icon";
import { SectionHeader } from "@/components/ui/SectionHeader";
import { Tags } from "@/components/ui/Tag";
import { ACESSIBILIDADE, INICIO } from "@/content/textos";
import type { AreaInvestigacao, ArtigoResumo, Canal } from "@/lib/api/tipos";

import styles from "./KnowledgePreview.module.css";

type Props = {
  youtube: Canal | undefined;
  investigacao: AreaInvestigacao[];
  artigos: ArtigoResumo[];
};

/**
 * 05 / Conhecimento (08 §1.8): cartão do canal YouTube confirmado, investigação (só se existir)
 * e os 3 artigos mais recentes (só se houver). Sem dados, a secção não aparece.
 */
export function KnowledgePreview({ youtube, investigacao, artigos }: Props) {
  const t = INICIO.conhecimento;
  const temInvestigacao = investigacao.length > 0 || artigos.length > 0;
  if (!youtube && !temInvestigacao) return null;
  return (
    <section className="sec" aria-labelledby="conhecimento-titulo">
      <div className="wrap">
        <SectionHeader indice={t.indice} titulo={t.titulo} lead={t.lead} id="conhecimento-titulo" />
        <div className={styles.know} data-reveal>
          {youtube ? (
            <article className={styles.kcard}>
              <div className={styles.topo}>
                <span className={styles.badge}>
                  <Icon as={CirclePlay} size={16} />
                  {t.video.etiqueta}
                </span>
                <SocialIcon marca="youtube" size={22} />
              </div>
              <h3>
                <a href={youtube.url} target="_blank" rel="noopener noreferrer">
                  Canal {youtube.identificador || "YouTube"}
                  <span className="sr-only"> {ACESSIBILIDADE.externo}</span>
                </a>
              </h3>
              <p>{t.video.texto}</p>
              <span className={styles.falso} aria-hidden="true">
                {t.video.link}
                <Icon as={ArrowUpRight} size={16} />
              </span>
            </article>
          ) : null}
          {temInvestigacao ? (
            <article className={styles.kcard}>
              <div className={styles.topo}>
                <span className={styles.badge}>
                  <Icon as={FlaskConical} size={16} />
                  {t.investigacao.etiqueta}
                </span>
                <Icon as={BookOpen} size={24} />
              </div>
              <h3>
                <Link href="/conhecimento/#investigacao">{t.investigacao.titulo}</Link>
              </h3>
              <p>{t.investigacao.texto}</p>
              <Tags itens={investigacao.map((a) => a.nome)} suave />
              <span className={styles.falso} aria-hidden="true">
                Explorar
                <Icon as={ArrowRight} size={16} />
              </span>
            </article>
          ) : null}
        </div>
        {artigos.length > 0 ? (
          <div className={styles.artigos}>
            <h3>{t.artigos}</h3>
            <div className={styles.know}>
              {artigos.slice(0, 3).map((a) => (
                <ArticleCard key={a.slug} artigo={a} nivel="h4" />
              ))}
            </div>
          </div>
        ) : null}
      </div>
    </section>
  );
}
