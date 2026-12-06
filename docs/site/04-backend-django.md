# 04 — Backend Django + DRF

## 1. Versões e dependências

| Pacote | Versão | Nota |
|---|---|---|
| Python | 3.12 ou 3.13 | |
| Django | 6.0.x | Fixar a última patch; passar a 6.1 só quando **todas** as dependências a suportarem oficialmente (verificar no CI) |
| djangorestframework | 3.17.x | |
| drf-spectacular (+ sidecar) | última 0.x | Pinar e rever o diff do schema a cada actualização (a biblioteca fica deliberadamente abaixo de 1.0) |
| django-filter, django-cors-headers, django-environ | últimas | |
| django-unfold | última | Tema do admin; confirmar a compatibilidade com Django 6.0 nas *release notes* antes de fixar |
| django-simple-history | ≥ 3.9 | Suporta Django 6.0 e 6.1 |
| django-otp, django-axes | últimas | 2FA e limite de tentativas no admin |
| django-cloudinary-storage, cloudinary | últimas | Media |
| whitenoise, gunicorn, psycopg[binary] | últimas | |
| sentry-sdk | última | |
| **Desenvolvimento:** pytest, pytest-django, factory-boy, pytest-cov, ruff, mypy, django-stubs, djangorestframework-stubs | | |

## 2. Configuração (`config/settings/`)

- `base.py`: apps, middleware, DRF, spectacular, Unfold, i18n (`LANGUAGE_CODE="pt-pt"`, `TIME_ZONE="Africa/Luanda"`), storage, logging.
- `dev.py`: `DEBUG=True`, consola de e-mail, storage local.
- `prod.py`: segurança completa (`03` §7), Cloudinary, SMTP ou Resend, Sentry.
- `test.py`: BD de teste, password hasher rápido, e-mail em memória.
- **Configuração por ambiente** com `django-environ`. **Falhar no arranque** se faltar uma variável obrigatória em produção.
- `DJANGO_SETTINGS_MODULE` por variável. Não existe lógica de "detectar ambiente" no código.

Variáveis: ver `10` §3.

## 3. App `nucleo` — base comum

```python
class Carimbado(models.Model):            # abstracto
    criado_em = models.DateTimeField(auto_now_add=True)
    actualizado_em = models.DateTimeField(auto_now=True)
    class Meta: abstract = True

class EstadoEditorial(models.TextChoices):
    RASCUNHO = "rascunho", "Rascunho"
    REVISAO = "revisao", "Em revisão"
    PUBLICADO = "publicado", "Publicado"
    ARQUIVADO = "arquivado", "Arquivado"

class Publicavel(Carimbado):              # abstracto
    estado_editorial = models.CharField(max_length=12, choices=EstadoEditorial, default=EstadoEditorial.RASCUNHO, db_index=True)
    publicado_em = models.DateTimeField(null=True, blank=True)
    ordem = models.PositiveSmallIntegerField(default=0)
    objects = PublicavelManager()         # .publicados()
    def validar_publicacao(self) -> list[str]: return []   # sobrescrito por cada modelo
    def clean(self):
        if self.estado_editorial == EstadoEditorial.PUBLICADO:
            erros = self.validar_publicacao()
            if erros: raise ValidationError(erros)
    class Meta: abstract = True
```

Inclui ainda:
- `validators.py`: `validar_texto_institucional(texto)`, que rejeita "CEO", "CTO", "COO", "CFO", "Chief", "Head of", "Lead", "TODO", "lorem", "de ponta", "revolucion*", "disruptiv*", "world-class" e "líder de mercado", sem distinção de maiúsculas;
- `SlugUnicoMixin` (slug automático a partir do nome, sem acentos);
- `enums.py` com os enums oficiais (§5).

## 4. Modelos por app

