import { Info } from "lucide-react";

import { Icon } from "@/components/ui/Icon";
import { PROJECTO } from "@/content/textos";

import styles from "./Notice.module.css";

/** Aviso obrigatório em domínios sensíveis (saúde, finanças), logo abaixo do cabeçalho (08 §5). */
export function SensitiveNotice({ texto }: { texto: string }) {
  if (!texto.trim()) return null;
  return (
    <div className={styles.note} role="note" aria-label={PROJECTO.aviso}>
      <Icon as={Info} size={20} />
      <p>{texto}</p>
    </div>
  );
}
