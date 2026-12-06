// 1) Efeito de "digitando" no topo
const alvo = document.querySelector(".digitando");
if (alvo) {
  const frases = JSON.parse(alvo.dataset.frases);
  let f = 0, letra = 0, apagando = false;
  (function digitar() {
    const frase = frases[f];
    alvo.textContent = frase.slice(0, letra);
    if (!apagando && letra < frase.length) letra++;
    else if (apagando && letra > 0) letra--;
    else if (!apagando) { apagando = true; return setTimeout(digitar, 1600); }
    else { apagando = false; f = (f + 1) % frases.length; }
    setTimeout(digitar, apagando ? 45 : 90);
  })();
}

// 2) Elementos aparecem suavemente ao rolar a página
const observador = new IntersectionObserver((itens) => {
  itens.forEach((item) => {
    if (item.isIntersecting) {
      item.target.classList.add("visivel");
      observador.unobserve(item.target);
    }
  });
}, { threshold: 0.12 });
document.querySelectorAll(".revelar").forEach((el, i) => {
  el.style.transitionDelay = `${(i % 4) * 80}ms`;
  observador.observe(el);
});

// 3) Menu ganha fundo ao rolar
const topo = document.querySelector(".topo");
window.addEventListener("scroll", () => topo.classList.toggle("rolado", window.scrollY > 40));

// 4) Menu do celular
const botao = document.querySelector(".menu-btn");
const menu = document.querySelector(".menu");
botao.addEventListener("click", () => {
  const aberto = menu.classList.toggle("aberto");
  botao.setAttribute("aria-expanded", aberto);
  botao.textContent = aberto ? "✕" : "☰";
});
menu.querySelectorAll("a").forEach((a) => a.addEventListener("click", () => {
  menu.classList.remove("aberto");
  botao.textContent = "☰";
}));
