# Gera public_html/ a partir de site/ (GTM, canonical, og, sitemap, robots). Rode depois do build.py.
import os,re,shutil,datetime
os.chdir(os.path.dirname(os.path.abspath(__file__)))
B='https://zeloprotege.com/'
# a fila de midia das redes (public_html/assets/fila) nao e gerada: guarda e devolve
# as previas dos sites das revendas (public_html/previas) tambem nao sao geradas: sao guardadas do mesmo jeito,
# ficam fora do sitemap e nao recebem Tag Manager nem canonical (cada previa leva a sua propria meta noindex)
_guardar=[('public_html/assets/fila','.fila_tmp'),('public_html/previas','.previas_tmp')]
for _d,_tmp in _guardar:
    if os.path.isdir(_d):
        shutil.rmtree(_tmp,ignore_errors=True); shutil.move(_d,_tmp)
shutil.rmtree('public_html',ignore_errors=True); shutil.copytree('site','public_html')
for _d,_tmp in _guardar:
    if os.path.isdir(_tmp): shutil.move(_tmp,_d)
GTM_H="""<!-- Google Tag Manager -->
<script>(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':new Date().getTime(),event:'gtm.js'});var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);})(window,document,'script','dataLayer','GTM-M7WF3MT');</script>
<!-- End Google Tag Manager -->
"""
GTM_B='<!-- Google Tag Manager (noscript) -->\n<noscript><iframe src="https://www.googletagmanager.com/ns.html?id=GTM-M7WF3MT" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>\n'
urls=[]
for r,_,fs in os.walk('public_html'):
    for f in fs:
        if not f.endswith('.html'): continue
        p=os.path.join(r,f); rel=os.path.relpath(p,'public_html').replace(os.sep,'/')
        if rel.startswith('previas/'): continue
        if rel=='produtos/ia-para-cameras/demo/index.html': continue  # abre dentro da pagina do produto: sem Tag Manager, fora do sitemap, com a sua propria noindex
        s=open(p,encoding='utf-8').read()
        url=B if rel=='index.html' else (B+rel[:-len('index.html')] if rel.endswith('/index.html') else B+rel)
        mo=re.search(r'<!--og:(.*?)-->',s); ogimg=(mo.group(1) if mo and mo.group(1) else B+'assets/img/zsg-condominio.jpg')
        t=re.search(r'<title>(.*?)</title>',s).group(1); d=re.search(r'<meta name="description" content="(.*?)">',s).group(1)
        extra=f'<meta name="p:domain_verify" content="04d4a8a92d98b9a2e1ccda8f90d16ed5"/>\n<link rel="canonical" href="{url}">\n<meta property="og:type" content="website">\n<meta property="og:site_name" content="Zelo Equipamentos">\n<meta property="og:title" content="{t}">\n<meta property="og:description" content="{d}">\n<meta property="og:url" content="{url}">\n<meta property="og:image" content="{ogimg}">\n'
        if rel in ('busca.html','404.html'): extra='<meta name="robots" content="noindex">\n'+extra
        assert s.count('<meta charset="utf-8">')==1 and s.count('<body>')==1
        s=s.replace('</head>',extra+'</head>',1)
        if not rel.endswith('-3d/index.html'):  # o modelo 3D tambem abre dentro da pagina do produto: sem Tag Manager, para nao contar a visita em dobro
            s=s.replace('<meta charset="utf-8">\n','<meta charset="utf-8">\n'+GTM_H,1).replace('<body>\n','<body>\n'+GTM_B,1)
        open(p,'w',encoding='utf-8').write(s)
        if rel not in ('busca.html','404.html'): urls.append(url)
order=lambda u:(u!=B, u.count('/'), u)
today=datetime.date.today().isoformat()
open('public_html/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{u}</loc><lastmod>{today}</lastmod></url>\n' for u in sorted(urls,key=order))+'</urlset>\n')
open('public_html/robots.txt','w').write('User-agent: *\nDisallow: /wp-admin/\nAllow: /wp-admin/admin-ajax.php\nDisallow: /busca.html\nDisallow: /assets/fila/\n\nSitemap: https://zeloprotege.com/sitemap.xml\n')
print(len(urls),'urls')
