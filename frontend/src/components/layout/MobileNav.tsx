"use client";

import { Menu, X } from "lucide-react";
import { usePathname } from "next/navigation";
import { useCallback, useEffect, useRef, useState } from "react";

import { Logo } from "@/components/brand/Logo";
import { Button } from "@/components/ui/Button";
import { Icon } from "@/components/ui/Icon";
import { ACESSIBILIDADE, CTA_PRINCIPAL } from "@/content/textos";

import styles from "./MobileNav.module.css";
import { NavLinks } from "./NavLinks";

/** Menu móvel: painel de ecrã inteiro com foco preso, Esc fecha e devolve o foco (07 §4). */
export function MobileNav() {
  const [aberto, setAberto] = useState(false);
  const botao = useRef<HTMLButtonElement>(null);
  const painel = useRef<HTMLDivElement>(null);
  const caminho = usePathname();

  const fechar = useCallback(() => {
    setAberto(false);
    botao.current?.focus();
  }, []);

  // Fecha ao mudar de página (ajuste de estado durante a renderização, sem efeito).
  const [caminhoAnterior, setCaminhoAnterior] = useState(caminho);
  if (caminho !== caminhoAnterior) {
    setCaminhoAnterior(caminho);
    setAberto(false);
  }

  useEffect(() => {
    if (!aberto) return;
    const anterior = document.body.style.overflow;
    document.body.style.overflow = "hidden";
    const focaveis = () =>
      Array.from(
        painel.current?.querySelectorAll<HTMLElement>("a[href], button:not([disabled])") ?? [],
      );
    focaveis()[0]?.focus();
    const teclas = (evento: KeyboardEvent) => {
      if (evento.key === "Escape") {
        evento.preventDefault();
        fechar();
        return;
      }
      if (evento.key !== "Tab") return;
      const lista = focaveis();
      const primeiro = lista[0];
      const ultimo = lista[lista.length - 1];
      if (!primeiro || !ultimo) return;
      if (evento.shiftKey && document.activeElement === primeiro) {
        evento.preventDefault();
        ultimo.focus();
      } else if (!evento.shiftKey && document.activeElement === ultimo) {
        evento.preventDefault();
        primeiro.focus();
      }
    };
    document.addEventListener("keydown", teclas);
    return () => {
      document.body.style.overflow = anterior;
      document.removeEventListener("keydown", teclas);
    };
  }, [aberto, fechar]);

  return (
    <>
      <button
        ref={botao}
        type="button"
        className={styles.burger}
        aria-expanded={aberto}
        aria-controls="menu-movel"
        onClick={() => setAberto(true)}
      >
        <Icon as={Menu} size={16} />
        {ACESSIBILIDADE.menuAbrir}
      </button>
      <div
        id="menu-movel"
        ref={painel}
        className={styles.painel}
        role="dialog"
        aria-modal="true"
        aria-label={ACESSIBILIDADE.navPrincipal}
        hidden={!aberto}
      >
        <div className={`wrap ${styles.topo}`}>
          <Logo />
          <button
            type="button"
            className={styles.burger}
            onClick={fechar}
            aria-label={ACESSIBILIDADE.menuFechar}
          >
            <Icon as={X} size={16} />
          </button>
        </div>
        <nav className={`wrap ${styles.links}`} aria-label={ACESSIBILIDADE.navPrincipal}>
          <NavLinks aoNavegar={() => setAberto(false)} />
        </nav>
        <div className={`wrap ${styles.rodape}`}>
          <Button href={CTA_PRINCIPAL.href} variant="primary">
            {CTA_PRINCIPAL.rotulo}
          </Button>
        </div>
      </div>
    </>
  );
}
