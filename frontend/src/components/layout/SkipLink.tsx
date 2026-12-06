import { ACESSIBILIDADE } from "@/content/textos";

import styles from "./SkipLink.module.css";

export function SkipLink() {
  return (
    <a href="#conteudo" className={styles.skip}>
      {ACESSIBILIDADE.saltar}
    </a>
  );
}
