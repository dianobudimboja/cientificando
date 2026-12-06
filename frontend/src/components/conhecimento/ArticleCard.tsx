import Link from "next/link";

import type { ArtigoResumo } from "@/lib/api/tipos";
import { dataLonga } from "@/lib/format";

import styles from "./ArticleCard.module.css";

export function ArticleCard({
  artigo,
  nivel = "h3",
}: {
  artigo: ArtigoResumo;
  nivel?: "h2" | "h3" | "h4";
}) {
  const Titulo = nivel;
  return (
    <article className={styles.card}>
      <span className={styles.cat}>{artigo.categoria.nome}</span>
      <Titulo className={styles.titulo}>
        <Link href={`/conhecimento/artigos/${artigo.slug}/`}>{artigo.titulo}</Link>
      </Titulo>
      <p>{artigo.resumo}</p>
      <p className={styles.meta}>
        {artigo.publicado_em ? (
          <time dateTime={artigo.publicado_em}>{dataLonga(artigo.publicado_em)}</time>
        ) : null}
        {artigo.publicado_em ? " · " : null}
        {artigo.tempo_leitura} min de leitura
      </p>
    </article>
  );
}
