"use client";

import { CircleAlert, Send, ShieldCheck } from "lucide-react";
import Link from "next/link";
import { type ReactNode, useActionState, useEffect, useId, useRef, useState } from "react";

import { enviarContacto } from "@/app/contacto/actions";
import { Button } from "@/components/ui/Button";
import { Icon } from "@/components/ui/Icon";
import type { EstadoContacto } from "@/lib/contacto";
import { ESTADO_INICIAL, MENSAGEM_MAX, MENSAGEM_MIN } from "@/lib/contacto-limites";

import styles from "./ContactForm.module.css";

const ROTULOS: Record<string, string> = {
  nome: "Nome",
  email: "E-mail",
  organizacao: "Organização",
  tipo: "Tipo de pedido",
  mensagem: "O problema",
  consentimento: "Consentimento",
};

/** Tipo de pedido com o ícone já renderizado no servidor (o mapa de ícones não vai para o cliente). */
export type TipoComIcone = { valor: string; rotulo: string; icone: ReactNode };

type Props = {
  tipos: TipoComIcone[];
  tipoInicial?: string;
  /** Liga «Política de Privacidade» só quando a página está publicada. */
  privacidadePublicada: boolean;
  titulo?: string;
  contorno?: boolean;
};

function Erro({ id, texto }: { id: string; texto?: string }) {
  if (!texto) return null;
  return (
    <p id={id} className={styles.erro}>
      <Icon as={CircleAlert} size={16} />
      {texto}
    </p>
  );
}

