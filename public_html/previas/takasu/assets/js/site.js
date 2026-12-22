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
})();
