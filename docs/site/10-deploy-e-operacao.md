# 10 — Deploy, lançamento e operação

## 1. Alojamento (plano gratuito, em produção desde 07/12/2026)

| Peça | Serviço | Configuração | Limitações do plano gratuito |
|---|---|---|---|
| Frontend | **Vercel Hobby** (`cientificando.vercel.app`) | *Root Directory* = `frontend`; Node 22 (`engines` do `package.json`) | Funções até 300 s; a Server Action do contacto pede `maxDuration = 100` |
| Backend | **Render Free**, Web Service Docker (`backend/Dockerfile`), em `https://cientificando-api.onrender.com` | Ramo `plataforma-v3` até ao merge; depois `main`. *Health Check Path*: `/static/admin/css/base.css`. *Docker Command*: ver abaixo | **Adormece ao fim de 15 min sem pedidos**; o arranque a frio chegou a 74 s (medido em 09/12/2026). 512 MB de RAM (2 workers). Saídas SMTP nas portas 25, 465 e 587 **bloqueadas**. Sem disco persistente nem *cron jobs* |
| Base de dados | **Neon Free** (Postgres, Frankfurt) | `DATABASE_CONN_MAX_AGE=0` | **100 CU-horas por mês**; o compute suspende-se ao fim de 5 min sem ligações. Ligações persistentes ou pedidos frequentes à BD gastam o limite |
| Media | **Cloudinary** (chaves novas) | `CLOUDINARY_URL` | — |
| E-mail | **Resend**, por SMTP na porta **2587** | `EMAIL_URL` (ver §3); remetente `onboarding@resend.dev` | Com o remetente de teste `onboarding@resend.dev`, o Resend só entrega ao e-mail da própria conta. Para enviar a outros destinatários é preciso verificar um domínio |
| Anti-spam | **Cloudflare Turnstile** | Chave do site no frontend; chave secreta só no backend | — |
| Despertador | **GitHub Actions** (`.github/workflows/manter-api-acordada.yml`) | De 10 em 10 min, `GET /static/admin/css/base.css` | Os agendamentos só correm no ramo por omissão (`main`), podem atrasar alguns minutos e são suspensos ao fim de 60 dias sem actividade no repositório |
| Erros | Sentry (opcional, `SENTRY_DSN`) | — | — |

**Docker Command do Render** (escrito **sem aspas**: com aspas, o arranque falhou no primeiro deploy):
```
/bin/sh -c python manage.py migrate --noinput && exec gunicorn config.wsgi:application --bind 0.0.0.0:8000 --workers 2 --timeout 60 --access-logfile -
```
O `collectstatic` corre no **build** da imagem, com `config.settings.build`: herda de `prod` e usa o mesmo armazenamento do WhiteNoise, que gera o `staticfiles.json`. Por isso não entra no arranque. O CI (`backend.yml`, job `imagem`) arranca a imagem como o Render e exige `GET /gestao/login/` = 200.

**Health check e despertador sem BD:** `/static/admin/css/base.css` é servido pelo WhiteNoise sem tocar no Postgres. Nunca usar `/saude/` nem `/api/` para isto: acordavam o Neon de 10 em 10 minutos e gastavam as CU-horas.

**Domínio próprio (recomendação):** registar um domínio da organização (ex.: `cientificando.ao` ou `cientificando.org`) e apontá-lo para a Vercel, com o backend em `api.<domínio>`. Permite também verificar o domínio no Resend. **Não usar `cientificando.com`**: não é vosso.

## 2. Ambientes

| Ambiente | Frontend | Backend | BD |
|---|---|---|---|
| Local | `localhost:3000` | `localhost:8000` | Docker (porta 5433) |
| Preview | Preview da Vercel por PR | O mesmo backend de produção (o plano gratuito não tem staging) | BD de produção |
| Produção | `cientificando.vercel.app` | `cientificando-api.onrender.com` | Neon (Frankfurt) |

## 3. Variáveis de ambiente

Os valores ficam **só** nos painéis do Render e da Vercel. Cada valor é colado sem aspas, sem espaços e sem o nome da variável.
- **Backend:** em produção, o arranque falha se `TURNSTILE_SECRET_KEY`, `FRONTEND_API_KEY`, `REVALIDATE_SECRET`, `DATABASE_URL` ou `EMAIL_URL` tiverem espaços ou quebras de linha.
- **Frontend:** o build falha se `NEXT_PUBLIC_TURNSTILE_SITE_KEY` não tiver o formato `0x…`, ou se alguma variável `NEXT_PUBLIC_*` tiver SECRET, PRIVATE ou PASSWORD no nome.

