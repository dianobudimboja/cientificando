import { PORTFOLIO } from "@/content/textos";
import { getProjecto, getProjectos } from "@/lib/api/queries";
import { imagemPartilha, TAMANHO_OG } from "@/lib/og";

export const size = TAMANHO_OG;
export const contentType = "image/png";
export const alt = "Projecto do portfólio da Cientificando, com a fase actual";

export async function generateStaticParams() {
  const { results } = await getProjectos();
  return results.map((p) => ({ slug: p.slug }));
}

/** OG dinâmica por projecto: grelha navy, nome e fase (02 §6). */
export default async function Image({ params }: { params: Promise<{ slug: string }> }) {
  const { slug } = await params;
  const [projecto, lista] = await Promise.all([getProjecto(slug), getProjectos()]);
  if (!projecto) {
    return imagemPartilha({ kicker: PORTFOLIO.titulo, titulo: "Cientificando" });
  }
  return imagemPartilha({
    kicker: `${PORTFOLIO.titulo} · ${projecto.area.nome}`,
    titulo: projecto.nome,
    resumo: projecto.resumo,
    fase: {
      posicao: projecto.fase_posicao,
      rotulo: projecto.fase_rotulo,
      total: lista.escala_fases.length,
    },
  });
}
