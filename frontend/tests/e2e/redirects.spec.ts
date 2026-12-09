import { expect, test } from "@playwright/test";

/** 02 §5: URLs do site anterior → 301. */
const REDIRECTS: [string, string][] = [
  ["/sobre/", "/organizacao/"],
  ["/servicos/", "/solucoes/"],
  ["/ia/", "/solucoes/inteligencia-artificial/"],
  ["/investigacao/", "/conhecimento/#investigacao"],
  ["/divulgacao/", "/conhecimento/"],
  ["/insights/", "/conhecimento/"],
  ["/insights/um-artigo/", "/conhecimento/artigos/um-artigo/"],
  ["/projectos/", "/portfolio/"],
  ["/projectos/nexa/", "/portfolio/nexa/"],
  ["/equipa/", "/organizacao/equipa/"],
  ["/equipa/alguem/", "/organizacao/equipa/"],
  ["/carreiras/", "/organizacao/colaborar/"],
  ["/contacto/obrigado/", "/contacto/enviado/"],
];

test.describe("redirects 301", () => {
  test.skip(({ isMobile }) => isMobile, "Independente do dispositivo");
  for (const [origem, destino] of REDIRECTS) {
    test(`${origem} → ${destino}`, async ({ request, baseURL }) => {
      const r = await request.get(origem, { maxRedirects: 0 });
      expect(r.status()).toBe(301);
      expect(r.headers()["location"]).toBe(
        destino.startsWith("/") ? destino : `${baseURL}${destino}`,
      );
    });
  }
});
