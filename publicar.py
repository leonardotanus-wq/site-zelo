#!/usr/bin/env python3
"""Monta o site e confere antes de publicar.
Uso:  python3 publicar.py            -> monta site/ e public_html/ e roda as conferencias
A publicacao acontece quando o commit chega ao ramo main: o servidor puxa o repositorio a cada 30 minutos
e copia public_html/ para o site. Nunca apague arquivos de public_html/ a mao."""
import json, os, re, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__))
PROIBIDO = [r"menos de 1 segundo", r"quem confia", r"\[CONFIRMAR", r"Zelo Protege(?!\w)", r"lorem ipsum", r"mais de 200 centros", r"22 estados"]
def checar_textos():
    erros = []
    for nome in ("artigos_novos.json", "reescritas.json"):
        d = json.load(open(os.path.join(H, nome), encoding="utf-8"))
        itens = d if isinstance(d, list) else [dict(v, slug=k) for k, v in d.items()]
        vistos = set()
        for a in itens:
            txt = " ".join(str(a.get(k, "")) for k in ("titulo", "titulo_curto", "descricao", "html"))
            for p in PROIBIDO:
                if re.search(p, txt, flags=re.I):
                    erros.append(f"{nome}: '{a.get('slug')}' contem texto proibido: {p}")
            if re.search(r"\d+\s?%", re.sub(r"<[^>]+>", " ", a.get("html", ""))):
                erros.append(f"{nome}: '{a.get('slug')}' contem percentual; a Zelo nao usa percentuais de ganho")
            if isinstance(d, list):
                for k in ("data", "cat", "titulo", "slug", "descricao", "html"):
                    if not a.get(k): erros.append(f"{nome}: artigo sem o campo {k}")
                if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", a.get("slug", "")): erros.append(f"slug invalido: {a.get('slug')}")
                if not re.fullmatch(r"\d{2}/\d{2}/\d{4}", a.get("data", "")): erros.append(f"data invalida em {a.get('slug')}")
                if a.get("cat") not in ("ind", "cond", "com", "trans"): erros.append(f"categoria invalida em {a.get('slug')}")
                if len(a.get("descricao", "")) > 160: erros.append(f"descricao com mais de 160 caracteres em {a.get('slug')}")
                if a.get("slug") in vistos: erros.append(f"slug repetido: {a.get('slug')}")
                vistos.add(a.get("slug"))
    return erros
def main():
    erros = checar_textos()
    if erros:
        print("NAO PUBLICAR:\n- " + "\n- ".join(erros)); sys.exit(1)
    for s in ("build.py", "postprocess.py"):
        r = subprocess.run([sys.executable, os.path.join(H, s)], capture_output=True, text=True)
        print(r.stdout.strip()[-200:])
        if r.returncode: print(r.stderr[-1500:]); sys.exit(1)
    pub = os.path.join(H, "public_html")
    n = sum(f.endswith(".html") for _, _, fs in os.walk(pub) for f in fs)
    for a in json.load(open(os.path.join(H, "artigos_novos.json"), encoding="utf-8")):
        p = os.path.join(pub, a["slug"], "index.html")
        assert os.path.exists(p), "pagina do artigo nao foi gerada: " + a["slug"]
        assert a["slug"] + "/" in open(os.path.join(pub, "blog.html"), encoding="utf-8").read(), "artigo fora da lista do blog"
        assert a["slug"] + "/" in open(os.path.join(pub, "sitemap.xml"), encoding="utf-8").read(), "artigo fora do sitemap"
    assert n >= 54, "paginas a menos do que o esperado"
    # versao em espanhol: as mesmas regras de texto valem para public_html/es/
    es = [os.path.join(r, f) for r, _, fs in os.walk(os.path.join(pub, "es")) for f in fs if f.endswith(".html")]
    assert len(es) >= 7, "paginas em espanhol a menos do que o esperado"
    sm = open(os.path.join(pub, "sitemap.xml"), encoding="utf-8").read()
    for p in es:
        t = open(p, encoding="utf-8").read()
        txt = re.sub(r"<script.*?</script>|<[^>]+>", " ", t, flags=re.S)
        for ruim in (r"menos de 1 segundo", r"qui[eé]n(es)? conf[ií]a", r"\[CONFIRMAR", r"Zelo Protege(?!\w)", r"R\$", r"\breales\b"):
            assert not re.search(ruim, txt, flags=re.I), f"texto proibido em {p}: {ruim}"
        assert '<html lang="es"' in t and 'hreflang="pt-BR"' in t and 'hreflang="es"' in t, "pagina em espanhol sem idioma ou hreflang: " + p
        rel = os.path.relpath(p, pub).replace(os.sep, "/")
        assert ("https://zeloprotege.com/" + (rel[:-len("index.html")] if rel.endswith("index.html") else rel)) in sm, "pagina em espanhol fora do sitemap: " + rel
    print(f"OK: {n} paginas em public_html/. Faca o commit e o push para o ramo main.")
if __name__ == "__main__":
    main()
