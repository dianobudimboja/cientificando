import { Mail, MapPin } from "lucide-react";

import { Icon } from "@/components/ui/Icon";
import type { Organizacao } from "@/lib/api/tipos";

import styles from "./UtilityBar.module.css";

/** Barra de 38 px: localização; à direita (≥ 760 px) o e-mail e a assinatura institucional. */
export function UtilityBar({ organizacao }: { organizacao: Organizacao }) {
  return (
    <div className={styles.utility}>
      <div className={`wrap ${styles.in}`}>
        <span className={styles.item}>
          <Icon as={MapPin} size={16} />
          {organizacao.localizacao}
        </span>
        <div className={styles.r}>
          <a className={styles.item} href={`mailto:${organizacao.email}`}>
            <Icon as={Mail} size={16} />
            {organizacao.email}
          </a>
          <span className={styles.item}>{organizacao.assinaturas.institucional}</span>
        </div>
      </div>
    </div>
  );
}
