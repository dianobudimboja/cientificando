# Páginas legais — versões provisórias (07/12/2026)

Textos da Política de Privacidade e dos Termos de Utilização, **em revisão jurídica**. São a fonte de `backend/apps/institucional/dados/paginas-legais.json`.

O `carregar_dados_oficiais` só cria as páginas legais quando ainda não existem e **nunca as sobrescreve**. Na produção, já criadas, actualizam-se no admin.

## Como colar no admin

Em `/gestao/` → **Institucional** → **Páginas legais**, abrir cada página e preencher:

| Página | Slug | Título | Actualizada em | Conteúdo |
|---|---|---|---|---|
| Privacidade | `privacidade` | Política de Privacidade | 07/12/2026 | todo o ficheiro [`privacidade.md`](privacidade.md) |
| Termos | `termos` | Termos de Utilização | 07/12/2026 | todo o ficheiro [`termos.md`](termos.md) |

O conteúdo é Markdown: copiar o ficheiro inteiro, incluindo a primeira linha (`> **Versão de 07/12/2026 — em revisão jurídica.** …`), que é a nota visível no topo da página.

Depois de gravar e publicar, a revalidação actualiza o site em poucos segundos.

## O que mudou face à versão anterior

- **Nota visível de versão provisória.**
- **Privacidade:**
  - responsável pelo tratamento e lei aplicável (Lei n.º 22/11, de 17 de Junho);
  - base legal (consentimento);
  - prazo de 24 meses, que também se aplica aos pedidos importados do site anterior;
  - quem tem acesso;
  - a lista dos subcontratantes (Vercel, Render, Neon, Cloudflare Turnstile, Resend e Cloudinary) e a caixa Gmail que recebe as notificações;
  - transferências para fora de Angola, marcadas como em análise;
  - direitos, incluindo a reclamação à Agência de Protecção de Dados (APD);
  - cookies e segurança.
- **Termos:**
  - formulário de contacto;
  - aviso dos domínios sensíveis;
  - lei aplicável.

## A confirmar na revisão jurídica

- O enquadramento das transferências internacionais e se é preciso notificar ou pedir autorização à APD.
- Se os dados técnicos guardados (resumo do IP e tipo de navegador) precisam de outro fundamento além do consentimento.
- O prazo de resposta aos pedidos de exercício de direitos.
- A eliminação aos 24 meses exige correr `python manage.py limpar_contactos_antigos` periodicamente (ver `10` §7). Não é automática no plano gratuito.
