import type { Metadata } from "next";
import { createElement } from "react";

import { SITE } from "@/content/textos";

import type { Organizacao } from "./api/tipos";

export const SITE_URL = (process.env.SITE_URL ?? "https://cientificando.vercel.app").replace(
  /\/$/,
  "",
);

/** URL absoluto com barra final (trailingSlash: true). */
export function urlAbsoluto(caminho: string): string {
  const [base = "", ancora] = caminho.split("#");
  const comBarra = base.endsWith("/") ? base : `${base}/`;
  return `${SITE_URL}${comBarra}${ancora ? `#${ancora}` : ""}`;
}

type Opcoes = {
  /** Título da página (sem sufixo). Na home usa-se o título completo. */
  title?: string;
  description: string;
  path: string;
  image?: string;
  noindex?: boolean;
  tipo?: "website" | "article";
};

/** Metadata por página: título "<Página> — Cientificando", canonical, Open Graph e Twitter (02 §6). */
export function buildMetadata({
  title,
  description,
  path,
  image,
  noindex = false,
  tipo = "website",
}: Opcoes): Metadata {
  const tituloCompleto = title ? `${title} — ${SITE.nome}` : SITE.tituloInicio;
  const url = urlAbsoluto(path);
  return {
    title: { absolute: tituloCompleto },
    description,
    alternates: { canonical: url },
    openGraph: {
      type: tipo,
      locale: "pt_PT",
      siteName: SITE.nome,
      title: tituloCompleto,
      description,
      url,
      ...(image ? { images: [{ url: image, width: 1200, height: 630 }] } : {}),
    },
    twitter: { card: "summary_large_image", title: tituloCompleto, description },
    ...(noindex ? { robots: { index: false, follow: true } } : {}),
  };
}

type Json = Record<string, unknown>;

/** <script type="application/ld+json"> com escape de "<" (evita fechar o script). */
export function JsonLd({ dados }: { dados: Json }) {
  return createElement("script", {
    type: "application/ld+json",
    dangerouslySetInnerHTML: { __html: JSON.stringify(dados).replace(/</g, "\u003c") },
  });
}

export function organizacaoJsonLd(org: Organizacao): Json {
  return {
    "@context": "https://schema.org",
    "@type": "Organization",
    name: org.nome,
    url: urlAbsoluto("/"),
    logo: `${SITE_URL}/brand/vertical-cor.svg`,
    email: org.email,
    description: org.declaracao_identidade,
    address: { "@type": "PostalAddress", addressLocality: "Luanda", addressCountry: "AO" },
    sameAs: org.canais.map((c) => c.url),
  };
}

export function websiteJsonLd(): Json {
  return {
    "@context": "https://schema.org",
    "@type": "WebSite",
    name: SITE.nome,
    url: urlAbsoluto("/"),
    inLanguage: "pt-PT",
  };
}

export function migalhasJsonLd(itens: { href: string; rotulo: string }[]): Json {
  return {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    itemListElement: itens.map((m, i) => ({
      "@type": "ListItem",
      position: i + 1,
      name: m.rotulo,
      item: urlAbsoluto(m.href),
    })),
  };
}
