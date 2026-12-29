(function () {
  var WA = '5531973014947';
  var root = document.documentElement.getAttribute('data-root') || '';
  var idx = window.ZELO_INDEX || [];
  var ES = (document.documentElement.lang || '').toLowerCase().indexOf('es') === 0;
  function norm(s) { return (s || '').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/oes\b/g, 'ao'); }
  var STOP = { de: 1, do: 1, da: 1, dos: 1, das: 1, para: 1, com: 1, em: 1, no: 1, na: 1, um: 1, uma: 1, que: 1, por: 1, meu: 1, minha: 1, como: 1, qual: 1 };
  function search(q) {
    var words = norm(q).split(/\s+/).filter(function (w) { return w.length > 1 && !STOP[w]; }).map(function (w) { return w.length > 4 ? w.replace(/s$/, '') : w; });
    if (!words.length) return [];
    var out = [];
    idx.forEach(function (it) {
      var t = norm(it.t), d = norm(it.d + ' ' + it.x), score = 0, ok = true;
      words.forEach(function (w) {
        var st = t.indexOf(w) >= 0, sd = d.indexOf(w) >= 0;
        if (!st && !sd) ok = false;
        score += (st ? 5 : 0) + (sd ? 1 : 0);
      });
      if (ok) out.push({ it: it, s: score + (it.k === 'Produto' ? 6 : 0) + (it.k === 'Solução' ? 4 : 0) + (it.k === 'Página' ? 1 : 0) });
    });
    out.sort(function (a, b) { return b.s - a.s; });
    return out.map(function (o) { return o.it; });
  }
  function href(u) { return /^https?:/.test(u) ? u : root + u; }
  function esc(s) { var d = document.createElement('div'); d.textContent = s; return d.innerHTML; }

  // menu no celular
  var site = document.querySelector('.site'), burger = document.querySelector('.burger');
  if (burger) burger.addEventListener('click', function () {
    var on = site.classList.toggle('open');
    burger.setAttribute('aria-expanded', on ? 'true' : 'false');
  });

  // menu "Mais"
  var more = document.querySelector('.more'), mbtn = more && more.querySelector('.morebtn');
  if (mbtn) {
    var setMore = function (on) { more.classList.toggle('open', on); mbtn.setAttribute('aria-expanded', on ? 'true' : 'false'); };
    mbtn.addEventListener('click', function () { setMore(!more.classList.contains('open')); });
    document.addEventListener('click', function (e) { if (!more.contains(e.target)) setMore(false); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') setMore(false); });
  }

  // sugestões da busca do topo
  var box = document.querySelector('.search'), inp = box && box.querySelector('input'), sug = box && box.querySelector('.sug');
  if (inp && sug) {
    inp.addEventListener('input', function () {
      var r = search(inp.value).slice(0, 6);
      if (!r.length) { sug.classList.remove('on'); sug.innerHTML = ''; return; }
      sug.innerHTML = r.map(function (it) {
        return '<a href="' + href(it.u) + '"><span>' + esc(it.t) + '</span><small>' + esc(it.k) + '</small></a>';
      }).join('');
      sug.classList.add('on');
    });
    document.addEventListener('click', function (e) { if (!box.contains(e.target)) sug.classList.remove('on'); });
    inp.addEventListener('keydown', function (e) { if (e.key === 'Escape') sug.classList.remove('on'); });
  }

  // busca: guarda o termo e abre a página de resultados (funciona sem parâmetros na URL)
  function goSearch(term) { try { sessionStorage.setItem('zelo-q', term); } catch (err) {} }
  document.querySelectorAll('form[role="search"]').forEach(function (f) {
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var el = f.querySelector('input[type="search"]');
      goSearch(el ? el.value : '');
      location.href = root + 'busca.html';
    });
  });
  document.querySelectorAll('a[data-q]').forEach(function (a) {
    a.addEventListener('click', function () { goSearch(a.getAttribute('data-q')); });
  });

  // página de resultados
  var res = document.getElementById('resultados');
  if (res) {
    var q = new URLSearchParams(location.search).get('q') || '';
    if (!q) { try { q = sessionStorage.getItem('zelo-q') || ''; } catch (err) {} }
    var field = document.getElementById('q2'); if (field) field.value = q;
    var head = document.getElementById('res-titulo');
    if (!q.trim()) { head.textContent = 'Digite o que você procura.'; }
    else {
      var r = search(q);
      head.textContent = r.length ? r.length + (r.length === 1 ? ' resultado' : ' resultados') + ' para “' + q + '”' : 'Nada encontrado para “' + q + '”.';
      res.innerHTML = r.map(function (it) {
        return '<a href="' + href(it.u) + '"><small>' + esc(it.k) + '</small><b>' + esc(it.t) + '</b><span>' + esc(it.d) + '</span></a>';
      }).join('');
      if (!r.length) document.getElementById('res-vazio').hidden = false;
    }
  }

  // filtros (produtos, projetos, blog)
  document.querySelectorAll('[data-filtros]').forEach(function (bar) {
    var items = document.querySelectorAll(bar.getAttribute('data-filtros'));
    function apply(v) {
      bar.querySelectorAll('button').forEach(function (x) { x.classList.toggle('on', x.getAttribute('data-v') === v); x.setAttribute('aria-pressed', x.getAttribute('data-v') === v ? 'true' : 'false'); });
      items.forEach(function (el) { el.hidden = !(v === 'todos' || (' ' + el.getAttribute('data-seg') + ' ').indexOf(' ' + v + ' ') >= 0); });
    }
    bar.querySelectorAll('button').forEach(function (b) { b.addEventListener('click', function () { apply(b.getAttribute('data-v')); }); });
    var want = new URLSearchParams(location.search).get('seg');
    if (want && bar.querySelector('[data-v="' + want + '"]')) apply(want);
  });

  // formulários: montam a mensagem e abrem o WhatsApp
  document.querySelectorAll('form[data-wa]').forEach(function (f) {
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var lines = [f.getAttribute('data-wa')];
      f.querySelectorAll('input,select,textarea').forEach(function (el) {
        var lab = f.querySelector('label[for="' + el.id + '"]');
        var val = el.tagName === 'SELECT' && el.selectedIndex >= 0 ? el.options[el.selectedIndex].text : el.value;
        if (el.value && lab) lines.push(lab.textContent.trim() + ': ' + val);
      });
      var url = 'https://wa.me/' + WA + '?text=' + encodeURIComponent(lines.join('\n'));
      var go = f.querySelector('.wa-go');
      if (!go) {
        go = document.createElement('a'); go.className = 'btn line wa-go full'; go.target = '_blank'; go.rel = 'noopener';
        go.textContent = ES ? 'Mensaje listo. Abrir WhatsApp →' : 'Mensagem pronta. Abrir o WhatsApp →'; go.style.textAlign = 'center'; f.appendChild(go);
      }
      go.href = url;
      var w = null; try { w = window.open(url, '_blank'); } catch (err) {}
      if (!w) go.focus();
    });
  });

  // ampliar: fotos e vídeos abrem no centro da tela, com o site escurecido atrás
  (function () {
    var lb = null, last = null;
    function close() {
      if (!lb) return;
      var v = lb.querySelector('video'); if (v) { try { v.pause(); } catch (err) {} }
      lb.parentNode.removeChild(lb); lb = null; document.body.classList.remove('lb-open');
      if (last && last.focus) last.focus();
    }
    function open(node, from) {
      close(); last = from;
      lb = document.createElement('div'); lb.className = 'lb'; lb.setAttribute('role', 'dialog'); lb.setAttribute('aria-modal', 'true'); lb.setAttribute('aria-label', ES ? 'Imagen ampliada' : 'Imagem ampliada');
      var x = document.createElement('button'); x.type = 'button'; x.className = 'x'; x.textContent = ES ? 'Cerrar ✕' : 'Fechar ✕';
      x.addEventListener('click', close);
      lb.addEventListener('click', function (e) { if (e.target === lb) close(); });
      lb.appendChild(node); lb.appendChild(x); document.body.appendChild(lb); document.body.classList.add('lb-open'); x.focus();
    }
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') close(); });
    document.querySelectorAll('main img').forEach(function (im) {
      if (im.closest('a,button,.logos,.seg5')) return;
      im.classList.add('zoom'); im.tabIndex = 0; im.setAttribute('role', 'button');
      if (!im.title) im.title = ES ? 'Haga clic para ampliar' : 'Clique para ampliar';
      function go() { var big = document.createElement('img'); big.src = im.getAttribute('data-full') || im.currentSrc || im.src; big.alt = im.alt || ''; open(big, im); }
      im.addEventListener('click', go);
      im.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); go(); } });
    });
    document.querySelectorAll('.vbtn[data-video]').forEach(function (b) {
      b.addEventListener('click', function () {
        var v = document.createElement('video'); v.controls = true; v.autoplay = true; v.playsInline = true; v.src = b.getAttribute('data-video');
        open(v, b);
      });
    });
  })();

  // idiomas: quando o navegador está no outro idioma do site, uma faixa sugere a outra versão. Só sugere, nunca redireciona.
  (function () {
    var alt = document.querySelector('.nav a.lang[hreflang]');
    if (!alt) return;
    var to = alt.getAttribute('hreflang').toLowerCase().slice(0, 2);
    var nav = ((navigator.languages && navigator.languages[0]) || navigator.language || '').toLowerCase();
    if (nav.indexOf(to) !== 0) return;
    try { if (localStorage.getItem('zelo-idioma')) return; } catch (err) {}
    var bar = document.createElement('div'); bar.className = 'langbar'; bar.setAttribute('lang', to);
    var a = document.createElement('a'); a.href = alt.href; a.textContent = to === 'es' ? 'Ver el sitio en español' : 'Ver o site em português';
    var x = document.createElement('button'); x.type = 'button'; x.textContent = '✕'; x.setAttribute('aria-label', to === 'es' ? 'Cerrar' : 'Fechar');
    function keep() { try { localStorage.setItem('zelo-idioma', '1'); } catch (err) {} }
    x.addEventListener('click', function () { bar.parentNode.removeChild(bar); keep(); });
    a.addEventListener('click', keep);
    bar.appendChild(a); bar.appendChild(x); document.body.insertBefore(bar, document.body.firstChild);
  })();

  // pré-seleciona o produto vindo de ?produto=
  var pre = new URLSearchParams(location.search).get('produto'), sel = document.getElementById('o-produto');
  if (pre && sel) Array.prototype.forEach.call(sel.options, function (o) { if (o.value === pre) sel.value = pre; });
})();

/* modelo 3D: no computador carrega ao chegar perto; no celular, só com o toque */
document.querySelectorAll('.m3d').forEach(function(box){
  function abrir(){
    if(box.querySelector('iframe'))return;
    var f=document.createElement('iframe');
    f.src=box.getAttribute('data-src');f.title='Modelo 3D do equipamento';
    box.textContent='';box.appendChild(f);
  }
  box.querySelector('.m3d-start').addEventListener('click',abrir);
  var leve=navigator.connection&&navigator.connection.saveData;
  if(window.IntersectionObserver&&window.matchMedia('(min-width:901px) and (pointer:fine)').matches&&!leve){
    var o=new IntersectionObserver(function(es){if(es[0].isIntersecting){o.disconnect();abrir();}},{rootMargin:'200px'});
    o.observe(box);
  }
});
