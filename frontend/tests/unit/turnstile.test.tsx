import { act, fireEvent, render, screen, waitFor } from "@testing-library/react";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";

import type { ApiTurnstile } from "@/components/forms/useTurnstile";
import type { EstadoContacto } from "@/lib/contacto";

// A Server Action corre no servidor; aqui devolve sempre um erro (validação, 429, Turnstile…).
const enviarContacto =
  vi.fn<(anterior: EstadoContacto, dados: FormData) => Promise<EstadoContacto>>();
vi.mock("@/app/contacto/actions", () => ({
  enviarContacto: (anterior: EstadoContacto, dados: FormData) => enviarContacto(anterior, dados),
}));

const { ContactForm } = await import("@/components/forms/ContactForm");

type Opcoes = Parameters<ApiTurnstile["render"]>[1];
let opcoes: Opcoes | undefined;
const turnstile = {
  render: vi.fn((_alvo: HTMLElement, o: Opcoes) => {
    opcoes = o;
    return "widget-1";
  }),
  reset: vi.fn(),
  remove: vi.fn(),
} satisfies ApiTurnstile;

beforeEach(() => {
  vi.stubEnv("NEXT_PUBLIC_TURNSTILE_SITE_KEY", "1x00000000000000000000AA");
  // jsdom não tem IntersectionObserver: o formulário "entra no ecrã" de imediato.
  vi.stubGlobal(
    "IntersectionObserver",
    class {
      constructor(private readonly cb: IntersectionObserverCallback) {}
      observe() {
        this.cb([{ isIntersecting: true } as IntersectionObserverEntry], this as never);
      }
      disconnect() {}
    },
  );
  window.turnstile = turnstile;
  opcoes = undefined;
  enviarContacto.mockResolvedValue({ erros: { geral: "Erro do servidor." }, valores: {} });
});

afterEach(() => {
  vi.unstubAllEnvs();
  vi.unstubAllGlobals();
  vi.clearAllMocks();
  delete window.turnstile;
});

function desenhar() {
  render(<ContactForm tipos={[]} privacidadePublicada={false} />);
  expect(turnstile.render).toHaveBeenCalledTimes(1);
  expect(opcoes?.sitekey).toBe("1x00000000000000000000AA");
}

describe("Turnstile no formulário de contacto", () => {
  it("modo explícito: botão desactivado («A verificar…») até haver token", () => {
    desenhar();
    expect(screen.getByRole("button", { name: "A verificar…" })).toBeDisabled();
    act(() => opcoes?.callback?.("token-1"));
    expect(screen.getByRole("button", { name: "Enviar pedido" })).toBeEnabled();
  });

  it("token expirado: reset do widget e o envio volta a esperar", () => {
    desenhar();
    act(() => opcoes?.callback?.("token-1"));
    act(() => opcoes?.["expired-callback"]?.());
    expect(turnstile.reset).toHaveBeenCalledWith("widget-1");
    expect(screen.getByRole("button", { name: "A verificar…" })).toBeDisabled();
  });

  it("depois de qualquer resposta da Server Action, o widget é renovado", async () => {
    desenhar();
    act(() => opcoes?.callback?.("token-1"));
    fireEvent.click(screen.getByRole("button", { name: "Enviar pedido" }));
    await waitFor(() => expect(enviarContacto).toHaveBeenCalledTimes(1));
    await waitFor(() => expect(turnstile.reset).toHaveBeenCalledWith("widget-1"));
    expect(await screen.findByText("Erro do servidor.")).toBeInTheDocument();
    expect(screen.getByRole("button", { name: "A verificar…" })).toBeDisabled();
  });
});