**Backend** (Render; `backend/.env.example`, sem valores):
```
DJANGO_SETTINGS_MODULE=config.settings.prod
DJANGO_SECRET_KEY=            # obrigatório; gerar novo
DJANGO_ALLOWED_HOSTS=cientificando-api.onrender.com
DJANGO_CSRF_TRUSTED_ORIGINS=https://cientificando-api.onrender.com
DATABASE_URL=                 # Neon (com ?sslmode=require)
DATABASE_CONN_MAX_AGE=0       # Neon Free: sem ligações persistentes (ver §1)
CLOUDINARY_URL=               # chaves NOVAS
EMAIL_URL=smtp+tls://resend:<chave do Resend>@smtp.resend.com:2587
DEFAULT_FROM_EMAIL=Cientificando <onboarding@resend.dev>
CONTACTO_EMAIL_DESTINO=cientificando17@gmail.com
CONTACTO_IP_SAL=              # sal para o hash do IP
FRONTEND_URL=https://cientificando.vercel.app
FRONTEND_API_KEY=             # partilhado com o frontend (X-Frontend-Key)
REVALIDATE_SECRET=            # partilhado com o frontend
TURNSTILE_SECRET_KEY=         # chave SECRETA do Turnstile: só aqui, nunca no frontend
SENTRY_DSN=                   # opcional
```
**Porquê `EMAIL_URL` e não `RESEND_API_KEY`:** o Render Free bloqueia o SMTP nas portas 587, 465 e 25, que eram as fixas no código anterior com `RESEND_API_KEY`. O Resend aceita SMTP também na porta 2587 (STARTTLS). Com `EMAIL_URL`, o servidor e a porta mudam no painel, sem código. A `RESEND_API_KEY` deixou de ser lida (comentário em `config/settings/prod.py`).

**Frontend** (Vercel):
```
API_URL=https://cientificando-api.onrender.com
SITE_URL=https://cientificando.vercel.app     # lida só no servidor; NÃO usar NEXT_PUBLIC_SITE_URL
FRONTEND_API_KEY=
REVALIDATE_SECRET=
NEXT_PUBLIC_TURNSTILE_SITE_KEY=               # chave do SITE (0x…), pública
```
**Regra:** nenhuma chave secreta numa variável `NEXT_PUBLIC_*`. O Next embute-as no JavaScript enviado ao browser (incidente de 07/12/2026: a chave secreta do Turnstile foi colada numa delas e teve de ser rodada).

## 4. Corte (lançamento)

**Pré-requisitos:**
- Fase 8 aprovada;
- decisões da tabela de `00` §3 aplicadas e validadas no admin (fases, problema da Nexa, evidência da LISPA);
- **credenciais antigas rodadas**.

**Feito na Fase 9 (07/12/2026):**
1. **Base de dados (Neon) e carga a partir do PC**, com `uv` e a `DATABASE_URL` do Neon só na sessão do terminal. Não fica em nenhum ficheiro.
   ```
   cd backend
   uv run python manage.py migrate
   uv run python manage.py carregar_dados_oficiais     # uma vez; repetir exige --forcar
   uv run python manage.py createsuperuser
   uv run python manage.py configurar_2fa <utilizador> # QR do TOTP para a app de autenticação
   uv run python manage.py importar_legado --dsn <BD antiga>
   ```
   Correr com `DJANGO_SETTINGS_MODULE=config.settings.prod` e as variáveis de §3 definidas na sessão. Com projectos na BD, o `carregar_dados_oficiais` recusa correr sem `--forcar`, que reporia o JSON por cima do que foi editado no admin.
2. **Backend no Render:** Web Service Docker com o Docker Command e o health check de §1, e as variáveis de §3.
3. **Frontend na Vercel:** *Root Directory* = `frontend` e as variáveis de §3. **O *Root Directory* só funciona no `main` depois do merge.** Até lá, só os previews do ramo `plataforma-v3` usam a pasta `frontend/`; o deploy de produção, feito a partir do `main`, ainda não a tem.
4. **Verificado no preview do PR #2:** o formulário de contacto (Turnstile, gravação e página de confirmação).

**Falta:**
5. **Admin:** rever e **publicar** só o que está confirmado. Nas páginas legais, colar as versões provisórias de `docs/site/legais/`.
6. **Merge do PR #2 para `main`** (com autorização do Diano). Depois, no Render, mudar o *Branch* do serviço para `main`. O despertador passa a correr a partir daqui.
7. **Promover para produção** na Vercel e verificar a lista de §6. A Vercel mantém os deploys anteriores, por isso o rollback é imediato (§5).
8. **Search Console:** confirmar a verificação (meta mantida), submeter `sitemap.xml` e pedir a indexação da home.
9. **Desligar o site antigo** só depois de 14 dias estável. O backend antigo fica parado (não apagado) mais 30 dias.

## 5. Rollback

