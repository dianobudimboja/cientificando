import { render, screen } from "@testing-library/react";

import { PhaseTracker, descricaoFase } from "@/components/portfolio/PhaseTracker";

const ESCALA = [
  ["ideia", "Ideia"],
  ["descoberta", "Descoberta"],
  ["prototipo", "Protótipo"],
  ["mvp", "MVP"],
  ["piloto", "Piloto"],
  ["producao", "Produção"],
  ["manutencao", "Manutenção"],
].map(([valor, rotulo]) => ({ valor: valor!, rotulo: rotulo! }));

describe("PhaseTracker", () => {
  it("tem texto alternativo com a posição", () => {
    render(<PhaseTracker escala={ESCALA} posicao={2} faseRotulo="Protótipo" />);
    expect(screen.getByText("Fase actual: Protótipo, 3 de 7")).toBeInTheDocument();
  });

  it("marca as fases concluídas e a actual", () => {
    const { container } = render(<PhaseTracker escala={ESCALA} posicao={3} faseRotulo="MVP" />);
    const pontos = container.querySelectorAll("i");
    expect(pontos).toHaveLength(7);
    expect(container.querySelectorAll("i.feito")).toHaveLength(3);
    expect(pontos[3]).toHaveClass("actual");
    expect(container.querySelectorAll("i.actual")).toHaveLength(1);
  });

  it("mostra o nome da fase (não depende só da cor)", () => {
    render(<PhaseTracker escala={ESCALA} posicao={0} faseRotulo="Ideia" />);
    expect(screen.getByText("Ideia", { selector: "b" })).toBeInTheDocument();
  });

  it("escala completa no PhaseStage", () => {
    const { container } = render(
      <PhaseTracker escala={ESCALA} posicao={4} faseRotulo="Piloto" rotulos="escala" />,
    );
    expect(container.querySelector(".agora")).toHaveTextContent("Piloto");
  });

  it("rótulos da escala alinhados com os pontos e o último abreviado", () => {
    const { container } = render(
      <PhaseTracker escala={ESCALA} posicao={3} faseRotulo="MVP" rotulos="escala" />,
    );
    const rotulos = [...container.querySelectorAll<HTMLElement>(".g7 span")];
    expect(rotulos.map((r) => r.textContent)).toEqual(["Ideia", "Protótipo", "Piloto", "Manut."]);
    // Os do meio ficam centrados no ponto i de 6; as pontas encostam aos extremos.
    expect(rotulos[1]!.style.left).toContain("* 2 / 6");
    expect(rotulos[2]!.style.left).toContain("* 4 / 6");
    expect(rotulos[0]!.style.left).toBe("");
    expect(rotulos[3]!.style.left).toBe("");
  });

  it("suspenso ou encerrado não tem rastreador", () => {
    const { container } = render(
      <PhaseTracker escala={ESCALA} posicao={null} faseRotulo="Suspenso" />,
    );
    expect(container.querySelectorAll("i")).toHaveLength(0);
    expect(screen.getByText("Suspenso")).toBeInTheDocument();
    expect(descricaoFase("Suspenso", null, 7)).toBe("Fase actual: Suspenso");
  });
});
