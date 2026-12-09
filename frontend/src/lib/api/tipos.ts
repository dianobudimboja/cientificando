/** Aliases dos tipos gerados (schema.d.ts). Nunca escrever tipos de resposta à mão. */
import type { components } from "./schema";

type S = components["schemas"];

export type Organizacao = S["Organizacao"];
export type Institucional = S["Institucional"];
export type PassoMetodo = S["PassoMetodo"];
export type Principio = S["Principio"];
export type Padrao = S["Padrao"];
export type Area = S["Area"];
export type AreaDetalhe = S["AreaDetalhe"];
export type ListaProjectos = S["ListaProjectos"];
export type ProjectoResumo = S["ProjectoResumo"];
export type ProjectoDetalhe = S["ProjectoDetalhe"];
export type EscalaFase = S["EscalaFase"];
export type Membro = S["Membro"];
export type Participacao = S["Participacao"];
export type ArtigoResumo = S["ArtigoResumo"];
export type ArtigoDetalhe = S["ArtigoDetalhe"];
export type PaginaArtigos = S["PaginatedArtigoResumoList"];
export type Categoria = S["Categoria"];
export type Video = S["Video"];
export type AreaInvestigacao = S["AreaInvestigacao"];
export type PaginaLegal = S["PaginaLegal"];
export type MapaDoSite = S["MapaDoSite"];
export type TipoPedido = S["TipoPedido"];
export type TipoPedidoValor = S["TipoPedidoEnum"];
export type Imagem = S["Imagem"];
export type Marco = S["Marco"];
export type Pilar = S["Pilar"];
export type Canal = S["Canal"];
export type PedidoContacto = S["PedidoContactoRequest"];