- **Frontend:** "Promote to Production" do deploy anterior, na Vercel (< 1 min).
- **Backend:** no Render, *Rollback* para o deploy anterior (separador *Events*/*Deploys*). As migrações são aditivas na v1, por isso não há rollback de BD.
- **Se o problema for de conteúdo:** despublicar no admin; a revalidação actualiza o site.

## 6. Lista de verificação de lançamento

- [ ] As 13 rotas de `02` §4 respondem 200; os redirects respondem 301; `/contacto/enviado/` tem noindex.
- [ ] Nenhum texto "TODO", "lorem", "CEO", "1.º lugar" ou "cientificando.com" em todo o site (`grep` no build e o comando `verificar_conteudo`).
- [ ] O formulário envia e grava; o e-mail chega; o 6.º envio por hora é bloqueado.
- [ ] Editar um projecto actualiza o site em menos de 1 min.
- [ ] Lighthouse e axe dentro dos orçamentos, em produção.
- [ ] Imagem de partilha correcta (testar com o depurador de partilha do LinkedIn e do Facebook).
- [ ] `/gestao/` exige 2FA; `/api/schema/docs/` não está exposto em produção.
- [ ] Backups da BD activos e um restauro testado.

## 7. Operação editorial

| Cadência | Tarefa | Quem |
|---|---|---|
| Por alteração | Actualizar a fase e a data do projecto quando muda; marcos com data e evidência | Área responsável do projecto, com a Direcção a publicar |
| Semanal | Tratar os pedidos de contacto (estado e resposta) | Comunicação e Relações Institucionais |
| Mensal | Rever o painel: projectos sem actualização há mais de 180 dias, participações sem evidência; correr `verificar_conteudo` | Direcção |
| Trimestral | Testar o restauro de backup; rever os PRs do Dependabot pendentes (§8) e os acessos ao admin | Engenharia e Produto |
| Anual | Rever os textos legais com um jurista; rever a equipa publicada e as autorizações de foto | Direcção |

**Regra de ouro (Documentação Oficial §13):** antes de publicar, perguntar "isto é verificável?". Se não for, fica em rascunho.

## 8. Actualizações de dependências

O Dependabot (`.github/dependabot.yml`) só lê a configuração do ramo `main`. Faz o seguinte:

| O quê | Como chega |
|---|---|
| Minor e patch do **frontend** (npm) | Um único PR por mês: `frontend-minor-patch` |
| Minor e patch do **backend** (uv) | Um único PR por mês: `backend-minor-patch` |
| Minor e patch das GitHub Actions | Um único PR por mês: `actions-minor-patch` |
| **Segurança** (alertas do GitHub) | Um PR por alerta, logo que é publicado, sem esperar pelo dia 1 |
| Majors que não estão ignoradas | Um PR por dependência |

- **Limite:** no máximo 3 PRs de versão abertos por ecossistema. Os de segurança não contam para este limite.
- **Majors ignoradas:** `typescript`, `eslint`, `next`, `react`, `react-dom`, `django` e `djangorestframework`.
- **`@types/node`:** fica em 22.x, alinhado com o Node de produção (`engines.node`, `.nvmrc` e CI).
- **Django 6.1:** está ignorado até haver uma decisão explícita. Só se passa para 6.1 quando django-unfold, django-simple-history, drf-spectacular, django-otp e django-axes a suportarem oficialmente. O `pyproject.toml` mantém também `django>=6.0,<6.1`.

**Como rever um PR do Dependabot:**
1. **Ler as notas de versão** de cada pacote do PR. O Dependabot põe-nas na descrição. Procurar mudanças que partem compatibilidade, descontinuações e alterações de comportamento, mesmo em minor e patch.
2. **CI verde:**
   - **backend:** `qualidade` e `imagem`;
   - **frontend:** `qualidade` e `build-e2e`, com o orçamento de JS, os e2e e o Lighthouse.
   Se uma referência visual mudar, perceber porquê antes de a aceitar.
3. **Testar o preview da Vercel antes do merge:**
   - navegar pelas páginas principais;
   - enviar o formulário de contacto (Turnstile, gravação e página de confirmação);
   - confirmar que a consola não tem erros.
   Num PR do backend, depois do deploy, confirmar também `/gestao/login/` e um projecto no admin.
4. **Merge** só com os passos 1 a 3 cumpridos. A seguir, verificar a produção: as rotas principais, o contacto e o admin. Se falhar, fazer o rollback de §5.
5. **Nunca fazer merge de uma major sem plano.** O plano é um ramo próprio que diz:
   - o que muda;
   - que dependências têm de acompanhar (por exemplo, o Next com o `eslint-config-next`, ou o Django com as apps do admin);
   - como se testa;
   - como se volta atrás.

   Um PR de major aberto pelo Dependabot fica fechado ou à espera até haver esse plano.

**Segurança:** os PRs de segurança têm prioridade e seguem os mesmos passos, sem esperar pelo ciclo mensal. As security releases do Next.js são acompanhadas também nas notas oficiais (`03` §7).
