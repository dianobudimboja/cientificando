/** Constantes do formulário de contacto sem dependências (seguras para o bundle do cliente). */
import type { EstadoContacto } from "./contacto";

export const MENSAGEM_MIN = 20;
export const MENSAGEM_MAX = 5000;
export const ESTADO_INICIAL: EstadoContacto = { erros: {}, valores: {} };
