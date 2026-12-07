import { expect, test } from "@playwright/test";

test.describe("erros e cabeçalhos", () => {
  test.skip(({ isMobile }) => isMobile, "Independente do dispositivo");

  test("404 com layout completo e caminhos de saída", async ({ page }) => {
    const resposta = await page.goto("/nao-existe/");
    expect(resposta?.status()).toBe(404);
    await expect(page.getByRole("heading", { name: "Página não encontrada." })).toBeVisible();
    const main = page.getByRole("main");
    for (const nome of ["Início", "Portfólio", "Contacto"]) {
      await expect(main.getByRole("link", { name: new RegExp(nome) }).first()).toBeVisible();
    }
    await expect(page.getByRole("contentinfo")).toBeVisible();
  });

  test("cabeçalhos de segurança", async ({ request }) => {
    const h = (await request.get("/")).headers();
    expect(h["content-security-policy"]).toContain("frame-ancestors 'none'");
    expect(h["content-security-policy"]).toContain("object-src 'none'");
    expect(h["x-content-type-options"]).toBe("nosniff");
    expect(h["referrer-policy"]).toBe("strict-origin-when-cross-origin");
    expect(h["strict-transport-security"]).toContain("max-age=");
    expect(h["permissions-policy"]).toContain("camera=()");
    expect(h["x-powered-by"]).toBeUndefined();
  });

  test("robots e sitemap", async ({ request }) => {
    const robots = await (await request.get("/robots.txt")).text();
    expect(robots).toContain("Disallow: /contacto/enviado/");
    const sitemap = await (await request.get("/sitemap.xml")).text();
    expect(sitemap).toContain("/portfolio/nexa/");
    expect(sitemap).not.toContain("/portfolio/kiva/");
  });

  test("confirmação do contacto não é indexada", async ({ page }) => {
    await page.goto("/contacto/enviado/");
    await expect(page.locator('meta[name="robots"]')).toHaveAttribute("content", /noindex/);
  });
});
