"""Enums oficiais (Documentação Oficial v2.1 §3, §6, §7, §9, §12, §13).

São a única fonte dos valores aceites pela BD, pela API e pelo admin.
"""

from django.db import models


class EstadoEditorial(models.TextChoices):
    RASCUNHO = "rascunho", "Rascunho"
    REVISAO = "revisao", "Em revisão"
    PUBLICADO = "publicado", "Publicado"
    ARQUIVADO = "arquivado", "Arquivado"


class Fase(models.TextChoices):
    """Fases oficiais de um projecto (§6)."""

    IDEIA = "ideia", "Ideia"
    DESCOBERTA = "descoberta", "Descoberta"
    PROTOTIPO = "prototipo", "Protótipo"
    MVP = "mvp", "MVP"
    PILOTO = "piloto", "Piloto"
    PRODUCAO = "producao", "Em produção"
    MANUTENCAO = "manutencao", "Em manutenção"
    SUSPENSO = "suspenso", "Suspenso"
    ENCERRADO = "encerrado", "Encerrado"


FASES_PUBLICAVEIS = frozenset(
    {
        Fase.DESCOBERTA,
        Fase.PROTOTIPO,
        Fase.MVP,
        Fase.PILOTO,
        Fase.PRODUCAO,
        Fase.MANUTENCAO,
        Fase.ENCERRADO,
    }
)
# Escala de 7 posições usada pela UI do pipeline (05 §projectos: fase_posicao 0–6)
ESCALA_PIPELINE: tuple[Fase, ...] = (
    Fase.IDEIA,
    Fase.DESCOBERTA,
    Fase.PROTOTIPO,
    Fase.MVP,
    Fase.PILOTO,
    Fase.PRODUCAO,
    Fase.MANUTENCAO,
)
# "Disponível" ou "em uso" só a partir do piloto (CLAUDE.md §4.4)
FASES_COM_LINK_DE_UTILIZACAO = frozenset({Fase.PILOTO, Fase.PRODUCAO, Fase.MANUTENCAO})


class Papel(models.TextChoices):
    """Papéis oficiais numa participação (§6, §12, §13)."""

    REGISTO = "registo", "Registo"
    CANDIDATURA = "candidatura", "Candidatura"
    PARTICIPACAO = "participacao", "Participação"
    SELECCIONADO = "seleccionado", "Seleccionado"
    FINALISTA = "finalista", "Finalista"
    VENCEDOR = "vencedor", "Vencedor"


PAPEIS_PUBLICAVEIS = frozenset(
    {Papel.PARTICIPACAO, Papel.SELECCIONADO, Papel.FINALISTA, Papel.VENCEDOR}
)
PAPEIS_COM_EVIDENCIA = frozenset({Papel.SELECCIONADO, Papel.FINALISTA, Papel.VENCEDOR})
# Ordem de relevância (para a "participação de destaque" de um projecto)
ORDEM_PAPEIS: tuple[Papel, ...] = (
    Papel.REGISTO,
    Papel.CANDIDATURA,
    Papel.PARTICIPACAO,
    Papel.SELECCIONADO,
    Papel.FINALISTA,
    Papel.VENCEDOR,
)


class AreaFuncional(models.TextChoices):
    """Áreas funcionais da equipa (§7). Não são cargos."""

    DIRECCAO = "direccao", "Direcção e Estratégia"
    ENGENHARIA = "engenharia", "Engenharia e Produto"
    DADOS = "dados", "Dados e Inteligência"
    FINANCAS = "financas", "Finanças e Administração"
    NEGOCIOS = "negocios", "Negócios e Crescimento"
    COMUNICACAO = "comunicacao", "Comunicação e Relações Institucionais"


class TipoProjecto(models.TextChoices):
    PRODUTO_PROPRIO = "produto_proprio", "Produto próprio"
    INICIATIVA = "iniciativa", "Iniciativa"
    EM_PARCERIA = "em_parceria", "Em parceria"


class Titularidade(models.TextChoices):
    CIENTIFICANDO = "cientificando", "Cientificando"
    EM_FORMALIZACAO = "em_formalizacao", "Em formalização"
    PARCERIA = "parceria", "Parceria"


class EstadoMarco(models.TextChoices):
    CONCLUIDO = "concluido", "Concluído"
    PREVISTO = "previsto", "Previsto"


class TipoLink(models.TextChoices):
    SITE = "site", "Site"
    DEMO = "demo", "Demonstração"
    REPOSITORIO = "repositorio", "Repositório"
    DOCUMENTO = "documento", "Documento"


TIPOS_LINK_DE_UTILIZACAO = frozenset({TipoLink.SITE, TipoLink.DEMO})


class FaseMetodo(models.TextChoices):
    """Os três momentos do ciclo de execução (§9)."""

    ANALISAR = "analisar", "Analisar"
    COMPREENDER = "compreender", "Compreender"
    TRANSFORMAR = "transformar", "Transformar"


class TipoCanal(models.TextChoices):
    YOUTUBE = "youtube", "YouTube"
    INSTAGRAM = "instagram", "Instagram"
    LINKEDIN = "linkedin", "LinkedIn"
    GITHUB = "github", "GitHub"
    OUTRO = "outro", "Outro"


class QuemParticipa(models.TextChoices):
    ORGANIZACAO = "organizacao", "Organização"
    MEMBROS = "membros", "Membros"


class TipoPedido(models.TextChoices):
    SOFTWARE = "software", "Desenvolvimento de software"
    IA = "ia", "Inteligência artificial"
    DADOS = "dados", "Dados"
    PRODUTO = "produto", "Produto digital"
    PARCERIA = "parceria", "Parceria"
    IMPRENSA_PROGRAMA = "imprensa_programa", "Imprensa ou programa"
    OUTRO = "outro", "Outro"


# Ícone Lucide de cada tipo de pedido (07 §5, Contacto)
ICONES_TIPO_PEDIDO: dict[str, str] = {
    TipoPedido.SOFTWARE: "code-xml",
    TipoPedido.IA: "bot",
    TipoPedido.DADOS: "database",
    TipoPedido.PRODUTO: "layout-dashboard",
    TipoPedido.PARCERIA: "handshake",
    TipoPedido.IMPRENSA_PROGRAMA: "newspaper",
    TipoPedido.OUTRO: "message-square",
}


class EstadoPedido(models.TextChoices):
    NOVO = "novo", "Novo"
    EM_ANALISE = "em_analise", "Em análise"
    RESPONDIDO = "respondido", "Respondido"
    ARQUIVADO = "arquivado", "Arquivado"
