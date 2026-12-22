# -*- coding: utf-8 -*-
"""Gera a página da Área do Investidor (investidor.zeloprotege.com) no padrão do site novo.
Usa os mesmos blocos do build.py; todos os links e arquivos apontam para https://zeloprotege.com/."""
import os, re, urllib.parse
import build as B
from build import e, hero, sec, head2, product_card, case_card, logos, head, header, footer
from data import PRODUCTS, CASES, TIMELINE, SISTEMA, DIFERENCIAIS, CONTACT

R = "https://zeloprotege.com/"
URL = "https://investidor.zeloprotege.com/"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "extras", "investidor")

wa = "https://wa.me/" + CONTACT["wa_num"] + "?text=" + urllib.parse.quote("Olá, tenho interesse em conhecer a Zelo como investidor.")
mail = "mailto:" + CONTACT["email"] + "?subject=" + urllib.parse.quote("Investimento na Zelo Equipamentos")

b = hero(R, None, "Área do investidor", "Tecnologia patenteada, fábrica própria e presença em todos os estados.",
         "A Zelo desenvolve e fabrica portões e portas rápidas em Betim (MG) desde 2008. Conheça a empresa e converse com a gente sobre investimento.",
         acts=f'<a class="btn" href="#contato-investidor">Falar com a Zelo</a><a class="btn ghost" href="{R}produtos.html">Conhecer os produtos</a>', small=True)
assert b.count('<section class="hero sm" style="">') == 1
b = b.replace('<section class="hero sm" style="">', '<section class="hero sm grad">')

b += sec('<div class="kicker">A Zelo em números</div><h2 class="h">Uma operação que já está em escala.</h2>'
         '<div class="stats mt"><div class="stat"><b>5 mi<span>+</span></b><i>Usuários</i></div>'
         '<div class="stat"><b>400<span>+</span></b><i>Centros de serviços e revendas</i></div>'
         '<div class="stat"><b>26</b><i>Estados e o Distrito Federal</i></div><div class="stat"><b>2008</b><i>Ano de fundação</i></div></div>', "dark")

b += sec(f"""<div class="g2"><div class="body"><div class="kicker">Quem somos</div><h2 class="h">De escritório de projetos a fabricante de equipamentos exclusivos.</h2>
<p>A Zelo nasceu em 2008, em Belo Horizonte, como uma empresa de projetos mecânicos e industriais. Em 2012 surgiu a ideia de um portão de garagem rápido o bastante para impedir a entrada de criminosos. Daí vieram as patentes, a fábrica e uma linha completa de portões e portas rápidas.</p>
<p>Hoje a empresa está instalada no Distrito Industrial de Betim, em Minas Gerais, com alta capacidade de montagem e equipe própria de engenharia e de P&amp;D.</p></div>
<img class="photo tall" src="{R}assets/img/equipe-fabrica.jpg" alt="Equipe Zelo na fábrica em Betim"></div>""")

b += sec('<div class="kicker">Por que a Zelo</div><h2 class="h">O que poucas empresas do mercado possuem.</h2><div class="reasons mt">' +
         "".join(f'<div class="reason"><div class="n">{k + 1:02d}</div><h3>{e(t)}</h3><p>{e(d)}</p></div>' for k, (t, d) in enumerate(DIFERENCIAIS)) + "</div>", "soft")

b += sec('<div class="kicker">O Sistema Zelo</div><h2 class="h">Uma tecnologia própria, protegida por patentes.</h2><div class="reasons mt">' +
         "".join(f'<div class="reason"><div class="n">{k + 1:02d}</div><h3>{e(t)}</h3><p>{e(d)}</p></div>' for k, (t, d) in enumerate(SISTEMA)) + "</div>")

b += sec(head2("Produtos", "Uma linha para cada tipo de entrada.", "Condomínios, indústrias, comércio, transporte público e alta segurança.") +
         '<div class="g3 mt">' + "".join(product_card(R, p) for p in PRODUCTS[:6]) +
         f'</div><div class="acts" style="margin-top:36px"><a class="btn line" href="{R}produtos.html">Ver todos os produtos</a></div>', "soft")

b += sec('<div class="g2 top"><div><div class="kicker">Linha do tempo</div><h2 class="h">Inovação desde o primeiro projeto.</h2></div><ol class="tl">' +
         "".join(f"<li><b>{y}</b><span>{e(t)}</span></li>" for y, t in TIMELINE) + "</ol></div>", "dark")

b += sec('<div class="kicker">Onde a Zelo abre portas</div><h2 class="h">Alguns equipamentos em operação.</h2><div class="g3 mt">' +
         "".join(case_card(R, c) for c in CASES[:3]) + f'</div><div class="acts" style="margin-top:32px"><a class="btn line" href="{R}projetos.html">Ver projetos</a></div>', "soft")
b += logos(R, "")

b += sec(f"""<div class="g2"><div class="body"><div class="kicker">Contato com investidores</div><h2 class="h">Vamos conversar sobre o futuro da Zelo.</h2>
<p>Se você tem interesse em investir na Zelo, fale direto com a gente. Respondemos pelo WhatsApp ou por e-mail.</p>
<div class="acts" style="margin-top:28px"><a class="btn" href="{wa}" target="_blank" rel="noopener">Falar pelo WhatsApp</a><a class="btn ghost" href="{mail}">Enviar e-mail</a></div></div>
<div class="body"><p><strong>{e(CONTACT["email"])}</strong><br>{e(CONTACT["wa"])} · WhatsApp<br>{e(CONTACT["tel"])}</p>
<p>{e(CONTACT["rua"])}<br>{e(CONTACT["bairro"])}<br>{e(CONTACT["cidade"])}</p></div></div>""", "dark", "contato-investidor")

title = "Área do investidor · Zelo Equipamentos"
desc = "Conheça a Zelo Equipamentos: tecnologia patenteada, fábrica própria em Betim (MG), mais de 5 milhões de usuários e presença em todos os estados do Brasil."
page = head(R, title, desc) + header(R, None) + b + footer(R)

# Mesmas marcações do site principal: Google Tag Manager, canonical e compartilhamento
import importlib.util
spec = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "postprocess.py"), encoding="utf-8").read()
GTM_H = re.search(r'GTM_H="""(.*?)"""', spec, re.S).group(1)
GTM_B = re.search(r"GTM_B='(.*?)'\n", spec).group(1).encode().decode("unicode_escape")
extra = (f'<link rel="canonical" href="{URL}">\n<meta property="og:type" content="website">\n<meta property="og:site_name" content="Zelo Equipamentos">\n'
         f'<meta property="og:title" content="{e(title)}">\n<meta property="og:description" content="{e(desc)}">\n<meta property="og:url" content="{URL}">\n'
         f'<meta property="og:image" content="{R}assets/img/fabrica-aerea.jpg">\n')
page = page.replace('<meta charset="utf-8">\n', '<meta charset="utf-8">\n' + GTM_H, 1).replace("</head>", extra + "</head>", 1).replace("<body>\n", "<body>\n" + GTM_B, 1)
os.makedirs(OUT, exist_ok=True)
open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(page)
print("ok", len(page))
