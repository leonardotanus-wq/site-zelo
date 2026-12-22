/* Takasu Tecnologia - comportamento do site
   Para trocar o número do WhatsApp, altere a linha abaixo
   (formato: 55 + DDD + número, só algarismos). */
var WHATSAPP = "5511947338061";

(function () {
  // menu no celular
  var botao = document.querySelector(".abre-menu");
  var menu = document.querySelector(".menu");
  if (botao && menu) {
    botao.addEventListener("click", function () {
      var aberto = menu.classList.toggle("aberto");
      botao.setAttribute("aria-expanded", aberto ? "true" : "false");
    });
    menu.addEventListener("click", function (e) {
      if (e.target.tagName === "A") { menu.classList.remove("aberto"); botao.setAttribute("aria-expanded", "false"); }
    });
  }

  // formulário de contato: monta a mensagem e abre o WhatsApp
  var form = document.getElementById("form-contato");
  if (form) {
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var v = function (id) { var el = document.getElementById(id); return el ? el.value.trim() : ""; };
      var linhas = ["Olá, vim pelo site da Takasu Tecnologia."];
      if (v("f-assunto")) linhas.push("Assunto: " + v("f-assunto"));
      if (v("f-nome")) linhas.push("Nome: " + v("f-nome"));
      if (v("f-empresa")) linhas.push("Empresa: " + v("f-empresa"));
      if (v("f-cidade")) linhas.push("Cidade: " + v("f-cidade"));
      if (v("f-telefone")) linhas.push("Telefone: " + v("f-telefone"));
      if (v("f-mensagem")) linhas.push("Mensagem: " + v("f-mensagem"));
      var url = "https://wa.me/" + WHATSAPP + "?text=" + encodeURIComponent(linhas.join("\n"));
      var depois = document.getElementById("f-depois");
      var link = document.getElementById("f-link");
      if (link) link.href = url;
      if (depois) depois.classList.add("visivel");
      var a = document.createElement("a");
      a.href = url; a.target = "_blank"; a.rel = "noopener";
      document.body.appendChild(a); a.click(); a.remove();
    });
  }
  // galeria em carrossel
  document.querySelectorAll("[data-carrossel]").forEach(function (c) {
    var trilho = c.querySelector(".trilho");
    var slides = Array.prototype.slice.call(trilho.querySelectorAll(".slide"));
    var legenda = c.querySelector(".legenda [data-legenda]"), conta = c.querySelector(".legenda [data-conta]");
    var setas = c.querySelectorAll(".seta");
    var atual = -1;
    function centro(el) { return el.offsetLeft - trilho.offsetLeft + el.offsetWidth / 2; }
    function marca() {
      var meio = trilho.scrollLeft + trilho.clientWidth / 2, melhor = 0, dist = Infinity;
      slides.forEach(function (s, i) { var d = Math.abs(centro(s) - meio); if (d < dist) { dist = d; melhor = i; } });
      if (melhor === atual) return;
      atual = melhor;
      slides.forEach(function (s, i) {
        s.classList.toggle("ativo", i === atual);
        var v = s.querySelector("video"); if (v && i !== atual && !v.paused) v.pause();
      });
      if (legenda) legenda.textContent = slides[atual].getAttribute("data-legenda");
      if (conta) conta.textContent = (atual + 1) + " de " + slides.length;
      setas[0].disabled = atual === 0; setas[1].disabled = atual === slides.length - 1;
    }
    function vai(i) {
      i = Math.max(0, Math.min(slides.length - 1, i));
      trilho.scrollTo({ left: centro(slides[i]) - trilho.clientWidth / 2, behavior: "smooth" });
    }
    var espera;
    trilho.addEventListener("scroll", function () { clearTimeout(espera); espera = setTimeout(marca, 60); });
    window.addEventListener("resize", marca);
    setas.forEach(function (b) { b.addEventListener("click", function () { vai(atual + Number(b.getAttribute("data-dir"))); }); });
    slides.forEach(function (s, i) { s.addEventListener("click", function () { if (i !== atual) vai(i); }); });
    trilho.addEventListener("keydown", function (e) {
      if (e.key === "ArrowRight") { e.preventDefault(); vai(atual + 1); }
      if (e.key === "ArrowLeft") { e.preventDefault(); vai(atual - 1); }
    });
    marca();
    window.addEventListener("load", marca);
    document.addEventListener("takasu:vista", function () { trilho.scrollLeft = 0; atual = -1; marca(); });
  });
})();
