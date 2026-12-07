"use client";

import { useEffect, useState } from "react";

import styles from "./ProjectTabs.module.css";

type Separador = { id: string; rotulo: string };

/**
 * Separadores-âncora com scroll-spy (08 §5). Sem JS são simples links para as secções.
 * A secção activa é a última cujo topo já passou por baixo do cabeçalho e dos separadores.
 */
export function ProjectTabs({ separadores, rotulo }: { separadores: Separador[]; rotulo: string }) {
  const [activo, setActivo] = useState(separadores[0]?.id ?? "");

  useEffect(() => {
    let pedido = 0;
    const calcular = () => {
      pedido = 0;
      // Cabeçalho (76) + separadores (52) + margem; coincide com o destino das âncoras.
      const limite = 76 + 52 + 48;
      let actual = separadores[0]?.id ?? "";
      for (const s of separadores) {
        const el = document.getElementById(s.id);
        if (el && el.getBoundingClientRect().top <= limite) actual = s.id;
      }
      // No fim da página, a última secção (curta) fica activa.
      if (window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 4) {
        actual = separadores.at(-1)?.id ?? actual;
      }
      setActivo(actual);
    };
    const agendar = () => {
      if (!pedido) pedido = requestAnimationFrame(calcular);
    };
    agendar();
    window.addEventListener("scroll", agendar, { passive: true });
    window.addEventListener("resize", agendar);
    return () => {
      window.removeEventListener("scroll", agendar);
      window.removeEventListener("resize", agendar);
      if (pedido) cancelAnimationFrame(pedido);
    };
  }, [separadores]);

  if (separadores.length < 2) return null;
  return (
    <nav className={styles.tabs} aria-label={rotulo}>
      <div className={`wrap ${styles.in}`}>
        {separadores.map((s) => (
          <a
            key={s.id}
            href={`#${s.id}`}
            aria-current={s.id === activo ? "true" : undefined}
            onClick={() => setActivo(s.id)}
          >
            {s.rotulo}
          </a>
        ))}
      </div>
    </nav>
  );
}
