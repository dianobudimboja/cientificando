import { expect, test } from "@playwright/test";

/**
 * Envio de contacto ponta-a-ponta (Fase 7): o pedido chega ao backend, fica gravado e gera
 * o e-mail (consola em dev). Precisa do backend com FRONTEND_API_KEY igual à do frontend.
 * Em dev o Turnstile usa a chave de teste ou é ignorado (sem segredo no backend).
 */
test.describe("contacto", () => {
  test("pré-selecciona o tipo a partir de ?tipo=", async ({ page }) => {
    await page.goto("/contacto/?tipo=ia");
    await expect(page.locator('input[name="tipo"][value="ia"]')).toBeChecked();
  });

  test("mostra erros por campo sem enviar", async ({ page }) => {
    await page.goto("/contacto/");
    await page.locator('input[name="nome"]').fill("A");
    await page.locator('input[name="email"]').fill("invalido");
    await page.locator('textarea[name="mensagem"]').fill("curto");
    await page.locator('input[name="consentimento"]').check();
    // Desliga a validação nativa para exercitar a do servidor.
    await page.locator("form").evaluate((f) => f.setAttribute("novalidate", ""));
    await page.getByRole("button", { name: "Enviar pedido" }).click();
    await expect(
      page.getByText("O nome tem de ter pelo menos 2 caracteres.").first(),
    ).toBeVisible();
    await expect(page.getByText("Indique um e-mail válido.").first()).toBeVisible();
    await expect(page).toHaveURL(/\/contacto\/$/);
  });

  test("envia e chega à confirmação", async ({ page }) => {
    test.skip(!process.env.E2E_CONTACTO, "Grava um pedido real: só com E2E_CONTACTO=1");
    await page.goto("/contacto/?tipo=software");
    await page.locator('input[name="nome"]').fill("Teste Automático");
    await page.locator('input[name="email"]').fill(`e2e+${Date.now()}@exemplo.org`);
    await page
      .locator('textarea[name="mensagem"]')
      .fill("Pedido de teste ponta-a-ponta gerado pelo Playwright. Pode ser ignorado.");
    await page.locator('input[name="consentimento"]').check();
    await page.getByRole("button", { name: "Enviar pedido" }).click();
    await expect(page).toHaveURL(/\/contacto\/enviado\/$/, { timeout: 15_000 });
    await expect(page.getByRole("heading", { name: "Recebemos a sua mensagem." })).toBeVisible();
  });
});
