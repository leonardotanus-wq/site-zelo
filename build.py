# -*- coding: utf-8 -*-
"""Gera o site estático da Zelo Equipamentos em ./site (abre direto do disco, sem servidor)."""
import os, json, html
from data import *
from data_extra import *
from idiomas import ALT_ES, hreflang

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "site")
e = html.escape
P = {p["slug"]: p for p in PRODUCTS}
for i, p in enumerate(PRODUCTS):
    p["num"] = "%02d" % (i + 1)
# IA para câmeras: tecnologia com página própria (ia_cameras.html); entra no catálogo, no rodapé e no formulário, mas não na lista de equipamentos
IA = dict(slug="ia-para-cameras", name="IA para câmeras", tipo="Tecnologia · câmeras", segs=SEG_ORDER, img="ia-para-cameras/assets/cartao.jpg",
          desc="Escreva em português o que a câmera deve observar. O sistema responde com luz, voz, sirene ou com o portão.")
WA_LINK = "https://wa.me/" + CONTACT["wa_num"]
INDEX = []


def add_index(t, u, k, d="", x=""):
    INDEX.append(dict(t=t, u=u, k=k, d=d, x=x))


# ---------- blocos comuns ----------
# Versão dos arquivos de estilo e script: muda quando o CSS ou o JS mudam, para o navegador não usar cópia antiga
import hashlib
VER = hashlib.md5(b"".join(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "site", "assets", f), "rb").read() for f in ("site.css", "site.js")) + open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "data.py"), "rb").read()).hexdigest()[:10]


def head(R, title, desc):
    return f"""<!doctype html>
<html lang="pt-BR" data-root="{R}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="icon" href="{R}assets/img/favicon.png">
<!--alt--><link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap">
<link rel="stylesheet" href="{R}assets/site.css?v={VER}">
</head>
<body>
<a class="sr" href="#conteudo">Pular para o conteúdo</a>
"""


NAV = [("solucoes.html", "Soluções", "solucoes"), ("produtos.html", "Produtos", "produtos"), ("projetos.html", "Projetos", "projetos"),
       ("suporte.html", "Suporte", "suporte"), ("seja-revenda.html", "Seja revenda", "revenda")]


def header(R, active):
    nav = "".join(f'<a href="{R}{u}"{" class=\"on\" aria-current=\"page\"" if a == active else ""}>{t}</a>' for u, t, a in NAV)
    return f"""<header class="site"><div class="wrap">
<a class="logo" href="{R}index.html" aria-label="Zelo Equipamentos, página inicial"><img src="{R}assets/img/logo-zelo.png" alt="Zelo Equipamentos"></a>
<button class="burger" type="button" aria-label="Abrir menu" aria-expanded="false"><svg aria-hidden="true" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
<div class="search"><form role="search" action="{R}busca.html" method="get">
<svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#A8ABB0" stroke-width="2" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/></svg>
<label class="sr" for="q">Buscar no site</label><input id="q" name="q" type="search" autocomplete="off" placeholder="O que você procura?">
</form><div class="sug" role="listbox" aria-label="Sugestões"></div></div>
<nav class="nav" aria-label="Principal">{nav}
<div class="more"><button class="morebtn" type="button" aria-expanded="false" aria-controls="menu-mais">Mais <svg aria-hidden="true" width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round"><path d="M5 9l7 7 7-7"/></svg></button>
<div class="drop" id="menu-mais"><a href="{R}sobre.html">Sobre a Zelo</a><a href="{R}onde-encontrar.html">Onde encontrar</a><a href="{R}blog.html">Blog</a><a href="{R}contato.html">Contato</a><hr>
<a href="https://distribuidor.zeloprotege.com/">Área do distribuidor</a><a href="https://investidor.zeloprotege.com/">Área do investidor</a></div></div>
<a class="lang" href="{R}<!--es-->" lang="es" hreflang="es">Español</a></nav>
<a class="btn sm" href="{R}contato.html">Pedir orçamento</a>
</div></header>
<main id="conteudo">
"""


def footer(R):
    c = CONTACT
    prods = "".join(f'<a href="{R}produtos/{p["slug"]}.html">{e(p["name"])}</a>' for p in PRODUCTS + [IA])
    segs = "".join(f'<a href="{R}solucoes/{s}.html">{e(SEGS[s]["name"])}</a>' for s in SEG_ORDER)
    return f"""</main>
<footer class="foot"><div class="wrap cols">
<div><img src="{R}assets/img/logo-zelo.png" alt="Zelo Equipamentos"><span>Portas e portões rápidos, automáticos e inteligentes. Soluções para indústrias, condomínios e comércio.</span></div>
<div><h4>SOLUÇÕES</h4>{segs}</div>
<div><h4>PRODUTOS</h4>{prods}</div>
<div><h4>EMPRESA</h4><a href="{R}sobre.html">Sobre a Zelo</a><a href="{R}projetos.html">Projetos</a><a href="{R}onde-encontrar.html">Onde encontrar</a><a href="{R}seja-revenda.html">Seja revenda</a><a href="{R}suporte.html">Suporte e documentos</a><a href="{R}blog.html">Blog</a><a href="{R}contato.html">Contato</a>
<a href="https://distribuidor.zeloprotege.com/">Área do distribuidor</a><a href="https://investidor.zeloprotege.com/">Área do investidor</a><a href="{R}politica-de-privacidade/">Política de privacidade</a></div>
<div><h4>CONTATO</h4><span class="w">{c["tel"]}</span><span class="w">{c["wa"]} · WhatsApp</span><span class="w">{c["email"]}</span><span class="w">{c["ig"]}</span>
<h4 style="margin-top:20px">ENDEREÇO</h4><span class="w">{c["rua"]}</span><span class="w">{c["bairro"]}</span><span class="w">{c["cidade"]}</span></div>
</div>
<div class="wrap redes"><h4>REDES SOCIAIS</h4><div><a href="https://www.instagram.com/zeloprotege/" target="_blank" rel="noopener me">Instagram</a><a href="https://www.facebook.com/zeloprotege/" target="_blank" rel="noopener me">Facebook</a><a href="https://www.linkedin.com/company/zelo-protege/" target="_blank" rel="noopener me">LinkedIn</a><a href="https://www.youtube.com/@zeloprotege" target="_blank" rel="noopener me">YouTube</a><a href="https://x.com/ZeloProtege" target="_blank" rel="noopener me">X</a><a href="https://www.threads.com/@zeloprotege" target="_blank" rel="noopener me">Threads</a><a href="https://br.pinterest.com/zeloequipamentos/" target="_blank" rel="noopener me">Pinterest</a></div></div>
<div class="wrap end"><span>{c["razao"]}</span><span>www.zeloprotege.com · Português · <a href="{R}<!--es-->" lang="es" hreflang="es">Español</a></span></div></footer>
<a class="wa" href="{WA_LINK}" target="_blank" rel="noopener">WhatsApp</a>
<script src="{R}assets/search-index.js?v={VER}"></script>
<script src="{R}assets/site.js?v={VER}"></script>
</body></html>
"""


def hero(R, img, kicker, h1, lead, name=None, num=None, acts="", crumb=None, small=False, strip=True, extra="", show=False):
    # show=True: capa de produto, com a foto visível à direita do texto
    if img and show:
        bg = f"--img:url('{R}assets/img/{img}')"
    else:
        bg = f"background-image:linear-gradient(rgba(4,7,24,.64),rgba(4,7,24,.94)),url('{R}assets/img/{img}')" if img else ""
    cr = ""
    if crumb:
        cr = '<nav class="crumb" aria-label="Você está em">' + " / ".join(f'<a href="{R}{u}">{e(t)}</a>' if u else e(t) for t, u in crumb) + "</nav>"
    return f"""<section class="hero{' sm' if small else ''}{' show' if show else ''}" style="{bg}">
<div class="wrap">{cr}
<div class="kicker">{e(kicker)}</div>
<h1>{e(h1)}</h1>
<div class="rule"></div>
{f'<div class="name">{e(name)}</div>' if name else ''}
<p class="lead">{e(lead)}</p>
{extra}
{f'<div class="acts">{acts}</div>' if acts else ''}
</div></section>
"""


def sec(inner, cls="", id_=None):
    return f'<section class="sec {cls}"{f" id=\"{id_}\"" if id_ else ""}><div class="wrap">{inner}</div></section>\n'


def head2(kicker, h, sub=None):
    return f'<div class="kicker">{e(kicker)}</div><h2 class="h">{e(h)}</h2>' + (f'<p class="sub">{e(sub)}</p>' if sub else "")


_SM = {}


def cimg(R, name, alt, lazy=True):
    """Foto de card: versão de 640 px para carregar rápido; a original fica para telas grandes e para ampliar."""
    from PIL import Image
    if name not in _SM:
        src = os.path.join(OUT, "assets", "img", name)
        im = Image.open(src)
        w, h = im.size
        if w > 760:
            dst = os.path.join(OUT, "assets", "img", "sm", name)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            if not os.path.exists(dst) or os.path.getmtime(dst) < os.path.getmtime(src):
                sm = im.convert("RGB")
                sm.thumbnail((640, 10000))
                sm.save(dst, quality=78, optimize=True, progressive=True)
            _SM[name] = (w, round(640 * h / w))
        else:
            _SM[name] = None
    lz = ' loading="lazy"' if lazy else ""
    if not _SM[name]:
        return f'<img src="{R}assets/img/{name}" alt="{e(alt)}"{lz}>'
    w, hh = _SM[name]
    return (f'<img src="{R}assets/img/sm/{name}" srcset="{R}assets/img/sm/{name} 640w, {R}assets/img/{name} {w}w" sizes="(max-width:760px) 100vw, 420px" '
            f'width="640" height="{hh}" data-full="{R}assets/img/{name}" alt="{e(alt)}"{lz}>')


def product_card(R, p):
    return f"""<a class="card" href="{R}produtos/{p['slug']}.html" data-seg="{' '.join(p['segs'])}">
{f'<img src="{R}produtos/{p["img"]}" alt="Imagem ilustrativa: {e(p["name"])}" loading="lazy">' if p is IA else cimg(R, p['card'], p['name'])}
<div class="in"><span class="tag">{e(p['tipo'])}</span><h3>{e(p['name'])}</h3><p>{e(p['desc'])}</p><span class="more">Ver produto →</span></div></a>"""


