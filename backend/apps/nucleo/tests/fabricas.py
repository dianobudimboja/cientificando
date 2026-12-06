"""Fábricas (factory-boy). Dados fictícios só para testes, nunca carregados no site."""

from datetime import date

import factory
from django.contrib.auth.models import Group, User

from apps.conhecimento.models import AreaInvestigacao, Artigo, Categoria, Video
from apps.contactos.models import PedidoContacto
from apps.institucional.models import (
    AreaActuacao,
    Canal,
    Organizacao,
    PadraoEngenharia,
    PaginaLegal,
    PassoMetodo,
    Principio,
)
from apps.nucleo.enums import EstadoEditorial, Fase, Papel, TipoCanal
from apps.participacoes.models import Participacao, Programa
from apps.pessoas.models import Membro
from apps.portfolio.models import LinkPublico, Marco, Projecto

PUBLICADO = EstadoEditorial.PUBLICADO


class UtilizadorFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = User
        django_get_or_create = ("username",)
        skip_postgeneration_save = True

    username = factory.Sequence(lambda n: f"utilizador{n}")
    is_staff = True

    @factory.post_generation
    def grupo(self, create, extracted, **kwargs):
        if create and extracted:
            self.groups.add(Group.objects.get(name=extracted))


class OrganizacaoFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Organizacao

    declaracao_identidade = "Organização de teste."
    proposito = "Propósito de teste."
    visao = "Visão de teste."
    missao = "Missão de teste."
    missao_na_pratica = ["Investigar antes de propor"]
    proposta_valor = "Proposta de teste."
    assinatura_institucional = "Tecnologia • Inteligência • Impacto"
    assinatura_proposito = "Analisar • Compreender • Transformar"
    localizacao = "Luanda, Angola"
    email_publico = "teste@exemplo.ao"
    whatsapp_numero = "+244900000000"
    whatsapp_confirmado = True
    tempo_resposta = "até 3 dias úteis"


class CanalFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Canal
        django_get_or_create = ("tipo",)

    tipo = TipoCanal.YOUTUBE
    url = "https://www.youtube.com/@teste"
    identificador = "@teste"
    confirmado = True


class AreaFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = AreaActuacao
        django_get_or_create = ("slug",)

    slug = factory.Sequence(lambda n: f"area-{n}")
    nome = factory.Sequence(lambda n: f"Área {n}")
    icone = "code-xml"
    resumo = "Resumo da área."
    descricao = "Descrição da área."
    entregaveis = ["Entregável A", "Entregável B"]
    estado_editorial = PUBLICADO


class PrincipioFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Principio

    nome = factory.Sequence(lambda n: f"Princípio {n}")
    descricao = "Descrição."
    icone = "ruler"


class PassoFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = PassoMetodo

    numero = factory.Sequence(lambda n: (n % 8) + 1)
    fase = "analisar"
    nome = "Identificar"
    descricao = "Descrição."


class PadraoFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = PadraoEngenharia

    nome = factory.Sequence(lambda n: f"Padrão {n}")
    descricao = "Descrição."
    icone = "shield-check"


class ProjectoFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Projecto

    nome = factory.Sequence(lambda n: f"Projecto {n}")
    tipo = "iniciativa"
    institucional = True
    area = factory.SubFactory(AreaFactory)
    etiqueta = "Etiqueta"
    resumo = "Resumo do projecto."
    fase = Fase.PROTOTIPO
    fase_actualizada_em = factory.LazyFunction(date.today)
    problema = "Problema concreto."
    publico = "Público concreto."
    visao = "Visão."
    responsavel_area = "direccao"
    titularidade = "cientificando"
    estado_editorial = PUBLICADO


class MarcoFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Marco

    projecto = factory.SubFactory(ProjectoFactory)
    titulo = "Marco"
    estado = "previsto"


class LinkFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = LinkPublico

    projecto = factory.SubFactory(ProjectoFactory)
    rotulo = "Documento"
    url = "https://exemplo.ao/doc"
    tipo = "documento"


class MembroFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Membro

    nome_publico = factory.Sequence(lambda n: f"Pessoa Teste {n}")
    areas = ["engenharia"]
    contributo = "Engenharia de software."
    funcao_validada = True
    estado_editorial = PUBLICADO


class ProgramaFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Programa
        django_get_or_create = ("nome_oficial",)

    nome_oficial = factory.Sequence(lambda n: f"Programa {n}")
    organizador = "Organizador"


class ParticipacaoFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Participacao

    chave = factory.Sequence(lambda n: f"participacao-{n}")
    programa = factory.SubFactory(ProgramaFactory)
    edicao = "2026"
    papel = Papel.PARTICIPACAO
    estado_editorial = PUBLICADO


class CategoriaFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Categoria
        django_get_or_create = ("nome",)

    nome = "Engenharia"


class ArtigoFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Artigo

    titulo = factory.Sequence(lambda n: f"Artigo {n}")
    resumo = "Resumo do artigo."
    categoria = factory.SubFactory(CategoriaFactory)
    autor = factory.SubFactory(MembroFactory)
    corpo = "Texto do artigo. " * 50
    estado_editorial = PUBLICADO


class VideoFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Video

    titulo = factory.Sequence(lambda n: f"Vídeo {n}")
    url_youtube = factory.Sequence(lambda n: f"https://www.youtube.com/watch?v=video{n}")
    publicado_em = factory.LazyFunction(date.today)


class AreaInvestigacaoFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = AreaInvestigacao

    nome = factory.Sequence(lambda n: f"Investigação {n}")
    descricao = "Descrição."
    icone = "flask-conical"


class PaginaLegalFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = PaginaLegal
        django_get_or_create = ("slug",)

    slug = "privacidade"
    titulo = "Política de Privacidade"
    conteudo = "## Dados\n\nTexto."
    actualizada_em = factory.LazyFunction(date.today)
    validada_por_jurista = True
    estado_editorial = PUBLICADO


class PedidoFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = PedidoContacto

    nome = "Pessoa"
    email = "pessoa@exemplo.ao"
    tipo = "software"
    mensagem = "Mensagem suficientemente longa para o teste."
    consentimento = True
