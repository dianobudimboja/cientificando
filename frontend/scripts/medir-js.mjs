// Mede o JS de primeira carga de uma página (gzip), a partir dos <script src> do HTML.
import { gzipSync } from "node:zlib";

const base = process.env.BASE_URL ?? "http://localhost:3000";
const caminhos = process.argv.slice(2).length ? process.argv.slice(2) : ["/"];
for (const caminho of caminhos) {
  const html = await (await fetch(base + caminho)).text();
  // Os polyfills (nomodule) não são descarregados pelos browsers modernos.
  const tags = [...html.matchAll(/<script[^>]*>/g)]
    .map((m) => m[0])
    .filter((t) => !/nomodule/i.test(t));
  const srcs = [...new Set(tags.map((t) => /src="([^"]+)"/.exec(t)?.[1]).filter(Boolean))];
  let total = 0;
  const linhas = [];
  for (const src of srcs) {
    if (!src.startsWith("/")) continue;
    const corpo = Buffer.from(await (await fetch(base + src)).arrayBuffer());
    const gz = gzipSync(corpo, { level: 9 }).length;
    total += gz;
    linhas.push(`${(gz / 1024).toFixed(1).padStart(6)} KB  ${src}`);
  }
  console.log(`${caminho}: ${(total / 1024).toFixed(1)} KB gzip em ${linhas.length} ficheiros`);
  console.log(linhas.join("\n"));
}
