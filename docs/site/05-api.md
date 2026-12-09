# 05 — Contrato da API v1

**Princípios:**
- Base `/api/v1/`; JSON `snake_case`; datas ISO 8601.
- URLs de imagem absolutas, sempre com `largura`, `altura` e `alt`.
- **Público só GET**, só conteúdo publicado.
- Etiquetas legíveis em PT-PT junto de cada enum (`fase` + `fase_rotulo`).
- Erros: `{"detail": "…"}` ou `{"erros": {"campo": ["…"]}}`.
- Cabeçalhos dos GET: `Cache-Control: public, max-age=60, s-maxage=300, stale-while-revalidate=86400` e `ETag`.
- O schema OpenAPI 3.1 está em `/api/schema/`; a documentação navegável em `/api/schema/docs/` (só em dev e preview).

Todos os exemplos abaixo usam **dados reais da Documentação Oficial**. Onde aparecem fases, são as propostas de `00` §3, ainda por confirmar.

## Recursos

### `GET /organizacao/`
```json
{
  "nome": "Cientificando",
  "declaracao_identidade": "Somos uma organização de tecnologia e inteligência aplicada, construída para…",
  "proposito": "…", "visao": "…", "missao": "…", "missao_na_pratica": ["Investigar antes de propor", "…"],
  "proposta_valor": "Pensar profundamente o problema, construir correctamente a solução e criar tecnologia que seja realmente útil.",
  "assinaturas": { "institucional": "Tecnologia • Inteligência • Impacto", "proposito": "Analisar • Compreender • Transformar" },
  "localizacao": "Luanda, Angola",
  "email": "cientificando17@gmail.com",
  "whatsapp_url": "https://wa.me/244936069611",
  "tempo_resposta": "até 3 dias úteis",
  "canais": [ { "tipo": "youtube", "url": "https://www.youtube.com/@cientificando17", "identificador": "@cientificando17" } ],
  "google_verificacao": "gSAajwAjVubEhIEQJK6pklvLvGY2pnjoJkdVvfxAgA0"
}
```
Só canais com `confirmado=true`. `whatsapp_url` é `null` se `whatsapp_confirmado` for falso.

### `GET /institucional/` — blocos estáticos da marca num só pedido
```json
{
  "principios": [ { "nome": "Rigor", "descricao": "Trabalhar com evidência…", "icone": "ruler" } ],
  "metodo": [ { "numero": 1, "fase": "analisar", "fase_rotulo": "Analisar", "nome": "Identificar", "descricao": "O problema e o beneficiário." } ],
  "padroes": [ { "nome": "Seguro", "descricao": "…", "icone": "shield-check" } ]
}
```

### `GET /areas/` e `GET /areas/{slug}/`
Na lista: `slug`, `nome`, `icone`, `resumo`, `entregaveis[]`, `ordem`. No detalhe, acresce `descricao` (Markdown), `seo_descricao` e `projectos[]` (resumo dos projectos publicados da área).

### `GET /projectos/?area=<slug>&destaque=true`
```json
{
  "count": 5,
  "escala_fases": [ {"valor":"ideia","rotulo":"Ideia"}, {"valor":"descoberta","rotulo":"Descoberta"}, "… 7 posições" ],
  "results": [
    {
      "slug": "agrointel", "nome": "AgroIntel", "tipo": "iniciativa", "tipo_rotulo": "Iniciativa",
      "etiqueta": "Agricultura", "resumo": "Apoio à decisão no sector agrícola…",
      "area": { "slug": "dados", "nome": "Dados e sistemas inteligentes", "icone": "database" },
      "fase": "prototipo", "fase_rotulo": "Protótipo", "fase_posicao": 2, "fase_actualizada_em": "2026-12-06",
      "participacao_destaque": null,
      "logotipo": null, "capa": null, "destaque": true
    }
  ]
}
```
- `fase_posicao` é o índice na `escala_fases` (0–6); a UI do pipeline usa-o directamente.
- `participacao_destaque` é a participação publicada de papel mais alto (ex.: `{ "papel_rotulo": "Finalista", "programa": "Acelera Angola–Orange" }`).

