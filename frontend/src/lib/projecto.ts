import { PROJECTO } from "@/content/textos";

import type { ProjectoDetalhe } from "./api/tipos";

type Conteudo = Pick<
  ProjectoDetalhe,
  "problema" | "publico" | "visao" | "pilares_visao" | "marcos" | "participacoes"
>;

export type SeccoesProjecto = {
  problema: boolean;
  visao: boolean;
  marcos: boolean;
  participacoes: boolean;
};

export function seccoesDoProjecto(p: Conteudo): SeccoesProjecto {
  return {
    problema: Boolean(p.problema.trim() || p.publico.trim()),
    visao: Boolean(p.visao.trim() || p.pilares_visao.length),
    marcos: p.marcos.length > 0,
    participacoes: p.participacoes.length > 0,
  };
}

/** Separadores da ficha: os que não têm conteúdo escondem-se (09, Fase 6). */
export function separadoresDoProjecto(p: Conteudo) {
  const s = PROJECTO.separadores;
  const tem = seccoesDoProjecto(p);
  return [
    { id: "visao-geral", rotulo: s.geral },
    ...(tem.problema ? [{ id: "problema", rotulo: s.problema }] : []),
    ...(tem.visao ? [{ id: "visao", rotulo: s.visao }] : []),
    ...(tem.marcos ? [{ id: "marcos", rotulo: s.marcos }] : []),
    ...(tem.participacoes ? [{ id: "participacoes", rotulo: s.participacoes }] : []),
  ];
}
