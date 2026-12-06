// Versão estática (GitHub Pages): busca os repositórios públicos direto
// da API do GitHub, no navegador de quem visita, e adiciona à seção Projetos.
(async () => {
  const grade = document.querySelector("#projetos .grade-3");
  const usuario = grade?.dataset.github;
  if (!usuario) return;
  const esc = (t) => String(t ?? "").replace(/[&<>"']/g, (c) =>
    ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);
  try {
    const r = await fetch(`https://api.github.com/users/${usuario}/repos?sort=updated&per_page=100`);
    if (!r.ok) return;
    const repos = (await r.json()).filter((x) => !x.fork && !x.archived).slice(0, 9);
    for (const x of repos) {
      const tags = [x.language, ...(x.topics || []).slice(0, 3)].filter(Boolean);
      const card = document.createElement("article");
      card.className = "cartao projeto revelar visivel";
      card.innerHTML = `
        <div class="projeto-topo">
          <span class="pasta">📁</span>
          <div class="projeto-links">
            ${x.stargazers_count ? `<span title="Estrelas">⭐ ${x.stargazers_count}</span>` : ""}
            ${x.homepage ? `<a href="${esc(x.homepage)}" target="_blank" rel="noopener">Site ↗</a>` : ""}
            <a href="${esc(x.html_url)}" target="_blank" rel="noopener">Código ↗</a>
          </div>
        </div>
        <h3>${esc(x.name.replace(/[-_]/g, " "))}</h3>
        <p>${esc(x.description || "Projeto no GitHub.")}</p>
        <ul class="tags">${tags.map((t) => `<li>${esc(t)}</li>`).join("")}</ul>`;
      grade.appendChild(card);
    }
  } catch {
    /* sem internet ou limite da API: mostra só os projetos fixos */
  }
})();
