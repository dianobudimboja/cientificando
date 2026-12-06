import Image from "next/image";

import { SocialIcon } from "@/components/brand/SocialIcon";
import { EQUIPA } from "@/content/textos";
import type { Membro } from "@/lib/api/tipos";

import styles from "./MemberCard.module.css";

type Props = { membro: Membro; nivel?: "h2" | "h3" };

/**
 * Pessoa da equipa por área funcional e contributo. O único título é "Fundador".
 * Sem foto autorizada mostra-se o monograma (07 §8).
 */
export function MemberCard({ membro, nivel = "h3" }: Props) {
  const Titulo = nivel;
  return (
    <article className={styles.member}>
      <div className={styles.ph}>
        {membro.foto ? (
          <Image
            src={membro.foto.url}
            alt={membro.foto.alt || membro.nome}
            fill
            sizes="(min-width: 1100px) 290px, (min-width: 640px) 45vw, 90vw"
          />
        ) : (
          <span className={styles.mono} aria-hidden="true">
            {membro.iniciais}
          </span>
        )}
      </div>
      <div className={styles.texto}>
        {membro.fundador ? (
          <span className={styles.rl}>{EQUIPA.fundador}</span>
        ) : (
          // Mantém os nomes alinhados na grelha (como na referência).
          <span className={styles.rl} aria-hidden="true">
            {" "}
          </span>
        )}
        <Titulo>{membro.nome}</Titulo>
        {membro.areas.length ? (
          <ul className={styles.ar} aria-label={EQUIPA.areas}>
            {membro.areas.map((a) => (
              <li key={a.valor}>{a.rotulo}</li>
            ))}
          </ul>
        ) : null}
        {membro.contributo ? <p>{membro.contributo}</p> : null}
        {membro.linkedin_url || membro.github_url ? (
          <div className={styles.redes}>
            {membro.linkedin_url ? (
              <a href={membro.linkedin_url} target="_blank" rel="noopener noreferrer">
                LinkedIn<span className="sr-only"> de {membro.nome} (abre noutro separador)</span>
              </a>
            ) : null}
            {membro.github_url ? (
              <a
                href={membro.github_url}
                target="_blank"
                rel="noopener noreferrer"
                aria-label={`GitHub de ${membro.nome} (abre noutro separador)`}
              >
                <SocialIcon marca="github" />
              </a>
            ) : null}
          </div>
        ) : null}
      </div>
    </article>
  );
}
