import { Send } from "lucide-react";
import type { Metadata } from "next";

import { MethodRing } from "@/components/brand/MethodRing";
import { SocialIcon } from "@/components/brand/SocialIcon";
import { Symbol } from "@/components/brand/Symbol";
import { PhaseTracker } from "@/components/portfolio/PhaseTracker";
import { Button } from "@/components/ui/Button";
import { Icon } from "@/components/ui/Icon";
import { IconTile } from "@/components/ui/IconTile";
import { Kicker, SectionIndex } from "@/components/ui/Kicker";
import { LinkArrow } from "@/components/ui/LinkArrow";
import { SectionHeader } from "@/components/ui/SectionHeader";
import { Badge, Pill, Tags } from "@/components/ui/Tag";
import { getInstitucional, getProjectos } from "@/lib/api/queries";
import { ICONES } from "@/lib/icons";

import styles from "./estilo.module.css";

export const metadata: Metadata = {
  title: "Guia de estilo",
  robots: { index: false, follow: false },
};

const CORES = [
  "navy-950",
  "navy-900",
  "navy-800",
  "navy-700",
  "blue-700",
  "blue-600",
  "blue-500",
  "blue-300",
  "blue-50",
  "ink",
  "ink-2",
  "slate",
  "slate-300",
  "mist",
  "mist-2",
  "line",
  "line-2",
  "on-dark",
];

/** Guia de componentes e estados (09, Fase 4). Só existe em desenvolvimento. */
/** Guia de estilo: só em desenvolvimento (`page.dev.tsx`, ver `pageExtensions` em next.config.ts). */
export default async function Estilo() {
  const [institucional, projectos] = await Promise.all([getInstitucional(), getProjectos()]);
  const escala = projectos.escala_fases;
  return (
    <div className={`wrap ${styles.guia}`}>
      <h1 className="h-xl">Guia de estilo</h1>

      <section>
        <h2 className="h-m">Cores</h2>
        <ul className={styles.cores}>
          {CORES.map((c) => (
            <li key={c}>
              <span style={{ background: `var(--${c})` }} />
              <code>--{c}</code>
            </li>
          ))}
        </ul>
      </section>

      <section>
        <h2 className="h-m">Tipografia</h2>
        <p className="h-xl">Pensamos o problema.</p>
        <p className="h-l">Seis áreas. Uma abordagem.</p>
        <p className="h-m">Título médio</p>
        <p className="lead">Lead — Inter, 1.125 a 1.3125 rem, altura 1.55.</p>
        <p>Corpo — Inter, 1.0625 rem, altura 1.65.</p>
        <p className="muted">Texto secundário em slate.</p>
        <div className={styles.linha}>
          <Kicker>Kicker</Kicker>
          <SectionIndex>01 / Índice</SectionIndex>
        </div>
      </section>

      <section>
        <SectionHeader
          indice="01 / Cabeçalho de secção"
          titulo="Título de secção com 16ch no máximo."
          lead="Lead da secção, à direita a partir de 1000 px."
        />
      </section>

      <section>
        <h2 className="h-m">Botões</h2>
        <div className={styles.linha}>
          <Button href="/contacto/">Primary</Button>
          <Button href="/contacto/" variant="navy">
            Navy
          </Button>
          <Button href="/portfolio/" variant="line" icon={null}>
            Line
          </Button>
          <Button variant="primary" icon={Send} type="submit">
            Enviar pedido
          </Button>
          <Button variant="primary" disabled>
            Desactivado
          </Button>
        </div>
        <div className={`dark ${styles.linha} ${styles.painel}`}>
          <Button href="/" variant="white">
            White
          </Button>
          <Button href="/" variant="ghost" icon={null}>
            Ghost
          </Button>
          <LinkArrow href="/">Link em fundo escuro</LinkArrow>
        </div>
        <div className={styles.linha}>
          <LinkArrow href="/portfolio/">Link com seta</LinkArrow>
          <LinkArrow href="https://www.youtube.com/" externo>
            Link externo
          </LinkArrow>
        </div>
      </section>

      <section>
        <h2 className="h-m">Etiquetas e selos</h2>
        <Tags itens={["Aplicações web e móveis", "APIs e integrações"]} />
        <Tags itens={["Agentes de IA", "Ciência de dados"]} suave />
        <div className={styles.linha}>
          <Pill icon="gauge">Protótipo</Pill>
          <Badge>Finalista</Badge>
          <Badge tom="neutro">Participação</Badge>
          <Badge tom="ok">Concluído</Badge>
          <IconTile icon="code-xml" />
        </div>
      </section>

      <section>
        <h2 className="h-m">Rastreador de fases</h2>
        <div className={styles.grelha}>
          {escala.map((fase, i) => (
            <PhaseTracker key={fase.valor} escala={escala} posicao={i} faseRotulo={fase.rotulo} />
          ))}
          <PhaseTracker
            escala={escala}
            posicao={2}
            faseRotulo="Protótipo"
            rotulos="escala"
            grande
          />
          <PhaseTracker escala={escala} posicao={null} faseRotulo="Suspenso" />
        </div>
      </section>

      <section className={styles.aneis}>
        <div className={`dark ${styles.painel}`}>
          <MethodRing passos={institucional.metodo} animar />
        </div>
        <div className={styles.painelClaro}>
          <MethodRing passos={institucional.metodo} tema="claro" />
        </div>
      </section>

      <section>
        <h2 className="h-m">Marca e ícones</h2>
        <div className={styles.linha}>
          <Symbol size={48} label="Cientificando" />
          <span className={`dark ${styles.painel}`}>
            <Symbol size={48} negativo />
          </span>
          <SocialIcon marca="youtube" size={24} />
          <SocialIcon marca="github" size={24} />
        </div>
        <ul className={styles.icones}>
          {Object.entries(ICONES).map(([nome, componente]) => (
            <li key={nome}>
              <Icon as={componente} size={24} />
              <code>{nome}</code>
            </li>
          ))}
        </ul>
      </section>
    </div>
  );
}
