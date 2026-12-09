import { describe, expect, it } from "vitest";

import { errosDeAmbiente } from "@/lib/validar-ambiente";

const REAL = "0x4AAAAAAAbcDEF_12-xyz";
const TESTE = "1x00000000000000000000AA";

describe("validação do ambiente do frontend (falha o build)", () => {
  it("aceita uma chave real e, fora de produção, as chaves de teste da Cloudflare", () => {
    expect(
      errosDeAmbiente({ NEXT_PUBLIC_TURNSTILE_SITE_KEY: REAL, VERCEL_ENV: "production" }),
    ).toEqual([]);
    expect(errosDeAmbiente({ NEXT_PUBLIC_TURNSTILE_SITE_KEY: TESTE })).toEqual([]);
    expect(
      errosDeAmbiente({ NEXT_PUBLIC_TURNSTILE_SITE_KEY: TESTE, VERCEL_ENV: "preview" }),
    ).toEqual([]);
  });

  it.each([
    ["espaço", `${REAL} `],
    ["quebra de linha", `${REAL}\n`],
    ["nome colado com =", `NEXT_PUBLIC_TURNSTILE_SITE_KEY=${REAL}`],
    ["tabulação", `\t${REAL}`],
  ])("recusa a chave do site com %s", (_caso, valor) => {
    const erros = errosDeAmbiente({ NEXT_PUBLIC_TURNSTILE_SITE_KEY: valor });
    expect(erros).toHaveLength(1);
    expect(erros[0]).toContain("espaços, quebras de linha ou «=»");
    expect(erros[0]).not.toContain(REAL); // nunca mostra o valor
  });

  it("recusa formatos que não são ^0x… e chaves de teste em produção", () => {
    expect(errosDeAmbiente({ NEXT_PUBLIC_TURNSTILE_SITE_KEY: "abc123" })[0]).toContain("^0x");
    expect(
      errosDeAmbiente({ NEXT_PUBLIC_TURNSTILE_SITE_KEY: TESTE, VERCEL_ENV: "production" })[0],
    ).toContain("^0x");
  });

  it("em produção, a chave do site é obrigatória", () => {
    expect(errosDeAmbiente({ VERCEL_ENV: "production" })[0]).toContain("em falta");
    expect(errosDeAmbiente({})).toEqual([]);
  });

  it.each([
    "NEXT_PUBLIC_TURNSTILE_SECRET_KEY",
    "NEXT_PUBLIC_PRIVATE_TOKEN",
    "NEXT_PUBLIC_DB_PASSWORD",
    "NEXT_PUBLIC_secret",
  ])("recusa segredos em variáveis públicas: %s", (nome) => {
    const erros = errosDeAmbiente({ [nome]: "qualquer" });
    expect(erros).toHaveLength(1);
    expect(erros[0]).toContain(nome);
    expect(erros[0]).not.toContain("qualquer");
  });

  it("variáveis de servidor com SECRET no nome são permitidas", () => {
    expect(errosDeAmbiente({ REVALIDATE_SECRET: "x", TURNSTILE_SECRET_KEY: "y" })).toEqual([]);
  });
});
