"use client";

import { RefreshCw } from "lucide-react";

import { Button } from "@/components/ui/Button";
import { ERROS } from "@/content/textos";

import styles from "./estado.module.css";

export default function Erro({ reset }: { error: Error & { digest?: string }; reset: () => void }) {
  return (
    <section className={`gridbg ${styles.estado}`}>
      <div className="wrap">
        <h1 className="h-l">{ERROS.erro}</h1>
        <div className={styles.accoes}>
          <Button variant="navy" icon={RefreshCw} onClick={() => reset()}>
            {ERROS.recarregar}
          </Button>
        </div>
      </div>
    </section>
  );
}
