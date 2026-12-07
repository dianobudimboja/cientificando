import { expect, test } from "@playwright/test";

/** Regressão visual em 1440 e 390 px (Início, Projecto, Organização). */
const PAGINAS = [
  ["inicio", "/"],
  ["projecto", "/portfolio/nexa/"],
  ["organizacao", "/organizacao/"],
] as const;

test.describe("regressão visual", () => {
  for (const [nome, caminho] of PAGINAS) {
    test(nome, async ({ page }) => {
      await page.emulateMedia({ reducedMotion: "reduce" });
      await page.goto(caminho);
      await page.waitForLoadState("load");
      await page.evaluate(() => document.fonts.ready);
      // Só a primeira dobra: estável entre execuções e sem depender de imagens lazy.
      await expect(page).toHaveScreenshot(`${nome}.png`, { fullPage: false });
    });
  }
});
