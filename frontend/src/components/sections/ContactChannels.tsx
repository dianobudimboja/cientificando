import { Calendar, Languages, Mail, MapPin, MessageCircle } from "lucide-react";

import { Icon } from "@/components/ui/Icon";
import { ACESSIBILIDADE, SITE } from "@/content/textos";
import type { Organizacao } from "@/lib/api/tipos";
import { telefone } from "@/lib/format";

import styles from "./ContactInline.module.css";

/** Canais de contacto (e-mail, sede, idioma; WhatsApp e tempo de resposta na página de contacto). */
export function ContactChannels({
  organizacao,
  completo = false,
  claro = false,
}: {
  organizacao: Organizacao;
  completo?: boolean;
  /** Sobre fundo claro (página de contacto). */
  claro?: boolean;
}) {
  return (
    <ul className={[styles.canais, claro ? styles.claro : ""].join(" ")}>
      <li>
        <Icon as={Mail} />
        <div>
          <b>E-mail</b>
          <a href={`mailto:${organizacao.email}`}>{organizacao.email}</a>
        </div>
      </li>
      {completo && organizacao.whatsapp_url && organizacao.whatsapp_numero ? (
        <li>
          <Icon as={MessageCircle} />
          <div>
            <b>WhatsApp</b>
            <a href={organizacao.whatsapp_url} target="_blank" rel="noopener noreferrer">
              {telefone(organizacao.whatsapp_numero)}
              <span className="sr-only"> {ACESSIBILIDADE.externo}</span>
            </a>
          </div>
        </li>
      ) : null}
      <li>
        <Icon as={MapPin} />
        <div>
          <b>Sede</b>
          <span>{organizacao.localizacao}</span>
        </div>
      </li>
      <li>
        <Icon as={Languages} />
        <div>
          <b>Idioma</b>
          <span>{SITE.idioma}</span>
        </div>
      </li>
      {completo && organizacao.tempo_resposta ? (
        <li>
          <Icon as={Calendar} />
          <div>
            <b>Tempo de resposta</b>
            <span>{organizacao.tempo_resposta}</span>
          </div>
        </li>
      ) : null}
    </ul>
  );
}
