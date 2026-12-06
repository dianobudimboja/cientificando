import { Info } from "lucide-react";
import type { Metadata } from "next";

import { PageHero } from "@/components/layout/PageHero";
import { MemberCard } from "@/components/pessoas/MemberCard";
import { Icon } from "@/components/ui/Icon";
import { EQUIPA, ORGANIZACAO } from "@/content/textos";
import { getMembros } from "@/lib/api/queries";
import { buildMetadata } from "@/lib/seo";

import styles from "../organizacao.module.css";

export const metadata: Metadata = buildMetadata({
  title: EQUIPA.titulo,
  description: EQUIPA.descricao,
  path: "/organizacao/equipa/",
});

export default async function Equipa() {
  const membros = await getMembros();
  return (
    <>
      <PageHero
        migalhas={[
          { href: "/organizacao/", rotulo: ORGANIZACAO.kicker },
          { href: "/organizacao/equipa/", rotulo: EQUIPA.titulo },
        ]}
        titulo={EQUIPA.titulo}
        lead={EQUIPA.lead}
      />
      <section className="sec" aria-label={EQUIPA.titulo}>
        <div className="wrap">
          <div className={styles.team}>
            {membros.map((m) => (
              <MemberCard key={m.slug} membro={m} nivel="h2" />
            ))}
          </div>
          <p className={styles.notaEquipa}>
            <Icon as={Info} size={16} />
            {EQUIPA.nota}
          </p>
        </div>
      </section>
    </>
  );
}
