import Link from "next/link";

import { LinkArrow } from "@/components/ui/LinkArrow";
import { CONHECIMENTO } from "@/content/textos";
import type { ArtigoResumo, Categoria } from "@/lib/api/tipos";

import { ArticleCard } from "./ArticleCard";
import styles from "./ArticleList.module.css";

type Props = {
  artigos: ArtigoResumo[];
  categorias: Categoria[];
  /** Categoria activa (slug) ou "" para todas. */
  activa?: string;
  pagina?: number;
  totalPaginas?: number;
  youtubeUrl?: string;
  nivel?: "h2" | "h3";
};

function urlLista(categoria: string, pagina = 1) {
  const q = new URLSearchParams();
  if (categoria) q.set("categoria", categoria);
  if (pagina > 1) q.set("pagina", String(pagina));
  const s = q.toString();
  return `/conhecimento/artigos/${s ? `?${s}` : ""}`;
}

/** Grelha de artigos com filtro por categoria (links) e paginação; estado vazio honesto. */
export function ArticleList({
  artigos,
  categorias,
  activa = "",
  pagina = 1,
  totalPaginas = 1,
  youtubeUrl,
  nivel = "h3",
}: Props) {
  const t = CONHECIMENTO.artigos;
  if (artigos.length === 0 && !activa) {
    return (
      <div className={styles.vazio}>
        <p>{t.vazio}</p>
        {youtubeUrl ? (
          <LinkArrow href={youtubeUrl} externo>
            {t.vazioYoutube}
          </LinkArrow>
        ) : null}
      </div>
    );
  }
  return (
    <div className={styles.lista}>
      {categorias.length > 1 ? (
        <nav className={styles.cats} aria-label={t.categorias}>
          {[{ slug: "", nome: t.todas }, ...categorias].map((c) => (
            <Link
              key={c.slug || "todas"}
              href={urlLista(c.slug)}
              aria-current={c.slug === activa ? "page" : undefined}
            >
              {c.nome}
            </Link>
          ))}
        </nav>
      ) : null}
      <div className={styles.grelha}>
        {artigos.map((a) => (
          <ArticleCard key={a.slug} artigo={a} nivel={nivel} />
        ))}
      </div>
      {totalPaginas > 1 ? (
        <nav className={styles.paginacao} aria-label={t.paginacao}>
          {pagina > 1 ? (
            <Link href={urlLista(activa, pagina - 1)} rel="prev">
              {t.anterior}
            </Link>
          ) : (
            <span />
          )}
          <span aria-current="page">{t.pagina(pagina, totalPaginas)}</span>
          {pagina < totalPaginas ? (
            <Link href={urlLista(activa, pagina + 1)} rel="next">
              {t.seguinte}
            </Link>
          ) : (
            <span />
          )}
        </nav>
      ) : null}
    </div>
  );
}
