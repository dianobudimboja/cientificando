import { Button } from "@/components/ui/Button";

import styles from "./CtaBand.module.css";

type Props = {
  titulo: string;
  texto?: string;
  href: string;
  botao: string;
  /** Fundo mist (quando a secção anterior já é navy). */
  claro?: boolean;
};

/** Fecho de página: pergunta e um único botão (navy, com grelha). */
export function CtaBand({ titulo, texto, href, botao, claro = false }: Props) {
  return (
    <section className={claro ? "mist gridbg" : "dark gridbg"} aria-labelledby="cta-titulo">
      <div className={`wrap ${styles.in}`}>
        <div className={styles.texto}>
          <h2 id="cta-titulo" className="h-m">
            {titulo}
          </h2>
          {texto ? <p>{texto}</p> : null}
        </div>
        <Button href={href} variant={claro ? "navy" : "white"}>
          {botao}
        </Button>
      </div>
    </section>
  );
}
