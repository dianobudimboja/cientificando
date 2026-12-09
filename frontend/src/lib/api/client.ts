import "server-only";

import createClient from "openapi-fetch";

import type { paths } from "./schema";

/** Cliente tipado gerado a partir do schema OpenAPI do Django. Só corre no servidor. */
export const api = createClient<paths>({
  baseUrl: process.env.API_URL ?? "http://localhost:8000",
  headers: { Accept: "application/json" },
});

/** Um dia como rede de segurança; a revalidação imediata chega por /api/revalidate. */
export const REVALIDAR_SEGUNDOS = 86400;

/**
 * O openapi-fetch cria um `Request` e só passa ao `fetch` as opções globais do cliente.
 * Para as tags de cache do Next (por pedido) usa-se um `fetch` próprio em cada chamada.
 */
export function comTags(tags: string[]) {
  return {
    fetch: (pedido: Request) =>
      fetch(pedido, { cache: "force-cache", next: { tags, revalidate: REVALIDAR_SEGUNDOS } }),
  };
}

/**
 * Para pedidos com corpo (POST). O openapi-fetch entrega ao `fetch` um `Request` cujo corpo é um
 * stream, e o Node envia-o com `Transfer-Encoding: chunked`; o Django (WSGI, também atrás do
 * Gunicorn) não lê corpos chunked e recebe-o vazio. Aqui o corpo é materializado antes de enviar,
 * para seguir com `Content-Length`.
 */
export async function fetchComCorpo(pedido: Request, tempoLimiteMs?: number): Promise<Response> {
  const corpo =
    pedido.method === "GET" || pedido.method === "HEAD" ? undefined : await pedido.text();
  const sinais = [pedido.signal, ...(tempoLimiteMs ? [AbortSignal.timeout(tempoLimiteMs)] : [])];
  return fetch(pedido.url, {
    method: pedido.method,
    headers: pedido.headers,
    body: corpo,
    cache: "no-store",
    signal: AbortSignal.any(sinais),
  });
}

/**
 * Tempo máximo de espera pelo backend no envio do contacto. O Render Free adormece a API ao fim
 * de 15 min sem pedidos e o arranque a frio (contentor + Neon) chegou a 74 s (medido em 09/12/2026):
 * por isso 85 s (≥ 70 s). As páginas com o formulário têm `maxDuration` (Vercel) acima deste valor.
 */
export const TEMPO_LIMITE_CONTACTO_MS = 85_000;
