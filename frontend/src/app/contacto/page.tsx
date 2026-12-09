import type { Metadata } from "next";

import { ContactForm } from "@/components/forms/ContactForm";
import { PageHero } from "@/components/layout/PageHero";
import { ContactChannels } from "@/components/sections/ContactChannels";
import { NamedIcon } from "@/components/ui/NamedIcon";
import { CONTACTO } from "@/content/textos";
import { getMapaDoSite, getOrganizacao, getTiposPedido } from "@/lib/api/queries";
import { TIPOS_PEDIDO } from "@/lib/contacto";
import { buildMetadata } from "@/lib/seo";

import styles from "./contacto.module.css";

/**
 * A Server Action do contacto corre na função desta página. O envio espera até 85 s pelo backend
 * (arranque a frio do Render Free): a função tem de durar mais do que isso (Vercel).
 */
export const maxDuration = 100;

export const metadata: Metadata = buildMetadata({
  title: CONTACTO.titulo,
  description: CONTACTO.descricao,
  path: "/contacto/",
});

type Props = { searchParams: Promise<{ tipo?: string | string[] }> };

/** Contacto com o formulário completo; aceita ?tipo= para pré-seleccionar o pedido (08 §11). */
export default async function Contacto({ searchParams }: Props) {
  const { tipo } = await searchParams;
  const pedido = Array.isArray(tipo) ? tipo[0] : tipo;
  const tipoInicial = TIPOS_PEDIDO.find((t) => t === pedido) ?? "software";
  const [organizacao, tipos, mapa] = await Promise.all([
    getOrganizacao(),
    getTiposPedido(),
    getMapaDoSite(),
  ]);

  return (
    <>
      <PageHero
        migalhas={[{ href: "/contacto/", rotulo: CONTACTO.titulo }]}
        titulo={CONTACTO.titulo}
        lead={CONTACTO.lead}
      />
      <section className="sec" aria-label={CONTACTO.titulo}>
        <div className={`wrap ${styles.grelha}`}>
          <ContactForm
            tipos={tipos.map((t) => ({ ...t, icone: <NamedIcon nome={t.icone} size={16} /> }))}
            tipoInicial={tipoInicial}
            privacidadePublicada={mapa.paginas_legais.some((p) => p.slug === "privacidade")}
            contorno
          />
          <aside className={styles.canais} aria-labelledby="outros-canais">
            <h2 id="outros-canais">{CONTACTO.canais}</h2>
            <ContactChannels organizacao={organizacao} completo claro />
          </aside>
        </div>
      </section>
    </>
  );
}
