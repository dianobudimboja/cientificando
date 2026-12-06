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
export async function fetchComCorpo(pedido: Request): Promise<Response> {
  const corpo =
    pedido.method === "GET" || pedido.method === "HEAD" ? undefined : await pedido.text();
  return fetch(pedido.url, {
    method: pedido.method,
    headers: pedido.headers,
    body: corpo,
    cache: "no-store",
    signal: pedido.signal,
  });
}