def case_card(R, c):
    img = cimg(R, c["img"], c["t"]) if c["img"] else ""
    cp = next((x for x in CASE_PAGES if x["case"] == c["t"]), None)
    link = (f'<a class="more" href="{R}projetos/{cp["slug"]}.html">Ver o caso →</a>' if cp else
            f'<a class="more" href="{R}produtos/{c["p"]}.html">{e(P[c["p"]]["name"])} →</a>' if c["p"] else "")
    return f"""<article class="card" data-seg="{c['seg']}">{img}
<div class="in"><span class="tag">{e(SEGS[c['seg']]['short'])}{' · ' + e(c['loc']) if c['loc'] else ''}</span><h3>{e(c['t'])}</h3><p>{e(c['d'])}</p>{link}</div></article>"""


def media_block(R, m):
    """Vídeo em destaque com imagens ao lado. O vídeo abre ampliado ao clicar (site.js)."""
    f, po, cap = m["video"]
    vb = lambda f, po, cap: (f'<button class="vbtn" type="button" data-video="{R}assets/video/{f}" aria-label="{e(cap.replace("Vídeo: ", "Assistir ao vídeo: "))}">'
                             f'<img src="{R}assets/img/{po}" alt=""><span class="play" aria-hidden="true"></span></button>')
    if m.get("video2"):
        return '<div class="media two">' + vb(f, po, cap) + vb(*m["video2"]) + "</div>"
    return ('<div class="media' + (" one" if len(m["imgs"]) == 1 else "") + '">' + vb(f, po, cap) +
            "".join(f'<img src="{R}assets/img/{im}" alt="{e(al)}"{" class=\"fit\"" if cls else ""}>' for im, al, cls in m["imgs"]) + "</div>")


def flow(steps):
    return '<div class="kicker" style="margin-top:56px">Como funciona, passo a passo</div><ol class="flow">' + "".join(f"<li><span>{e(x)}</span></li>" for x in steps) + "</ol>"


def texto(ps):
    """Primeiro parágrafo à vista; o resto atrás de 'Saiba mais'."""
    out = f"<p>{e(ps[0])}</p>"
    if len(ps) > 1:
        out += '<details class="mais"><summary>Saiba mais</summary>' + "".join(f"<p>{e(x)}</p>" for x in ps[1:]) + "</details>"
    return out


def logos(R, cls="soft"):
    return sec('<div class="kicker">Onde a Zelo abre portas</div><h2 class="h">Clientes</h2><ul class="logos mt">' + "".join(
        f'<li class="{bg}"><img src="{R}assets/img/clientes/{f}.jpg" alt="{e(n)}" loading="lazy"></li>' for f, n, bg in CLIENT_LOGOS) + "</ul>", cls, "clientes")


def tiles(items):
    return '<ul class="tiles mt">' + "".join(f"<li>{e(x)}</li>" for x in items) + "</ul>"


def orcamento(R, produto=None, title="Peça o orçamento do seu portão ou porta.", id_="orcamento"):
    segopts = "".join(f"<option>{e(SEGS[s]['name'])}</option>" for s in SEG_ORDER)
    popts = '<option value="">Não sei, quero uma indicação</option>' + "".join(
        f'<option value="{p["slug"]}"{" selected" if p["slug"] == produto else ""}>{e(p["name"])}</option>' for p in PRODUCTS + [IA])
    c = CONTACT
    return sec(f"""<div class="g2 top">
<div><div class="kicker">Orçamento</div><h2 class="h">{e(title)}</h2><div class="rule" style="margin:22px 0"></div>
<p class="sub">Conte como é a sua entrada e receba a solução indicada por um consultor Zelo. Quando faz sentido, a Zelo encaminha o pedido à revenda da sua região.</p>
<p class="sub">Atendemos em todo o Brasil, com mais de 400 centros de serviços e revendas.</p>
<p class="alt" style="margin-top:22px">Prefere falar direto? {c['tel']} · <a href="{WA_LINK}" target="_blank" rel="noopener">WhatsApp {c['wa']}</a> · <a href="mailto:{c['email']}">{c['email']}</a></p></div>
<form class="form" data-wa="Pedido de orçamento pelo site Zelo">
<div class="f"><label for="o-seg">Segmento</label><select id="o-seg">{segopts}</select></div>
<div class="f"><label for="o-produto">Produto de interesse</label><select id="o-produto">{popts}</select></div>
<div class="f"><label for="o-acesso">Quem passa pela entrada</label><select id="o-acesso"><option>Veículos</option><option>Pedestres</option><option>Veículos e pedestres</option></select></div>
<div class="f"><label for="o-vao">Vão aproximado (largura × altura)</label><input id="o-vao" type="text" placeholder="ex.: 4 × 2,5 m"></div>
<div class="f"><label for="o-cidade">Cidade e UF</label><input id="o-cidade" type="text" autocomplete="address-level2"></div>
<div class="f"><label for="o-nome">Nome</label><input id="o-nome" type="text" autocomplete="name" required></div>
<div class="f full"><label for="o-zap">WhatsApp ou telefone</label><input id="o-zap" type="tel" autocomplete="tel" required></div>
<button class="btn full" type="submit">Enviar pedido pelo WhatsApp</button>
</form></div>""", "dark", id_)


def write(path, R, title, desc, body, active=None):
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        out = head(R, title, desc) + header(R, active) + body + footer(R)
        # idiomas: páginas com versão em espanhol recebem hreflang; o seletor leva à página equivalente ou ao início em espanhol
        out = out.replace("<!--alt-->", hreflang(LIVE, path) if path in ALT_ES else "").replace("<!--es-->", ALT_ES.get(path, "es/index.html"))
        f.write(out)


def dots(n):
    return f'<span role="img" aria-label="{n} de 3">' + "●" * n + "○" * (3 - n) + "</span>"


