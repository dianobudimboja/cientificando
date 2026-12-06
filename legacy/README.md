# Cientificando — Website Institucional

Website institucional da Cientificando, organização tecnológica angolana
com actuação em Engenharia de Software, Inteligência Artificial, Dados,
Investigação, Inovação e Divulgação Científica.

O projecto disponibiliza a presença institucional da organização, a
apresentação das suas áreas de actuação, projectos, equipa, iniciativas,
conteúdos e canais de contacto.

## Visão geral

A Cientificando combina conhecimento científico, engenharia e tecnologia
para desenvolver soluções orientadas a problemas concretos.

A organização mantém também uma vertente de divulgação científica e
comunicação tecnológica, procurando aproximar conhecimento, inovação e
sociedade.

> Analisar. Compreender. Transformar.

## Funcionalidades

O website disponibiliza, entre outras, as seguintes áreas:

- Apresentação institucional
- Áreas de actuação e serviços
- Projectos e iniciativas
- Perfis individuais dos membros da equipa
- Reconhecimentos e participação em programas e competições
- Artigos e conteúdos editoriais
- Formulário de contacto
- Página de carreiras
- Política de Privacidade
- Termos de Utilização
- Gestão de conteúdo através do Django Admin

O conteúdo institucional é mantido através de uma camada de administração
baseada em Django, permitindo actualizar informação sem alterar directamente
os templates do website.

## Stack

### Backend

- Python
- Django
- SQLite em desenvolvimento
- PostgreSQL previsto/recomendado para produção
- dj-database-url
- SMTP para envio de emails

### Frontend

- HTML5
- CSS3
- JavaScript
- Django Templates

### Desenvolvimento

- Git
- GitHub
- Ambiente virtual Python
- Variáveis de ambiente através de `.env`

## Arquitectura

O projecto segue uma organização modular baseada em aplicações Django,
separando responsabilidades por domínio funcional.

```text
cientificando_django/
│
├── cientificando_django/
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── ...
│
├── core/
│   ├── views/
│   ├── models/
│   └── ...
│
├── projects/
│   ├── models.py
│   ├── views.py
│   └── ...
│
├── team/
│   ├── models.py
│   ├── views.py
│   └── ...
│
├── blog/
│   ├── models.py
│   ├── views.py
│   └── ...
│
├── contact/
│   ├── models.py
│   ├── forms.py
│   └── views.py
│
├── templates/
│   ├── base.html
│   └── includes/
│
├── static/
│   ├── css/
│   ├── js/
│   └── img/
│
├── manage.py
├── requirements.txt
└── .env.example

