# brand-assets — activos oficiais da marca (Anexo A, Documentação Oficial v2.1)

| Pasta | Conteúdo | Destino no frontend |
|---|---|---|
| `fonts/` | Inter e Space Grotesk, variáveis (wght 400–700), subset latino com PT, WOFF2 | `frontend/src/fonts/` (via `next/font/local`) |
| `logos/` | Logótipo horizontal e vertical (cor/negativo), símbolo (cor/negativo), selo secundário — SVG com texto em curvas | `frontend/public/brand/` |
| `favicons/` | `favicon.ico` (16/32/48), `favicon.svg`, `apple-touch-icon-180.png`, `android-192/512.png` | `frontend/src/app/` (`favicon.ico`, `icon.svg`, `apple-icon.png`) e `frontend/public/` (`icon-192.png`, `icon-512.png`; ver `09` Fase 1) |
| `images/og-image.png` | Imagem de partilha 1200×630 | `frontend/src/app/opengraph-image.png` |
| `images/logo-nexa.png` | Logo do produto Nexa (identidade própria) | carregar no admin (`/gestao/`) como logótipo do projecto Nexa → Cloudinary |

Licenças das fontes: SIL Open Font License 1.1 (uso comercial livre).
Não editar os SVG à mão; não recriar o logótipo com texto.