# ---------- página de produto: UM modelo para todos ----------
def product_page(p):
    R = "../"
    segtxt = " · ".join(SEGS[s]["short"] for s in p["segs"])
    acts = f'<a class="btn" href="#orcamento">Pedir orçamento</a>' + ('<a class="btn ghost" href="#dados">Ver ficha técnica</a>' if p.get("spec") else "")
    if p.get("shop"):
        acts += f'<a class="btn ghost" href="{p["shop"]}">Comprar na Loja Zelo</a>'
    b = hero(R, p["hero"], f'{p["tipo"]} · {segtxt}', p["h1"], p["lead"], name=p["name"], acts=acts, show=True,
             extra=f'<a class="ia-chip" href="#ia">{e(p["ia"]["chip"])} →</a>' if p.get("ia") else "",
             crumb=[("Produtos", "produtos.html"), (p["name"], None)])

    # 1. apresentação
    i = p["intro"]
    q = f'<p class="quote">“{e(i["quote"][0])}”<small>{e(i["quote"][1])}</small></p>' if i.get("quote") else ""
    b += sec(f'<div class="g2"><div class="body"><div class="kicker">{e(i["k"])}</div><h2 class="h">{e(i["h"])}</h2>' +
             texto(i["ps"]) + q + "</div>" +
             (media_block(R, p["media"]) if p.get("media") else f'<img class="photo tall" src="{R}assets/img/{i["img"]}" alt="{e(i["alt"])}">') + "</div>" + (flow(p["flow"]) if p.get("flow") else ""), "", "apresentacao")

    # 2. visão geral (números)
    s = p["stats"]
    b += sec(f'<div class="kicker">Visão geral</div><h2 class="h">{e(s["h"])}</h2>' +
             (f'<img class="photo mt" src="{R}assets/img/{s["img"]}" alt="{e(s["alt"])}" loading="lazy">' if s.get("img") else "") +
             '<div class="stats mt">' + "".join(f'<div class="stat"><b>{e(a)}{f" <span>{e(u)}</span>" if u else ""}</b><i>{e(l)}</i></div>' for a, u, l in s["items"]) +
             f'</div><p class="note">{e(s["note"])}</p>', "dark", "visao-geral")

    # 2b. modelo 3D (produtos com a pasta produtos/<slug>-3d/)
    if p.get("m3d"):
        m = p["m3d"]
        src = f'{p["slug"]}-3d/'
        b += sec(f'<div class="kicker">Modelo 3D</div><h2 class="h">{e(m["h"])}</h2><p class="sub">{e(m["p"])}</p>'
                 f'<div class="m3d mt" data-src="{src}?embed"><button type="button" class="m3d-start"><img src="{R}assets/img/{m["img"]}" alt="{e(m["alt"])}" loading="lazy"><span class="btn">Abrir modelo 3D</span></button></div>'
                 f'<div class="m3d-ra"><img src="{R}assets/img/{m["qr"]}" width="132" height="132" alt="QR code para abrir o modelo 3D no celular" loading="lazy">'
                 f'<div><h3>{e(m["ra_h"])}</h3><p>{e(m["ra_p"])}</p><a class="btn" href="{src}">Ver no meu espaço</a></div></div>', "soft", "modelo-3d")

    # 3. destaques
    r = p["reasons"]
    b += sec(f'<div class="kicker">Destaques</div><h2 class="h">{e(r["h"])}</h2><div class="reasons mt">' +
             "".join(f'<div class="reason"><div class="n">{k + 1:02d}</div><h3>{e(t)}</h3><p>{e(d)}</p></div>' for k, (t, d) in enumerate(r["items"])) + "</div>", "", "destaques")

    # 3b. IA para câmeras como extra do produto (vídeos em produtos/ia-para-cameras/assets/)
    if p.get("ia"):
        a = p["ia"]
        b += """<style>
.ia-chip{display:inline-block;align-self:flex-start;width:fit-content;text-decoration:none;margin-top:4px;border:1px solid rgba(255,255,255,.45);border-radius:99px;padding:8px 16px;font-size:14px;font-weight:600;color:#fff;background:rgba(4,7,24,.45)}
.ia-filme{margin-top:40px;border-radius:6px;overflow:hidden;background:#04071a;aspect-ratio:16/9}.ia-filme video{display:block;width:100%;height:100%;object-fit:cover}
.ia-som{display:block;margin:14px 0 0;border:1px solid rgba(255,255,255,.5);background:transparent;color:#fff;font:inherit;font-size:15px;font-weight:600;padding:11px 20px;border-radius:4px;cursor:pointer}
#ia .steps{margin-top:40px}
@media (max-width:760px){.ia-filme{aspect-ratio:4/5;margin-left:-20px;margin-right:-20px;border-radius:0}}
</style>"""
        v = f'ia-para-cameras/assets/{a["video"]}'
        b += sec(f'<div class="kicker">Extra opcional · IA para câmeras</div><h2 class="h">{e(a["h"])}</h2><p class="sub">{e(a["p"])}</p>'
                 f'<div class="ia-filme"><video data-h="{v}" data-v="{v}-vertical" muted loop playsinline preload="none" aria-label="{e(a["alt"])}"></video></div><button class="ia-som" type="button">Assistir com som</button>'
                 '<ol class="steps">' + "".join(f"<li><strong>{e(t)}</strong><span>{e(d)}</span></li>" for t, d in a["steps"]) + "</ol>"
                 f'<div class="acts" style="margin-top:36px"><a class="btn" href="#orcamento">Pedir orçamento da porta</a><a class="btn ghost" href="ia-para-cameras.html#veja">Experimentar a IA com a minha câmera</a></div>'
                 f'<p class="small" style="margin-top:28px">{e(a["note"])}</p>', "dark", "ia")
        b += """<script>
(function(){var v=document.querySelector('.ia-filme video'),b=document.querySelector('.ia-som'),n=matchMedia('(max-width:760px)').matches?v.dataset.v:v.dataset.h,calmo=matchMedia('(prefers-reduced-motion: reduce)').matches;
v.poster=n+'.jpg?v=3';v.src=n+'.mp4?v=3';
b.onclick=function(){if(v.muted){v.muted=false;v.currentTime=0;v.play()}else v.muted=true;b.textContent=v.muted?'Assistir com som':'Tirar o som'};
if(calmo||!window.IntersectionObserver)v.controls=true;else new IntersectionObserver(function(es){es.forEach(function(x){if(x.isIntersecting){var p=v.play();if(p)p.catch(function(){})}else v.pause()})},{threshold:.35}).observe(v)})();
</script>
"""

    # 4. design (componentes)
    if p.get("parts"):
        d = p["parts"]
        b += sec(f'<div class="kicker">Design</div><h2 class="h">{e(d["h"])}</h2><div class="g2 top mt">'
                 f'<div class="frame"><img src="{R}assets/img/{d["img"]}" alt="{e(d["alt"])}" loading="lazy"></div><ol class="parts">' +
                 "".join(f'<li><span class="n">{k + 1}</span><span><strong>{e(t)}</strong><span>{e(x)}</span></span></li>' for k, (t, x) in enumerate(d["items"])) +
                 "</ol></div>", "soft", "design")

    # 5. opções
    if p.get("opts"):
        o = p["opts"]
        inner = f'<div class="kicker">{e(o["k"])}</div><h2 class="h">{e(o["h"])}</h2>'
        if o.get("cards"):
            inner += '<div class="g3 mt">' + "".join(
                f'<article class="card"><img src="{R}assets/img/{im}" alt="{e(al)}" loading="lazy"><div class="in"><span class="tag">{e(tag)}</span><h3>{e(t)}</h3><p>{e(d)}</p></div></article>'
                for im, al, t, tag, d in o["cards"]) + "</div>"
        cols = ""
        for t, items, note in o.get("lists", []):
            cols += f'<div><h3 class="listh">{e(t)}</h3><ul class="tags">' + "".join(f"<li>{e(x)}</li>" for x in items) + "</ul>" + (f'<p class="small">{e(note)}</p>' if note else "") + "</div>"
        if o.get("colors"):
            t, cs, note = o["colors"]
            cols += f'<div><h3 class="listh">{e(t)}</h3><ul class="sw">' + "".join(f'<li><span style="background:{c}"></span>{e(n)}</li>' for n, c in cs) + f'</ul><p class="small">{e(note)}</p></div>'
        if cols:
            inner += f'<div class="g2 top mt">{cols}</div>'
        b += sec(inner, "" if p.get("parts") else "soft", "opcoes")

    # 6. modelo de negócios (quando existe)
    if p.get("model"):
        m = p["model"]
        b += sec(f'<div class="kicker">Modelo de negócios</div><h2 class="h">{e(m["h"])}</h2><ol class="steps mt">' +
                 "".join(f"<li><strong>{e(t)}</strong><span>{e(d)}</span></li>" for t, d in m["steps"]) + "</ol>" +
                 f'<p class="note">Entre em contato para mais informações.</p><div class="acts" style="margin-top:20px"><a class="btn" href="{R}contato.html">Falar com a Zelo</a></div>', "", "modelo")

    # 7. aplicações
    b += sec('<div class="kicker">Aplicações</div><h2 class="h">Onde é usado.</h2>' + tiles(p["apps"]) +
             f'<p class="small" style="margin-top:22px">Veja os <a href="{R}projetos.html" style="color:#8FAEF2">projetos realizados</a> ou <a href="#orcamento" style="color:#8FAEF2">fale com a Zelo</a>.</p>', "dark", "aplicacoes")

    # 8. comparativo
    if p.get("cmp"):
        c = p["cmp"]
        rows = "".join(f'<tr><th scope="row">{e(l)}</th><td class="us">{dots(a)}</td><td>{dots(x)}</td><td>{dots(y)}</td></tr>' for l, a, x, y in c["rows"])
        b += sec(f'<div class="kicker">Desempenho comparado</div><h2 class="h">{e(c["h"])}</h2><div class="scroll mt"><table class="cmp"><thead><tr><th scope="col">CRITÉRIO</th>'
                 f'<th scope="col" class="us">{e(c["cols"][0]).upper()}</th><th scope="col">{e(c["cols"][1]).upper()}</th><th scope="col">{e(c["cols"][2]).upper()}</th></tr></thead><tbody>{rows}</tbody></table></div>'
                 f'<p class="small">{e(c["note"])}</p>', "soft", "comparativo")

    # 9. dados técnicos + downloads
    if p.get("spec") or p.get("downloads"):
        groups = "".join(f'<div><h3>{e(g)}</h3><dl>' + "".join(f"<div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>" for k, v in rows) + "</dl></div>" for g, rows in p.get("spec", []))
        if p.get("downloads"):
            groups += '<div><h3>Downloads</h3><ul class="dl">' + "".join(f'<li><a href="{u}">{e(t)} <span aria-hidden="true">PDF ↓</span></a></li>' for t, u in p["downloads"]) + "</ul></div>"
        band = f'<div class="band"><div class="kicker">{e(p["band"][0])}</div><div>{e(p["band"][1])}</div></div>' if p.get("band") else ""
        b += sec(f'<div class="kicker">Dados técnicos</div><h2 class="h">Especificações do equipamento.</h2><div class="spec mt">{groups}</div>{band}', "", "dados")

    # 10. investimento
    if p.get("price"):
        v = p["price"]
        b += sec('<div class="kicker">Investimento</div><h2 class="h">O que está incluso.</h2>'
                 '<div class="g2 top mt"><div><h3 class="listh">Incluso no equipamento</h3><ul class="plain">' + "".join(f"<li>{e(x)}</li>" for x in v["inc"]) +
                 '</ul></div><div><h3 class="listh">Orçado à parte</h3><ul class="plain">' + "".join(f"<li>{e(x)}</li>" for x in v["out"]) +
                 f'</ul></div></div><p class="small">Valores a partir de {e(v["big"])}, {e(v["sub"])}. {e(v["note"])}</p>', "soft", "investimento")

    # 11. galeria e vídeos
    if p.get("gallery") or p.get("videos"):
        inner = '<div class="kicker">Galeria</div><h2 class="h">Em operação.</h2>'
        if p.get("gallery"):
            inner += '<div class="gal mt">' + "".join(f'<figure><img src="{R}assets/img/{im}" alt="{e(al)}" loading="lazy"><figcaption>{e(cap)}</figcaption></figure>' for im, al, cap in p["gallery"]) + "".join(
                f'<figure><button class="vbtn" type="button" data-video="{R}assets/video/{vf}" aria-label="{e(al.replace("Vídeo: ", "Assistir ao vídeo: "))}"><img src="{R}assets/img/{po}" alt="" loading="lazy"><span class="play" aria-hidden="true"></span></button><figcaption>{e(cap)}</figcaption></figure>'
                for vf, po, al, cap in p.get("gallery_videos", [])) + "</div>"
        if p.get("videos"):
            inner += '<div class="vids mt">' + "".join(
                f'<a class="vid" href="https://www.youtube.com/watch?v={v}" target="_blank" rel="noopener"><img src="https://i.ytimg.com/vi/{v}/hqdefault.jpg" alt="" loading="lazy"><span>{e(t)} · YouTube</span></a>' for v, t in p["videos"]) + "</div>"
        b += sec(inner, "dark", "galeria")

    # 12. perguntas frequentes
    if p.get("faq"):
        b += sec('<div class="kicker">Como funciona</div><h2 class="h">Perguntas frequentes</h2><div class="faq mt">' +
                 "".join(f"<details><summary>{e(q_)}</summary><p>{e(a)}</p></details>" for q_, a in p["faq"]) + "</div>", "", "faq")

    # 13. relacionados
    b += sec('<div class="kicker">Veja também</div><h2 class="h">Outros portões e portas Zelo.</h2><div class="g3 mt">' + "".join(product_card(R, P[s]) for s in p["related"]) + "</div>", "soft")

    b += orcamento(R, p["slug"])
    ld = {"@context": "https://schema.org", "@type": "Product", "name": p["name"], "description": p["desc"], "category": p["tipo"],
          "image": LIVE + "assets/img/" + p["card"], "url": f"{LIVE}produtos/{p['slug']}.html",
          "brand": {"@type": "Brand", "name": "Zelo"}, "manufacturer": {"@type": "Organization", "name": "Zelo Equipamentos", "url": LIVE}}
    b += f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n'
    faq = p.get("faq", [])
    if faq:
        fq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q_, "acceptedAnswer": {"@type": "Answer", "text": a_}} for q_, a_ in faq]}
        b += f'<script type="application/ld+json">{json.dumps(fq, ensure_ascii=False)}</script>\n'
    write(f"produtos/{p['slug']}.html", R, PROD_TITLES[p['slug']] + " · Zelo Equipamentos", p["desc"], b, "produtos")
    add_index(p["name"], f"produtos/{p['slug']}.html", "Produto", p["desc"], p["keys"] + " " + p["tipo"] + " " + " ".join(p["apps"]) + " " + " ".join(SEGS[s]["name"] for s in p["segs"]))
    for q_, a in p.get("faq", []):
        add_index(f"{q_} ({p['name']})", f"produtos/{p['slug']}.html#faq", "Pergunta", a)
    for t, u in p.get("downloads", []):
        add_index(f"{t} · {p['name']}", u, "Documento", "Arquivo em PDF.", "manual download pdf datasheet apostila diagrama garantia")


