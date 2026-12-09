"""Carrega docs/site/dados-iniciais/dados-oficiais.json (04 §7).

- Idempotente: `update_or_create` pelo slug (ou pela `chave`, nas participações).
- Respeita o `estado_editorial` do JSON, mas corre sempre `full_clean()`: um registo marcado
  como publicado que falhe as regras de publicação fica em RASCUNHO, com aviso no terminal.
- `fase_confirmada`, `papel_confirmado` e `nota` (lista interna) vão para `notas_internas`.
- Fotos e logótipos só são carregados se autorizados e ainda não existirem.
- As páginas legais são criadas uma única vez, em revisão (nunca publicadas sem jurista).
- Protecção: se a BD já tiver projectos, recusa correr sem `--forcar`. Voltar a carregar repõe
  os textos e estados do JSON por cima do que a Direcção editou no admin.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from django.conf import settings
from django.core.exceptions import ValidationError
from django.core.files import File
from django.core.management.base import BaseCommand, CommandError, CommandParser
from django.db import transaction
from django.utils.dateparse import parse_date

from apps.conhecimento.models import AreaInvestigacao
from apps.institucional.models import (
    AreaActuacao,
    Canal,
    Organizacao,
    PadraoEngenharia,
    PaginaLegal,
    PassoMetodo,
    Principio,
)
from apps.nucleo.enums import EstadoEditorial
from apps.nucleo.models import Publicavel
from apps.participacoes.models import Participacao, Programa
from apps.pessoas.models import Membro
from apps.portfolio.models import LinkPublico, Marco, Parceiro, PilarVisao, Projecto, Tecnologia

PAGINAS_LEGAIS = (
    Path(__file__).resolve().parents[3] / "institucional" / "dados" / "paginas-legais.json"
)


class Command(BaseCommand):
    help = "Carrega (ou actualiza) os dados oficiais da Cientificando. Idempotente."

    def add_arguments(self, parser: CommandParser) -> None:
        parser.add_argument("--ficheiro", type=Path, default=settings.DADOS_OFICIAIS)
        parser.add_argument(
            "--forcar",
            action="store_true",
            help="Carregar mesmo que a BD já tenha projectos (repõe o JSON por cima do admin).",
        )

    # ------------------------------------------------------------------ util
    def _aviso(self, texto: str) -> None:
        self.avisos.append(texto)
        self.stdout.write(self.style.WARNING(f"  ! {texto}"))

    def _contar(self, chave: str, criado: bool) -> None:
        bloco = self.contagem.setdefault(chave, {"criados": 0, "actualizados": 0})
        bloco["criados" if criado else "actualizados"] += 1

    def _validar(self, obj: Any, rotulo: str) -> None:
        """full_clean; para conteúdo publicável que falhe as regras, despublica com aviso."""
        try:
            obj.full_clean()
        except ValidationError as erro:
            if isinstance(obj, Publicavel) and obj.estado_editorial == EstadoEditorial.PUBLICADO:
                obj.estado_editorial = EstadoEditorial.RASCUNHO
                obj.publicado_em = None
                self._aviso(f"{rotulo}: carregado em RASCUNHO — {'; '.join(erro.messages)}")
                obj.full_clean()
            else:
                raise CommandError(
                    f"{rotulo}: dados inválidos — {'; '.join(erro.messages)}"
                ) from erro
        obj.save()

    def _ficheiro(self, relativo: str) -> Path | None:
        """Resolve um caminho do JSON (relativo à raiz do repositório ou a docs/site/)."""
        if not relativo:
            return None
        raiz = Path(settings.REPO_DIR)
        candidatos = [raiz / relativo, raiz / "docs" / "site" / relativo]
        # As fotos autorizadas também existem na referência visual (versionada).
        candidatos.append(
            raiz / "docs" / "site" / "referencia-visual" / "assets" / Path(relativo).name
        )
        return next((c for c in candidatos if c.is_file()), None)

    @staticmethod
    def _data(valor: str | None) -> Any:
        return parse_date(valor) if valor else None

    # ---------------------------------------------------------------- handle
    def handle(self, *args: Any, **opcoes: Any) -> None:
        caminho: Path = opcoes["ficheiro"]
        if Projecto.objects.exists() and not opcoes.get("forcar"):
            raise CommandError(
                "A base de dados já tem projectos: a carga inicial já foi feita. Voltar a "
                "carregar repõe os textos, fases e estados do JSON por cima do que foi editado "
                "no admin (/gestao/). Se é mesmo isso que pretende, repita com --forcar."
            )
        if not caminho.is_file():
            raise CommandError(f"Ficheiro não encontrado: {caminho}")
        dados = json.loads(caminho.read_text(encoding="utf-8"))
        self.avisos: list[str] = []
        self.contagem: dict[str, dict[str, int]] = {}

        with transaction.atomic():
            self._organizacao(dados["organizacao"])
            self._canais(dados.get("canais", []))
            self._areas(dados.get("areas", []))
            self._simples(Principio, "nome", dados.get("principios", []), "princípios")
            self._simples(PassoMetodo, "numero", dados.get("metodo", []), "método")
            self._simples(PadraoEngenharia, "nome", dados.get("padroes", []), "padrões")
            self._simples(
                AreaInvestigacao, "nome", dados.get("areas_investigacao", []), "investigação"
            )
            self._projectos(dados.get("projectos", []))
            self._membros(dados.get("membros", []))
            self._participacoes(dados.get("participacoes", []))
            self._paginas_legais()

        for bloco, n in self.contagem.items():
            self.stdout.write(f"{bloco}: {n['criados']} criados, {n['actualizados']} actualizados")
        self.stdout.write(
            self.style.SUCCESS(f"Dados oficiais carregados ({len(self.avisos)} avisos).")
        )

    # ---------------------------------------------------------------- blocos
    def _organizacao(self, d: dict[str, Any]) -> None:
        org = Organizacao.obter() or Organizacao()
        criado = org.pk is None
        for campo in (
            "nome",
            "declaracao_identidade",
            "proposito",
            "visao",
            "missao",
            "missao_na_pratica",
            "proposta_valor",
            "assinatura_institucional",
            "assinatura_proposito",
            "localizacao",
            "email_publico",
            "whatsapp_numero",
            "whatsapp_confirmado",
            "tempo_resposta",
            "google_verificacao",
        ):
            if campo in d:
                setattr(org, campo, d[campo])
        self._validar(org, "Organização")
        self._contar("organização", criado)

    def _canais(self, canais: list[dict[str, Any]]) -> None:
        for d in canais:
            canal, criado = Canal.objects.get_or_create(tipo=d["tipo"])
            canal.url = d.get("url", "")
            canal.identificador = d.get("identificador", "")
            canal.confirmado = bool(d.get("confirmado"))
            canal.ordem = d.get("ordem", 0)
            self._validar(canal, f"Canal {d['tipo']}")
            self._contar("canais", criado)

    def _areas(self, areas: list[dict[str, Any]]) -> None:
        for d in areas:
            area, criado = AreaActuacao.objects.get_or_create(
                slug=d["slug"], defaults={"nome": d["nome"], "icone": d["icone"]}
            )
            for campo in (
                "nome",
                "icone",
                "resumo",
                "descricao",
                "entregaveis",
                "ordem",
                "pagina_propria",
                "seo_descricao",
            ):
                if campo in d:
                    setattr(area, campo, d[campo])
            area.estado_editorial = d.get("estado_editorial", EstadoEditorial.RASCUNHO)
            self._validar(area, f"Área {d['slug']}")
            self._contar("áreas", criado)

    def _simples(self, modelo: Any, chave: str, itens: list[dict[str, Any]], rotulo: str) -> None:
        for d in itens:
            obj, criado = modelo.objects.get_or_create(
                **{chave: d[chave]}, defaults={k: v for k, v in d.items() if k != chave}
            )
            for campo, valor in d.items():
                setattr(obj, campo, valor)
            self._validar(obj, f"{rotulo.capitalize()} {d[chave]}")
            self._contar(rotulo, criado)

    def _projectos(self, projectos: list[dict[str, Any]]) -> None:
        for d in projectos:
            area = AreaActuacao.objects.get(slug=d["area"])
            projecto = Projecto.objects.filter(slug=d["slug"]).first()
            criado = projecto is None
            if projecto is None:
                projecto = Projecto(slug=d["slug"])
            for campo in (
                "nome",
                "tipo",
                "institucional",
                "etiqueta",
                "resumo",
                "fase",
                "problema",
                "publico",
                "visao",
                "sensivel",
                "aviso_dominio_sensivel",
                "responsavel_area",
                "titularidade",
                "destaque",
                "ordem",
                "seo_descricao",
            ):
                if campo in d:
                    setattr(projecto, campo, d[campo])
            projecto.area = area
            projecto.fase_actualizada_em = self._data(d.get("fase_actualizada_em"))
            notas = []
            if d.get("nota_interna"):
                notas.append(d["nota_interna"])
            if "fase_confirmada" in d:
                notas.append(
                    "Fase confirmada pela Direcção (06/12/2026)."
                    if d["fase_confirmada"]
                    else "Fase por confirmar."
                )
            projecto.notas_internas = "\n".join(notas)
            # 1.º passo: gravar em rascunho para poder criar as relações
            alvo = d.get("estado_editorial", EstadoEditorial.RASCUNHO)
            projecto.estado_editorial = EstadoEditorial.RASCUNHO
            projecto.save()

            projecto.tecnologias.set(
                [Tecnologia.objects.get_or_create(nome=n)[0] for n in d.get("tecnologias", [])]
            )
            projecto.projectoparceiro_set.all().delete()
            for i, p in enumerate(d.get("parceiros", [])):
                parceiro, _ = Parceiro.objects.get_or_create(
                    nome=p["nome"],
                    defaults={"url": p.get("url", ""), "confirmado": p.get("confirmado", False)},
                )
                projecto.projectoparceiro_set.create(parceiro=parceiro, ordem=i)
            projecto.pilares_visao.all().delete()
            for i, p in enumerate(d.get("pilares_visao", [])):
                pilar = PilarVisao(projecto=projecto, ordem=i, **p)
                pilar.full_clean()
                pilar.save()
            projecto.marcos.all().delete()
            for i, m in enumerate(d.get("marcos", [])):
                marco = Marco(
                    projecto=projecto,
                    ordem=i,
                    titulo=m["titulo"],
                    estado=m["estado"],
                    data=self._data(m.get("data")),
                    evidencia_url=m.get("evidencia_url", ""),
                )
                marco.full_clean()
                marco.save()
            projecto.links.all().delete()
            for i, lk in enumerate(d.get("links", [])):
                link = LinkPublico(projecto=projecto, ordem=i, **lk)
                link.full_clean()
                link.save()

            origem = self._ficheiro(d.get("logotipo_origem", ""))
            if origem and not projecto.logotipo:
                with origem.open("rb") as f:
                    projecto.logotipo.save(origem.name, File(f), save=False)

            if "fase_confirmada" in d:
                self._aviso(f"Projecto {d['slug']}: «fase_confirmada» escrita nas notas internas.")
            # 2.º passo: estado pretendido, com validação completa
            projecto.estado_editorial = alvo
            self._validar(projecto, f"Projecto {d['slug']}")
            self._contar("projectos", criado)

    def _membros(self, membros: list[dict[str, Any]]) -> None:
        for d in membros:
            membro = Membro.objects.filter(slug=d["slug"]).first()
            criado = membro is None
            if membro is None:
                membro = Membro(slug=d["slug"])
            for campo in (
                "nome_publico",
                "fundador",
                "areas",
                "contributo",
                "funcao_validada",
                "autoriza_foto",
                "linkedin_url",
                "github_url",
                "ordem",
            ):
                if campo in d:
                    setattr(membro, campo, d[campo])
            membro.autorizacao_registada_em = self._data(d.get("autorizacao_registada_em"))
            membro.notas_internas = d.get("nota_interna", "")
            membro.estado_editorial = d.get("estado_editorial", EstadoEditorial.RASCUNHO)
            if membro.autoriza_foto and not membro.foto:
                origem = self._ficheiro(d.get("foto_origem_legado", ""))
                if origem:
                    with origem.open("rb") as f:
                        membro.foto.save(f"{d['slug']}{origem.suffix.lower()}", File(f), save=False)
                elif d.get("foto_origem_legado"):
                    self._aviso(f"Membro {d['slug']}: foto autorizada mas ficheiro não encontrado.")
            if not membro.autoriza_foto and membro.foto:
                membro.foto.delete(save=False)
            self._validar(membro, f"Membro {d['slug']}")
            self._contar("membros", criado)

    def _participacoes(self, participacoes: list[dict[str, Any]]) -> None:
        for d in participacoes:
            programa, _ = Programa.objects.get_or_create(nome_oficial=d["programa"])
            if d.get("organizador") and programa.organizador != d["organizador"]:
                programa.organizador = d["organizador"]
                self._validar(programa, f"Programa {d['programa']}")
            participacao = Participacao.objects.filter(chave=d["chave"]).first()
            criado = participacao is None
            if participacao is None:
                participacao = Participacao(chave=d["chave"])
            participacao.programa = programa
            participacao.edicao = d.get("edicao", "")
            participacao.data = self._data(d.get("data"))
            participacao.papel = d["papel"]
            participacao.quem = d.get("quem", "organizacao")
            participacao.categoria = d.get("categoria", "")
            participacao.evidencia_url = d.get("evidencia_url", "")
            participacao.projecto = (
                Projecto.objects.get(slug=d["projecto"]) if d.get("projecto") else None
            )
            notas = [d["nota"]] if d.get("nota") else []
            notas.append(
                "Papel confirmado pela Direcção."
                if d.get("papel_confirmado")
                else "Papel por confirmar."
            )
            # A «nota» do JSON é de trabalho interno: não é publicada (texto público fica vazio).
            participacao.notas_internas = "\n".join(notas)
            participacao.estado_editorial = d.get("estado_editorial", EstadoEditorial.RASCUNHO)
            self._aviso(
                f"Participação {d['chave']}: «papel_confirmado» e nota escritos nas notas internas."
            )
            self._validar(participacao, f"Participação {d['chave']}")
            self._contar("participações", criado)

    def _paginas_legais(self) -> None:
        if not PAGINAS_LEGAIS.is_file():
            return
        dados = json.loads(PAGINAS_LEGAIS.read_text(encoding="utf-8"))
        for d in dados["paginas"]:
            if PaginaLegal.objects.filter(slug=d["slug"]).exists():
                self._contar("páginas legais", False)
                continue  # nunca sobrescrever o que foi editado no admin
            pagina = PaginaLegal(
                slug=d["slug"],
                titulo=d["titulo"],
                conteudo=d["conteudo"],
                actualizada_em=self._data(d["actualizada_em"]),
                estado_editorial=EstadoEditorial.REVISAO,
            )
            self._validar(pagina, f"Página legal {d['slug']}")
            self._contar("páginas legais", True)
