# dados-iniciais — dados oficiais para `carregar_dados_oficiais`

O ficheiro `dados-oficiais.json` é lido pelo comando `python manage.py carregar_dados_oficiais`. O comando é idempotente: usa `update_or_create` pelo slug (ou pela `chave`, nas participações).

| Bloco | Origem | Estado ao carregar |
|---|---|---|
| `organizacao`, `canais` | Documentação Oficial §1–§4 e §13 | Canais só públicos com `confirmado: true` (apenas o YouTube) |
| `areas` (7), `principios` (9), `padroes` (5) | §3, §5 e §10 | **Publicado** (texto institucional) |
| `metodo` (8 passos) | §9. As descrições curtas de cada passo são uma condensação editorial: **rever** antes de publicar | Publicado |
| `projectos` (5) | §6 + respostas de 06/12/2026 | Fases confirmadas. AgroIntel publicado; os restantes em rascunho (ver `00` §3) |
| `membros` (5) | §7: áreas funcionais e contributo; **sem cargos** | **Publicado**. Todas as funções validadas; fotos autorizadas (Rúben sem foto) |
| `participacoes` (8) | Lista interna | LISPA JumpStart e ANGOTIC **publicadas** (participação); as restantes em rascunho |
| `areas_investigacao` | — | Vazio: preencher no admin |

**Notas para a implementação:**
- `fase_confirmada` e `papel_confirmado` não são campos do modelo. O comando escreve-os nas `notas_internas` e mostra um aviso.
- `foto_origem_legado` indica a foto no site antigo (`legacy/media/team/…`). O comando só carrega a foto para o Cloudinary se `autoriza_foto` for `true`.
- `logotipo_origem` da Nexa: `brand-assets/images/logo-nexa.png`.
- **Não** existem dados da Teresa, do "Cientificando AI" nem de "1.º lugar". Não acrescentar.
