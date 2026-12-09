/**
 * Validação das variáveis de ambiente do frontend, corrida pelo next.config.ts (falha o build).
 *
 * Incidente da Fase 9: a chave secreta do Turnstile foi colada numa variável NEXT_PUBLIC_, que o
 * Next embute no JavaScript público. Também um valor colado com espaços, quebra de linha ou
 * `NOME=valor` estraga o widget sem erro visível. Sem dependências: é importado pelo next.config.
 */

/** Chave pública real do Turnstile. */
const CHAVE_TURNSTILE = /^0x[0-9A-Za-z_-]+$/;
/** Chaves de teste oficiais da Cloudflare (1x… passa, 2x… bloqueia, 3x… obriga a interagir). */
const CHAVE_TURNSTILE_TESTE = /^[123]x0{20}[A-F]{2}$/;
/** Nomes que denunciam um segredo numa variável que vai para o browser. */
const NOME_DE_SEGREDO = /SECRET|PRIVATE|PASSWORD/i;

export function errosDeAmbiente(ambiente: Record<string, string | undefined>): string[] {
  const erros: string[] = [];
  const producao = ambiente.VERCEL_ENV === "production";

  const chave = ambiente.NEXT_PUBLIC_TURNSTILE_SITE_KEY;
  if (chave) {
    if (/[\s=]/.test(chave)) {
      erros.push(
        "NEXT_PUBLIC_TURNSTILE_SITE_KEY contém espaços, quebras de linha ou «=». Cole só o valor da chave do site (0x…).",
      );
    } else if (!CHAVE_TURNSTILE.test(chave) && !(CHAVE_TURNSTILE_TESTE.test(chave) && !producao)) {
      erros.push(
        "NEXT_PUBLIC_TURNSTILE_SITE_KEY não tem o formato de uma chave de site do Turnstile (^0x[0-9A-Za-z_-]+$).",
      );
    }
  } else if (producao) {
    erros.push(
      "NEXT_PUBLIC_TURNSTILE_SITE_KEY em falta: o formulário de contacto não funciona sem ela.",
    );
  }

  for (const nome of Object.keys(ambiente).sort()) {
    if (nome.startsWith("NEXT_PUBLIC_") && NOME_DE_SEGREDO.test(nome)) {
      erros.push(
        `${nome}: as variáveis NEXT_PUBLIC_ vão para o JavaScript público; um segredo nunca pode estar numa delas. Remova-a e rode o segredo.`,
      );
    }
  }
  return erros;
}
