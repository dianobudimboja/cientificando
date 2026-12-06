import { NamedIcon } from "@/components/ui/NamedIcon";

import styles from "./Organizacao.module.css";

type Bloco = { icone: string; titulo: string; texto: string };

/** Governação em fundo navy: registo de decisões, segurança e reconhecimento (.gov). */
export function GovernanceBlock({ blocos }: { blocos: readonly Bloco[] }) {
  return (
    <div className={styles.gov}>
      {blocos.map((b) => (
        <article key={b.titulo}>
          <NamedIcon nome={b.icone} size={24} />
          <h3>{b.titulo}</h3>
          <p>{b.texto}</p>
        </article>
      ))}
    </div>
  );
}
