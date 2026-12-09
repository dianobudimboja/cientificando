import "@/styles/tokens.css";
import "@/styles/base.css";

import type { Metadata, Viewport } from "next";
import localFont from "next/font/local";
import type { ReactNode } from "react";

import { Footer } from "@/components/layout/Footer";
import { Header } from "@/components/layout/Header";
import { Reveal } from "@/components/layout/Reveal";
import { SkipLink } from "@/components/layout/SkipLink";
import { UtilityBar } from "@/components/layout/UtilityBar";
import { SITE } from "@/content/textos";
import { getAreas, getMapaDoSite, getOrganizacao, getProjectos } from "@/lib/api/queries";
import { JsonLd, SITE_URL, organizacaoJsonLd, websiteJsonLd } from "@/lib/seo";

const display = localFont({
  src: "../fonts/space-grotesk-var-latin.woff2",
  variable: "--font-display",
  weight: "400 700",
  display: "swap",
  fallback: ["Arial", "sans-serif"],
});

const corpo = localFont({
  src: "../fonts/inter-var-latin.woff2",
  variable: "--font-body",
  weight: "400 700",
  display: "swap",
  fallback: ["Arial", "sans-serif"],
});

export async function generateMetadata(): Promise<Metadata> {
  const organizacao = await getOrganizacao();
  return {
    metadataBase: new URL(SITE_URL),
    title: { default: SITE.tituloInicio, template: `%s — ${SITE.nome}` },
    description: SITE.descricaoInicio,
    applicationName: SITE.nome,
    formatDetection: { telephone: false },
    ...(organizacao.google_verificacao
      ? { verification: { google: organizacao.google_verificacao } }
      : {}),
  };
}

export const viewport: Viewport = {
  themeColor: "#0E1B33",
  width: "device-width",
  initialScale: 1,
};

export default async function RootLayout({ children }: { children: ReactNode }) {
  const [organizacao, areas, projectos, mapa] = await Promise.all([
    getOrganizacao(),
    getAreas(),
    getProjectos(),
    getMapaDoSite(),
  ]);
  const areasComPagina = areas.filter((a) => a.pagina_propria);
  return (
    <html lang="pt-PT" className={`${display.variable} ${corpo.variable}`}>
      <body>
        <SkipLink />
        <UtilityBar organizacao={organizacao} />
        <Header />
        <main id="conteudo" tabIndex={-1}>
          {children}
        </main>
        <Footer
          organizacao={organizacao}
          areas={areasComPagina}
          projectos={projectos.results}
          mapa={mapa}
        />
        <Reveal />
        <JsonLd dados={organizacaoJsonLd(organizacao)} />
        <JsonLd dados={websiteJsonLd()} />
      </body>
    </html>
  );
}
