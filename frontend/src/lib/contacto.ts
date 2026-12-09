import { z } from "zod";

import type { TipoPedidoValor } from "./api/tipos";

/** Valores aceites pelo backend; o `satisfies` e o tipo abaixo garantem que coincidem com o schema. */
export const TIPOS_PEDIDO = [
  "software",
  "ia",
  "dados",
  "produto",
  "parceria",
  "imprensa_programa",
  "outro",
] as const satisfies readonly TipoPedidoValor[];
type _TodosOsTipos =
  Exclude<TipoPedidoValor, (typeof TIPOS_PEDIDO)[number]> extends never ? true : never;
export const TODOS_OS_TIPOS_COBERTOS: _TodosOsTipos = true;

import { MENSAGEM_MAX, MENSAGEM_MIN } from "./contacto-limites";

export { ESTADO_INICIAL, MENSAGEM_MAX, MENSAGEM_MIN } from "./contacto-limites";

/** As mesmas regras e mensagens do serializer do backend (05 e apps/contactos/serializers.py). */
export const esquemaContacto = z.object({
  nome: z
    .string()
    .trim()
    .min(1, "Indique o seu nome.")
    .min(2, "O nome tem de ter pelo menos 2 caracteres.")
    .max(150, "O nome não pode ter mais de 150 caracteres."),
  email: z
    .string()
    .trim()
    .min(1, "Indique o seu e-mail.")
    .pipe(z.email("Indique um e-mail válido.")),
  organizacao: z
    .string()
    .trim()
    .max(150, "A organização não pode ter mais de 150 caracteres.")
    .default(""),
  tipo: z.enum(TIPOS_PEDIDO, "Escolha o tipo de pedido."),
  mensagem: z
    .string()
    .trim()
    .min(1, "Descreva o problema.")
    .min(MENSAGEM_MIN, `A mensagem tem de ter pelo menos ${MENSAGEM_MIN} caracteres.`)
    .max(MENSAGEM_MAX, `A mensagem não pode ter mais de ${MENSAGEM_MAX} caracteres.`),
  consentimento: z.literal(true, "É necessário aceitar o tratamento dos dados."),
  website: z.string().max(200).default(""),
  turnstile_token: z.string().max(4096).default(""),
});

export type DadosContacto = z.infer<typeof esquemaContacto>;
export type CampoContacto = keyof DadosContacto;

export type EstadoContacto = {
  erros: Partial<Record<CampoContacto | "geral", string>>;
  valores: Partial<Record<"nome" | "email" | "organizacao" | "tipo" | "mensagem", string>>;
};

/** Converte o FormData do formulário (checkbox "on", widget Turnstile) no objecto a validar. */
export function lerFormulario(dados: FormData) {
  const texto = (campo: string) => {
    const valor = dados.get(campo);
    return typeof valor === "string" ? valor : "";
  };
  return {
    nome: texto("nome"),
    email: texto("email"),
    organizacao: texto("organizacao"),
    tipo: texto("tipo"),
    mensagem: texto("mensagem"),
    consentimento: dados.get("consentimento") === "on",
    website: texto("website"),
    turnstile_token: texto("cf-turnstile-response"),
  };
}

/** Primeira mensagem de erro por campo. */
export function errosPorCampo(erro: z.ZodError): EstadoContacto["erros"] {
  const erros: EstadoContacto["erros"] = {};
  for (const problema of erro.issues) {
    const campo = problema.path[0];
    if (typeof campo === "string" && !(campo in erros)) {
      erros[campo as CampoContacto] = problema.message;
    }
  }
  return erros;
}
