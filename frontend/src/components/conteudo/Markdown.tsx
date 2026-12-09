import type { ReactNode } from "react";
import type { Components } from "react-markdown";
import ReactMarkdown from "react-markdown";
import rehypeSanitize from "rehype-sanitize";
import remarkGfm from "remark-gfm";

import { ACESSIBILIDADE } from "@/content/textos";

import styles from "./Markdown.module.css";

type Props = {
  texto: string;
  /**
   * "bloco": texto dentro de uma secção que já tem h2 (títulos descem para h3/h4).
   * "artigo": corpo de artigo, com h2 e h3 próprios e medida de 68ch.
   */
  modo?: "bloco" | "artigo";
  className?: string;
};

function ligacao({ href = "", children }: { href?: string; children?: ReactNode }) {
  const externo = /^https?:\/\//.test(href);
  if (!externo) return <a href={href}>{children}</a>;
  return (
    <a href={href} target="_blank" rel="noopener noreferrer">
      {children}
      <span className="sr-only"> {ACESSIBILIDADE.externo}</span>
    </a>
  );
}

const BLOCO: Components = {
  h1: ({ children }) => <h3>{children}</h3>,
  h2: ({ children }) => <h3>{children}</h3>,
  h3: ({ children }) => <h4>{children}</h4>,
  a: ligacao,
};

const ARTIGO: Components = {
  h1: ({ children }) => <h2>{children}</h2>,
  a: ligacao,
  table: ({ children }) => (
    <div className={styles.tabela} role="region" aria-label="Tabela" tabIndex={0}>
      <table>{children}</table>
    </div>
  ),
};

/**
 * Markdown vindo do CMS, sanitizado (rehype-sanitize, sem HTML arbitrário).
 * Só corre no servidor: o parser não entra no bundle do cliente.
 */
export function Markdown({ texto, modo = "bloco", className }: Props) {
  if (!texto.trim()) return null;
  return (
    <div
      className={[styles.md, modo === "artigo" ? styles.artigo : "", className]
        .filter(Boolean)
        .join(" ")}
    >
      <ReactMarkdown
        remarkPlugins={[remarkGfm]}
        rehypePlugins={[rehypeSanitize]}
        components={modo === "artigo" ? ARTIGO : BLOCO}
      >
        {texto}
      </ReactMarkdown>
    </div>
  );
}
