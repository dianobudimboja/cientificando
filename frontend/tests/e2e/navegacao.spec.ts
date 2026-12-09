import { expect, test } from "@playwright/test";

test.describe("navegação", () => {
  test("navegação principal marca a página actual", async ({ page, isMobile }) => {
    test.skip(isMobile, "Em móvel usa-se o menu");
    await page.goto("/");
    const nav = page.getByRole("navigation", { name: "Principal" });
    for (const [rotulo, caminho] of [
      ["Soluções", "/solucoes/"],
      ["Portfólio", "/portfolio/"],
      ["Conhecimento", "/conhecimento/"],
      ["Organização", "/organizacao/"],
    ] as const) {
      await nav.getByRole("link", { name: rotulo }).click();
      await expect(page).toHaveURL(new RegExp(`${caminho}$`));
      await expect(nav.getByRole("link", { name: rotulo })).toHaveAttribute("aria-current", "page");
    }
    await page.getByRole("link", { name: "Iniciar conversa" }).first().click();
    await expect(page).toHaveURL(/\/contacto\/$/);
  });

  test("menu móvel abre, prende o foco, fecha com Esc e devolve o foco", async ({
    page,
    isMobile,
  }) => {
    test.skip(!isMobile, "Só em móvel");
    await page.goto("/");
    const botao = page.getByRole("button", { name: "Menu", exact: true });
    await botao.click();
    const painel = page.getByRole("dialog", { name: "Principal" });
    await expect(painel).toBeVisible();
    await expect(botao).toHaveAttribute("aria-expanded", "true");
    for (let i = 0; i < 12; i += 1) await page.keyboard.press("Tab");
    expect(await painel.evaluate((el) => el.contains(document.activeElement))).toBe(true);
    await page.keyboard.press("Escape");
    await expect(painel).toBeHidden();
    await expect(botao).toBeFocused();
    await botao.click();
    await painel.getByRole("link", { name: "Portfólio" }).click();
    await expect(page).toHaveURL(/\/portfolio\/$/);
    await expect(painel).toBeHidden();
  });

  test("ligação para saltar para o conteúdo", async ({ page }) => {
    await page.goto("/portfolio/");
    await page.keyboard.press("Tab");
    const saltar = page.getByRole("link", { name: "Saltar para o conteúdo" });
    await expect(saltar).toBeFocused();
    await page.keyboard.press("Enter");
    await expect(page).toHaveURL(/#conteudo$/);
  });
});
