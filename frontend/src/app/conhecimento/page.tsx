import { ArrowUpRight, CirclePlay } from "lucide-react";
import type { Metadata } from "next";

import { SocialIcon } from "@/components/brand/SocialIcon";
import { ArticleList } from "@/components/conhecimento/ArticleList";
import { PageHero } from "@/components/layout/PageHero";
import { Icon } from "@/components/ui/Icon";
import { SectionIndex } from "@/components/ui/Kicker";
import { LinkArrow } from "@/components/ui/LinkArrow";
import { NamedIcon } from "@/components/ui/NamedIcon";
import { ACESSIBILIDADE, CONHECIMENTO } from "@/content/textos";
import {
  getArtigos,
  getCategorias,
  getInvestigacao,
  getOrganizacao,
  getVideos,
} from "@/lib/api/queries";
import { dataLonga } from "@/lib/format";
import { buildMetadata } from "@/lib/seo";

import styles from "./conhecimento.module.css";

export const metadata: Metadata = buildMetadata({
  title: CONHECIMENTO.titulo,
  description: CONHECIMENTO.descricao,
  path: "/conhecimento/",
});

export default async function Conhecimento() {
  const [organizacao, videos, artigos, categorias, investigacao] = await Promise.all([
    getOrganizacao(),
    getVideos(),
    getArtigos(),
    getCategorias(),
    getInvestigacao(),
  ]);
  const youtube = organizacao.canais.find((c) => c.tipo === "youtube");
  const t = CONHECIMENTO;
  const paginasArtigos = artigos ? Math.ceil(artigos.count / 12) : 0;

  return (
    <>
      <PageHero
        migalhas={[{ href: "/conhecimento/", rotulo: t.titulo }]}
        titulo={t.titulo}
        lead={t.lead}
      >
        <nav className={styles.indice} aria-label="Secções">
          <a href="#videos">{t.videos.indice}</a>
          <a href="#artigos">{t.artigos.indice}</a>
          <a href="#investigacao">{t.investigacao.indice}</a>
        </nav>
      </PageHero>

      <section className="sec" id="videos" aria-labelledby="videos-titulo">
        <div className={`wrap ${styles.dupla}`}>
          <div className={styles.topo}>
            <SectionIndex>{t.videos.indice}</SectionIndex>
            <h2 id="videos-titulo" className="h-m">
              {t.videos.titulo}
            </h2>
          </div>
          <div className={styles.videos}>
            {youtube ? (
              <article className={styles.canal}>
                <div className={styles.canalTopo}>
                  <span className={styles.badge}>
                    <Icon as={CirclePlay} size={16} />
                    {t.videos.canal}
                  </span>
                  <SocialIcon marca="youtube" size={22} />
                </div>
                <h3>{youtube.identificador || "YouTube"}</h3>
                <p>{t.videos.texto}</p>
                <LinkArrow href={youtube.url} externo>
                  {t.videos.verCanal}
                </LinkArrow>
              </article>
            ) : null}
            {videos.length ? (
              <div className={styles.listaVideos}>
                <h3>{t.videos.lista}</h3>
                <ul>
                  {videos.map((v) => (
                    <li key={v.url_youtube}>
                      <a href={v.url_youtube} target="_blank" rel="noopener noreferrer">
                        <span>{v.titulo}</span>
                        <span className="sr-only"> {ACESSIBILIDADE.externo}</span>
                        <Icon as={ArrowUpRight} size={16} />
                      </a>
                      <time dateTime={v.publicado_em}>{dataLonga(v.publicado_em)}</time>
                    </li>
                  ))}
                </ul>
              </div>
            ) : null}
          </div>
        </div>
      </section>

      <section className="sec mist" id="artigos" aria-labelledby="artigos-titulo">
        <div className="wrap">
          <div className={styles.topo}>
            <SectionIndex>{t.artigos.indice}</SectionIndex>
            <h2 id="artigos-titulo" className="h-m">
              {t.artigos.titulo}
            </h2>
          </div>
          <ArticleList
            artigos={artigos?.results ?? []}
            categorias={categorias}
            youtubeUrl={youtube?.url}
          />
          {paginasArtigos > 1 ? (
            <div className={styles.mais}>
              <LinkArrow href="/conhecimento/artigos/">{t.artigos.todos}</LinkArrow>
            </div>
          ) : null}
        </div>
      </section>

      <section className="sec" id="investigacao" aria-labelledby="investigacao-titulo">
        <div className={`wrap ${styles.dupla}`}>
          <div className={styles.topo}>
            <SectionIndex>{t.investigacao.indice}</SectionIndex>
            <h2 id="investigacao-titulo" className="h-m">
              {t.investigacao.titulo}
            </h2>
            <p className={styles.regra}>{t.investigacao.regra}</p>
          </div>
          {investigacao.length ? (
            <ul className={styles.investigacao}>
              {investigacao.map((a) => (
                <li key={a.nome}>
                  <NamedIcon nome={a.icone} size={24} />
                  <div>
                    <h3>{a.nome}</h3>
                    {a.descricao ? <p>{a.descricao}</p> : null}
                  </div>
                </li>
              ))}
            </ul>
          ) : (
            <p className={styles.vazio}>{t.investigacao.vazio}</p>
          )}
        </div>
      </section>
    </>
  );
}