# ---------- demais páginas ----------
def filters(target, with_all="Todos"):
    return f'<div class="filters" data-filtros="{target}" role="group" aria-label="Filtrar por segmento"><button type="button" class="on" data-v="todos" aria-pressed="true">{with_all}</button>' + \
        "".join(f'<button type="button" data-v="{s}" aria-pressed="false">{e(SEGS[s]["short"])}</button>' for s in SEG_ORDER) + "</div>"


def seg_cards(R):
    return '<div class="g3 mt">' + "".join(
        f'<a class="card" href="{R}solucoes/{s}.html">{cimg(R, SEGS[s]["img"], "")}<div class="in"><span class="tag">{e(SEGS[s]["name"])}</span><h3>{e(SEGS[s]["prod"])}</h3><p>{e(SEGS[s]["lead"])}</p><span class="more">Ver soluções →</span></div></a>'
        for s in SEG_ORDER) + "</div>"


def seg5(R):
    """Os 5 segmentos como cards grandes com foto, no topo do início."""
    return '<div class="seg5">' + "".join(
        f'<a href="{R}solucoes/{s}.html"><img src="{R}assets/img/{SEGS[s]["img"]}" alt=""><span class="tag">{e(SEGS[s]["short"])}</span><b>{e(SEGS[s]["prod"])}</b></a>'
        for s in SEG_ORDER) + "</div>"


def posts_list(items, limit=None, R=""):
    out = '<ul class="posts">'
    for d, c, t, slug in items[:limit]:
        out += f'<li data-seg="{POST_CAT[c][1]}"><a href="{R}{slug}/"><time>{d}</time><b>{e(t)}</b><small>{POST_CAT[c][0]}</small></a></li>'
    return out + "</ul>"


def build_home():
    R = ""
    atalhos = [("Substituir a cancela", "produtos/zelo-marketing.html"), ("Controle de pedestres", "produtos/zelo-mobi.html"),
               ("Todos os produtos", "produtos.html"), ("Manual do Smart Gate", "suporte.html#documentos")]
    topo = seg5(R) + '<div class="chips">' + "".join(f'<a href="{u}">{e(t)}</a>' for t, u in atalhos) + "</div>"
    b = hero(R, None, "Zelo Equipamentos · Fabricante", "Portões e portas rápidas para garagens, indústrias e comércio.",
             "O Zelo Smart Gate abre e fecha em aproximadamente 1 segundo. Escolha o seu tipo de entrada.", extra=topo, small=True)
    assert b.count('<section class="hero sm" style="">') == 1
    b = b.replace('<section class="hero sm" style="">', '<section class="hero sm grad">')
    b += sec('<div class="kicker">Tecnologia Zelo</div><h2 class="h">O Zelo Smart Gate abre e fecha em aproximadamente 1 segundo.</h2>'
             '<div class="stats mt"><div class="stat"><b>~1 <span>s</span></b><i>Ciclo do Zelo Smart Gate, o portão de garagem</i></div><div class="stat"><b>4 <span>m/s</span></b><i>Velocidade das portas industriais, até</i></div>'
             '<div class="stat"><b>400<span>+</span></b><i>Centros de serviços e revendas</i></div><div class="stat"><b>5 mi<span>+</span></b><i>Usuários</i></div></div>'
             '<p class="note">Funcionam com poeira, sol, chuva e vento. São simples de instalar e de manter, com fechamento em diversos materiais. Tecnologia própria e patenteada.</p>'
             f'<div class="acts" style="margin-top:28px"><a class="btn" href="sobre.html#sistema">Como funciona</a><a class="btn ghost" href="sobre.html">Sobre a empresa</a></div>', "dark")
    b += sec(head2("Produtos", "Portões e portas Zelo.") + '<div class="g3 mt">' + "".join(product_card(R, p) for p in PRODUCTS[:6]) +
             '</div><div class="acts" style="margin-top:36px"><a class="btn line" href="produtos.html">Ver todos os produtos</a></div>', "soft")
    b += sec('<div class="kicker">Onde a Zelo abre portas</div><h2 class="h">Alguns equipamentos em operação.</h2><p class="sub">De condomínios e indústrias a sistemas de transporte público.</p>'
             '<div class="g3 mt">' + "".join(case_card(R, c) for c in CASES[:3]) + '</div><div class="acts" style="margin-top:32px"><a class="btn ghost" href="projetos.html">Ver projetos</a></div>', "dark")
    b += logos(R, "")
    b += sec(head2("Blog", "Conteúdo para quem decide.") + '<div class="mt">' + posts_list(POSTS, 4) + '</div><div class="acts" style="margin-top:28px"><a class="btn line" href="blog.html">Ver todos os artigos</a></div>', "soft")
    b += orcamento(R)
    c = CONTACT
    org = {"@context": "https://schema.org", "@type": "Organization", "name": "Zelo Equipamentos", "alternateName": "Zelo Protege",
           "legalName": "Zelo Equipamentos e Sistemas de Segurança Ltda.", "url": LIVE, "logo": LIVE + "assets/img/logo-zelo.png",
           "description": "Fabricante de portões e portas rápidas para garagens, indústrias e comércio, em Betim (MG).", "foundingDate": "2008",
           "email": c["email"], "telephone": "+55 31 2127-3310", "sameAs": ["https://www.instagram.com/zeloprotege/", "https://www.facebook.com/zeloprotege/", "https://www.youtube.com/channel/UCgPidBJI4Xi-bcm_x4mQUHA", "https://x.com/ZeloProtege", "https://www.threads.com/@zeloprotege", "https://www.linkedin.com/company/zelo-protege/", "https://br.pinterest.com/zeloequipamentos/", "https://www.google.com/maps?cid=16170224361792444167"], "hasMap": "https://www.google.com/maps?cid=16170224361792444167",
           "address": {"@type": "PostalAddress", "streetAddress": "Rua Toyota, 789, Jardim Piemonte Norte, Distrito Industrial",
                       "addressLocality": "Betim", "addressRegion": "MG", "postalCode": "32689-314", "addressCountry": "BR"},
           "contactPoint": [{"@type": "ContactPoint", "contactType": "sales", "telephone": "+55 31 97301-4947", "areaServed": "BR", "availableLanguage": "pt-BR"}]}
    b += f'<script type="application/ld+json">{json.dumps(org, ensure_ascii=False)}</script>\n'
    write("index.html", R, "Zelo Equipamentos · Portões e portas rápidas para garagens, indústrias e comércio",
          "Portões e portas rápidas para garagens, indústrias e comércio. Conheça o Zelo Smart Gate, o portão de garagem que abre e fecha em aproximadamente 1 segundo.", b)


def build_solucoes():
    R = ""
    b = hero(R, "ind-hero.jpg", "Soluções", "Portões e portas para cada tipo de entrada: garagem, doca, loja e estação.", "Escolha o seu segmento e veja os equipamentos indicados, os projetos realizados e o conteúdo relacionado.", small=True, strip=False)
    b += sec(head2("Segmentos", "Por onde você quer começar?") + seg_cards(R))
    b += orcamento(R)
    write("solucoes.html", R, "Soluções por segmento · Zelo Equipamentos", "Soluções Zelo para condomínios, indústria, comércio, transporte e alta segurança.", b, "solucoes")
    add_index("Soluções por segmento", "solucoes.html", "Página", "Condomínios, indústria, comércio, transporte e alta segurança.")
    R = "../"
    for s in SEG_ORDER:
        g = SEGS[s]
        b = hero(R, g["img"], "Soluções · " + g["short"], g["h1"], g["lead"], small=True, strip=False, crumb=[("Soluções", "solucoes.html"), (g["name"], None)],
                 acts='<a class="btn" href="#orcamento">Pedir orçamento</a><a class="btn ghost" href="#produtos">Ver equipamentos</a>')
        q = f'<p class="quote">“{e(g["quote"][0])}”<small>{e(g["quote"][1])}</small></p>' if g["quote"] else ""
        b += sec(f'<div class="g2"><div class="body"><div class="kicker">O desafio</div><h2 class="h">{e(g["intro_h"])}</h2>' + texto(g["intro"]) + q + "</div>" +
                 (media_block(R, g["media"]) if g.get("media") else f'<img class="photo tall" src="{R}assets/img/{g["img2"]}" alt="" loading="lazy">') + "</div>" + (flow(g["flow"]) if g.get("flow") else ""))
        b += sec('<div class="kicker">O que resolvemos</div><h2 class="h">Resultados na prática.</h2><div class="reasons mt">' +
                 "".join(f'<div class="reason"><div class="n">{k + 1:02d}</div><h3>{e(t)}</h3><p>{e(d)}</p></div>' for k, (t, d) in enumerate(g["points"])) + "</div>", "soft")
        b += sec(head2("Equipamentos indicados", "Produtos para " + g["name"].lower() + ".") + '<div class="g3 mt">' + "".join(product_card(R, P[x]) for x in g["products"]) + "</div>", "", "produtos")
        cs = [c for c in CASES if c["seg"] == s]
        if cs:
            b += sec('<div class="kicker">Onde a Zelo abre portas</div><h2 class="h">Alguns equipamentos em operação.</h2><div class="g3 mt">' + "".join(case_card(R, c) for c in cs[:3]) + "</div>", "dark")
        ps = [x for x in POSTS if POST_CAT[x[1]][1] == s]
        if ps:
            b += sec(head2("Blog", "Para se aprofundar.") + '<div class="mt">' + posts_list(ps, 5, R=R) + "</div>")
        fq = SEG_FAQ.get(s, [])
        if fq:
            b += sec('<div class="kicker">Perguntas frequentes</div><h2 class="h">Dúvidas de quem está escolhendo.</h2><div class="faq mt">' +
                     "".join(f"<details><summary>{e(q_)}</summary><p>{e(a_)}</p></details>" for q_, a_ in fq) + "</div>", "soft", "faq")
            ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q_, "acceptedAnswer": {"@type": "Answer", "text": a_}} for q_, a_ in fq]}
            b += f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n'
            for q_, a_ in fq:
                add_index(q_, f"solucoes/{s}.html#faq", "Pergunta", a_)
        b += orcamento(R)
        write(f"solucoes/{s}.html", R, SEG_TITLES[s] + " · Zelo Equipamentos", g["lead"], b, "solucoes")
        add_index(g["name"], f"solucoes/{s}.html", "Solução", g["lead"], g["h1"] + " " + " ".join(t for t, _ in g["points"]) + " " + " ".join(P[x]["keys"] for x in g["products"][:2]))


