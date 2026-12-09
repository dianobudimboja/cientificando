import { ContactForm } from "@/components/forms/ContactForm";
import { NamedIcon } from "@/components/ui/NamedIcon";
import { Kicker } from "@/components/ui/Kicker";
import { INICIO } from "@/content/textos";
import type { Organizacao, TipoPedido } from "@/lib/api/tipos";

import { ContactChannels } from "./ContactChannels";
import styles from "./ContactInline.module.css";

type Props = { organizacao: Organizacao; tipos: TipoPedido[]; privacidadePublicada: boolean };

/** 06 / Contacto em fundo navy, com o formulário completo (08 §1.9). */
export function ContactInline({ organizacao, tipos, privacidadePublicada }: Props) {
  const t = INICIO.contacto;
  return (
    <section className="sec dark gridbg" id="contacto" aria-labelledby="contacto-titulo">
      <div className="wrap">
        <div className={styles.contact}>
          <div className={styles.esq}>
            <Kicker>{t.indice}</Kicker>
            <h2 className="h-l" id="contacto-titulo">
              {t.titulo}
            </h2>
            <p className="lead">{t.lead}</p>
            <ContactChannels organizacao={organizacao} />
          </div>
          <ContactForm
            tipos={tipos.map((t) => ({ ...t, icone: <NamedIcon nome={t.icone} size={16} /> }))}
            privacidadePublicada={privacidadePublicada}
          />
        </div>
      </div>
    </section>
  );
}
