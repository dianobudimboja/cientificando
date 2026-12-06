"use client";

import { usePathname } from "next/navigation";
import { useEffect } from "react";

/**
 * Reveal ao entrar no ecrã (opacidade + 12 px, 480 ms, uma vez). Só esconde elementos
 * `[data-reveal]` que estão abaixo do ecrã na primeira observação (sem forçar reflow);
 * sem JS ou com prefers-reduced-motion nada fica escondido.
 */
export function Reveal() {
  const caminho = usePathname();
  useEffect(() => {
    if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    if (!("IntersectionObserver" in window)) return;
    const vistos = new WeakSet<Element>();
    const observador = new IntersectionObserver(
      (entradas) => {
        for (const entrada of entradas) {
          const el = entrada.target as HTMLElement;
          if (!vistos.has(el)) {
            vistos.add(el);
            // Primeira observação: só os que ainda estão abaixo do ecrã ficam por revelar.
            if (!entrada.isIntersecting && entrada.boundingClientRect.top > 0) {
              el.classList.add("por-revelar");
              continue;
            }
          }
          if (entrada.isIntersecting) {
            el.classList.add("revelado");
            el.classList.remove("por-revelar");
            observador.unobserve(el);
          }
        }
      },
      { rootMargin: "0px 0px -8% 0px" },
    );
    document.querySelectorAll("[data-reveal]").forEach((el) => observador.observe(el));
    return () => observador.disconnect();
  }, [caminho]);
  return null;
}
