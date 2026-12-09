"use client";

import { useCallback, useEffect, useRef, useState } from "react";

/** Parte da API global do Turnstile usada aqui (https://developers.cloudflare.com/turnstile/). */
type OpcoesTurnstile = {
  sitekey: string;
  language?: string;
  theme?: "light" | "dark" | "auto";
  callback?: (token: string) => void;
  "expired-callback"?: () => void;
  "error-callback"?: () => void;
  "timeout-callback"?: () => void;
};

export type ApiTurnstile = {
  render: (alvo: HTMLElement, opcoes: OpcoesTurnstile) => string | undefined;
  reset: (widget?: string) => void;
  remove: (widget: string) => void;
};

declare global {
  interface Window {
    turnstile?: ApiTurnstile;
  }
}

/** Modo explícito: o widget só é desenhado por `turnstile.render`, com os nossos callbacks. */
export const SCRIPT_TURNSTILE =
  "https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit";

/**
 * Widget Turnstile desenhado de forma explícita (Fase 9, ponto 9).
 *
 * - O script só é pedido quando o formulário se aproxima do ecrã (desempenho).
 * - O token é de uso único e expira em 300 s: `expired-callback` e `timeout-callback` renovam o
 *   widget, e quem usa o hook chama `renovar()` depois de cada resposta do servidor.
 * - `token` fica vazio enquanto não houver um visto válido (o botão de envio espera por ele).
 *   O widget também escreve o token no campo escondido `cf-turnstile-response` do formulário.
 */
export function useTurnstile(chave: string | undefined) {
  const alvo = useRef<HTMLDivElement>(null);
  const widget = useRef<string | null>(null);
  const [token, setToken] = useState("");

  const renovar = useCallback(() => {
    setToken("");
    if (widget.current) window.turnstile?.reset(widget.current);
  }, []);

  useEffect(() => {
    const elemento = alvo.current;
    if (!chave || !elemento) return;
    let activo = true;

    const desenhar = () => {
      if (!activo || widget.current || !window.turnstile) return;
      widget.current =
        window.turnstile.render(elemento, {
          sitekey: chave,
          language: "pt",
          theme: "light",
          callback: (novo) => setToken(novo),
          "expired-callback": renovar,
          "timeout-callback": renovar,
          // Em erro, o próprio Turnstile volta a tentar; até lá não há token válido.
          "error-callback": () => setToken(""),
        }) ?? null;
    };

    const carregar = () => {
      if (window.turnstile) {
        desenhar();
        return;
      }
      let script = document.querySelector<HTMLScriptElement>("script[data-turnstile]");
      if (!script) {
        script = document.createElement("script");
        script.src = SCRIPT_TURNSTILE;
        script.async = true;
        script.dataset.turnstile = "";
        document.head.appendChild(script);
      }
      script.addEventListener("load", desenhar, { once: true });
    };

    const observador = new IntersectionObserver(
      (entradas) => {
        if (entradas.some((e) => e.isIntersecting)) {
          carregar();
          observador.disconnect();
        }
      },
      { rootMargin: "600px 0px" },
    );
    observador.observe(elemento);

    return () => {
      activo = false;
      observador.disconnect();
      if (widget.current) {
        window.turnstile?.remove(widget.current);
        widget.current = null;
      }
    };
  }, [chave, renovar]);

  return { alvo, token, renovar };
}
