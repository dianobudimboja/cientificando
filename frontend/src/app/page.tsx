// Substituída na Fase 5 pela página inicial completa (08 §1).
import { INICIO } from "@/content/textos";

export default function Inicio() {
  return (
    <section className="sec gridbg">
      <div className="wrap">
        <h1 className="h-xl">
          {INICIO.hero.tituloA} {INICIO.hero.tituloB}
        </h1>
      </div>
    </section>
  );
}
