"use client";

import type { ReactNode } from "react";
import { useSyncExternalStore } from "react";

import styles from "./Pipeline.module.css";
import filtro from "./PortfolioFilter.module.css";

type Item = { slug: string; area: string; linha: ReactNode };
type Rotulos = { grupo: string; todas: string; vazio: string; um: string; varios: string };

const EVENTO = "cientificando:filtro";

function subscrever(aviso: () => void) {
  window.addEventListener("popstate", aviso);
  window.addEventListener(EVENTO, aviso);
  return () => {
    window.removeEventListener("popstate", aviso);
    window.removeEventListener(EVENTO, aviso);
  };
}
const lerArea = () => new URLSearchParams(window.location.search).get("area") ?? "";
const semArea = () => "";

/**
 * Filtros do portfólio por área, sem recarregar; o estado fica no URL (?area=).
 * O HTML estático mostra todos os projectos (sem JS continua tudo visível).
 */
export function PortfolioFilter({
  areas,
  itens,
  cabecalho,
  rotulos,
}: {
  areas: { slug: string; nome: string }[];
  itens: Item[];
  cabecalho: ReactNode;
  rotulos: Rotulos;
}) {
  const pedida = useSyncExternalStore(subscrever, lerArea, semArea);
  const area = areas.some((a) => a.slug === pedida) ? pedida : "";
  const visiveis = area ? itens.filter((i) => i.area === area) : itens;

  function escolher(slug: string) {
    const url = new URL(window.location.href);
    if (slug) url.searchParams.set("area", slug);
    else url.searchParams.delete("area");
    window.history.replaceState(window.history.state, "", url);
    window.dispatchEvent(new Event(EVENTO));
  }

  const opcoes = [{ slug: "", nome: rotulos.todas }, ...areas];
  return (
    <>
      <div className={filtro.barra}>
        <div className={filtro.chips} role="group" aria-label={rotulos.grupo}>
          {opcoes.map((o) => (
            <button
              key={o.slug || "todas"}
              type="button"
              aria-pressed={o.slug === area}
              onClick={() => escolher(o.slug)}
            >
              {o.nome}
            </button>
          ))}
        </div>
        <p className={filtro.contagem} aria-live="polite">
          {visiveis.length === 1 ? rotulos.um : `${visiveis.length} ${rotulos.varios}`}
        </p>
      </div>
      {visiveis.length ? (
        <div className={styles.pipe}>
          {cabecalho}
          <ul className={styles.lista}>
            {visiveis.map((i) => (
              <li key={i.slug}>{i.linha}</li>
            ))}
          </ul>
        </div>
      ) : (
        <p className={styles.vazio}>{rotulos.vazio}</p>
      )}
    </>
  );
}
