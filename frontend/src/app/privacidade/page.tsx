import type { Metadata } from "next";
import { notFound } from "next/navigation";

import { LegalPage } from "@/components/legal/LegalPage";
import { getPaginaLegal } from "@/lib/api/queries";
import { buildMetadata } from "@/lib/seo";

export async function generateMetadata(): Promise<Metadata> {
  const pagina = await getPaginaLegal("privacidade");
  if (!pagina) return { robots: { index: false } };
  return buildMetadata({
    title: pagina.titulo,
    description: `${pagina.titulo} da Cientificando, organização tecnológica angolana, sediada em Luanda.`,
    path: "/privacidade/",
  });
}

/** Só existe quando a página está publicada; até lá, 404 (08 §12). */
export default async function Pagina() {
  const pagina = await getPaginaLegal("privacidade");
  if (!pagina) notFound();
  return <LegalPage pagina={pagina} />;
}
