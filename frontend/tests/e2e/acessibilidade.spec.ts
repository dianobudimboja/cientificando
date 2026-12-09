import AxeBuilder from "@axe-core/playwright";
import { expect, test } from "@playwright/test";

import { ORIGENS_EXTERNAS, PAGINAS } from "./paginas";

/** axe (WCAG 2.2 AA) sem violações sérias ou críticas e consola sem erros, em todas as páginas. */
test.describe("acessibilidade e consola", () => {
  for (const caminho of PAGINAS) {
    test(caminho, async ({ page }) => {
      const erros: string[] = [];
      page.on("console", (m) => {
        if (m.type() === "error" && !ORIGENS_EXTERNAS.test(m.location().url + m.text())) {
          erros.push(m.text());
        }
      });
      page.on("pageerror", (e) => erros.push(e.message));
      await page.goto(caminho);
      await page.waitForLoadState("load");
      const resultado = await new AxeBuilder({ page })
        .withTags(["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa"])
        .exclude("iframe")
        .analyze();
      const graves = resultado.violations
        .filter((v) => v.impact === "serious" || v.impact === "critical")
        .map((v) => `${v.id}: ${v.nodes.map((n) => n.target.join(" ")).join(", ")}`);
      expect(graves).toEqual([]);
      // O 404 é esperado na página inexistente (pedido do documento), não um erro do site.
      expect(erros.filter((e) => !/404/.test(e))).toEqual([]);
    });
  }

  test("reduced motion: nada fica escondido por animação", async ({ page }) => {
    await page.emulateMedia({ reducedMotion: "reduce" });
    await page.goto("/");
    await page.mouse.wheel(0, 4000);
    const escondidos = await page
      .locator(".por-revelar")
      .evaluateAll((els) => els.filter((el) => getComputedStyle(el).opacity === "0").length);
    expect(escondidos).toBe(0);
  });
});
