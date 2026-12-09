import type { NextConfig } from "next";

import { errosDeAmbiente } from "./src/lib/validar-ambiente";

// Fase 9, ponto 10: configuração inválida falha o build (nunca mostra valores).
const errosAmbiente = errosDeAmbiente(process.env);
if (errosAmbiente.length > 0) {
  throw new Error(`Configuração inválida:\n- ${errosAmbiente.join("\n- ")}`);
}

const emDesenvolvimento = process.env.NODE_ENV !== "production";
const apiUrl = new URL(process.env.API_URL ?? "http://localhost:8000");
const apiLocal = ["localhost", "127.0.0.1"].includes(apiUrl.hostname);

/** Imagens: Cloudinary (produção) e o próprio backend (media em desenvolvimento). */
const origensDeImagem = ["https://res.cloudinary.com", apiUrl.origin];

const csp = [
  "default-src 'self'",
  // Next.js injecta scripts inline de hidratação; nonces obrigariam a renderização dinâmica (sem SSG).
  `script-src 'self' 'unsafe-inline'${emDesenvolvimento ? " 'unsafe-eval'" : ""} https://challenges.cloudflare.com`,
  "style-src 'self' 'unsafe-inline'",
  `img-src 'self' data: blob: ${origensDeImagem.join(" ")}`,
  "font-src 'self'",
  `connect-src 'self' https://challenges.cloudflare.com${emDesenvolvimento ? " ws:" : ""}`,
  "frame-src https://challenges.cloudflare.com",
  "frame-ancestors 'none'",
  "form-action 'self'",
  "base-uri 'self'",
  "object-src 'none'",
  ...(emDesenvolvimento ? [] : ["upgrade-insecure-requests"]),
].join("; ");

/** Em todas as respostas (documentos e ficheiros estáticos). */
const cabecalhosGerais = [
  { key: "X-Content-Type-Options", value: "nosniff" },
  { key: "X-Frame-Options", value: "DENY" },
  { key: "Referrer-Policy", value: "strict-origin-when-cross-origin" },
  { key: "Strict-Transport-Security", value: "max-age=63072000; includeSubDomains; preload" },
  { key: "Cross-Origin-Opener-Policy", value: "same-origin" },
];

/**
 * Só nos documentos HTML: a CSP e a Permissions-Policy aplicam-se ao documento que as recebe e não
 * têm efeito em scripts, folhas de estilo, fontes ou imagens. Enviá-las com cada ficheiro estático
 * só acrescentava ≈ 0,6 KB de cabeçalhos por pedido.
 */
const cabecalhosDeDocumento = [
  { key: "Content-Security-Policy", value: csp },
  {
    key: "Permissions-Policy",
    value: "camera=(), microphone=(), geolocation=(), interest-cohort=()",
  },
];

/** Todas as rotas excepto /_next/static/ e ficheiros com extensão estática. */
const rotasDeDocumento =
  "/:path((?!_next/static/)(?!.*\\.(?:js|css|woff2|png|svg|ico|webmanifest)$).*)";

const config: NextConfig = {
  // Páginas `page.dev.tsx` (ex.: o guia de estilo em /_estilo/) só existem em desenvolvimento:
  // no build de produção não são rotas (404 e fora do sitemap).
  pageExtensions: emDesenvolvimento ? ["dev.tsx", "tsx", "ts"] : ["tsx", "ts"],
  trailingSlash: true,
  poweredByHeader: false,
  reactStrictMode: true,
  images: {
    formats: ["image/avif", "image/webp"],
    remotePatterns: [
      { protocol: "https", hostname: "res.cloudinary.com" },
      {
        protocol: apiUrl.protocol.replace(":", "") as "http" | "https",
        hostname: apiUrl.hostname,
        port: apiUrl.port,
        pathname: "/media/**",
      },
    ],
    // Só quando a própria API é local (dev, CI e builds locais); em produção a media é Cloudinary.
    dangerouslyAllowLocalIP: emDesenvolvimento || apiLocal,
  },
  async headers() {
    return [
      { source: "/:path*", headers: cabecalhosGerais },
      { source: rotasDeDocumento, headers: cabecalhosDeDocumento },
    ];
  },
  async redirects() {
    // 02 §5: URLs do site anterior.
    const permanente = (source: string, destination: string) => ({
      source,
      destination,
      // 301 explícito (02 §5): o "permanent" do Next devolve 308.
      statusCode: 301 as const,
    });
    return [
      permanente("/sobre/", "/organizacao/"),
      permanente("/servicos/", "/solucoes/"),
      permanente("/ia/", "/solucoes/inteligencia-artificial/"),
      permanente("/investigacao/", "/conhecimento/#investigacao"),
      permanente("/divulgacao/", "/conhecimento/"),
      permanente("/insights/", "/conhecimento/"),
      permanente("/insights/:slug/", "/conhecimento/artigos/:slug/"),
      permanente("/projectos/", "/portfolio/"),
      permanente("/projectos/:slug/", "/portfolio/:slug/"),
      permanente("/equipa/", "/organizacao/equipa/"),
      permanente("/equipa/:slug/", "/organizacao/equipa/"),
      permanente("/carreiras/", "/organizacao/colaborar/"),
      permanente("/contacto/obrigado/", "/contacto/enviado/"),
    ];
  },
};

export default config;