### `institucional`
- **`Organizacao`** (singleton):
  - `nome`, `declaracao_identidade`, `proposito`, `visao`, `missao`, `missao_na_pratica` (JSON: lista);
  - `proposta_valor`, `assinatura_institucional`, `assinatura_proposito`;
  - `localizacao` ("Luanda, Angola"), `email_publico`;
  - `whatsapp_numero` + `whatsapp_confirmado`;
  - `tempo_resposta` (ex.: "até 3 dias úteis");
  - `google_verificacao`.
- **`Canal`**:
  - `tipo` (youtube, instagram, linkedin, github, outro), `url`, `identificador` (ex.: @cientificando17);
  - `confirmado` (bool; §13: só canais confirmados são públicos);
  - `ordem`.
- **`AreaActuacao`** (Publicavel):
  - `slug` (engenharia-de-software…), `nome`, `icone` (nome Lucide, validado contra uma lista), `resumo` (≤ 220), `descricao` (Markdown);
  - `entregaveis` (JSON: lista ≤ 6), `seo_descricao`;
  - as 7 áreas da Documentação Oficial §5.
- **`Principio`**: `nome`, `descricao`, `icone`, `ordem` (os 9 da §3).
- **`PassoMetodo`**: `numero` (1–8), `fase` (analisar, compreender, transformar), `nome`, `descricao` (o ciclo da §9).
- **`PadraoEngenharia`**: `nome`, `descricao`, `icone`, `ordem` (os 5 da §10).
- **`PaginaLegal`**: `slug` (privacidade, termos), `titulo`, `conteudo` (Markdown), `actualizada_em`.

### `portfolio`
- **`Projecto`** (Publicavel, com histórico):
  - `nome`, `slug`, `tipo` (produto_proprio, iniciativa, em_parceria);
  - `institucional` (bool, obrigatório `True` para publicar);
  - `area` (FK AreaActuacao), `etiqueta` (≤ 32), `resumo` (≤ 180);
  - `fase` (enum FASES), `fase_actualizada_em` (date);
  - `problema` (≤ 800), `publico` (≤ 200), `visao` (Markdown);
  - `pilares_visao` (inline: `titulo`, `descricao`, `icone`);
  - `sensivel` (bool), `aviso_dominio_sensivel`;
  - `responsavel_area` (enum AREAS_FUNCIONAIS), `titularidade` (cientificando, em_formalizacao, parceria);
  - `logotipo` (opcional), `capa` (opcional), `destaque` (bool), `seo_descricao`.
- **`Marco`** (inline): `projecto`, `titulo`, `estado` (concluido, previsto), `data`, `evidencia_url`, `ordem`.
- **`Parceiro`** (M2M com through): `nome`, `url`, `confirmado`.
- **`Tecnologia`** (M2M): `nome`.
- **`LinkPublico`** (inline): `rotulo`, `url`, `tipo` (site, demo, repositorio, documento).

### `pessoas`
- **`Membro`** (Publicavel, com histórico):
  - `nome_publico`, `slug`, `fundador` (bool, único via `UniqueConstraint(condition=Q(fundador=True))`);
  - `areas` (ArrayField ou M2M de enum AREAS_FUNCIONAIS, 1–2), `contributo` (≤ 220);
  - `funcao_validada` (bool);
  - `autoriza_foto` (bool), `autorizacao_registada_em` (date), `foto` (4:5);
  - `linkedin_url`, `github_url`.
  - **Não existe o campo "cargo".**

### `participacoes`
- **`Programa`**: `nome_oficial`, `organizador`, `url`.
- **`Participacao`** (Publicavel, com histórico):
  - `programa` (FK), `edicao`, `data`;
  - `papel` (enum PAPEIS);
  - `quem` (organizacao, membros); `membros` (M2M opcional);
  - `projecto` (FK opcional);
  - `categoria` (obrigatória se vencedor), `evidencia_url`, `evidencia_ficheiro` (privado, não exposto na API), `nota` (≤ 200).

