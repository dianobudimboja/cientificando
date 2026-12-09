import {
  ArrowUpRight,
  BadgeCheck,
  Calendar,
  ClipboardList,
  Cpu,
  Gauge,
  Handshake,
  Tag as TagIcon,
  UserRound,
} from "lucide-react";
import type { LucideIcon } from "lucide-react";
import Link from "next/link";
import type { ReactNode } from "react";

import { Button } from "@/components/ui/Button";
import { Icon } from "@/components/ui/Icon";
import { NamedIcon } from "@/components/ui/NamedIcon";
import { Tags } from "@/components/ui/Tag";
import { ACESSIBILIDADE, PROJECTO } from "@/content/textos";
import type { ProjectoDetalhe } from "@/lib/api/tipos";
import { mesAno } from "@/lib/format";

import styles from "./ProjectFacts.module.css";

type Linha = { rotulo: string; icone: ReactNode; valor: ReactNode };

function icone(as: LucideIcon) {
  return <Icon as={as} size={16} />;
}

function externo(url: string, rotulo: string) {
  return (
    <a href={url} target="_blank" rel="noopener noreferrer">
      {rotulo}
      <span className="sr-only"> {ACESSIBILIDADE.externo}</span>
    </a>
  );
}

/**
 * Ficha sticky do projecto (08 §5). A área responsável é uma área funcional, nunca o nome
 * de uma pessoa com cargo. As linhas sem dados não aparecem.
 */
export function ProjectFacts({
  projecto,
  contacto,
}: {
  projecto: ProjectoDetalhe;
  contacto: string;
}) {
  const f = PROJECTO.ficha;
  const linhas: Linha[] = [
    { rotulo: f.fase, icone: icone(Gauge), valor: projecto.fase_rotulo },
    {
      rotulo: f.area,
      icone: <NamedIcon nome={projecto.area.icone} size={16} />,
      valor: <Link href={`/solucoes/${projecto.area.slug}/`}>{projecto.area.nome}</Link>,
    },
    { rotulo: f.tipo, icone: icone(TagIcon), valor: projecto.tipo_rotulo },
  ];
  if (projecto.responsavel_area_rotulo) {
    linhas.push({
      rotulo: f.responsavel,
      icone: icone(UserRound),
      valor: projecto.responsavel_area_rotulo,
    });
  }
  if (projecto.titularidade_rotulo) {
    linhas.push({
      rotulo: f.titularidade,
      icone: icone(BadgeCheck),
      valor: projecto.titularidade_rotulo,
    });
  }
  if (projecto.tecnologias.length) {
    linhas.push({
      rotulo: f.tecnologias,
      icone: icone(Cpu),
      valor: <Tags itens={projecto.tecnologias} suave />,
    });
  }
  if (projecto.parceiros.length) {
    linhas.push({
      rotulo: f.parceiros,
      icone: icone(Handshake),
      valor: (
        <ul className={styles.lista}>
          {projecto.parceiros.map((p) => (
            <li key={p.nome}>{p.url ? externo(p.url, p.nome) : p.nome}</li>
          ))}
        </ul>
      ),
    });
  }
  if (projecto.links.length) {
    linhas.push({
      rotulo: f.links,
      icone: icone(ArrowUpRight),
      valor: (
        <ul className={styles.lista}>
          {projecto.links.map((l) => (
            <li key={l.url}>{externo(l.url, l.rotulo || l.tipo_rotulo)}</li>
          ))}
        </ul>
      ),
    });
  }
  if (projecto.fase_actualizada_em) {
    linhas.push({
      rotulo: f.actualizado,
      icone: icone(Calendar),
      valor: (
        <time dateTime={projecto.fase_actualizada_em}>{mesAno(projecto.fase_actualizada_em)}</time>
      ),
    });
  }

  return (
    <aside className={styles.fact} aria-labelledby="ficha">
      <h2 id="ficha">
        <Icon as={ClipboardList} size={16} />
        {f.titulo}
      </h2>
      <dl>
        {linhas.map((l) => (
          <div key={l.rotulo}>
            <dt>
              {l.icone}
              {l.rotulo}
            </dt>
            <dd>{l.valor}</dd>
          </div>
        ))}
      </dl>
      <div className={styles.act}>
        <Button href={contacto} variant="navy">
          {f.falar}
        </Button>
      </div>
    </aside>
  );
}
