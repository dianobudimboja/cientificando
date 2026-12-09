import { readFileSync } from "node:fs";

import { afterEach, describe, expect, it, vi } from "vitest";

import { ERRO_SEM_RESPOSTA, ERRO_TURNSTILE } from "@/lib/contacto-mensagens";
import { ESTADO_INICIAL } from "@/lib/contacto-limites";
import type * as ClienteApi from "@/lib/api/client";

vi.mock("server-only", () => ({}));
vi.mock("next/headers", () => ({ headers: async () => new Headers() }));
vi.mock("next/navigation", () => ({
  redirect: (url: string) => {
    throw new Error(`redirect:${url}`);
  },
}));
const post = vi.fn();
vi.mock("@/lib/api/client", async (original) => ({
  ...(await original<typeof ClienteApi>()),
  api: { POST: (...args: unknown[]) => post(...args) },
}));

const { enviarContacto } = await import("@/app/contacto/actions");
const { TEMPO_LIMITE_CONTACTO_MS } = await import("@/lib/api/client");

function formulario(): FormData {
  const dados = new FormData();
  dados.set("nome", "Visitante");
  dados.set("email", "visitante@exemplo.ao");
  dados.set("tipo", "software");
  dados.set("mensagem", "Uma mensagem com mais de vinte caracteres.");
  dados.set("consentimento", "on");
  dados.set("cf-turnstile-response", "token");
  return dados;
}

afterEach(() => vi.clearAllMocks());

describe("Server Action do contacto (arranque a frio do Render)", () => {
  it("espera pelo backend pelo menos 70 s, e a função da Vercel dura mais do que isso", () => {
    expect(TEMPO_LIMITE_CONTACTO_MS).toBeGreaterThanOrEqual(70_000);
    for (const pagina of ["src/app/page.tsx", "src/app/contacto/page.tsx"]) {
      const duracao = Number(
        /export const maxDuration = (\d+);/.exec(readFileSync(pagina, "utf8"))?.[1],
      );
      expect(duracao * 1000, pagina).toBeGreaterThan(TEMPO_LIMITE_CONTACTO_MS);
    }
  });

  it("tempo esgotado: mensagem clara em PT-PT", async () => {
    post.mockRejectedValue(
      new DOMException("The operation was aborted due to timeout", "TimeoutError"),
    );
    const estado = await enviarContacto(ESTADO_INICIAL, formulario());
    expect(estado.erros.geral).toBe(ERRO_SEM_RESPOSTA);
    expect(estado.valores.nome).toBe("Visitante");
  });

  it("503 do Render (a acordar): a mesma mensagem", async () => {
    post.mockResolvedValue({ response: new Response(null, { status: 503 }), error: undefined });
    const estado = await enviarContacto(ESTADO_INICIAL, formulario());
    expect(estado.erros.geral).toBe(ERRO_SEM_RESPOSTA);
  });

  it("Turnstile recusado: pede para aguardar o novo visto", async () => {
    post.mockResolvedValue({
      response: new Response(null, { status: 400 }),
      error: { erros: { turnstile_token: ["recusado"] } },
    });
    const estado = await enviarContacto(ESTADO_INICIAL, formulario());
    expect(estado.erros.geral).toBe(ERRO_TURNSTILE);
  });

  it("o POST usa o fetch com tempo-limite", async () => {
    post.mockResolvedValue({ response: new Response(null, { status: 429 }), error: undefined });
    await enviarContacto(ESTADO_INICIAL, formulario());
    expect(typeof post.mock.calls[0]?.[1]?.fetch).toBe("function");
  });
});
