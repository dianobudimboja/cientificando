const FUSO = "Africa/Luanda";

function paraData(valor: string): Date {
  // Datas ISO sem hora ("2026-12-06") são interpretadas ao meio-dia para não mudarem de dia.
  return new Date(/^\d{4}-\d{2}-\d{2}$/.test(valor) ? `${valor}T12:00:00Z` : valor);
}

/** "6 de dezembro de 2026" */
export function dataLonga(valor: string): string {
  return new Intl.DateTimeFormat("pt-PT", {
    day: "numeric",
    month: "long",
    year: "numeric",
    timeZone: FUSO,
  }).format(paraData(valor));
}

/** "dezembro de 2026" */
export function mesAno(valor: string): string {
  return new Intl.DateTimeFormat("pt-PT", {
    month: "long",
    year: "numeric",
    timeZone: FUSO,
  }).format(paraData(valor));
}

/** "06/12/2026" */
export function dataCurta(valor: string): string {
  return new Intl.DateTimeFormat("pt-PT", {
    day: "2-digit",
    month: "2-digit",
    year: "numeric",
    timeZone: FUSO,
  }).format(paraData(valor));
}

/** Número de WhatsApp legível: "+244 936 069 611". */
export function telefone(numero: string): string {
  const m = /^\+(\d{3})(\d{3})(\d{3})(\d{3})$/.exec(numero);
  return m ? `+${m[1]} ${m[2]} ${m[3]} ${m[4]}` : numero;
}
