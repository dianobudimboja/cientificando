"use client";

import { usePathname } from "next/navigation";
import { useEffect } from "react";

/**
 * Reveal ao entrar no ecrã (opacidade + 12 px, 480 ms, uma vez). Só actua em elementos
 * `[data-reveal]` que ainda estão abaixo do ecrã; desligado com prefers-reduced-motion.
 */
export function Reveal() {
  const caminho = usePathname();
  useEffect(() => {
    if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    if (!("IntersectionObserver" in window)) return;
    const alvos = Array.from(document.querySelectorAll<HTMLElement>("[data-reveal]")).filter(
      (el) => el.getBoundingClientRect().top > window.innerHeight,
    );
    if (alvos.length === 0) return;
    const observador = new IntersectionObserver(
      (entradas) => {
        for (const entrada of entradas) {
          if (!entrada.isIntersecting) continue;
          const el = entrada.target as HTMLElement;
          el.classList.add("revelado");
          el.classList.remove("por-revelar");
          observador.unobserve(el);
        }
      },
      { rootMargin: "0px 0px -8% 0px" },
    );
    for (const el of alvos) {
      el.classList.add("por-revelar");
      observador.observe(el);
    }
    return () => observador.disconnect();
  }, [caminho]);
  return null;
}