/** Formulário de contacto (06 §5): Server Action progressiva, erros por campo e resumo com foco. */
export function ContactForm({
  tipos,
  tipoInicial = "software",
  privacidadePublicada,
  titulo = "Pedido de contacto",
  contorno = false,
}: Props) {
  const [estado, accao, pendente] = useActionState<EstadoContacto, FormData>(
    enviarContacto,
    ESTADO_INICIAL,
  );
  const id = useId();
  const resumo = useRef<HTMLDivElement>(null);
  const [mensagem, setMensagem] = useState(estado.valores.mensagem ?? "");
  const [valoresAnteriores, setValoresAnteriores] = useState(estado.valores);
  if (estado.valores !== valoresAnteriores) {
    setValoresAnteriores(estado.valores);
    setMensagem(estado.valores.mensagem ?? "");
  }
  const erros = estado.erros;
  const comErros = Object.keys(erros).length > 0;
  const chaveTurnstile = process.env.NEXT_PUBLIC_TURNSTILE_SITE_KEY;

  useEffect(() => {
    if (comErros) resumo.current?.focus();
  }, [estado, comErros]);

  // O script do Turnstile só é pedido quando o formulário se aproxima do ecrã (desempenho).
  const turnstile = useRef<HTMLDivElement>(null);
  useEffect(() => {
    const alvo = turnstile.current;
    if (!alvo) return;
    const carregar = () => {
      if (document.querySelector("script[data-turnstile]")) return;
      const script = document.createElement("script");
      script.src = "https://challenges.cloudflare.com/turnstile/v0/api.js";
      script.async = true;
      script.defer = true;
      script.dataset.turnstile = "";
      document.head.appendChild(script);
    };
    const observador = new IntersectionObserver(
      (entradas) => {
        if (entradas.some((e) => e.isIntersecting)) {
          carregar();
          observador.disconnect();
        }
      },
      { rootMargin: "600px 0px" },
    );
    observador.observe(alvo);
    return () => observador.disconnect();
  }, []);

  const campo = (nome: string) => ({
    id: `${id}-${nome}`,
    name: nome,
    "aria-invalid": erros[nome as keyof typeof erros] ? true : undefined,
    "aria-describedby": erros[nome as keyof typeof erros] ? `${id}-${nome}-erro` : undefined,
  });
  const tipoSeleccionado = estado.valores.tipo || tipoInicial;
  const caracteres = mensagem.trim().length;

  return (
    <form
      action={accao}
      className={[styles.form, contorno ? styles.contorno : ""].join(" ")}
      aria-labelledby={`${id}-titulo`}
      noValidate
    >
      <h3 id={`${id}-titulo`}>{titulo}</h3>

      {comErros ? (
        <div ref={resumo} className={styles.resumo} tabIndex={-1} role="alert">
          <b>{erros.geral ?? "Reveja os campos assinalados."}</b>
          {Object.keys(erros).some((c) => c !== "geral" && c in ROTULOS) ? (
            <ul>
              {Object.entries(erros)
                .filter(([c]) => c in ROTULOS)
                .map(([c, texto]) => (
                  <li key={c}>
                    <a href={`#${id}-${c === "tipo" ? "tipo-0" : c}`}>
                      {ROTULOS[c]}: {texto}
                    </a>
                  </li>
                ))}
            </ul>
          ) : null}
        </div>
      ) : null}

      <div className={styles.row2}>
        <div className={styles.fld}>
          <label htmlFor={`${id}-nome`}>Nome</label>
          <input
            {...campo("nome")}
            autoComplete="name"
            required
            minLength={2}
            maxLength={150}
            defaultValue={estado.valores.nome}
            key={`nome-${estado.valores.nome}`}
          />
          <Erro id={`${id}-nome-erro`} texto={erros.nome} />
        </div>
        <div className={styles.fld}>
          <label htmlFor={`${id}-email`}>E-mail</label>
          <input
            {...campo("email")}
            type="email"
            autoComplete="email"
            required
            maxLength={254}
            defaultValue={estado.valores.email}
            key={`email-${estado.valores.email}`}
          />
          <Erro id={`${id}-email-erro`} texto={erros.email} />
        </div>
      </div>

      <div className={styles.fld}>
        <label htmlFor={`${id}-organizacao`}>
          Organização <small>(opcional)</small>
        </label>
        <input
          {...campo("organizacao")}
          autoComplete="organization"
          maxLength={150}
          defaultValue={estado.valores.organizacao}
          key={`org-${estado.valores.organizacao}`}
        />
        <Erro id={`${id}-organizacao-erro`} texto={erros.organizacao} />
      </div>

      <fieldset
        className={styles.fld}
        aria-describedby={erros.tipo ? `${id}-tipo-erro` : undefined}
      >
        <legend>Tipo de pedido</legend>
        <div className={styles.chips}>
          {tipos.map((tipo, i) => (
            <label key={tipo.valor} className={styles.chip}>
              <input
                type="radio"
                name="tipo"
                id={`${id}-tipo-${i}`}
                value={tipo.valor}
                defaultChecked={tipo.valor === tipoSeleccionado}
              />
              {tipo.icone}
              {tipo.rotulo}
            </label>
          ))}
        </div>
        <Erro id={`${id}-tipo-erro`} texto={erros.tipo} />
      </fieldset>

      <div className={styles.fld}>
        <label htmlFor={`${id}-mensagem`}>O problema</label>
        <textarea
          {...campo("mensagem")}
          aria-describedby={[`${id}-contador`, erros.mensagem ? `${id}-mensagem-erro` : ""]
            .filter(Boolean)
            .join(" ")}
          required
          minLength={MENSAGEM_MIN}
          maxLength={MENSAGEM_MAX}
          placeholder="Contexto, o que já tentou e o resultado que procura."
          value={mensagem}
          onChange={(e) => setMensagem(e.target.value)}
        />
        <span id={`${id}-contador`} className={`${styles.contador} tabular`}>
          {caracteres} / {MENSAGEM_MAX} (mínimo {MENSAGEM_MIN})
        </span>
        <Erro id={`${id}-mensagem-erro`} texto={erros.mensagem} />
      </div>

      <div className={styles.armadilha} aria-hidden="true">
        <label htmlFor={`${id}-website`}>Não preencher</label>
        <input id={`${id}-website`} name="website" tabIndex={-1} autoComplete="off" />
      </div>

      <div className={styles.fld}>
        <label className={styles.consent} htmlFor={`${id}-consentimento`}>
          <input {...campo("consentimento")} type="checkbox" required />
          <span>
            Aceito que estes dados sejam usados apenas para responder ao meu pedido
            {privacidadePublicada ? (
              <>
                , conforme a <Link href="/privacidade/">Política de Privacidade</Link>.
              </>
            ) : (
              "."
            )}
          </span>
        </label>
        <Erro id={`${id}-consentimento-erro`} texto={erros.consentimento} />
      </div>

      {chaveTurnstile ? (
        <div
          ref={turnstile}
          className={`cf-turnstile ${styles.turnstile}`}
          data-sitekey={chaveTurnstile}
          data-language="pt"
          data-theme="light"
        />
      ) : null}

      <div className={styles.rodape}>
        <small>
          <Icon as={ShieldCheck} size={16} />
          Sem cookies de publicidade. Dados mínimos.
        </small>
        <Button
          type="submit"
          variant="primary"
          icon={Send}
          disabled={pendente}
          aria-disabled={pendente}
        >
          {pendente ? "A enviar…" : "Enviar pedido"}
        </Button>
      </div>
    </form>
  );
}
