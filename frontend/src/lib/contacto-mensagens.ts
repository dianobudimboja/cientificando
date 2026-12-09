/** Mensagens do envio do contacto (PT-PT). Fora de `actions.ts`: um ficheiro "use server" só exporta funções. */

/** Backend sem resposta (ex.: a acordar no Render Free) ou indisponível. */
export const ERRO_SEM_RESPOSTA =
  "O nosso servidor não respondeu a tempo. Aguarde um minuto e envie outra vez, ou escreva-nos por e-mail.";

/** O Turnstile recusou o token (expirado, repetido ou inválido): o widget é renovado no cliente. */
export const ERRO_TURNSTILE =
  "A verificação anti-spam expirou ou falhou. Aguarde o novo visto e envie outra vez.";
