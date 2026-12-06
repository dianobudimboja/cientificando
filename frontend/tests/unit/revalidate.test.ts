// @vitest-environment node
import { revalidateTag } from "next/cache";

import { POST } from "@/app/api/revalidate/route";

vi.mock("next/cache", () => ({ revalidateTag: vi.fn() }));

const URL_ROTA = "http://localhost:3000/api/revalidate/";

function pedido(corpo: unknown, segredo?: string) {
  return new Request(URL_ROTA, {
    method: "POST",
    headers: {
      "content-type": "application/json",
      ...(segredo ? { "x-revalidate-secret": segredo } : {}),
    },
    body: typeof corpo === "string" ? corpo : JSON.stringify(corpo),
  });
}

describe("/api/revalidate", () => {
  beforeEach(() => {
    vi.stubEnv("REVALIDATE_SECRET", "segredo-de-teste");
    vi.mocked(revalidateTag).mockClear();
  });
  afterEach(() => vi.unstubAllEnvs());

  it("recusa sem segredo ou com segredo errado", async () => {
    expect((await POST(pedido({ tags: ["projectos"] }))).status).toBe(401);
    expect(await POST(pedido({ tags: ["projectos"] }, "errado"))).toHaveProperty("status", 401);
    expect(revalidateTag).not.toHaveBeenCalled();
  });

  it("recusa quando o servidor não tem segredo configurado", async () => {
    vi.stubEnv("REVALIDATE_SECRET", "");
    expect(await POST(pedido({ tags: ["projectos"] }, ""))).toHaveProperty("status", 401);
  });

  it("valida o corpo", async () => {
    expect((await POST(pedido("{não é json", "segredo-de-teste"))).status).toBe(400);
    expect((await POST(pedido({ tags: [] }, "segredo-de-teste"))).status).toBe(400);
    expect((await POST(pedido({ tags: ["<script>"] }, "segredo-de-teste"))).status).toBe(400);
  });

  it("revalida cada tag uma vez, com expiração imediata", async () => {
    const resposta = await POST(
      pedido({ tags: ["projectos", "projecto:nexa", "projectos"] }, "segredo-de-teste"),
    );
    expect(resposta.status).toBe(200);
    expect(revalidateTag).toHaveBeenCalledTimes(2);
    expect(revalidateTag).toHaveBeenCalledWith("projecto:nexa", { expire: 0 });
  });
});
