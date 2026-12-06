import { Button } from "@/components/ui/Button";
import { CTA_PRINCIPAL, ERROS } from "@/content/textos";

import styles from "./estado.module.css";

export const metadata = {
  title: { absolute: "Página não encontrada — Cientificando" },
  robots: { index: false },
};

export default function NaoEncontrada() {
  return (
    <section className={`gridbg ${styles.estado}`}>
      <div className="wrap">
        <p className={styles.codigo}>404</p>
        <h1 className="h-l">{ERROS.naoEncontrada}</h1>
        <p className="lead">{ERROS.naoEncontradaTexto}</p>
        <div className={styles.accoes}>
          <Button href="/" variant="navy" icon={null}>
            Início
          </Button>
          <Button href="/portfolio/" variant="line" icon={null}>
            Portfólio
          </Button>
          <Button href={CTA_PRINCIPAL.href} variant="primary">
            Contacto
          </Button>
        </div>
      </div>
    </section>
  );
}
