import { Button } from "@/components/ui/Button";

import styles from "./CtaBand.module.css";

type Props = {
  titulo: string;
  texto?: string;
  href: string;
  botao: string;
};

/** Fecho de página: pergunta e um único botão (navy, com grelha). */
export function CtaBand({ titulo, texto, href, botao }: Props) {
  return (
    <section className="dark gridbg" aria-labelledby="cta-titulo">
      <div className={`wrap ${styles.in}`}>
        <div className={styles.texto}>
          <h2 id="cta-titulo" className="h-m">
            {titulo}
          </h2>
          {texto ? <p>{texto}</p> : null}
        </div>
        <Button href={href} variant="white">
          {botao}
        </Button>
      </div>
    </section>
  );
}
