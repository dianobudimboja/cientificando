import { CONHECIMENTO } from "@/content/textos";
import { getArtigo, getArtigos } from "@/lib/api/queries";
import { imagemPartilha, TAMANHO_OG } from "@/lib/og";

export const size = TAMANHO_OG;
export const contentType = "image/png";
export const alt = "Artigo da Cientificando";

export async function generateStaticParams() {
  const primeira = await getArtigos();
  return (primeira?.results ?? []).map((a) => ({ slug: a.slug }));
}

/** OG dinâmica por artigo: grelha navy, categoria e título (02 §6). */
export default async function Image({ params }: { params: Promise<{ slug: string }> }) {
  const { slug } = await params;
  const artigo = await getArtigo(slug);
  return imagemPartilha({
    kicker: artigo ? `${CONHECIMENTO.titulo} · ${artigo.categoria.nome}` : CONHECIMENTO.titulo,
    titulo: artigo?.titulo ?? "Cientificando",
    resumo: artigo?.resumo,
  });
}