### `GET /projectos/{slug}/`
Todos os campos da lista, mais:
- `problema`, `publico`, `visao` (Markdown);
- `pilares_visao[]` (`titulo`, `descricao`, `icone`);
- `sensivel`, `aviso_dominio_sensivel`;
- `responsavel_area` e `responsavel_area_rotulo`;
- `titularidade` e `titularidade_rotulo`;
- `marcos[]` (`titulo`, `estado`, `data`, `evidencia_url`);
- `parceiros[]` (só confirmados), `tecnologias[]`, `links[]`;
- `participacoes[]` (publicadas);
- `seo_descricao`, `relacionados[]` (2 projectos).

### `GET /membros/`
```json
[ { "slug": "diano-c-budimbo-ja", "nome": "Diano C. Budimbo Já", "fundador": true,
    "areas": [ {"valor": "direccao", "rotulo": "Direcção e Estratégia"}, {"valor": "engenharia", "rotulo": "Engenharia e Produto"} ],
    "contributo": "Direcção institucional, orientação estratégica, produto e liderança tecnológica.",
    "foto": null, "linkedin_url": null, "github_url": null } ]
```
`foto` é `null` se não houver autorização. **Não existe o campo `cargo`.**

### `GET /participacoes/?projecto=<slug>`
Campos: `programa`, `organizador`, `edicao`, `data`, `papel`, `papel_rotulo`, `quem`, `projecto` (slug e nome), `categoria`, `evidencia_url`, `nota`. O `evidencia_ficheiro` nunca é exposto.

### `GET /artigos/?categoria=<slug>&page=1` e `GET /artigos/{slug}/`
- Lista paginada (12 por página): `slug`, `titulo`, `resumo`, `categoria`, `autor` (nome e slug), `publicado_em`, `tempo_leitura`, `capa`.
- O detalhe acresce `corpo` (Markdown), `seo_descricao` e `relacionados[]`.

### `GET /videos/` e `GET /investigacao/`
- Vídeos: `titulo`, `url_youtube`, `publicado_em`, `destaque`.
- Áreas de investigação activas: `nome`, `descricao`, `icone`.

### `GET /paginas-legais/{slug}/`
`titulo`, `conteudo` (Markdown), `actualizada_em`.

### `GET /mapa-do-site/`
Slugs e `actualizado_em` de projectos, áreas e artigos publicados (usado por `sitemap.ts`).

### `POST /contactos/` (só para o frontend)
- **Cabeçalhos:** `X-Frontend-Key: <segredo>`, `X-Visitor-IP: <ip>`.
- **Corpo:**
```json
{ "nome": "Ana Silva", "email": "ana@empresa.ao", "organizacao": "Empresa, Lda.", "tipo": "software",
  "mensagem": "Precisamos de…", "consentimento": true, "website": "", "turnstile_token": "…" }
```
- **Respostas:**
  - `201 {"ok": true}`;
  - `400 {"erros": {...}}` com mensagens PT-PT (nome de 2 a 150 caracteres, e-mail válido, mensagem de 20 a 5000, consentimento obrigatório);
  - `403` sem chave;
  - `429 {"detail": "Demasiados pedidos. Tente novamente mais tarde."}`.
- Honeypot (`website`) preenchido → `201` sem gravar nem enviar.

`GET /contactos/tipos/` devolve `[{"valor":"software","rotulo":"Desenvolvimento de software","icone":"code-xml"}, …]`.

### `POST /api/revalidate` (no **frontend**, chamado pelo backend)
- Cabeçalho `x-revalidate-secret`. Corpo `{"tags": ["projectos", "projecto:agrointel"]}`.
- O frontend compara o segredo em tempo constante e chama `revalidateTag` para cada tag.

## Geração de tipos (frontend)

```bash
python manage.py spectacular --file ../frontend/src/lib/api/schema.yaml --validate
cd ../frontend && npx openapi-typescript src/lib/api/schema.yaml -o src/lib/api/schema.d.ts
```
O CI do frontend falha se o `schema.d.ts` gerado diferir do que está no repositório.