### `conhecimento`
- **`Categoria`**: `nome`, `slug`.
- **`Artigo`** (Publicavel):
  - `titulo`, `slug`, `resumo` (≤ 220), `categoria`, `autor` (FK Membro);
  - `corpo` (Markdown), `capa`, `tempo_leitura` (calculado no `save`), `seo_descricao`.
- **`Video`**: `titulo`, `url_youtube`, `publicado_em`, `destaque`. Sem embed automático.
- **`AreaInvestigacao`**: `nome`, `descricao`, `icone`, `ordem`, `activa`.

### `contactos`
- **`PedidoContacto`**:
  - `nome`, `email`, `organizacao`, `tipo` (software, ia, dados, produto, parceria, imprensa_programa, outro), `mensagem`;
  - `consentimento` (bool, obrigatório);
  - `estado` (novo, em_analise, respondido, arquivado), `notas_internas`, `atribuido_a` (FK User);
  - `ip_hash` (SHA-256 com sal, nunca o IP em claro), `user_agent` (truncado), `criado_em`.
  - Retenção: comando `limpar_contactos_antigos` (meses configurável, por defeito 24).

### `publicacao`
- `signals.py`: revalidação do frontend (`03` §5), com o mapa modelo → tags.
- `services.py`: `publicar(obj, utilizador)`, que verifica a permissão do grupo Direcção, corre `full_clean()`, define `publicado_em` e regista no histórico.
- Painel inicial do Unfold (`03` §4).

## 5. Enums oficiais e regras de publicação

```python
class Fase(models.TextChoices):            # Documentação Oficial §6
    IDEIA="ideia","Ideia"; DESCOBERTA="descoberta","Descoberta"; PROTOTIPO="prototipo","Protótipo"
    MVP="mvp","MVP"; PILOTO="piloto","Piloto"; PRODUCAO="producao","Em produção"
    MANUTENCAO="manutencao","Em manutenção"; SUSPENSO="suspenso","Suspenso"; ENCERRADO="encerrado","Encerrado"
FASES_PUBLICAVEIS = {DESCOBERTA, PROTOTIPO, MVP, PILOTO, PRODUCAO, MANUTENCAO, ENCERRADO}
ESCALA_PIPELINE = [IDEIA, DESCOBERTA, PROTOTIPO, MVP, PILOTO, PRODUCAO, MANUTENCAO]   # 7 posições (UI)

class Papel(models.TextChoices):           # §6, §12, §13
    REGISTO="registo","Registo"; CANDIDATURA="candidatura","Candidatura"; PARTICIPACAO="participacao","Participação"
    SELECCIONADO="seleccionado","Seleccionado"; FINALISTA="finalista","Finalista"; VENCEDOR="vencedor","Vencedor"
PAPEIS_PUBLICAVEIS = {PARTICIPACAO, SELECCIONADO, FINALISTA, VENCEDOR}
PAPEIS_COM_EVIDENCIA = {SELECCIONADO, FINALISTA, VENCEDOR}

class AreaFuncional(models.TextChoices):   # §7
    DIRECCAO="direccao","Direcção e Estratégia"; ENGENHARIA="engenharia","Engenharia e Produto"
    DADOS="dados","Dados e Inteligência"; FINANCAS="financas","Finanças e Administração"
    NEGOCIOS="negocios","Negócios e Crescimento"; COMUNICACAO="comunicacao","Comunicação e Relações Institucionais"
```

`validar_publicacao()`, executada no `clean()` quando o estado passa a "publicado":

