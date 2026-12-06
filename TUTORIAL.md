# Tutorial: seu portfólio em Python com VS Code

Este guia mostra, do zero, como rodar e personalizar o seu site de portfólio feito com **Python + Flask**.

## Como o projeto é organizado

```
portfolio/
├── app.py            ← o "servidor" em Python (Flask)
├── dados.py          ← SEUS textos: nome, experiência, habilidades, GitHub...
├── requirements.txt  ← lista de bibliotecas que o projeto usa
├── templates/
│   └── index.html    ← a estrutura da página (HTML + Jinja)
└── static/
    ├── css/style.css ← cores, fontes e animações
    ├── js/main.js    ← efeito de digitação, menu do celular, animação ao rolar
    └── img/          ← coloque aqui fotos, se quiser
```

A ideia é simples: o `app.py` lê os dados de `dados.py`, encaixa no `index.html` e entrega a página pronta no navegador.

---

## Passo 1: Instalar o Python

1. Acesse https://www.python.org/downloads/ e baixe a versão mais recente (3.12 ou mais nova).
2. **Importante (Windows):** na primeira tela do instalador, marque **"Add python.exe to PATH"** e depois clique em *Install Now*.
3. Para conferir, abra o Prompt de Comando (tecla Windows, digite `cmd`) e rode:
   ```
   python --version
   ```
   Deve aparecer algo como `Python 3.13.x`.

## Passo 2: Instalar o VS Code e as extensões

1. Baixe em https://code.visualstudio.com/ e instale.
2. Abra o VS Code, clique no ícone de **Extensões** (quadradinhos na barra lateral, ou `Ctrl+Shift+X`) e instale:
   - **Python** (da Microsoft) — obrigatória
   - **Pylance** (vem junto com a de Python)
   - **Portuguese (Brazil) Language Pack** — opcional, deixa o VS Code em português
   - **Prettier** — opcional, organiza HTML/CSS
   - **Better Jinja** — opcional, colore o HTML com `{{ }}` e `{% %}`

## Passo 3: Abrir o projeto

1. Descompacte o arquivo `portfolio.zip` em uma pasta fácil, por exemplo `Documentos\portfolio`.
2. No VS Code: **Arquivo → Abrir Pasta...** e escolha a pasta `portfolio`.
3. Se perguntar se você confia nos autores, clique em **Sim**.

## Passo 4: Criar o ambiente virtual (venv)

O ambiente virtual é uma "caixinha" só para as bibliotecas deste projeto.

1. Abra o terminal do VS Code: **Terminal → Novo Terminal** (ou ``Ctrl+` ``).
2. Rode:
   ```
   python -m venv venv
   ```
3. Ative o ambiente:
   - **Windows:** `venv\Scripts\activate`
   - **Mac/Linux:** `source venv/bin/activate`

   Vai aparecer `(venv)` no começo da linha do terminal. ✅

   > Se o Windows reclamar de "execução de scripts desabilitada", rode uma vez:
   > `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` e confirme com `S`.
4. Diga ao VS Code para usar esse Python: `Ctrl+Shift+P` → digite **Python: Select Interpreter** → escolha o que tem `venv` no caminho.

## Passo 5: Instalar as bibliotecas

Com o `(venv)` ativo:
```
pip install -r requirements.txt
```

## Passo 6: Rodar o site 🚀

```
python app.py
```
Abra o navegador em **http://127.0.0.1:5000**. Pronto, seu portfólio está no ar no seu computador!

O modo `debug=True` faz o site recarregar sozinho: salve um arquivo (`Ctrl+S`), atualize o navegador (`F5`) e veja a mudança. Para parar o servidor, clique no terminal e aperte `Ctrl+C`.

---

## Passo 7: Personalizar

### Seus textos → `dados.py`
Tudo o que aparece no site está nesse arquivo: nome, frases do efeito de digitação, resumo, experiências, formação, certificações e contatos. Edite, salve e atualize o navegador.

- `"whatsapp": ""` esconde o botão de WhatsApp (seu número fica público no site, decida se quer).
- `"linkedin": "https://www.linkedin.com/in/seu-perfil"` mostra o botão do LinkedIn.
- Para ter um botão "Currículo": coloque o PDF em `static/curriculo.pdf` e use `"curriculo_pdf": "/static/curriculo.pdf"`.

### Projetos do GitHub (automático)
No topo de `dados.py`:
```python
GITHUB_USUARIO = "seu-usuario"
```
O `app.py` consulta a API pública do GitHub e mostra até 9 repositórios (ignora forks e arquivados), com linguagem, estrelas e link. Dica: no GitHub, preencha a **descrição** e os **topics** de cada repositório, porque é isso que aparece no cartão.

Também dá para adicionar projetos manualmente em `PROJETOS_DESTAQUE`.

### Cores → `static/css/style.css`
No começo do arquivo, troque `--cor1` e `--cor2` para mudar o gradiente do site inteiro. Exemplo verde/amarelo: `--cor1: #00c853; --cor2: #ffd600;`.

---

## Passo 8: Guardar no GitHub

1. Instale o Git: https://git-scm.com/downloads
2. Crie um arquivo `.gitignore` com a linha `venv/` (para não subir a pasta do ambiente).
3. No VS Code, clique no ícone **Controle de Código-Fonte** (`Ctrl+Shift+G`) → **Publicar no GitHub**. Ele faz login e cria o repositório para você.

## Passo 9: Colocar na internet (grátis)

**Opção A: Render** (https://render.com)
1. Crie conta com o GitHub.
2. **New → Web Service** → escolha o repositório do portfólio.
3. Configure:
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `gunicorn app:app`
   - Instance type: **Free**
4. Clique em **Create**. Em alguns minutos você recebe um link `https://seu-portfolio.onrender.com`.
   (No plano grátis o site "dorme" sem visitas e leva uns segundos para acordar.)

**Opção B: PythonAnywhere** (https://www.pythonanywhere.com) — também tem plano grátis para apps Flask e não dorme, mas a configuração é mais manual (Web → Add a new web app → Flask).

Sempre que você mudar algo e enviar para o GitHub (`Sincronizar alterações`), o Render atualiza o site sozinho.

---

## Próximos passos para aprender

- Adicionar uma foto sua no topo (`static/img/foto.jpg` + uma tag `<img>` no `index.html`).
- Criar uma página só para cada projeto (nova rota no `app.py` + novo template).
- Um formulário de contato que envia e-mail (Flask-Mail).
- Modo claro/escuro com um botão em JavaScript.
