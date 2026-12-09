"use server";

import { headers } from "next/headers";
import { redirect } from "next/navigation";

import { TEMPO_LIMITE_CONTACTO_MS, api, fetchComCorpo } from "@/lib/api/client";
import { type EstadoContacto, errosPorCampo, esquemaContacto, lerFormulario } from "@/lib/contacto";
import { ERRO_SEM_RESPOSTA, ERRO_TURNSTILE } from "@/lib/contacto-mensagens";

const ERRO_GERAL = "Não foi possível enviar o pedido. Tente novamente ou escreva-nos por e-mail.";
const ERRO_LIMITE = "Demasiados pedidos. Tente novamente mais tarde.";

/** IP real do visitante: primeiro valor de x-forwarded-for (Vercel) ou x-real-ip. */
function ipDoVisitante(cabecalhos: Headers): string {
  const encaminhado = cabecalhos.get("x-forwarded-for")?.split(",")[0]?.trim();
  return encaminhado || cabecalhos.get("x-real-ip") || "";
}

/**
 * Server Action do contacto (03 §6): valida com Zod, envia ao backend com a chave do frontend
 * e o IP do visitante, mapeia 400/429 e redirecciona para /contacto/enviado/.
 */
export async function enviarContacto(
  _anterior: EstadoContacto,
  dados: FormData,
): Promise<EstadoContacto> {
  const bruto = lerFormulario(dados);
  const valores = {
    nome: bruto.nome,
    email: bruto.email,
    organizacao: bruto.organizacao,
    tipo: bruto.tipo,
    mensagem: bruto.mensagem,
  };
  const validado = esquemaContacto.safeParse(bruto);
  if (!validado.success) {
    return { erros: errosPorCampo(validado.error), valores };
  }

  const cabecalhos = await headers();
  let estado: number;
  let corpo: unknown;
  try {
    const { response, error } = await api.POST("/api/v1/contactos/", {
      body: validado.data,
      params: {
        header: {
          "X-Frontend-Key": process.env.FRONTEND_API_KEY ?? "",
          "X-Visitor-IP": ipDoVisitante(cabecalhos),
        },
      },
      headers: { "X-Visitor-UA": (cabecalhos.get("user-agent") ?? "").slice(0, 255) },
      fetch: (pedido) => fetchComCorpo(pedido, TEMPO_LIMITE_CONTACTO_MS),
    });
    estado = response.status;
    corpo = error;
  } catch {
    // Tempo esgotado (AbortSignal.timeout) ou ligação recusada: o backend não respondeu.
    return { erros: { geral: ERRO_SEM_RESPOSTA }, valores };
  }

  if (estado === 201) redirect("/contacto/enviado/");
  if (estado === 429) return { erros: { geral: ERRO_LIMITE }, valores };
  if (estado === 502 || estado === 503 || estado === 504) {
    return { erros: { geral: ERRO_SEM_RESPOSTA }, valores };
  }
  if (estado === 400 && corpo && typeof corpo === "object" && "erros" in corpo) {
    const erros: EstadoContacto["erros"] = {};
    for (const [campo, mensagens] of Object.entries(
      (corpo as { erros: Record<string, unknown> }).erros,
    )) {
      const primeira = Array.isArray(mensagens) ? mensagens[0] : mensagens;
      if (typeof primeira === "string") erros[campo as keyof EstadoContacto["erros"]] = primeira;
    }
    if (erros.turnstile_token) erros.geral = ERRO_TURNSTILE;
    return { erros: Object.keys(erros).length ? erros : { geral: ERRO_GERAL }, valores };
  }
  return { erros: { geral: ERRO_GERAL }, valores };
}