def build_produtos():
    R = ""
    b = hero(R, "render-porta.jpg", "Produtos", "Portões e portas rápidas Zelo.", "Equipamentos exclusivos e patenteados, desenvolvidos pela engenharia Zelo. Filtre por segmento ou use a busca.", small=True, strip=False)
    b += sec(head2("Catálogo 2026", "Todos os produtos.") + filters("#lista-produtos > a") + '<div class="g3" id="lista-produtos" style="margin-top:20px">' + "".join(product_card(R, p) for p in PRODUCTS + [IA]) + "</div>")
    b += orcamento(R)
    write("produtos.html", R, "Produtos · Zelo Equipamentos", "Catálogo de portões e portas rápidas Zelo: Smart Gate, Smart Fold, portas industriais, Zelo Marketing, Mobi, BRT, Ultra, Combate e IA para câmeras.", b, "produtos")
    add_index("Todos os produtos", "produtos.html", "Página", "Catálogo completo de equipamentos Zelo.", "catálogo linha equipamentos")
    for p in PRODUCTS:
        product_page(p)
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "ia_cameras.html"), encoding="utf-8") as f:
        write("produtos/ia-para-cameras.html", "../", "IA para câmeras Zelo: escreva a regra em português · Zelo Equipamentos",
              "Escreva em português o que a câmera deve observar e o que o portão, a luz ou a sirene devem fazer. Experimente com a sua própria câmera.", f.read(), "produtos")
    add_index(IA["name"], "produtos/ia-para-cameras.html", "Produto", IA["desc"], "inteligência artificial câmera anti-invasão detecção pessoas sirene alarme refletor gestos supermercado shopping BRT")


def build_projetos():
    R = ""
    b = hero(R, "brt-hero.jpg", "Projetos", "Onde a Zelo abre portas.", "Instalações em shoppings, hospitais, indústrias, condomínios e sistemas de transporte público.", small=True, strip=False)
    b += sec(head2("Projetos realizados", "Alguns equipamentos em operação.") + filters("#lista-projetos > article") + '<div class="g3" id="lista-projetos" style="margin-top:20px">' + "".join(case_card(R, c) for c in CASES) + "</div>")
    b += logos(R, "soft")
    b += orcamento(R)
    write("projetos.html", R, "Projetos · Zelo Equipamentos", "Projetos realizados pela Zelo: BRT de Belo Horizonte e Recife, shoppings, indústrias e condomínios.", b, "projetos")
    add_index("Projetos realizados", "projetos.html", "Página", "Onde a Zelo abre portas: clientes e instalações.", " ".join(CLIENTS))
    for c in CASES:
        add_index(c["t"] + (" · " + c["loc"] if c["loc"] else ""), "projetos.html", "Projeto", c["d"])


def build_cases():
    R = "../"
    for cp in CASE_PAGES:
        p = P[cp["prod"]]
        b = hero(R, None, "Projetos · " + SEGS[cp["seg"]]["short"], cp["h1"], cp["lead"], small=True, strip=False,
                 crumb=[("Projetos", "projetos.html"), (cp["case"], None)],
                 acts=f'<a class="btn" href="#orcamento">Pedir orçamento</a><a class="btn ghost" href="{R}produtos/{p["slug"]}.html">Ver o {e(p["name"])}</a>')
        b = b.replace('<section class="hero sm" style="">', '<section class="hero sm grad">')
        b += sec('<div class="g2"><div class="body"><div class="kicker">O projeto</div>' + f'<h2 class="h">{e(cp["case"])}</h2>' + texto(cp["intro"]) + "</div>" + media_block(R, cp["media"]) + "</div>")
        b += sec('<div class="kicker">Como foi resolvido</div><h2 class="h">Do desafio ao equipamento.</h2><div class="reasons mt">' +
                 "".join(f'<div class="reason"><div class="n">{k + 1:02d}</div><h3>{e(t)}</h3><p>{e(d)}</p></div>' for k, (t, d) in enumerate(cp["pts"])) + "</div>", "soft")
        b += sec('<div class="kicker">Ficha do projeto</div><h2 class="h">Em resumo.</h2><div class="scroll mt"><table class="docs"><tbody>' +
                 "".join(f"<tr><td>{e(k)}</td><td>{e(v)}</td></tr>" for k, v in cp["fatos"]) + "</tbody></table></div>")
        b += sec(head2("Equipamento", "O produto usado neste projeto.") + '<div class="mt" style="max-width:420px">' + product_card(R, p) + "</div>", "soft")
        outros = [c for c in CASES if c["t"] != cp["case"]][:3]
        b += sec('<div class="kicker">Onde a Zelo abre portas</div><h2 class="h">Outros projetos.</h2><div class="g3 mt">' + "".join(case_card(R, c) for c in outros) +
                 f'</div><div class="acts" style="margin-top:32px"><a class="btn ghost" href="{R}projetos.html">Ver todos os projetos</a></div>', "dark")
        b += orcamento(R, cp["prod"])
        ld = {"@context": "https://schema.org", "@type": "Article", "headline": cp["title"], "description": cp["desc"], "inLanguage": "pt-BR",
              "image": LIVE + "assets/img/" + cp["media"]["imgs"][0][0], "mainEntityOfPage": f'{LIVE}projetos/{cp["slug"]}.html',
              "author": {"@type": "Organization", "name": "Zelo Equipamentos"}, "publisher": {"@type": "Organization", "name": "Zelo Equipamentos", "url": LIVE},
              "about": {"@type": "Product", "name": p["name"], "url": f'{LIVE}produtos/{p["slug"]}.html'}}
        b += f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n'
        write(f"projetos/{cp['slug']}.html", R, cp["title"] + " · Zelo", cp["desc"], b, "projetos")
        add_index("Caso " + cp["case"], f"projetos/{cp['slug']}.html", "Projeto", cp["desc"])


def build_onde():
    R = ""
    c = CONTACT
    ufs = "AC AL AP AM BA CE DF ES GO MA MT MS MG PA PB PR PE PI RJ RN RS RO RR SC SP SE TO".split()
    b = hero(R, "fabrica-aerea.jpg", "Onde encontrar", "A Zelo atende você em todo o Brasil.", "Rede presente em mais de 470 cidades, em todos os estados e no Distrito Federal.", small=True, strip=False)
    b += sec(f"""<div class="g2 top"><div><div class="kicker">Atendimento</div><h2 class="h">Diga onde você está.</h2>
<p class="sub">O primeiro atendimento é sempre da Zelo. Quando faz sentido, encaminhamos você à revenda autorizada da sua região, para instalação e manutenção.</p>
<form class="form mt" data-wa="Quero atendimento da Zelo na minha cidade">
<div class="f"><label for="r-uf">Estado</label><select id="r-uf">{''.join(f'<option>{u}</option>' for u in ufs)}</select></div>
<div class="f"><label for="r-cidade">Cidade</label><input id="r-cidade" type="text" required></div>
<div class="f"><label for="r-nome">Nome</label><input id="r-nome" type="text" required></div>
<div class="f"><label for="r-zap">WhatsApp ou telefone</label><input id="r-zap" type="tel" required></div>
<button class="btn full" type="submit">Falar com a Zelo pelo WhatsApp</button></form>
<p class="alt" style="margin-top:18px">{c['tel']} · {c['wa']} (WhatsApp) · <a href="mailto:{c['email']}">{c['email']}</a></p></div>
<figure style="margin:0;justify-self:center;width:100%;max-width:560px"><img src="assets/img/mapa-rede.svg" alt="Mapa do Brasil com as cidades onde a rede Zelo está presente" width="640" height="655" style="width:100%;height:auto"><figcaption class="small" style="margin-top:10px">Cada ponto azul é uma cidade com revenda cadastrada ou centro de serviços. O ponto amarelo é a fábrica, em Betim (MG).</figcaption></figure></div>""")
    b += sec('<div class="kicker">Rede Zelo</div><h2 class="h">Cidades com atuação da rede.</h2>'
             '<p class="sub">A Zelo atende em todo o Brasil. Nestas cidades há revendas cadastradas ou centros de serviços da rede.</p><div class="rede mt">' +
             "".join(f'<div><h3>{e(uf)}</h3><p>{e(", ".join(cs))}</p></div>' for uf, cs in REDE) +
             '</div><p class="small" style="margin-top:24px">Não achou a sua cidade? Fale com a Zelo: o primeiro atendimento é sempre nosso.</p>', "", "cidades")
    b += sec('<div class="kicker">Quer representar a Zelo?</div><h2 class="h">Seja uma revenda autorizada.</h2><div class="acts" style="margin-top:26px"><a class="btn" href="seja-revenda.html">Conheça o programa</a></div>', "dark")
    write("onde-encontrar.html", R, "Onde encontrar · Zelo Equipamentos", "A Zelo atende em todo o Brasil e indica a revenda autorizada da sua região quando for o caso.", b)
    add_index("Onde encontrar", "onde-encontrar.html", "Página", "A Zelo atende em todo o Brasil e indica a revenda da sua região quando for o caso.", "distribuidor revendedor instalador perto cidade estado comprar")


