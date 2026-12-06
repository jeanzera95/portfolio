"""
Gera a versão estática do portfólio (pasta docs/) para o GitHub Pages.

Rode sempre que mudar dados.py, o HTML ou o CSS:
    python gerar_site.py
Depois envie para o GitHub (git add . / git commit / git push).
"""
import shutil
from pathlib import Path

import app as site

RAIZ = Path(__file__).parent
DESTINO = RAIZ / "docs"

# No site estático os repositórios são buscados pelo navegador (static/js/repos.js).
site.buscar_repos_github = lambda: []

with site.app.test_client() as cliente:
    html = cliente.get("/").get_data(as_text=True)

html = html.replace('href="/static/', 'href="static/').replace('src="/static/', 'src="static/')
github = site.dados.GITHUB_USUARIO.strip()
html = html.replace('<div class="grade-3">', f'<div class="grade-3" data-github="{github}">', 1)
html = html.replace(
    '<script src="static/js/main.js"></script>',
    '<script src="static/js/main.js"></script>\n  <script src="static/js/repos.js"></script>',
)

shutil.rmtree(DESTINO, ignore_errors=True)
shutil.copytree(RAIZ / "static", DESTINO / "static")
(DESTINO / "index.html").write_text(html, encoding="utf-8")
(DESTINO / ".nojekyll").write_text("")
print("Site estático gerado em docs/")
