import { Markdown } from "@/components/conteudo/Markdown";
import { PageHero } from "@/components/layout/PageHero";
import { LEGAL } from "@/content/textos";
import type { PaginaLegal } from "@/lib/api/tipos";
import { dataLonga } from "@/lib/format";

/** Página legal vinda do CMS (Markdown). Só existe quando publicada (validada por jurista). */
export function LegalPage({ pagina }: { pagina: PaginaLegal }) {
  return (
    <>
      <PageHero
        migalhas={[{ href: `/${pagina.slug}/`, rotulo: pagina.titulo }]}
        titulo={pagina.titulo}
        tamanho="l"
      >
        <p className="muted">
          {LEGAL.actualizada}{" "}
          <time dateTime={pagina.actualizada_em}>{dataLonga(pagina.actualizada_em)}</time>
        </p>
      </PageHero>
      <section className="sec">
        <div className="wrap">
          <Markdown texto={pagina.conteudo} modo="artigo" />
        </div>
      </section>
    </>
  );
}
