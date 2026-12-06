import Link from "next/link";

import { Logo } from "@/components/brand/Logo";
import { Button } from "@/components/ui/Button";
import { ACESSIBILIDADE, CTA_PRINCIPAL } from "@/content/textos";

import styles from "./Header.module.css";
import { MobileNav } from "./MobileNav";
import { NavLinks } from "./NavLinks";

/** Cabeçalho sticky de 76 px (07 §4). */
export function Header() {
  return (
    <header className={styles.hdr}>
      <div className={`wrap ${styles.in}`}>
        <Link href="/" className={styles.logo} aria-label="Cientificando — início">
          <Logo prioridade />
        </Link>
        <nav className={styles.nav} aria-label={ACESSIBILIDADE.navPrincipal}>
          <NavLinks />
        </nav>
        <span className={styles.cta}>
          <Button href={CTA_PRINCIPAL.href} variant="navy">
            {CTA_PRINCIPAL.rotulo}
          </Button>
        </span>
        <MobileNav />
      </div>
    </header>
  );
}
