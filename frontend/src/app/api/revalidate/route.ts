import { timingSafeEqual } from "node:crypto";

import { revalidateTag } from "next/cache";
import { NextResponse } from "next/server";
import { z } from "zod";

const corpo = z.object({
  tags: z
    .array(z.string().regex(/^[a-z0-9:-]{1,100}$/))
    .min(1)
    .max(50),
});

function segredoValido(recebido: string | null): boolean {
  const esperado = process.env.REVALIDATE_SECRET;
  if (!esperado || !recebido) return false;
  const a = Buffer.from(recebido);
  const b = Buffer.from(esperado);
  return a.length === b.length && timingSafeEqual(a, b);
}

/**
 * Revalidação on-demand chamada pelo backend depois de cada publicação (03 §5).
 * `expire: 0` faz o conteúdo despublicado desaparecer de imediato (sem stale-while-revalidate).
 */
export async function POST(pedido: Request) {
  if (!segredoValido(pedido.headers.get("x-revalidate-secret"))) {
    return NextResponse.json({ erro: "Não autorizado." }, { status: 401 });
  }
  let json: unknown;
  try {
    json = await pedido.json();
  } catch {
    return NextResponse.json({ erro: "JSON inválido." }, { status: 400 });
  }
  const dados = corpo.safeParse(json);
  if (!dados.success) {
    return NextResponse.json({ erro: "Tags inválidas." }, { status: 400 });
  }
  const tags = [...new Set(dados.data.tags)];
  for (const tag of tags) revalidateTag(tag, { expire: 0 });
  return NextResponse.json({ revalidadas: tags, em: new Date().toISOString() });
}
