# 10 — Deploy, lançamento e operação

## 1. Alojamento

| Peça | Recomendação | Alternativas | Nota |
|---|---|---|---|
| Frontend | **Vercel** (projecto `frontend/`, domínio `cientificando.vercel.app`) | — | O endereço oficial mantém-se. Os visitantes só tocam aqui |
| Backend | **Container gerido** (Render ou Railway), com `backend/Dockerfile` | Fly.io; ou manter na Vercel (Python serverless) | Como o site é estático com ISR, um *cold start* do backend não afecta os visitantes. Na Vercel serverless, o admin fica mais lento e os ficheiros estáticos exigem cuidado extra: só se o custo for decisivo (pergunta 9) |
| Base de dados | **Postgres gerido** (Neon, ou o do fornecedor do backend), com backups diários | Supabase (só Postgres) | Mesma região do backend (Europa: menor latência a partir de Luanda do que os EUA) |
| Media | **Cloudinary** (conta existente, **com chaves novas**) | — | |
| E-mail | **Resend** (domínio verificado), ou o SMTP Gmail actual com password de aplicação nova | — | O Gmail serve para começar; o Resend melhora a entregabilidade |
| Anti-spam | **Cloudflare Turnstile** (gratuito) | — | |
| Erros | **Sentry** (plano gratuito), nos dois projectos | — | |

**Domínio próprio (recomendação):** registar um domínio da organização (ex.: `cientificando.ao` ou `cientificando.org`, conforme disponibilidade) e apontá-lo para a Vercel, com o backend em `api.<domínio>`. Até lá, o backend usa o subdomínio do fornecedor. **Não usar `cientificando.com`**: não é vosso.

## 2. Ambientes

| Ambiente | Frontend | Backend | BD |
|---|---|---|---|
| Local | `localhost:3000` | `localhost:8000` | Docker |
| Preview | Preview da Vercel por PR | Ambiente de staging (1 instância) | BD de staging (dados oficiais carregados) |
| Produção | `cientificando.vercel.app` | Produção | BD de produção |

## 3. Variáveis de ambiente

**Backend** (`backend/.env.example`, sem valores):
```
DJANGO_SETTINGS_MODULE=config.settings.prod
DJANGO_SECRET_KEY=            # obrigatório; gerar novo
DJANGO_ALLOWED_HOSTS=         # ex.: api.exemplo.ao,cientificando-api.onrender.com
DJANGO_CSRF_TRUSTED_ORIGINS=  # https://<host do backend>
DATABASE_URL=
CLOUDINARY_URL=               # chaves NOVAS
EMAIL_URL= / RESEND_API_KEY=
CONTACTO_EMAIL_DESTINO=cientificando17@gmail.com
CONTACTO_IP_SAL=              # sal para o hash do IP
FRONTEND_URL=https://cientificando.vercel.app
FRONTEND_API_KEY=             # partilhado com o frontend (X-Frontend-Key)
REVALIDATE_SECRET=            # partilhado com o frontend
TURNSTILE_SECRET_KEY=
SENTRY_DSN=
```
**Frontend** (Vercel):
```
API_URL=https://<host do backend>
FRONTEND_API_KEY=
REVALIDATE_SECRET=
NEXT_PUBLIC_TURNSTILE_SITE_KEY=
NEXT_PUBLIC_SITE_URL=https://cientificando.vercel.app
SENTRY_DSN=
```

## 4. Corte (lançamento)

**Pré-requisitos:**
- Fase 8 aprovada;
- decisões da tabela de `00` §3 aplicadas e validadas no admin (fases, problema da Nexa, evidência da LISPA);
- **credenciais antigas rodadas**.

1. **Exportar os contactos antigos:** com o site antigo ainda no ar, correr `python manage.py importar_legado --dsn <DATABASE_URL antigo>` contra a BD nova. Confirmar a contagem.
2. **Backend de produção:**
   - deploy;
   - `migrate`;
   - `carregar_dados_oficiais`;
   - criar os utilizadores da Direcção (2FA activado) e dos Editores;
   - rever e **publicar** no admin só o que está confirmado.
3. **Frontend:**
   - ligar o projecto Vercel existente à pasta `frontend/` (*Root Directory*);
   - definir as variáveis;
   - fazer deploy de preview e verificar a lista de §6.
4. **Promover para produção.** A Vercel mantém os deploys anteriores, por isso o rollback é imediato (§5).
5. **Search Console:** confirmar a verificação (meta mantida), submeter `sitemap.xml` e pedir a indexação da home.
6. **Desligar o site antigo** só depois de 14 dias estável. O backend antigo fica parado (não apagado) mais 30 dias.

## 5. Rollback

- **Frontend:** "Promote to Production" do deploy anterior, na Vercel (< 1 min).
- **Backend:** redeploy da imagem anterior. As migrações são aditivas na v1, por isso não há rollback de BD.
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
| Trimestral | Testar o restauro de backup; rever dependências e acessos ao admin | Engenharia e Produto |
| Anual | Rever os textos legais com um jurista; rever a equipa publicada e as autorizações de foto | Direcção |

**Regra de ouro (Documentação Oficial §13):** antes de publicar, perguntar "isto é verificável?". Se não for, fica em rascunho.
