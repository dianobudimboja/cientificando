import "server-only";

import { readFile } from "node:fs/promises";
import { join } from "node:path";

import { ImageResponse } from "next/og";

export const TAMANHO_OG = { width: 1200, height: 630 };

type Opcoes = {
  kicker: string;
  titulo: string;
  resumo?: string;
  /** Rastreador de fases (projectos): posição 0–6 e rótulo. */
  fase?: { posicao: number | null; rotulo: string; total: number };
};

const NAVY = "#0E1B33";
const AZUL = "#2563EB";
const AZUL_300 = "#8FB4FF";
const ON_DARK = "#C9D3E3";
const LINHA = "rgba(255,255,255,0.14)";

/**
 * Imagem de partilha 1200×630 a partir dos tokens (07 §8): grelha navy, título e fase.
 * Usa a fonte por omissão do next/og (as fontes da marca só existem em woff2).
 */
export async function imagemPartilha({ kicker, titulo, resumo, fase }: Opcoes) {
  const logo = await readFile(
    join(process.cwd(), "public/brand/horizontal-negativo.svg"),
    "base64",
  );
  const total = fase?.total ?? 7;
  return new ImageResponse(
    <div
      style={{
        width: "100%",
        height: "100%",
        display: "flex",
        flexDirection: "column",
        justifyContent: "space-between",
        padding: "64px 72px",
        backgroundColor: NAVY,
        backgroundImage:
          "linear-gradient(rgba(255,255,255,0.05) 1px, transparent 1px), linear-gradient(90deg, rgba(255,255,255,0.05) 1px, transparent 1px)",
        backgroundSize: "72px 72px",
        color: "#fff",
      }}
    >
      {/* eslint-disable-next-line @next/next/no-img-element -- next/og só aceita <img> */}
      <img src={`data:image/svg+xml;base64,${logo}`} width={266} height={50} alt="" />
      <div style={{ display: "flex", flexDirection: "column", gap: 20 }}>
        <div
          style={{
            display: "flex",
            alignItems: "center",
            gap: 14,
            fontSize: 22,
            letterSpacing: 4,
            textTransform: "uppercase",
            color: AZUL_300,
          }}
        >
          <div style={{ width: 12, height: 12, borderRadius: 6, backgroundColor: AZUL }} />
          {kicker}
        </div>
        <div style={{ fontSize: titulo.length > 40 ? 60 : 84, fontWeight: 700, lineHeight: 1.05 }}>
          {titulo}
        </div>
        {resumo ? (
          <div style={{ fontSize: 28, lineHeight: 1.4, color: ON_DARK, maxWidth: 940 }}>
            {resumo.length > 140 ? `${resumo.slice(0, 137)}…` : resumo}
          </div>
        ) : null}
      </div>
      {fase ? (
        <div style={{ display: "flex", alignItems: "center", gap: 28 }}>
          {fase.posicao !== null ? (
            <div
              style={{ display: "flex", alignItems: "center", width: 520, position: "relative" }}
            >
              <div
                style={{
                  position: "absolute",
                  left: 8,
                  right: 8,
                  top: 9,
                  height: 2,
                  backgroundColor: LINHA,
                }}
              />
              <div
                style={{
                  position: "absolute",
                  left: 8,
                  top: 9,
                  height: 2,
                  width: `${(504 * fase.posicao) / (total - 1)}px`,
                  backgroundColor: AZUL,
                }}
              />
              <div style={{ display: "flex", justifyContent: "space-between", width: "100%" }}>
                {Array.from({ length: total }, (_, i) => (
                  <div
                    key={i}
                    style={{
                      width: 20,
                      height: 20,
                      borderRadius: 10,
                      backgroundColor: i < fase.posicao! ? AZUL : NAVY,
                      border: `3px solid ${i <= fase.posicao! ? AZUL : LINHA}`,
                      boxShadow: i === fase.posicao ? `0 0 0 6px rgba(37,99,235,0.35)` : "none",
                    }}
                  />
                ))}
              </div>
            </div>
          ) : null}
          <div style={{ fontSize: 30, fontWeight: 700, color: AZUL_300 }}>{fase.rotulo}</div>
        </div>
      ) : (
        <div style={{ fontSize: 24, color: ON_DARK }}>cientificando.vercel.app</div>
      )}
    </div>,
    TAMANHO_OG,
  );
}
