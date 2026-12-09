import "server-only";

import { api, comTags } from "./client";

/**
 * Funções por recurso, com as tags de revalidação (03 §5).
 * Build resiliente (06 §3): se a API falhar, lança-se um erro e o build falha.
 * Um 404 devolve `null` (a página decide se mostra notFound()).
 */
function falha(recurso: string, estado: number): never {
  throw new Error(`API ${recurso}: HTTP ${estado}`);
}

export async function getOrganizacao() {
  const { data, response } = await api.GET("/api/v1/organizacao/", comTags(["organizacao"]));
  if (!data) falha("organizacao", response.status);
  return data;
}

export async function getInstitucional() {
  const { data, response } = await api.GET("/api/v1/institucional/", comTags(["principios"]));
  if (!data) falha("institucional", response.status);
  return data;
}

export async function getAreas() {
  const { data, response } = await api.GET("/api/v1/areas/", comTags(["areas"]));
  if (!data) falha("areas", response.status);
  return data;
}

export async function getArea(slug: string) {
  const { data, response } = await api.GET("/api/v1/areas/{slug}/", {
    params: { path: { slug } },
    ...comTags(["areas", `area:${slug}`, "projectos"]),
  });
  if (response.status === 404) return null;
  if (!data) falha(`area ${slug}`, response.status);
  return data;
}

export async function getProjectos(filtros: { area?: string; destaque?: boolean } = {}) {
  const { data, response } = await api.GET("/api/v1/projectos/", {
    params: { query: filtros },
    ...comTags(["projectos"]),
  });
  if (!data) falha("projectos", response.status);
  return data;
}

export async function getProjecto(slug: string) {
  const { data, response } = await api.GET("/api/v1/projectos/{slug}/", {
    params: { path: { slug } },
    ...comTags(["projectos", `projecto:${slug}`]),
  });
  if (response.status === 404) return null;
  if (!data) falha(`projecto ${slug}`, response.status);
  return data;
}

export async function getMembros() {
  const { data, response } = await api.GET("/api/v1/membros/", comTags(["membros"]));
  if (!data) falha("membros", response.status);
  return data;
}

export async function getParticipacoes() {
  const { data, response } = await api.GET("/api/v1/participacoes/", comTags(["participacoes"]));
  if (!data) falha("participacoes", response.status);
  return data;
}

export async function getArtigos(filtros: { categoria?: string; page?: number } = {}) {
  const { data, response } = await api.GET("/api/v1/artigos/", {
    params: { query: filtros },
    ...comTags(["artigos"]),
  });
  if (response.status === 404) return null; // página fora do intervalo
  if (!data) falha("artigos", response.status);
  return data;
}

export async function getArtigo(slug: string) {
  const { data, response } = await api.GET("/api/v1/artigos/{slug}/", {
    params: { path: { slug } },
    ...comTags(["artigos", `artigo:${slug}`]),
  });
  if (response.status === 404) return null;
  if (!data) falha(`artigo ${slug}`, response.status);
  return data;
}

export async function getCategorias() {
  const { data, response } = await api.GET("/api/v1/categorias/", comTags(["artigos"]));
  if (!data) falha("categorias", response.status);
  return data;
}

export async function getVideos() {
  const { data, response } = await api.GET("/api/v1/videos/", comTags(["videos"]));
  if (!data) falha("videos", response.status);
  return data;
}

export async function getInvestigacao() {
  const { data, response } = await api.GET("/api/v1/investigacao/", comTags(["investigacao"]));
  if (!data) falha("investigacao", response.status);
  return data;
}

export async function getPaginaLegal(slug: "privacidade" | "termos") {
  const { data, response } = await api.GET("/api/v1/paginas-legais/{slug}/", {
    params: { path: { slug } },
    ...comTags(["paginas-legais", `pagina-legal:${slug}`]),
  });
  if (response.status === 404) return null;
  if (!data) falha(`pagina legal ${slug}`, response.status);
  return data;
}

export async function getMapaDoSite() {
  const { data, response } = await api.GET("/api/v1/mapa-do-site/", comTags(["mapa-do-site"]));
  if (!data) falha("mapa-do-site", response.status);
  return data;
}

export async function getTiposPedido() {
  const { data, response } = await api.GET("/api/v1/contactos/tipos/", comTags(["contactos"]));
  if (!data) falha("contactos/tipos", response.status);
  return data;
}
