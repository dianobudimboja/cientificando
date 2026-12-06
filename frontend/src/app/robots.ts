import type { MetadataRoute } from "next";

import { urlAbsoluto } from "@/lib/seo";

export default function robots(): MetadataRoute.Robots {
  return {
    rules: [{ userAgent: "*", allow: "/", disallow: ["/contacto/enviado/", "/api/"] }],
    sitemap: urlAbsoluto("/sitemap.xml").replace(/\/$/, ""),
  };
}