def build_suporte():
    R = ""
    c = CONTACT
    rows = ""
    for p in PRODUCTS:
        for t, u in p.get("downloads", []):
            rows += f'<tr><td>{e(p["name"])}</td><td>{e(t)}</td><td><a href="{u}">Baixar PDF</a></td></tr>'
        if not p.get("downloads"):
            rows += f'<tr><td>{e(p["name"])}</td><td>Manual e ficha técnica</td><td><a href="#assistencia">Sob consulta</a></td></tr>'
    b = hero(R, "maquina-2.jpg", "Suporte", "Documentos, manuais e respostas.", "Tudo o que você precisa para instalar, operar e manter os equipamentos Zelo.", small=True, strip=False)
    b += sec(head2("Documentos técnicos", "Manuais, apostilas e garantias.") + f'<div class="scroll mt"><table class="docs"><thead><tr><th>PRODUTO</th><th>DOCUMENTO</th><th>ARQUIVO</th></tr></thead><tbody>{rows}</tbody></table></div>'
             '<p class="small">Os documentos marcados como "sob consulta" são enviados pelo suporte.</p>', "", "documentos")
    faq = ""
    for p in PRODUCTS:
        if p.get("faq"):
            faq += f'<h3 class="listh" style="margin-top:44px">{e(p["name"])}</h3><div class="faq" style="margin-top:6px">' + "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in p["faq"]) + "</div>"
    b += sec(head2("Perguntas frequentes", "Respostas por equipamento.") + faq, "soft", "faq")
    b += sec(f"""<div class="g2 top"><div><div class="kicker">Assistência</div><h2 class="h">Precisa de ajuda com um equipamento?</h2>
<p class="sub">Fale com a Zelo. Nós atendemos o seu pedido e, quando for o caso, acionamos a revenda autorizada da sua região.</p>
<p class="alt" style="margin-top:22px">{c['tel']} · <a href="{WA_LINK}" target="_blank" rel="noopener">WhatsApp {c['wa']}</a> · <a href="mailto:{c['email']}">{c['email']}</a></p></div>
<form class="form" data-wa="Pedido de suporte pelo site Zelo">
<div class="f"><label for="s-prod">Equipamento</label><select id="s-prod">{''.join(f'<option>{e(p["name"])}</option>' for p in PRODUCTS)}</select></div>
<div class="f"><label for="s-cidade">Cidade e UF</label><input id="s-cidade" type="text"></div>
<div class="f"><label for="s-nome">Nome</label><input id="s-nome" type="text" required></div>
<div class="f"><label for="s-zap">WhatsApp ou telefone</label><input id="s-zap" type="tel" required></div>
<div class="f full"><label for="s-msg">O que está acontecendo?</label><textarea id="s-msg"></textarea></div>
<button class="btn full" type="submit">Enviar pelo WhatsApp</button></form></div>""", "dark", "assistencia")
    write("suporte.html", R, "Suporte e documentos · Zelo Equipamentos", "Manuais, apostilas técnicas, diagramas, termos de garantia e perguntas frequentes dos equipamentos Zelo.", b, "suporte")
    add_index("Suporte e documentos", "suporte.html", "Página", "Manuais, apostilas, garantias e perguntas frequentes.", "assistência técnica manutenção conserto garantia manual")


def build_revenda():
    R = ""
    b = hero(R, "equipe-fabrica.jpg", "Seja revenda", "Leve a tecnologia Zelo para a sua região.", "Uma rede com mais de 400 centros de serviços e revendas, atendendo todo o Brasil.", small=True, strip=False,
             acts='<a class="btn" href="#cadastro">Quero ser revenda</a><a class="btn ghost" href="https://distribuidor.zeloprotege.com/">Já sou distribuidor</a>')
    pts = [("Produtos exclusivos", "Equipamentos próprios e patenteados, que muitas vezes tornam a Zelo a única fornecedora capaz de atender o cliente."),
           ("Treinamento técnico", "A Zelo capacita a equipe da revenda para instalar e manter os equipamentos."),
           ("Logística eficiente", "Equipamentos projetados para montagem simplificada e envio em frete fracionado, com menor volume e peso."),
           ("Vários mercados", "Condomínios, indústria, comércio, transporte e alta segurança, com um catálogo para cada um."),
           ("Receita de serviços", "No Zelo Marketing, as revendas autorizadas são responsáveis pela instalação e pela manutenção, pagas pela Zelo."),
           ("Indicação de clientes", "A Zelo faz o primeiro atendimento e encaminha o cliente à revenda da região sempre que faz sentido.")]
    b += sec('<div class="kicker">Por que ser revenda</div><h2 class="h">O que a rede Zelo oferece.</h2><div class="reasons mt">' +
             "".join(f'<div class="reason"><div class="n">{k + 1:02d}</div><h3>{e(t)}</h3><p>{e(d)}</p></div>' for k, (t, d) in enumerate(pts)) + "</div>")
    b += sec('<div class="kicker">Capacitação</div><h2 class="h">Milhares de pessoas, um só propósito.</h2><div class="gal mt">'
             '<figure><img src="assets/img/treinamento-1.jpg" alt="Turma de instaladores com certificados" loading="lazy"><figcaption>Turma de instaladores certificados</figcaption></figure>'
             '<figure><img src="assets/img/treinamento-2.jpg" alt="Equipe com certificados de treinamento" loading="lazy"><figcaption>Treinamento técnico na Zelo</figcaption></figure>'
             '<figure><img src="assets/img/feira.jpg" alt="Estande da Zelo em feira do setor" loading="lazy"><figcaption>Presença em feiras do setor</figcaption></figure></div>', "dark")
    b += sec("""<div class="g2 top"><div><div class="kicker">Cadastro</div><h2 class="h">Quero ser uma revenda Zelo.</h2>
<p class="sub">Preencha os dados e a equipe comercial entra em contato.</p>
</div>
<form class="form" data-wa="Quero ser revenda Zelo">
<div class="f"><label for="v-nome">Nome</label><input id="v-nome" type="text" required></div>
<div class="f"><label for="v-emp">Empresa</label><input id="v-emp" type="text"></div>
<div class="f"><label for="v-cidade">Cidade e UF</label><input id="v-cidade" type="text" required></div>
<div class="f"><label for="v-zap">WhatsApp ou telefone</label><input id="v-zap" type="tel" required></div>
<div class="f full"><label for="v-atua">Com o que a empresa trabalha hoje?</label><textarea id="v-atua" placeholder="ex.: automação de portões, segurança eletrônica, serralheria"></textarea></div>
<button class="btn full" type="submit">Enviar pelo WhatsApp</button></form></div>""", "soft", "cadastro")
    write("seja-revenda.html", R, "Seja revenda · Zelo Equipamentos", "Seja uma revenda autorizada Zelo: produtos exclusivos e patenteados, treinamento técnico e atendimento em todo o Brasil.", b, "revenda")
    add_index("Seja uma revenda Zelo", "seja-revenda.html", "Página", "Produtos exclusivos, treinamento técnico e rede em todo o Brasil.", "distribuidor revendedor representante parceiro instalador curso treinamento")


def build_sobre():
    R = ""
    b = hero(R, "fabrica-aerea.jpg", "Sobre a Zelo", "Fabricante de portões e portas rápidas, em Betim (MG).", "Especialistas em portas e portões para os mais diversos setores: condominial, indústria, comércio, área portuária, mineração e muito mais.", small=True, strip=False)
    b += sec("""<div class="g2"><div class="body"><div class="kicker">Quem somos</div><h2 class="h">Projetos inteligentes e personalizados, prontos para redefinir a forma de acessar.</h2>
<p>A Zelo oferece soluções eficientes e inovadoras em controle de acesso. Fundada em 2008 em Belo Horizonte como uma empresa de projetos, tornou-se fabricante de equipamentos exclusivos.</p>
<p>Atualmente instalada no Distrito Industrial de Betim, em Minas Gerais, possui alta capacidade de montagem e equipe de engenharia e de P&amp;D de novos produtos.</p></div>
<img class="photo tall" src="assets/img/equipe-fabrica.jpg" alt="Equipe Zelo na fábrica em Betim"></div>""")
    b += sec('<div class="kicker">Missão, visão e valores</div><h2 class="h">O que nos move.</h2><ol class="steps mt">'
             '<li><strong>Missão</strong><span>Desenvolver e difundir novas tecnologias.</span></li>'
             '<li><strong>Visão</strong><span>Ser referência nacional em soluções inovadoras, principalmente de controle de acesso e segurança.</span></li>'
             '<li><strong>Valores</strong><span>Inovação, qualidade, compromisso com o cliente e ética.</span></li></ol>'
             '<div class="stats" style="margin-top:56px"><div class="stat"><b>26</b><i>Estados e o Distrito Federal</i></div><div class="stat"><b>5 mi<span>+</span></b><i>Usuários</i></div>'
             '<div class="stat"><b>400<span>+</span></b><i>Centros de serviços e revendas</i></div><div class="stat"><b>2008</b><i>Ano de fundação</i></div></div>', "dark")
    b += sec('<div class="kicker">O Sistema Zelo</div><h2 class="h">O que o Sistema Zelo permite.</h2><div class="reasons mt">' +
             "".join(f'<div class="reason"><div class="n">{k + 1:02d}</div><h3>{e(t)}</h3><p>{e(d)}</p></div>' for k, (t, d) in enumerate(SISTEMA)) + "</div>", "", "sistema")
    b += sec("""<div class="g2"><img class="photo tall" src="assets/img/maquina-2.jpg" alt="Máquina de fabricação de telas de cabo de aço" loading="lazy">
<div class="body"><div class="kicker">Engenharia própria</div><h2 class="h">Máquina própria para fabricar telas de cabo de aço.</h2>
<p>O equipamento foi projetado para atender às necessidades dos nossos próprios produtos. As telas de cabo de aço são extremamente versáteis e aplicáveis em uma ampla gama de projetos: segurança em incêndios, saneamento, construção civil e agropecuária.</p>
<p>São reconhecidas pela durabilidade, maleabilidade, leveza e grande resistência a cortes.</p></div></div>""", "soft")
    b += sec('<div class="kicker">Diferenciais competitivos</div><h2 class="h">O que poucas empresas do mercado possuem.</h2><div class="reasons mt">' +
             "".join(f'<div class="reason"><div class="n">{k + 1:02d}</div><h3>{e(t)}</h3><p>{e(d)}</p></div>' for k, (t, d) in enumerate(DIFERENCIAIS)) + "</div>")
    b += sec('<div class="g2 top"><div><div class="kicker">Linha do tempo</div><h2 class="h">De escritório de projetos a fabricante.</h2></div><ol class="tl">' +
             "".join(f"<li><b>{y}</b><span>{e(t)}</span></li>" for y, t in TIMELINE) + "</ol></div>", "dark", "historia")
    b += sec('<div class="kicker">Onde a Zelo abre portas</div><h2 class="h">Alguns equipamentos em operação.</h2><div class="g3 mt">' + "".join(case_card(R, c) for c in CASES[:3]) + '</div><div class="acts" style="margin-top:32px"><a class="btn line" href="projetos.html">Ver projetos</a></div>', "soft")
    b += logos(R, "")
    b += orcamento(R)
    write("sobre.html", R, "Sobre a Zelo · Zelo Equipamentos", "Fundada em 2008, a Zelo desenvolve e fabrica portas e portões rápidos patenteados em Betim/MG.", b)
    add_index("Sobre a Zelo", "sobre.html", "Página", "História, missão, números e diferenciais da Zelo Equipamentos.", "empresa história missão visão valores fábrica Betim patentes quem somos Zelo Protege")