| Modelo | Regra | Mensagem |
|---|---|---|
| Projecto | `institucional` tem de ser verdadeiro | "Só projectos institucionais podem ser publicados (Documentação Oficial §6)." |
| Projecto | `fase` em `FASES_PUBLICAVEIS` | "A fase «Ideia»/«Suspenso» não é publicável." |
| Projecto | `problema`, `publico`, `resumo` e `fase_actualizada_em` preenchidos | "Preencha o problema, o público e a data da fase." |
| Projecto | `sensivel` implica `aviso_dominio_sensivel` | "Projectos em domínios sensíveis exigem aviso (§10)." |
| Projecto | links de tipo "site" ou "demo" só com fase ≥ piloto | "Só projectos em piloto ou produção podem ter link de utilização." |
| Marco | "concluído" exige data | |
| Membro | `funcao_validada` | "A função tem de ser validada internamente antes de publicar (§7)." |
| Membro | foto só com `autoriza_foto` | "Sem autorização registada, a foto não é publicada." |
| Participação | `papel` em `PAPEIS_PUBLICAVEIS` | "Registo e candidatura não são publicáveis como resultado." |
| Participação | papel em `PAPEIS_COM_EVIDENCIA` exige `evidencia_url` ou ficheiro | "Finalista, seleccionado e vencedor exigem evidência (§6)." |
| Participação | vencedor exige `categoria` | |
| Todos os textos publicados | `validar_texto_institucional` | "Termo não permitido: «CEO» (Documentação Oficial §7 e §13)." |

Aviso (não bloqueia): `fase_actualizada_em` com mais de 180 dias aparece no painel do admin.

## 6. Admin (Unfold)

- Navegação lateral agrupada: **Conteúdo** (Projectos, Áreas, Artigos, Vídeos), **Organização** (Organização, Equipa, Princípios, Método, Padrões, Canais, Páginas legais), **Participações**, **Contactos**, **Sistema** (Utilizadores, Grupos, Histórico).
- **Listagens:** estado editorial com badge colorido, fase, data da última actualização, filtros e pesquisa.
- **Formulários:** separadores (Geral · Conteúdo · Ficha · Marcos · SEO · Histórico), contadores de caracteres nos campos com limite, pré-visualização de Markdown, e um selector de ícone com a lista Lucide permitida.
- **Acções:**
  - "Submeter para revisão" (Editores);
  - "Publicar" e "Arquivar" (Direcção);
  - "Ver no site" (abre o URL do frontend);
  - "Revalidar no site" (força a revalidação).
- **Contactos:** listagem por estado, acções "Marcar como respondido" e "Atribuir a mim", exportação CSV (só Direcção).

## 7. Comandos de gestão

- `carregar_dados_oficiais`: carrega `docs/site/dados-iniciais/dados-oficiais.json` (organização, áreas, princípios, método, padrões, canais, projectos, membros, participações). É **idempotente** (`update_or_create` por slug) e respeita o `estado_editorial` do JSON, mas corre sempre `full_clean()`: um registo marcado como publicado que falhe as regras de §5 é carregado em **rascunho**, com aviso no terminal.
- `importar_legado --dsn <DATABASE_URL antigo>`: importa os `ContactSubmission` antigos para `PedidoContacto` (estado "arquivado") e **nada mais**. O conteúdo vem dos dados oficiais, não da BD antiga.
- `limpar_contactos_antigos --meses 24`.
- `verificar_conteudo`: corre `validar_publicacao()` em tudo o que está publicado (usado no CI e em cron mensal).

## 8. Testes (pytest)

- **Modelos:** cada regra de §5 com um caso válido e um inválido. Unicidade do fundador. Idempotência do slug.
- **API** (`05`): forma das respostas (comparadas com o schema), só publicados, 404 para rascunhos, paginação e filtros, `Cache-Control`, número de queries por endpoint (`django_assert_max_num_queries`).
- **Contactos:**
  - sem chave do frontend → 403;
  - Turnstile inválido → 400;
  - honeypot preenchido → 201 sem gravar;
  - 6.º pedido na hora → 429;
  - sucesso → 1 registo e 1 e-mail após o commit.
- **Revalidação:** o sinal envia as tags certas (mock), e uma falha de rede não levanta excepção.
- **Admin:** um Editor não consegue publicar; a Direcção consegue; o histórico regista o autor.
- **Cobertura:** ≥ 85% nas apps.
