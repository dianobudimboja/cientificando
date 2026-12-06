import { readFileSync } from "node:fs";
import { resolve } from "node:path";

import { Circle } from "lucide-react";

import { ICONES, iconePorNome } from "@/lib/icons";

describe("whitelist de ícones", () => {
  it("coincide com a do backend (apps/nucleo/icones.py)", () => {
    const caminho = resolve(process.cwd(), "../backend/apps/nucleo/icones.py");
    const fonte = readFileSync(caminho, "utf-8");
    const bloco = fonte.slice(fonte.indexOf("ICONES_PERMITIDOS"), fonte.indexOf(")\n\n"));
    const backend = [...bloco.matchAll(/"([a-z0-9-]+)"/g)].map((m) => m[1]);
    expect(backend.length).toBeGreaterThan(50);
    expect(Object.keys(ICONES).sort()).toEqual([...backend].sort());
  });

  it("um nome desconhecido cai em Circle e regista um aviso", () => {
    const aviso = vi.spyOn(console, "warn").mockImplementation(() => {});
    expect(iconePorNome("rocket")).toBe(Circle);
    expect(aviso).toHaveBeenCalledOnce();
    aviso.mockRestore();
  });
});
