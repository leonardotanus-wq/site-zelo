# -*- coding: utf-8 -*-
"""Gera a página da Área do Distribuidor (distribuidor.zeloprotege.com) no padrão do site novo.
Usa os mesmos blocos do build.py; todos os links e arquivos apontam para https://zeloprotege.com/."""
import os, re, urllib.parse
from build import e, hero, sec, head2, product_card, head, header, footer, P
from data import PRODUCTS, CONTACT

R = "https://zeloprotege.com/"
URL = "https://distribuidor.zeloprotege.com/"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "extras", "distribuidor")

wa = "https://wa.me/" + CONTACT["wa_num"] + "?text=" + urllib.parse.quote("Olá, sou revenda Zelo e preciso de atendimento.")
mail = "mailto:" + CONTACT["email2"] + "?subject=" + urllib.parse.quote("Atendimento à revenda Zelo")

b = hero(R, None, "Área do distribuidor", "O que a revenda Zelo precisa, em um só lugar.",
         "Documentos técnicos, produtos, treinamento e contato direto com a equipe comercial da Zelo.",
         acts=f'<a class="btn" href="https://portal.zeloprotege.com/">Entrar no Portal da revenda</a><a class="btn ghost" href="#contato-revenda">Falar com o comercial</a>', small=True)
assert b.count('<section class="hero sm" style="">') == 1
b = b.replace('<section class="hero sm" style="">', '<section class="hero sm grad">')

atalhos = [("Portal da revenda", "Notícias e conteúdo exclusivo, com login da revenda.", "https://portal.zeloprotege.com/", "Entrar no Portal"),
           ("Documentos técnicos", "Apostilas, manuais, diagrama elétrico e termo de garantia.", "#documentos", "Ver documentos"),
           ("Suporte técnico", "Perguntas frequentes e pedido de assistência por equipamento.", R + "suporte.html", "Abrir o suporte"),
           ("Orçamento para cliente", "Envie o pedido do seu cliente para a equipe comercial.", R + "contato.html", "Pedir orçamento")]
b += sec('<div class="kicker">Atalhos</div><h2 class="h">Por onde você quer começar?</h2><div class="reasons mt">' +
         "".join(f'<div class="reason"><div class="n">{k + 1:02d}</div><h3>{e(t)}</h3><p>{e(d)}</p><p><a href="{u}" style="color:var(--blue);font-weight:600">{e(a)} →</a></p></div>' for k, (t, d, u, a) in enumerate(atalhos)) + "</div>")

rows = ""
for p in PRODUCTS:
    for nome, link in p.get("downloads", []):
        rows += f'<tr><td>{e(p["name"])}</td><td>{e(nome)}</td><td><a href="{link}" target="_blank" rel="noopener">Baixar PDF</a></td></tr>'
b += sec('<div class="kicker">Documentos técnicos</div><h2 class="h">Manuais, apostilas e garantias.</h2>'
         f'<div class="scroll mt"><table class="docs"><thead><tr><th>PRODUTO</th><th>DOCUMENTO</th><th>ARQUIVO</th></tr></thead><tbody>{rows}</tbody></table></div>'
         '<p class="small" style="margin-top:16px">Documentos de outros equipamentos são enviados pela equipe comercial, sob consulta.</p>', "soft", "documentos")

b += sec(head2("Produtos", "A linha que você representa.", "Páginas completas, com ficha técnica, fotos e vídeos para mostrar ao cliente.") +
         '<div class="g3 mt">' + "".join(product_card(R, p) for p in PRODUCTS[:6]) +
         f'</div><div class="acts" style="margin-top:36px"><a class="btn line" href="{R}produtos.html">Ver todos os produtos</a></div>')

b += sec(f"""<div class="g2"><div class="body"><div class="kicker">Treinamento</div><h2 class="h">A Zelo capacita a equipe da revenda.</h2>
<p>A equipe da revenda é treinada para instalar e manter os equipamentos. Os equipamentos são projetados para montagem simplificada e envio em frete fracionado, com menor volume e peso.</p>
<p>Para agendar um treinamento ou tirar dúvidas de instalação, fale com a equipe comercial.</p></div>
<img class="photo tall" src="{R}assets/img/treinamento-1.jpg" alt="Turma de instaladores certificados pela Zelo" loading="lazy"></div>""", "soft")

b += sec('<div class="kicker">Atendimento ao cliente final</div><h2 class="h">Como a Zelo e a revenda trabalham juntas.</h2><ol class="steps mt">'
         '<li><strong>A Zelo atende</strong><span>O primeiro atendimento ao cliente é sempre da Zelo.</span></li>'
         '<li><strong>A Zelo encaminha</strong><span>Quando faz sentido, o cliente é encaminhado à revenda da região.</span></li>'
         '<li><strong>A revenda instala e mantém</strong><span>A revenda autorizada faz a instalação e a manutenção dos equipamentos.</span></li></ol>')

b += sec(f"""<div class="g2"><div class="body"><div class="kicker">Contato comercial</div><h2 class="h">Fale direto com a Zelo.</h2>
<p>Pedidos, dúvidas técnicas e apoio a propostas: a equipe comercial responde pelo WhatsApp ou por e-mail.</p>
<div class="acts" style="margin-top:28px"><a class="btn" href="{wa}" target="_blank" rel="noopener">Falar pelo WhatsApp</a><a class="btn ghost" href="{mail}">Enviar e-mail</a></div></div>
<div class="body"><p><strong>Comercial · {e(CONTACT["com"])}</strong><br>{e(CONTACT["wa"])} · WhatsApp<br>{e(CONTACT["tel"])}</p>
<p>{e(CONTACT["email2"])}<br>{e(CONTACT["email"])}</p>
<p>Ainda não é revenda? <a href="{R}seja-revenda.html" style="color:#fff;text-decoration:underline">Conheça o programa</a>.</p></div></div>""", "dark", "contato-revenda")

title = "Área do distribuidor · Zelo Equipamentos"
desc = "Área das revendas Zelo: documentos técnicos, produtos, treinamento, Portal da revenda e contato direto com a equipe comercial."
page = head(R, title, desc) + header(R, None) + b + footer(R)

spec = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "postprocess.py"), encoding="utf-8").read()
GTM_H = re.search(r'GTM_H="""(.*?)"""', spec, re.S).group(1)
GTM_B = re.search(r"GTM_B='(.*?)'\n", spec).group(1).encode().decode("unicode_escape")
extra = (f'<link rel="canonical" href="{URL}">\n<meta property="og:type" content="website">\n<meta property="og:site_name" content="Zelo Equipamentos">\n'
         f'<meta property="og:title" content="{e(title)}">\n<meta property="og:description" content="{e(desc)}">\n<meta property="og:url" content="{URL}">\n'
         f'<meta property="og:image" content="{R}assets/img/equipe-fabrica.jpg">\n')
page = page.replace('<meta charset="utf-8">\n', '<meta charset="utf-8">\n' + GTM_H, 1).replace("</head>", extra + "</head>", 1).replace("<body>\n", "<body>\n" + GTM_B, 1)
os.makedirs(OUT, exist_ok=True)
open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(page)
print("ok", len(page))
