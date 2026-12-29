# -*- coding: utf-8 -*-
"""Páginas que existem em mais de um idioma. Chave: caminho da página em português; valor: caminho da versão em espanhol.
Usado pelo build.py (seletor de idioma e hreflang das páginas em português) e pelo build_es.py (páginas em espanhol)."""
ALT_ES = {
    "index.html": "es/index.html",
    "produtos.html": "es/productos.html",
    "contato.html": "es/contacto.html",
    "produtos/smart-gate.html": "es/productos/smart-gate.html",
    "produtos/portas-rapidas-industriais.html": "es/productos/puertas-rapidas-industriales.html",
    "produtos/porta-brt.html": "es/productos/puerta-rapida-brt.html",
    "produtos/zelo-mobi.html": "es/productos/zelo-mobi.html",
}
ALT_PT = {v: k for k, v in ALT_ES.items()}


def url(live, path):
    """Endereço público de um caminho do site (index.html vira a pasta)."""
    return live + (path[:-len("index.html")] if path.endswith("index.html") else path)


def hreflang(live, pt_path):
    """Marcação que avisa aos buscadores quais páginas são a mesma em outro idioma."""
    es = ALT_ES[pt_path]
    return (f'<link rel="alternate" hreflang="pt-BR" href="{url(live, pt_path)}">\n'
            f'<link rel="alternate" hreflang="es" href="{url(live, es)}">\n'
            f'<link rel="alternate" hreflang="x-default" href="{url(live, pt_path)}">\n')
