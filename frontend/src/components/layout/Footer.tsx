import { ArrowUpRight, Mail } from "lucide-react";
import Link from "next/link";

import { Logo } from "@/components/brand/Logo";
import { NOME_DA_REDE, SocialIcon, temIconeDeMarca } from "@/components/brand/SocialIcon";
import { Icon } from "@/components/ui/Icon";
import { ACESSIBILIDADE, RODAPE, SITE } from "@/content/textos";
import type { Area, MapaDoSite, Organizacao, ProjectoResumo } from "@/lib/api/tipos";

import styles from "./Footer.module.css";

type Props = {
  organizacao: Organizacao;
  areas: Area[];
  projectos: ProjectoResumo[];
  mapa: MapaDoSite;
};

/** Rodapé (08 §14): marca, Soluções, Portfólio, Organização, Conhecimento, legais e redes confirmadas. */
export function Footer({ organizacao, areas, projectos, mapa }: Props) {
  const legais = new Set(mapa.paginas_legais.map((p) => p.slug));
  const ano = new Date().getFullYear();
  return (
    <footer className={styles.ftr}>
      <div className="wrap">
        <div className={styles.top}>
          <div className={styles.marca}>
            <Logo negativo />
            <p>{SITE.declaracaoCurta}</p>
            <p className={styles.sig}>{organizacao.assinaturas.proposito}</p>
            <div className={styles.social}>
              {organizacao.canais.map((canal) => {
                const nome = NOME_DA_REDE[canal.tipo] ?? canal.tipo;
                const rotulo = canal.identificador ? `${nome} ${canal.identificador}` : nome;
                return (
                  <a
                    key={canal.tipo}
                    href={canal.url}
                    target="_blank"
                    rel="noopener noreferrer me"
                    aria-label={`${rotulo} ${ACESSIBILIDADE.externo}`}
                  >
                    {temIconeDeMarca(canal.tipo) ? (
                      <SocialIcon marca={canal.tipo} />
                    ) : (
                      <>
                        {nome}
                        <Icon as={ArrowUpRight} size={16} />
                      </>
                    )}
                  </a>
                );
              })}
              <a href={`mailto:${organizacao.email}`} aria-label={`E-mail: ${organizacao.email}`}>
                <Icon as={Mail} size={16} />
              </a>
            </div>
          </div>
          <div className={styles.cols}>
            <nav aria-labelledby="rodape-solucoes">
              <h2 id="rodape-solucoes">{RODAPE.colunas.solucoes}</h2>
              <ul>
                {areas.map((area) => (
                  <li key={area.slug}>
                    <Link href={`/solucoes/${area.slug}/`}>{area.nome}</Link>
                  </li>
                ))}
              </ul>
            </nav>
            <nav aria-labelledby="rodape-portfolio">
              <h2 id="rodape-portfolio">Portfólio</h2>
              <ul>
                {projectos.slice(0, 3).map((p) => (
                  <li key={p.slug}>
                    <Link href={`/portfolio/${p.slug}/`}>{p.nome}</Link>
                  </li>
                ))}
                <li>
                  <Link href="/portfolio/">Todos os projectos</Link>
                </li>
              </ul>
            </nav>
            <nav aria-labelledby="rodape-organizacao">
              <h2 id="rodape-organizacao">{RODAPE.colunas.organizacao}</h2>
              <ul>
                {RODAPE.organizacao.map((l) => (
                  <li key={l.href}>
                    <Link href={l.href}>{l.rotulo}</Link>
                  </li>
                ))}
              </ul>
            </nav>
            <nav aria-labelledby="rodape-conhecimento">
              <h2 id="rodape-conhecimento">{RODAPE.colunas.conhecimento}</h2>
              <ul>
                {RODAPE.conhecimento.map((l) => (
                  <li key={l.href}>
                    <Link href={l.href}>{l.rotulo}</Link>
                  </li>
                ))}
              </ul>
            </nav>
          </div>
        </div>
        <div className={styles.base}>
          <span>
            © {ano} {SITE.nome} · {organizacao.localizacao}
          </span>
          {legais.size > 0 ? (
            <nav aria-label={ACESSIBILIDADE.navLegal}>
              {legais.has("privacidade") ? (
                <Link href="/privacidade/">{RODAPE.privacidade}</Link>
              ) : null}
              {legais.has("termos") ? <Link href="/termos/">{RODAPE.termos}</Link> : null}
            </nav>
          ) : null}
        </div>
      </div>
    </footer>
  );
}
