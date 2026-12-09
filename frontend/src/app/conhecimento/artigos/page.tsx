import type { Metadata } from "next";
import { notFound } from "next/navigation";

import { ArticleList } from "@/components/conhecimento/ArticleList";
import { PageHero } from "@/components/layout/PageHero";
import { CONHECIMENTO } from "@/content/textos";
import { getArtigos, getCategorias, getOrganizacao } from "@/lib/api/queries";
import { buildMetadata } from "@/lib/seo";

type Props = {
  searchParams: Promise<{ categoria?: string | string[]; pagina?: string | string[] }>;
};

const primeiro = (v: string | string[] | undefined) => (Array.isArray(v) ? v[0] : v) ?? "";

export const metadata: Metadata = buildMetadata({
  title: `${CONHECIMENTO.artigos.indice} — ${CONHECIMENTO.titulo}`,
  description: CONHECIMENTO.artigos.descricao,
  path: "/conhecimento/artigos/",
});

/** Lista completa de artigos: filtro por categoria e paginação no URL (?categoria=, ?pagina=). */
export default async function Artigos({ searchParams }: Props) {
  const q = await searchParams;
  const pagina = Math.max(1, Number.parseInt(primeiro(q.pagina), 10) || 1);
  const [categorias, organizacao] = await Promise.all([getCategorias(), getOrganizacao()]);
  const pedida = primeiro(q.categoria);
  const categoria = categorias.some((c) => c.slug === pedida) ? pedida : "";
  const artigos = await getArtigos({
    ...(categoria ? { categoria } : {}),
    ...(pagina > 1 ? { page: pagina } : {}),
  });
  if (!artigos) notFound();
  const youtube = organizacao.canais.find((c) => c.tipo === "youtube");

  return (
    <>
      <PageHero
        migalhas={[
          { href: "/conhecimento/", rotulo: CONHECIMENTO.titulo },
          { href: "/conhecimento/artigos/", rotulo: CONHECIMENTO.artigos.indice },
        ]}
        titulo={CONHECIMENTO.artigos.indice}
        lead={CONHECIMENTO.artigos.titulo}
        tamanho="l"
      />
      <section className="sec" aria-label={CONHECIMENTO.artigos.indice}>
        <div className="wrap">
          <ArticleList
            artigos={artigos.results}
            categorias={categorias}
            activa={categoria}
            pagina={pagina}
            totalPaginas={Math.max(1, Math.ceil(artigos.count / 12))}
            youtubeUrl={youtube?.url}
            nivel="h2"
          />
        </div>
      </section>
    </>
  );
}