def build_blog():
    R = ""
    b = hero(R, "tela-macro.jpg", "Blog", "Conteúdo para quem decide.", "Artigos sobre portas rápidas, controle de acesso e segurança em indústrias, condomínios e estacionamentos.", small=True, strip=False)
    bar = '<div class="filters" data-filtros="#lista-posts li" role="group" aria-label="Filtrar por assunto"><button type="button" class="on" data-v="todos" aria-pressed="true">Todos</button>' + \
          "".join(f'<button type="button" data-v="{v}" aria-pressed="false">{n}</button>' for n, v in (("Indústria", "industria"), ("Condomínios", "condominios"), ("Comércio", "comercio")) + ((("Transporte", "transporte"),) if any(p[1] == "trans" for p in POSTS) else ())) + "</div>"
    b += sec(head2("Artigos", f"{len(POSTS)} artigos publicados.") + bar + '<div id="lista-posts">' + posts_list(POSTS) + '</div>')
    b += orcamento(R)
    write("blog.html", R, "Blog · Zelo Equipamentos", "Artigos da Zelo sobre portas rápidas industriais, controle de acesso em condomínios e estacionamentos.", b)
    add_index("Blog", "blog.html", "Página", "Todos os artigos da Zelo.")
    for d, c, t, slug in POSTS:
        add_index(t, f"{slug}/", "Artigo", f"Publicado em {d} · {POST_CAT[c][0]}")


# ---------- artigos do blog (migrados do WordPress em 21/12/2026, mesmos endereços: /slug/) ----------
import re as _re

WP_POSTS = {p["slug"]: p for p in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "data_posts.json"), encoding="utf-8"))}
# ---------- artigos novos e reescritas (rotina do blog) ----------
# artigos_novos.json: lista de {"data": "dd/mm/aaaa", "cat": "ind|cond|com|trans", "titulo", "titulo_curto", "slug", "descricao", "html", "imagem" (opcional), "autor" (opcional)}
# reescritas.json: {"<slug de artigo antigo>": {"titulo", "descricao", "html", "modificado": "aaaa-mm-dd"}}
_HERE = os.path.dirname(os.path.abspath(__file__))
POST_CAT.setdefault("trans", ("Transporte", "transporte"))
_NOVOS = json.load(open(os.path.join(_HERE, "artigos_novos.json"), encoding="utf-8"))
_NOVOS_SHORT = {}
for _a in sorted(_NOVOS, key=lambda a: tuple(reversed(a["data"].split("/")))):
    _iso = "-".join(reversed(_a["data"].split("/"))) + "T12:00:00"
    _emb = {"author": [{"name": _a.get("autor") or "Leonardo Tanus"}]}
    if _a.get("imagem"):
        _emb["wp:featuredmedia"] = [{"source_url": _a["imagem"]}]
    WP_POSTS[_a["slug"]] = {"date": _iso, "modified": _a.get("modificado", _iso[:10]) + "T12:00:00" if _a.get("modificado") else _iso,
                            "slug": _a["slug"], "title": {"rendered": _a["titulo"]}, "excerpt": {"rendered": _a["descricao"]},
                            "content": {"rendered": _a["html"]}, "_embedded": _emb}
    POSTS.insert(0, (_a["data"], _a["cat"], _a["titulo"], _a["slug"]))
    _NOVOS_SHORT[_a["slug"]] = _a.get("titulo_curto") or _a["titulo"]
for _slug, _r in json.load(open(os.path.join(_HERE, "reescritas.json"), encoding="utf-8")).items():
    _w = WP_POSTS[_slug]
    _w["title"] = {"rendered": _r["titulo"]}
    _w["excerpt"] = {"rendered": _r["descricao"]}
    _w["content"] = {"rendered": _r["html"]}
    _w["modified"] = _r["modificado"] + "T12:00:00"
    for _i, _p in enumerate(POSTS):
        if _p[3] == _slug:
            POSTS[_i] = (_p[0], _p[1], _r["titulo"], _slug)
    if _r.get("titulo_curto"):
        _NOVOS_SHORT[_slug] = _r["titulo_curto"]

OLD_LINKS = {"produtos-e-solucoes/zelo-smart-gate/": "produtos/smart-gate.html", "produtos-e-solucoes/zelo-marketing/": "produtos/zelo-marketing.html",
             "produtos-e-solucoes/zelo-ultra/": "produtos/zelo-ultra.html", "produtos-e-solucoes/zelo-combate/": "produtos/zelo-combate.html"}


def _wa_blog():
    import urllib.parse
    return "https://wa.me/" + CONTACT["wa_num"] + "?text=" + urllib.parse.quote("Olá! Vim pelo blog da Zelo, pode me ajudar?")


def _clean_post(h, R):
    h = _re.sub(r'\s(data-start|data-end|srcset|sizes|decoding)="[^"]*"', "", h)
    h = _re.sub(r'<nav class="navigation post-navigation"[^>]*>.*?</nav>', "", h, flags=_re.S)
    h = _re.sub(r'</?div[^>]*>', "", h)
    h = _re.sub(r'<p>(&nbsp;|\s)*</p>', "", h)
    h = h.replace("menos de 1 segundo", "aproximadamente 1 segundo").replace("Zelo Protege", "Zelo Equipamentos").replace("Zelo-Protege", "Zelo-Equipamentos")
    h = _re.sub(r'href="(https?:)?//(api\.whatsapp\.com|wa\.me)/[^"]*"', f'href="{_wa_blog()}"', h)
    for old, new in OLD_LINKS.items():
        h = h.replace(f'href="{LIVE}{old}"', f'href="{R}{new}"')
    # links externos abrem em nova aba
    h = _re.sub(r'<a href="(https?://(?!zeloprotege\.com)[^"]+)"(?![^>]*target=)', r'<a href="\1" target="_blank" rel="noopener"', h)
    # sumário: link para âncora que não existe vira o id certo (diferença de maiúsculas) ou texto simples
    ids = {i.lower(): i for i in _re.findall(r'id="([^"]+)"', h)}
    def _fix(m):
        t = m.group(1)
        if f'id="{t}"' in h:
            return m.group(0)
        return f'<a href="#{ids[t.lower()]}">{m.group(2)}</a>' if t.lower() in ids else m.group(2)
    h = _re.sub(r'<a href="#([^"]+)"[^>]*>(.*?)</a>', _fix, h, flags=_re.S)
    # h1 só no título da página: subtítulos do texto descem um nível quando preciso
    h = h.replace("<h1", "<h2").replace("</h1>", "</h2>")
    return h.strip()


def _related(slug, cat):
    if "pombos" in slug:
        return ["projetos-especiais", "portas-rapidas-industriais"]
    if "marketing" in slug:
        return ["zelo-marketing", "smart-gate"]
    if "cancelas" in slug:
        return ["smart-gate", "zelo-marketing"]
    if cat == "ind" and any(k in slug for k in ("controle-de-entrada", "fluxo", "controle-de-acesso", "integracao")):
        return ["zelo-mobi", "portas-rapidas-industriais"]
    return {"ind": ["portas-rapidas-industriais", "projetos-especiais"], "cond": ["smart-gate", "smart-fold"], "com": ["smart-gate", "zelo-marketing"], "trans": ["porta-brt", "zelo-mobi"]}[cat]


SHORT = {
    "portas-rapidas-na-industria-alimenticia": "Portas rápidas na indústria alimentícia e contaminação",
    "melhorias-na-industria-energia-portoes": "Portas rápidas e eficiência energética na indústria",
    "checklist-de-seguranca": "Checklist de segurança para síndicos: a portaria",
    "solucoes-para-ambientes-de-alto-fluxo": "Zelo Smart Gate para ambientes de alto fluxo",
    "cancelas-em-estacionamentos": "Cancelas em estacionamentos: falsa sensação de segurança",
    "como-o-zelo-marketing": "Zelo Marketing: receita extra para o estacionamento",
    "metodos-eficazes": "Controle integrado de pragas na indústria de alimentos",
    "como-escolher-a-porta-rapida": "Como escolher a porta rápida ideal para a indústria",
    "por-que-implementar": "Controle de entrada e saída na segurança industrial",
    "manutencao-e-durabilidade": "Telas contra pombos: manutenção e durabilidade",
    "impacto-das-portas": "Portas rápidas e a qualidade de produtos sensíveis",
    "seguranca-e-automacao": "Portas rápidas que protegem a sua indústria",
    "controle-de-fluxo": "Controle de fluxo e rastreabilidade na indústria",
    "reducao-de-contaminacao": "Portas rápidas contra a contaminação cruzada",
    "economia-de-energia": "Portas rápidas: economia de energia e controle de clima",
    "otimizacao-do-controle": "Portas automáticas industriais e controle de acesso",
    "integracao-de-tecnologias": "Tecnologias de controle de acesso na indústria",
    "eficiencia-operacional": "Portas rápidas e produtividade na indústria",
    "por-que-instalar-telas": "Por que instalar telas contra pombos na indústria",
    "controle-de-acesso-em-condominio": "Controle de acesso em condomínio: segurança e gestão",
    "portao-eletronico-rapido": "Portão eletrônico rápido: agilidade e segurança",
    "portoes-automaticos-modernos": "Portões automáticos modernos para condomínios",
    "por-que-as-portas-rapidas": "Por que as portas rápidas são essenciais?",
}


