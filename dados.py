"""
Todas as informações do portfólio ficam aqui.
Para mudar o texto do site, edite este arquivo (não precisa mexer no HTML).
"""

# >>> Coloque aqui o seu usuário do GitHub (ex.: "jeanarruda").
# Os projetos públicos aparecem automaticamente na seção "Projetos".
GITHUB_USUARIO = "jeanzera95"

PERFIL = {
    "nome": "Jean Antônio Arruda",
    "titulo": "Analista e Desenvolvedor de Sistemas",
    "frases": [
        "Desenvolvedor Python",
        "Analista de Dados",
        "Power BI & SQL",
        "Web Design",
    ],
    "resumo": (
        "Formado em Análise e Desenvolvimento de Sistemas, transformo dados em "
        "decisões. Trabalho com análise de dados, relatórios e automação no dia a dia "
        "e busco novas oportunidades em Tecnologia da Informação para aplicar Python, "
        "SQL, Power BI e desenvolvimento web em projetos que geram resultado."
    ),
    "cidade": "Jacarezinho - PR",
    "email": "jeanantonioarruda@gmail.com",
    # Deixe "" para esconder o botão de WhatsApp.
    "whatsapp": "5543991972127",
    # Preencha com seus links (deixe "" para esconder).
    "linkedin": "",
    "curriculo_pdf": "",  # ex.: "/static/curriculo.pdf"
}

NUMEROS = [
    {"valor": "4+", "rotulo": "anos com análise de dados"},
    {"valor": "7", "rotulo": "certificações"},
    {"valor": "10+", "rotulo": "tecnologias"},
]

HABILIDADES = [
    {"grupo": "Dados & BI", "icone": "📊",
     "itens": ["Power BI", "Excel", "SQL", "SQL Server", "Dashboards"]},
    {"grupo": "Desenvolvimento", "icone": "💻",
     "itens": ["Python", "Java", "JavaScript", "HTML", "CSS", "Web Design"]},
    {"grupo": "Infra & Suporte", "icone": "🛠️",
     "itens": ["Manutenção de computadores", "Hardware", "Suporte ao cliente", "Pacote Office"]},
    {"grupo": "Comportamental", "icone": "🤝",
     "itens": ["Comunicação", "Resolução de problemas", "Relacionamento interpessoal",
               "Inglês intermediário alto"]},
]

EXPERIENCIAS = [
    {
        "cargo": "Assistente de Contas Médicas",
        "empresa": "Unimed Norte Pioneiro · Jacarezinho",
        "periodo": "08/2021 — atual",
        "pontos": [
            "Responsável pelo processo de cobrança de atendimentos gerados no mercado local.",
            "Processamento e análise de contas médicas, com encaminhamento para pagamento ou contestação.",
            "Criação e análise de dados e relatórios para identificar incoerências e demandas.",
            "Processamento de notas fiscais via CRM.",
        ],
    },
]

FORMACAO = [
    {"curso": "Análise e Desenvolvimento de Sistemas",
     "local": "UNINTER · Jacarezinho", "periodo": "2023 — 2025", "status": "Concluído"},
    {"curso": "Administração de Empresas",
     "local": "Colégio Estadual Rui Barbosa · Jacarezinho", "periodo": "2010 — 2013", "status": "Concluído"},
]

CERTIFICACOES = [
    "Power BI", "JavaScript", "Pacote Office Avançado", "Banco de Dados e SQL",
    "Python", "Hardware", "Web Design",
]

# Projetos fixos (aparecem sempre, mesmo sem GitHub). Edite ou apague à vontade.
PROJETOS_DESTAQUE = [
    {
        "nome": "Este portfólio",
        "descricao": "Site pessoal feito com Python (Flask), HTML, CSS e JavaScript, "
                     "que busca meus repositórios direto da API do GitHub.",
        "tags": ["Python", "Flask", "HTML", "CSS"],
        "link": "",
    },
]
