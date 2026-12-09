import { mkdirSync } from "node:fs";
import { resolve } from "node:path";

import { test } from "@playwright/test";

/** Capturas de página inteira para comparação com docs/site/referencia-visual (Fase 5+). */
const PAGINAS = [
  { nome: "index", caminho: "/" },
  { nome: "projecto", caminho: "/portfolio/nexa/" },
  { nome: "organizacao", caminho: "/organizacao/" },
  { nome: "solucoes", caminho: "/solucoes/" },
  { nome: "area", caminho: "/solucoes/inteligencia-artificial/" },
  { nome: "portfolio", caminho: "/portfolio/" },
  { nome: "equipa", caminho: "/organizacao/equipa/" },
  { nome: "conhecimento", caminho: "/conhecimento/" },
  { nome: "contacto", caminho: "/contacto/" },
];
const DESTINO = resolve(process.cwd(), "../docs/site/qa");

test.describe("capturas de QA", () => {
  test.skip(!process.env.CAPTURAS, "Só corre com CAPTURAS=1");

  for (const pagina of PAGINAS) {
    test(pagina.nome, async ({ page }, info) => {
      mkdirSync(DESTINO, { recursive: true });
      const resposta = await page.goto(pagina.caminho);
      test.skip(resposta?.status() === 404, "Página ainda não implementada");
      await page.emulateMedia({ reducedMotion: "reduce" });
      await page.waitForLoadState("load");
      await page.evaluate(() => document.fonts.ready);
      // Percorrer a página para carregar as imagens lazy (o fullPage não faz scroll).
      await page.evaluate(async () => {
        for (let y = 0; y < document.body.scrollHeight; y += 600) {
          window.scrollTo(0, y);
          await new Promise((r) => setTimeout(r, 50));
        }
        window.scrollTo(0, 0);
      });
      await page.waitForLoadState("load");
      const sufixo = info.project.name === "desktop" ? "desktop" : "mobile";
      await page.screenshot({
        path: `${DESTINO}/captura-${pagina.nome}-${sufixo}.png`,
        fullPage: true,
        // Em escala CSS: com o DPR do telemóvel, as páginas longas excedem o limite do Chromium.
        scale: "css",
      });
    });
  }
});