def build_posts():
    R = "../"
    for i, (d, c, t, slug) in enumerate(POSTS):
        wp = WP_POSTS[slug]
        title = html.unescape(_re.sub("<[^>]+>", "", wp["title"]["rendered"])).replace("Zelo Protege", "Zelo Equipamentos").strip()
        desc = html.unescape(_re.sub("<[^>]+>", "", wp["excerpt"]["rendered"])).replace("Zelo Protege", "Zelo Equipamentos").replace("[&hellip;]", "").replace("[…]", "").strip()
        desc = _re.sub(r"\s+", " ", desc)
        if len(desc) > 158:
            desc = desc[:155].rsplit(" ", 1)[0] + "…"
        fm = (wp.get("_embedded", {}).get("wp:featuredmedia") or [{}])[0].get("source_url")
        author = (wp.get("_embedded", {}).get("author") or [{}])[0].get("name") or "Equipe Zelo"
        cat, catslug = POST_CAT[c]
        body = _clean_post(wp["content"]["rendered"], R)
        url = f"{LIVE}{slug}/"
        ld = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": title, "description": desc,
              "datePublished": wp["date"], "dateModified": wp["modified"], "mainEntityOfPage": url, "inLanguage": "pt-BR",
              "author": {"@type": "Person", "name": author, "worksFor": {"@type": "Organization", "name": "Zelo Equipamentos"}},
              "publisher": {"@type": "Organization", "name": "Zelo Equipamentos", "url": LIVE, "logo": {"@type": "ImageObject", "url": LIVE + "assets/img/logo-zelo.png"}}}
        if fm:
            ld["image"] = fm
        upd = wp["modified"][:10] != wp["date"][:10]
        mod = "/".join(reversed(wp["modified"][:10].split("-")))
        b = f"""<section class="sec art-top"><div class="wrap art">
<nav class="crumb" aria-label="Você está em"><a href="{R}index.html">Início</a> / <a href="{R}blog.html">Blog</a> / {e(cat)}</nav>
<div class="kicker">{e(cat)}</div>
<h1 class="art-h">{e(title)}</h1>
<p class="art-meta"><time datetime="{wp['date'][:10]}">{d}</time>{f' · atualizado em {mod}' if upd else ''} · {e(author)}, Zelo Equipamentos</p>
{f'<img class="art-img" src="{fm}" alt="{e(title)}">' if fm else ''}
<div class="art-body">{body}</div>
<div class="art-cta"><p><strong>Quer ajuda para escolher a solução certa?</strong> Fale com a equipe técnica da Zelo.</p>
<div class="acts"><a class="btn" href="{R}contato.html">Pedir orçamento</a><a class="btn line" href="{_wa_blog()}" target="_blank" rel="noopener">Falar pelo WhatsApp</a></div></div>
</div></section>
<!--og:{fm or ''}-->
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
"""
        b += sec(head2("Produtos citados", "Conheça as soluções.") + '<div class="g3 mt">' + "".join(product_card(R, P[s]) for s in _related(slug, c)) + "</div>", "soft")
        others = [p for p in POSTS if p[1] == c and p[3] != slug][:3]
        b += sec(head2("Leia também", "Outros artigos de " + cat.lower() + ".") + '<div class="mt">' + posts_list(others, R=R) +
                 f'</div><div class="acts" style="margin-top:28px"><a class="btn line" href="{R}blog.html">Ver todos os artigos</a></div>')
        st = _NOVOS_SHORT.get(slug) or next(v for k, v in SHORT.items() if slug.startswith(k))
        write(f"{slug}/index.html", R, st + " · Zelo", desc, b)


def build_contato():
    R = ""
    c = CONTACT
    b = hero(R, "zsg-portaria.jpg", "Contato", "Fale com a Zelo.", "Peça um orçamento ou tire dúvidas com um consultor.", small=True, strip=False)
    b += orcamento(R, title="Peça o seu orçamento.")
    b += sec(f"""<div class="g2 top"><div><div class="kicker">Fale conosco</div><h2 class="h">Outros assuntos.</h2>
<ul class="plain mt"><li><strong>Telefone</strong> · {c['tel']}</li><li><strong>WhatsApp</strong> · {c['wa']}</li><li><strong>Comercial</strong> · {c['com']}</li>
<li><strong>E-mail</strong> · <a href="mailto:{c['email']}">{c['email']}</a> · <a href="mailto:{c['email2']}">{c['email2']}</a></li>
<li><strong>Endereço</strong> · {c['rua']}, {c['bairro']}, {c['cidade']}</li><li><strong>Instagram</strong> · <a href="https://www.instagram.com/zeloprotege/">{c['ig']}</a></li><li><strong>Outras redes</strong> · <a href="https://www.youtube.com/channel/UCgPidBJI4Xi-bcm_x4mQUHA">YouTube</a>, <a href="https://www.facebook.com/zeloprotege/">Facebook</a>, <a href="https://x.com/ZeloProtege">X</a>, <a href="https://www.threads.com/@zeloprotege">Threads</a>, <a href="https://www.linkedin.com/company/zelo-protege/">LinkedIn</a> e <a href="https://br.pinterest.com/zeloequipamentos/">Pinterest</a></li></ul></div>
<form class="form" data-wa="Mensagem pelo site Zelo">
<div class="f"><label for="c-nome">Nome</label><input id="c-nome" type="text" required></div>
<div class="f"><label for="c-email">E-mail</label><input id="c-email" type="email"></div>
<div class="f"><label for="c-zap">WhatsApp ou telefone</label><input id="c-zap" type="tel" required></div>
<div class="f"><label for="c-cidade">Cidade e UF</label><input id="c-cidade" type="text"></div>
<div class="f full"><label for="c-msg">Mensagem</label><textarea id="c-msg"></textarea></div>
<button class="btn full" type="submit">Enviar pelo WhatsApp</button></form></div>""", "soft", "fale-conosco")
    b += sec(f"""<div class="kicker">Onde estamos</div><h2 class="h">Fábrica em Betim, Minas Gerais.</h2>
<p class="sub">{c['rua']}, {c['bairro']}, {c['cidade']}. Atendimento de segunda a quinta, das 7h às 17h, e sexta, das 7h às 16h.</p>
<div class="mt" style="border-radius:14px;overflow:hidden;border:1px solid rgba(0,0,0,.08);line-height:0"><iframe title="Mapa: Zelo Equipamentos em Betim, MG" src="https://www.google.com/maps?q=Zelo+Protege,+Rua+Toyota,+789,+Betim,+MG&amp;output=embed" width="100%" height="420" style="border:0;display:block" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe></div>
<p class="mt"><a class="btn line" href="https://www.google.com/maps?cid=16170224361792444167" target="_blank" rel="noopener">Abrir no Google Maps</a></p>""", "", "onde-estamos")
    write("contato.html", R, "Contato e orçamento · Zelo Equipamentos", "Peça um orçamento ou fale com um consultor Zelo por WhatsApp, telefone ou e-mail.", b)
    add_index("Contato e orçamento", "contato.html", "Página", "Peça um orçamento ou fale com um consultor.", "telefone whatsapp email endereço preço comprar orçamento fale conosco")


def build_404():
    R = "/"
    b = hero(R, None, "Página não encontrada", "Esta página não existe ou mudou de endereço.", "Use a busca ou vá direto ao que procura.", small=True, strip=False,
             acts=f'<a class="btn" href="{R}produtos.html">Ver produtos</a><a class="btn ghost" href="{R}index.html">Página inicial</a><a class="btn ghost" href="{R}contato.html">Falar com a Zelo</a>')
    b += sec(head2("Segmentos", "Por onde você quer começar?") + seg_cards(R))
    b = b.replace('<section class="hero sm" style="">', '<section class="hero sm grad">')
    write("404.html", R, "Página não encontrada · Zelo Equipamentos", "A página que você procura não existe ou mudou de endereço.", b)


def build_privacidade():
    R = "../"
    wp = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "data_privacidade.json"), encoding="utf-8"))[0]
    h = wp["content"]["rendered"]
    h = _re.sub(r'\[/?vc_[^\]]*\]', "", h)
    h = _re.sub(r'<h1[^>]*>.*?</h1>', "", h, flags=_re.S)
    h = _re.sub(r'</?span[^>]*>', "", h)
    h = _re.sub(r'\s(style|class|data-[a-z-]+)="[^"]*"', "", h)
    h = _re.sub(r'<p>(&nbsp;|\s)*</p>', "", h)
    h = _re.sub(r'<a href="(https?://[^"]+)"(?![^>]*target=)', r'<a href="\1" target="_blank" rel="noopener"', h)
    h = _re.sub(r'<p>Versões anteriores:</p>', "", h)
    h = _re.sub(r'<p>[^<]*<a href="https://www\.americanas\.com\.br[^"]*"[^>]*>.*?</a></p>', "", h, flags=_re.S)
    h = h.replace("atendimento.acom@zeloprotege.com", CONTACT["email"])
    assert "americanas" not in h.lower() and "acom@" not in h
    mod = "/".join(reversed(wp["modified"][:10].split("-")))
    b = f"""<section class="sec art-top"><div class="wrap art">
<nav class="crumb" aria-label="Você está em"><a href="{R}index.html">Início</a> / Política de privacidade</nav>
<h1 class="art-h">Política de privacidade</h1>
<p class="art-meta">Última atualização: {mod}</p>
<div class="art-body">{h.strip()}</div>
</div></section>
"""
    write("politica-de-privacidade/index.html", R, "Política de privacidade · Zelo Equipamentos", "Como a Zelo Equipamentos trata os dados pessoais de quem usa o site.", b)


def build_busca():
    R = ""
    b = hero(R, None, "Busca", "O que você procura?", "Produtos, soluções, documentos, perguntas frequentes e artigos.", small=True, strip=False,
             extra='<div class="bigsearch"><form role="search" action="busca.html" method="get"><label class="sr" for="q2">Buscar</label><input id="q2" name="q" type="search" placeholder="ex.: portão de garagem"><button type="submit">Buscar</button></form></div>')
    b += sec('<h2 class="h" id="res-titulo" style="font-size:26px">Buscando…</h2><div class="results mt" id="resultados"></div>'
             '<div id="res-vazio" hidden><p class="sub">Tente outras palavras, veja <a href="produtos.html">todos os produtos</a> ou <a href="contato.html">fale com um consultor</a>.</p></div>')
    write("busca.html", R, "Busca · Zelo Equipamentos", "Busque no site da Zelo Equipamentos.", b)


if __name__ == "__main__":
    build_home(); build_solucoes(); build_produtos(); build_projetos(); build_cases(); build_onde(); build_suporte(); build_revenda(); build_sobre(); build_blog(); build_posts(); build_contato(); build_busca(); build_404(); build_privacidade()
    import sys, build_es
    n_es = build_es.build_all(sys.modules[__name__])
    with open(os.path.join(OUT, "assets", "search-index.js"), "w", encoding="utf-8") as f:
        f.write("window.ZELO_INDEX=" + json.dumps(INDEX, ensure_ascii=False) + ";")
    n = sum(len([x for x in fs if x.endswith(".html")]) for _, _, fs in os.walk(OUT))
    print(n, "páginas ·", n_es, "em espanhol ·", len(INDEX), "itens na busca")
