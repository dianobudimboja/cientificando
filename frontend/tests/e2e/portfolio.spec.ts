import { expect, test } from "@playwright/test";

test.describe("portfólio", () => {
  test("filtros por área sem recarregar, com estado no URL", async ({ page }) => {
    await page.goto("/portfolio/");
    const lista = page
      .locator("main ul")
      .filter({ has: page.getByRole("heading", { name: "Nexa" }) });
    await expect(page.getByText("2 projectos")).toBeVisible();
    await page.getByRole("button", { name: "Dados e sistemas inteligentes" }).click();
    await expect(page).toHaveURL(/\?area=dados$/);
    await expect(page.getByText("1 projecto", { exact: true })).toBeVisible();
    await expect(page.getByRole("heading", { name: "AgroIntel" })).toBeVisible();
    await expect(lista).toHaveCount(0);
    await page.getByRole("button", { name: "Todas" }).click();
    await expect(page).toHaveURL(/\/portfolio\/$/);
    await expect(page.getByText("2 projectos")).toBeVisible();
  });

  test("ligação directa com ?area= aplica o filtro", async ({ page }) => {
    await page.goto("/portfolio/?area=inteligencia-artificial");
    await expect(page.getByRole("button", { name: "Inteligência artificial" })).toHaveAttribute(
      "aria-pressed",
      "true",
    );
    await expect(page.getByRole("heading", { name: "AgroIntel" })).toHaveCount(0);
  });

  test("área sem projectos mostra o estado vazio", async ({ page }) => {
    await page.goto("/portfolio/");
    await page.getByRole("button", { name: "Engenharia de software" }).click();
    await expect(page.getByText("Ainda sem projectos publicados nesta área.")).toBeVisible();
  });

  test("ficha da Nexa: fase, separadores sem vazios e ficha", async ({ page }) => {
    await page.goto("/portfolio/nexa/");
    await expect(page.getByRole("heading", { level: 1, name: "Nexa" })).toBeVisible();
    await expect(page.getByText("Fase actual: MVP, 4 de 7").first()).toBeAttached();
    const tabs = page.getByRole("navigation", { name: "Secções do projecto" });
    await expect(tabs.getByRole("link")).toHaveText(["Visão geral", "Problema", "Visão"]);
    const ficha = page.getByRole("complementary", { name: "Ficha do projecto" });
    await expect(ficha.getByText("Direcção e Estratégia")).toBeVisible();
    await expect(ficha).not.toContainText(/\b(CEO|CTO|Head of|Lead|Chief|Founder)\b/);
    // A Nexa não é de domínio sensível: sem aviso.
    await expect(page.getByRole("note", { name: "Aviso" })).toHaveCount(0);
    await tabs.getByRole("link", { name: "Visão", exact: true }).click();
    await expect(page).toHaveURL(/#visao$/);
    await expect(tabs.getByRole("link", { name: "Visão", exact: true })).toHaveAttribute(
      "aria-current",
      "true",
    );
  });

  test("projecto em rascunho não é público", async ({ page }) => {
    for (const slug of ["kiva", "medintel", "conta-certa", "talvion"]) {
      const resposta = await page.goto(`/portfolio/${slug}/`);
      expect(resposta?.status(), slug).toBe(404);
    }
  });
});
