import Image from "next/image";

/** Logótipo horizontal oficial (brand-assets/logos). Nunca recriado com texto. */
export function Logo({
  negativo = false,
  prioridade = false,
}: {
  negativo?: boolean;
  prioridade?: boolean;
}) {
  return (
    <Image
      src={negativo ? "/brand/horizontal-negativo.svg" : "/brand/horizontal-cor.svg"}
      alt="Cientificando"
      width={160}
      height={30}
      priority={prioridade}
      unoptimized
      style={{ height: 30, width: "auto" }}
    />
  );
}
