/**
 * Lighthouse CI (06 §9 e CLAUDE.md §5): mobile, contra `next start` e o backend com os dados oficiais.
 * Não há artigos publicados nos dados oficiais; quando houver, acrescentar um URL de artigo.
 */
module.exports = {
  ci: {
    collect: {
      url: [
        "http://localhost:3000/",
        "http://localhost:3000/portfolio/nexa/",
        "http://localhost:3000/organizacao/",
      ],
      startServerCommand: "npm run start",
      startServerReadyPattern: "Ready",
      numberOfRuns: 3,
      settings: { chromeFlags: "--headless=new --no-sandbox" },
    },
    assert: {
      assertMatrix: [
        {
          matchingUrlPattern: ".*",
          assertions: {
            "categories:performance": ["error", { minScore: 0.95 }],
            "categories:accessibility": ["error", { minScore: 1 }],
            "categories:best-practices": ["error", { minScore: 1 }],
            "categories:seo": ["error", { minScore: 1 }],
            "largest-contentful-paint": ["error", { maxNumericValue: 2000 }],
            "cumulative-layout-shift": ["error", { maxNumericValue: 0.05 }],
          },
        },
        {
          // JS total da home ≤ 160 KB gzip (bytes transferidos). O JS próprio (≤ 30 KB gzip, sem a
          // base do Next.js/React) é verificado por `npm run orcamento:js`, que separa os dois.
          matchingUrlPattern: "^http://localhost:3000/$",
          assertions: {
            "resource-summary:script:size": ["error", { maxNumericValue: 160 * 1024 }],
          },
        },
      ],
    },
    upload: { target: "filesystem", outputDir: ".lighthouseci" },
  },
};
