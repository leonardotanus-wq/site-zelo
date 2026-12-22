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
  // vídeos: tocar ou pausar clicando em qualquer parte da imagem, não só no botão
  document.querySelectorAll("video").forEach(function (v) {
    var caixa = document.createElement("div"); caixa.className = "video-caixa";
    v.parentNode.insertBefore(caixa, v); caixa.appendChild(v);
    var b = document.createElement("button");
    b.type = "button"; b.className = "toca"; b.setAttribute("aria-label", "Reproduzir o vídeo");
    caixa.appendChild(b);
    function fora() { var s = v.closest(".slide"); return s && !s.classList.contains("ativo"); }
    b.addEventListener("click", function (e) {
      if (fora()) return;            // miniatura: o clique só traz o vídeo para o centro
      e.stopPropagation();
      var p = v.play(); if (p && p.catch) p.catch(function () {});
    });
    v.addEventListener("click", function (e) {
      if (fora() || v.paused) return;
      var r = v.getBoundingClientRect();
      if (e.clientY > r.bottom - 56) return;   // deixa a barra de controles funcionar
      e.preventDefault(); v.pause();
    });
    v.addEventListener("play", function () { b.hidden = true; });
    v.addEventListener("pause", function () { b.hidden = false; });
    v.addEventListener("ended", function () { b.hidden = false; });
  });

  // galeria em carrossel: item do centro grande, os demais como miniaturas clicáveis
  document.querySelectorAll("[data-carrossel]").forEach(function (c) {
    var palco = c.querySelector(".palco"), trilho = c.querySelector(".trilho");
    var slides = Array.prototype.slice.call(trilho.querySelectorAll(".slide"));
    var legenda = c.querySelector(".legenda [data-legenda]"), conta = c.querySelector(".legenda [data-conta]");
    var setas = c.querySelectorAll(".seta");
    var atual = 0;
    function monta() {
      var W = palco.clientWidth, H = palco.clientHeight;
      if (!W || !H) return;
      var celular = W < 640, gap = celular ? 8 : 12, hMini = H * (celular ? 0.26 : 0.34), x = 0, meio = 0;
      slides.forEach(function (s, i) {
        var r = Number(s.getAttribute("data-razao")) || 1.5, h, w;
        if (i === atual) { h = Math.min(H, (W * (celular ? 0.86 : 0.62)) / r); w = h * r; meio = x + w / 2; }
        else { h = hMini; w = Math.min(h * r, hMini * 1.6); }
        s.style.height = h + "px"; s.style.width = w + "px";
        s.classList.toggle("ativo", i === atual);
        s.setAttribute("aria-current", i === atual ? "true" : "false");
        var v = s.querySelector("video"); if (v) { v.controls = (i === atual); if (i !== atual && !v.paused) v.pause(); }
        x += w + gap;
      });
      trilho.style.transform = "translateX(" + (W / 2 - meio) + "px)";
      if (legenda) legenda.textContent = slides[atual].getAttribute("data-legenda");
      if (conta) conta.textContent = (atual + 1) + " de " + slides.length;
      setas[0].disabled = atual === 0; setas[1].disabled = atual === slides.length - 1;
    }
    function vai(i) { atual = Math.max(0, Math.min(slides.length - 1, i)); monta(); }
    setas.forEach(function (b) { b.addEventListener("click", function () { vai(atual + Number(b.getAttribute("data-dir"))); }); });
    slides.forEach(function (s, i) { s.addEventListener("click", function () { if (i !== atual) vai(i); }); });
    palco.addEventListener("keydown", function (e) {
      if (e.key === "ArrowRight") { e.preventDefault(); vai(atual + 1); }
      if (e.key === "ArrowLeft") { e.preventDefault(); vai(atual - 1); }
    });
    // passar com o dedo
    var x0 = null, y0 = null;
    palco.addEventListener("touchstart", function (e) { x0 = e.touches[0].clientX; y0 = e.touches[0].clientY; }, { passive: true });
    palco.addEventListener("touchend", function (e) {
      if (x0 === null) return;
      var dx = e.changedTouches[0].clientX - x0, dy = e.changedTouches[0].clientY - y0; x0 = null;
      if (Math.abs(dx) > 40 && Math.abs(dx) > Math.abs(dy)) vai(atual + (dx < 0 ? 1 : -1));
    }, { passive: true });
    window.addEventListener("resize", monta);
    window.addEventListener("load", monta);
    document.addEventListener("takasu:vista", monta);
    monta();
  });
})();
