import { Check } from "lucide-react";
import type { Metadata } from "next";

import { Button } from "@/components/ui/Button";
import { Icon } from "@/components/ui/Icon";
import { CONTACTO } from "@/content/textos";
import { buildMetadata } from "@/lib/seo";

import styles from "../../estado.module.css";

export const metadata: Metadata = buildMetadata({
  title: CONTACTO.enviado.titulo,
  description: CONTACTO.enviado.descricao,
  path: "/contacto/enviado/",
  noindex: true,
});

export default function Enviado() {
  const t = CONTACTO.enviado;
  return (
    <section className={`${styles.estado} mist gridbg`}>
      <div className="wrap">
        <span className={styles.icone}>
          <Icon as={Check} size={24} />
        </span>
        <h1 className="h-l">{t.titulo}</h1>
        <p className="lead">{t.texto}</p>
        <div className={styles.accoes}>
          <Button href="/portfolio/" variant="navy">
            {t.portfolio}
          </Button>
          <Button href="/conhecimento/" variant="line">
            {t.conhecimento}
          </Button>
        </div>
      </div>
    </section>
  );
}
