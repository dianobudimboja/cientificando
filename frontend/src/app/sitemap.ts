import type { MetadataRoute } from "next";

import { getMapaDoSite } from "@/lib/api/queries";
import { urlAbsoluto } from "@/lib/seo";

const FIXAS = [
  "/",
  "/solucoes/",
  "/portfolio/",
  "/conhecimento/",
  "/conhecimento/artigos/",
  "/organizacao/",
  "/organizacao/equipa/",
  "/organizacao/colaborar/",
  "/contacto/",
];

/** Sitemap a partir do mapa do site da API (só conteúdo publicado). */
export default async function sitemap(): Promise<MetadataRoute.Sitemap> {
  const mapa = await getMapaDoSite();
  const entrada = (caminho: string, data?: string) => ({
    url: urlAbsoluto(caminho),
    ...(data ? { lastModified: data } : {}),
  });
  return [
    ...FIXAS.map((c) => entrada(c)),
    ...mapa.areas.map((a) => entrada(`/solucoes/${a.slug}/`, a.actualizado_em)),
    ...mapa.projectos.map((p) => entrada(`/portfolio/${p.slug}/`, p.actualizado_em)),
    ...mapa.artigos.map((a) => entrada(`/conhecimento/artigos/${a.slug}/`, a.actualizado_em)),
    ...mapa.paginas_legais.map((p) => entrada(`/${p.slug}/`, p.actualizado_em)),
  ];
}
