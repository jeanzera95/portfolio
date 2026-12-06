import time

import requests
from flask import Flask, render_template

import dados

app = Flask(__name__)

# Guarda os repositórios por 10 minutos para não consultar o GitHub a cada visita.
_cache = {"tempo": 0, "repos": []}


def buscar_repos_github():
    usuario = dados.GITHUB_USUARIO.strip()
    if not usuario:
        return []
    if time.time() - _cache["tempo"] < 600:
        return _cache["repos"]
    try:
        resposta = requests.get(
            f"https://api.github.com/users/{usuario}/repos",
            params={"sort": "updated", "per_page": 100},
            timeout=5,
        )
        resposta.raise_for_status()
        repos = [
            {
                "nome": r["name"].replace("-", " ").replace("_", " "),
                "descricao": r["description"] or "Projeto no GitHub.",
                "tags": [t for t in [r["language"]] + r.get("topics", [])[:3] if t],
                "link": r["html_url"],
                "site": r.get("homepage") or "",
                "estrelas": r["stargazers_count"],
            }
            for r in resposta.json()
            if not r["fork"] and not r.get("archived")
        ]
        _cache.update(tempo=time.time(), repos=repos[:9])
    except requests.RequestException:
        pass  # Sem internet ou limite da API: mostra o que já tinha.
    return _cache["repos"]


@app.route("/")
def inicio():
    return render_template(
        "index.html",
        perfil=dados.PERFIL,
        numeros=dados.NUMEROS,
        habilidades=dados.HABILIDADES,
        experiencias=dados.EXPERIENCIAS,
        formacao=dados.FORMACAO,
        certificacoes=dados.CERTIFICACOES,
        projetos=dados.PROJETOS_DESTAQUE + buscar_repos_github(),
        github=dados.GITHUB_USUARIO.strip(),
        ano=time.strftime("%Y"),
    )


if __name__ == "__main__":
    app.run(debug=True)
