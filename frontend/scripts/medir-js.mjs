// Orçamento de JS de primeira carga (CLAUDE.md §5, 03 §8, 06 §9), medido no build (`npm run build`).
//   - JS total da home ≤ 160 KB gzip;
//   - JS próprio (sem a base do Next.js/React) ≤ 30 KB gzip.
// A «base» são os `rootMainFiles` do build-manifest (React, React DOM e runtime/router do Next),
// comuns a todas as páginas. O resto dos <script src> da página é JS próprio.
// Falha (código 1) se algum limite for excedido. Uso: node scripts/medir-js.mjs [/caminho/ ...]
import { readFileSync } from "node:fs";
import { gzipSync } from "node:zlib";

const KB = 1024;
const LIMITE_TOTAL = 160 * KB;
const LIMITE_PROPRIO = 30 * KB;

const manifesto = JSON.parse(readFileSync(".next/build-manifest.json", "utf8"));
const base = new Set(manifesto.rootMainFiles.map((f) => `/_next/${f}`));

const htmlDe = (caminho) => {
  const nome = caminho.replace(/^\/|\/$/g, "") || "index";
  return readFileSync(`.next/server/app/${nome}.html`, "utf8");
};

const kb = (n) => `${(n / KB).toFixed(1)} KB`;
const caminhos = process.argv.slice(2).length ? process.argv.slice(2) : ["/"];
let falhou = false;

for (const caminho of caminhos) {
  // Os polyfills (nomodule) não são descarregados pelos browsers modernos.
  const srcs = [
    ...new Set(
      [...htmlDe(caminho).matchAll(/<script[^>]*>/g)]
        .map((m) => m[0])
        .filter((t) => !/nomodule/i.test(t))
        .map((t) => /src="([^"]+)"/.exec(t)?.[1]?.split("?")[0])
        .filter((s) => s?.startsWith("/_next/")),
    ),
  ];
  let totalBase = 0;
  let totalProprio = 0;
  const linhas = [];
  for (const src of srcs) {
    const gz = gzipSync(readFileSync(`.next/${src.slice("/_next/".length)}`), { level: 9 }).length;
    const eBase = base.has(src);
    if (eBase) totalBase += gz;
    else totalProprio += gz;
    linhas.push(`${kb(gz).padStart(9)}  ${eBase ? "base   " : "próprio"}  ${src}`);
  }
  const total = totalBase + totalProprio;
  console.log(`${caminho} (gzip)\n${linhas.join("\n")}`);
  console.log(`  base ${kb(totalBase)} · próprio ${kb(totalProprio)} · total ${kb(total)}`);
  if (total > LIMITE_TOTAL) {
    console.error(`  ✗ JS total ${kb(total)} > ${kb(LIMITE_TOTAL)}`);
    falhou = true;
  }
  if (totalProprio > LIMITE_PROPRIO) {
    console.error(`  ✗ JS próprio ${kb(totalProprio)} > ${kb(LIMITE_PROPRIO)}`);
    falhou = true;
  }
}

if (falhou) process.exit(1);
console.log("Orçamento de JS cumprido.");
