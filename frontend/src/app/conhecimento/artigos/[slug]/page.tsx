import type { Metadata } from "next";
import Image from "next/image";
import Link from "next/link";
import { notFound } from "next/navigation";

import { ArticleCard } from "@/components/conhecimento/ArticleCard";
import { Markdown } from "@/components/conteudo/Markdown";
import { Breadcrumbs } from "@/components/layout/Breadcrumbs";
import { Kicker } from "@/components/ui/Kicker";
import { ACESSIBILIDADE, ARTIGO, CONHECIMENTO } from "@/content/textos";
import { getArtigo, getArtigos, getOrganizacao } from "@/lib/api/queries";
import type { ArtigoDetalhe } from "@/lib/api/tipos";
import { dataLonga } from "@/lib/format";
import { buildMetadata, JsonLd, urlAbsoluto } from "@/lib/seo";

import styles from "./artigo.module.css";

type Params = { params: Promise<{ slug: string }> };

export async function generateStaticParams() {
  const primeira = await getArtigos();
  return (primeira?.results ?? []).map((a) => ({ slug: a.slug }));
}

export async function generateMetadata({ params }: Params): Promise<Metadata> {
  const { slug } = await params;
  const artigo = await getArtigo(slug);
  if (!artigo) return {};
  return buildMetadata({
    title: artigo.titulo,
    description: artigo.seo_descricao || artigo.resumo,
    path: `/conhecimento/artigos/${artigo.slug}/`,
    tipo: "article",
  });
}

function artigoJsonLd(a: ArtigoDetalhe) {
  return {
    "@context": "https://schema.org",
    "@type": "Article",
    headline: a.titulo,
    description: a.resumo,
    url: urlAbsoluto(`/conhecimento/artigos/${a.slug}/`),
    inLanguage: "pt-PT",
    articleSection: a.categoria.nome,
    ...(a.publicado_em ? { datePublished: a.publicado_em } : {}),
    ...(a.capa ? { image: a.capa.url } : {}),
    ...(a.autor
      ? {
          author: {
            "@type": "Person",
            name: a.autor.nome,
            url: urlAbsoluto("/organizacao/equipa/"),
          },
        }
      : {}),
    publisher: { "@type": "Organization", name: "Cientificando", url: urlAbsoluto("/") },
  };
}

export default async function Artigo({ params }: Params) {
  const { slug } = await params;
  const [artigo, organizacao] = await Promise.all([getArtigo(slug), getOrganizacao()]);
  if (!artigo) notFound();
  const url = urlAbsoluto(`/conhecimento/artigos/${artigo.slug}/`);
  const texto = encodeURIComponent(artigo.titulo);
  const partilha = [
    {
      rotulo: ARTIGO.redes.linkedin,
      href: `https://www.linkedin.com/sharing/share-offsite/?url=${encodeURIComponent(url)}`,
    },
    {
      rotulo: ARTIGO.redes.x,
      href: `https://x.com/intent/post?url=${encodeURIComponent(url)}&text=${texto}`,
    },
    {
      rotulo: ARTIGO.redes.whatsapp,
      href: `https://wa.me/?text=${texto}%20${encodeURIComponent(url)}`,
    },
  ];
  const correcao = `mailto:${organizacao.email}?subject=${encodeURIComponent(`Correcção: ${artigo.titulo}`)}`;

  return (
    <>
      <article className={styles.artigo}>
        <header className={`${styles.cabecalho} mist gridbg`}>
          <div className={`wrap ${styles.cabecalhoIn}`}>
            <Breadcrumbs
              itens={[
                { href: "/conhecimento/", rotulo: CONHECIMENTO.titulo },
                { href: `/conhecimento/artigos/${artigo.slug}/`, rotulo: artigo.titulo },
              ]}
            />
            <Kicker>{artigo.categoria.nome}</Kicker>
            <h1 className="h-l">{artigo.titulo}</h1>
            {artigo.resumo ? <p className="lead">{artigo.resumo}</p> : null}
            <p className={styles.meta}>
              {artigo.autor ? (
                <>
                  {ARTIGO.por} <Link href="/organizacao/equipa/">{artigo.autor.nome}</Link>
                  {" · "}
                </>
              ) : null}
              {artigo.publicado_em ? (
                <>
                  <time dateTime={artigo.publicado_em}>{dataLonga(artigo.publicado_em)}</time>
                  {" · "}
                </>
              ) : null}
              {ARTIGO.leitura(artigo.tempo_leitura)}
            </p>
          </div>
        </header>
        <div className={`wrap ${styles.corpo}`}>
          {artigo.capa ? (
            <figure className={styles.capa}>
              <Image
                src={artigo.capa.url}
                alt={artigo.capa.alt}
                width={artigo.capa.largura}
                height={artigo.capa.altura}
                sizes="(min-width: 900px) 760px, 100vw"
                priority
              />
            </figure>
          ) : null}
          <Markdown texto={artigo.corpo} modo="artigo" />
          <footer className={styles.rodape}>
            <p>
              {ARTIGO.correccao} <a href={correcao}>{ARTIGO.escreva}</a>
            </p>
            <div className={styles.partilha}>
              <span>{ARTIGO.partilhar}:</span>
              {partilha.map((p) => (
                <a key={p.rotulo} href={p.href} target="_blank" rel="noopener noreferrer">
                  {p.rotulo}
                  <span className="sr-only"> {ACESSIBILIDADE.externo}</span>
                </a>
              ))}
              <a href={`mailto:?subject=${texto}&body=${encodeURIComponent(url)}`}>
                {ARTIGO.redes.email}
              </a>
            </div>
          </footer>
        </div>
      </article>
      {artigo.relacionados.length ? (
        <section className="sec mist" aria-labelledby="relacionados">
          <div className="wrap">
            <h2 id="relacionados" className={`h-m ${styles.relTitulo}`}>
              {ARTIGO.relacionados}
            </h2>
            <div className={styles.relacionados}>
              {artigo.relacionados.slice(0, 2).map((a) => (
                <ArticleCard key={a.slug} artigo={a} />
              ))}
            </div>
          </div>
        </section>
      ) : null}
      <JsonLd dados={artigoJsonLd(artigo)} />
    </>
  );
}
