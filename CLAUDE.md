# Site da Zelo Equipamentos (zeloprotege.com)

Site estático gerado por Python. Este repositório é a fonte do site: o servidor (HostGator) puxa o ramo `main`
a cada 30 minutos e copia `public_html/` para o site. **O que chega ao `main` vai ao ar.**

## Estrutura
- `build.py` + `data.py` + `data_extra.py`: geram as páginas em `site/`.
- `site/assets/`: CSS, JS, imagens e vídeos (fonte e saída ao mesmo tempo).
- `postprocess.py`: copia `site/` para `public_html/` e acrescenta Tag Manager, canonical, Open Graph, `sitemap.xml` e `robots.txt`.
- `public_html/`: o que é publicado. Não edite à mão; é gerado.
- `data_posts.json`: os 23 artigos antigos (vindos do WordPress).
- `artigos_novos.json`: artigos novos do blog (lista). `reescritas.json`: novas versões de artigos antigos.
- `publicar.py`: confere os textos, monta tudo e valida. Use sempre este comando.
- `build_investidor.py` e `build_distribuidor.py`: geram `extras/investidor` e `extras/distribuidor` (subdomínios; NÃO são publicados por este repositório).

## Publicar um artigo novo
1. Acrescente um item em `artigos_novos.json`:
   `{"data": "dd/mm/aaaa", "cat": "ind|cond|com|trans", "titulo": "...", "titulo_curto": "até 58 caracteres", "slug": "sem-acentos", "descricao": "até 155 caracteres", "html": "<p>...</p><h2>...</h2>..."}`
   O `html` é só o corpo: parágrafos, `h2`/`h3`, listas, tabelas e links. Sem `h1`, sem `div`, sem estilos. Links internos com endereço completo (`https://zeloprotege.com/produtos/smart-gate.html`).
2. Rode `python3 publicar.py`. Se ele disser "NAO PUBLICAR", corrija ou não publique.
3. Confira a página gerada em `public_html/<slug>/index.html`.
4. `git add -A && git commit -m "Blog: <título>" && git push origin main`.
5. Em até 30 minutos a página está em `https://zeloprotege.com/<slug>/`.

## Reescrever um artigo antigo
Acrescente em `reescritas.json`: `"<slug existente>": {"titulo", "titulo_curto", "descricao", "html", "modificado": "aaaa-mm-dd"}`. O endereço não muda. Depois, passos 2 a 5.

## Regras de texto da Zelo (valem para tudo que vai ao ar)
- A Zelo é fabricante ("montadora" só quando o assunto é capacidade de produção). Nome: Zelo Equipamentos. Instagram: @zeloprotege.
- Zelo Smart Gate: abre e fecha em "aproximadamente 1 segundo". Nunca "menos de 1 segundo".
- Sem percentuais de ganho, sem preço, sem números que não estejam no site. Números atuais: mais de 400 centros de serviços e revendas, presença em todos os estados (26 estados e o Distrito Federal), mais de 5 milhões de usuários, fundada em 2008, fabricando desde 2014.
- Nunca a expressão "quem confia". Clientes citados pelo nome e pelo segmento, só os que estão no site.
- Smart Fold: "tecnologia exclusiva Zelo" (sem patente). Tela do Zelo Combate: de aço trançada, fechada.
- Tom técnico e confiável, junto com sofisticado e inspiracional. Sem emojis.
- Nada com a marcação [CONFIRMAR] vai ao ar.

## Versão em espanhol (`/es/`)
- `build_es.py` gera `site/es/`: início, catálogo, quatro produtos (Zelo Smart Gate, Puertas Rápidas Industriales, Puerta Rápida BRT, Zelo Mobi) e contato. É chamado pelo `build.py`; não rode sozinho.
- Os textos em espanhol ficam no próprio `build_es.py` (dicionário `ES`) e são traduções das páginas em português. Mudou um dado do produto em `data.py`? Mude também em `build_es.py`. Fotos, vídeos, cores e PDFs vêm de `data.py`.
- `idiomas.py` (`ALT_ES`) liga cada página em português à sua versão em espanhol. É dele que saem o `hreflang` e o destino do botão "Español" / "Português". Página nova em espanhol: acrescente o par ali.
- As regras de texto da Zelo valem igual: "aproximadamente 1 segundo", sem preço (a seção de investimento não existe em espanhol), sem percentuais de ganho. O `publicar.py` confere `public_html/es/`.
- O site nunca redireciona pelo idioma nem pelo IP: só mostra uma faixa sugerindo a outra versão quando o navegador está em espanhol (ou em português, nas páginas em espanhol).
- Blog, páginas de cidade, projetos e os demais produtos continuam só em português.

## Cuidados
- Nunca apague nem renomeie páginas existentes (os endereços estão no Google).
- Não mexa em `.htaccess`: ele fica só no servidor.
- Imagens novas vão em `site/assets/img/`; fotos reais apenas, sem IA.

## Modelo 3D do Smart Gate
- `site/produtos/smart-gate-3d/`: visualizador 3D e realidade aumentada, página única com a sua pasta `assets/`. Não é gerada pelo `build.py`; edite direto. Não recebe Tag Manager, porque também abre dentro da página do produto (`?embed`).
- A seção "Modelo 3D" de `produtos/smart-gate.html` vem do campo `m3d` em `data.py`. Ao trocar um arquivo de `assets/`, aumente o `?v=` no `index.html` dela.
- `public_html/previas/smart-gate-ra/` só redireciona para esse endereço.

## IA para câmeras
- `ia_cameras.html`: corpo da página `produtos/ia-para-cameras.html` (o `build.py` põe cabeçalho e rodapé). Edite ali. O cartão do catálogo, o rodapé e o formulário vêm de `IA`, em `build.py`.
- `site/produtos/ia-para-cameras/assets/`: vídeos e capas (animações 3D ilustrativas). `site/produtos/ia-para-cameras/demo/`: a demonstração que abre dentro da página; não recebe Tag Manager nem entra no sitemap. Ao trocar um arquivo, aumente o `?v=` (o endereço do quadro da demonstração, em `ia_cameras.html`, também tem o seu). Teste no motor do Safari (WebKit), além do Chrome.
- A IA é um extra para vender a Porta Rápida BRT: a seção na página da porta vem do campo `ia` do produto, em `data.py`, e a página da IA leva para a porta. Mantenha "conceito em desenvolvimento" e "opcional" enquanto não houver instalação real.
- O teste ao vivo é só sorriso, dedos e regras escritas (`?modo=regras`). O modo de análise da pista (`?modo=brt`) fica fora do site: ninguém consegue simular uma pista no computador ou no celular.
- `public_html/previas/ia-para-cameras/` e `previas/zelo-visao/` só redirecionam para a página oficial.

## Fila de mídia das redes sociais
- `public_html/assets/fila/`: fotos e vídeos reais aguardando publicação no perfil do Google e no YouTube. É a única pasta de `public_html/` que não é gerada: o `postprocess.py` a preserva. Fica pública em `https://zeloprotege.com/assets/fila/<arquivo>` (fora do Google pelo `robots.txt`), que é o endereço usado pelo Metricool.
- `filas/google.csv` e `filas/youtube.csv`: a ordem da fila e o registro do que já foi publicado. As rotinas agendadas atualizam a coluna `situacao` e fazem o commit.
- Para acrescentar material: coloque o arquivo em `public_html/assets/fila/` (nome sem acentos nem espaços; vídeo em MP4) e acrescente uma linha no fim do CSV com `situacao` "na fila". Vídeo para o Google: até 30 segundos.
- Não apague arquivos da fila depois de publicados.
- Antes de acrescentar um arquivo à fila, rode `python3 filas/ja_existe.py <arquivo>`. Se responder "REPETIDO: public_html/assets/fila/...", o mesmo conteúdo já está na fila com outro nome: não acrescente (registre como "repetido: <arquivo igual>"). Se responder "REPETIDO: site/assets/...", a foto já é usada nas páginas do site: ela pode entrar na fila do Google uma vez, se for foto real e não estiver na lista abaixo.
- Já estão na galeria do Google desde 21/12/2026, vindos de `site/assets/img/` e `site/assets/video/`, e não devem entrar na fila do Google como novos: brt-card.jpg, mkt-real.jpg, caso-vettore.jpg, mobi-hero.jpg, zsg-portaria.jpg, zsg-condominio.jpg, caso-einstein.jpg, mkt-vettore.mp4, mobi-clausura.mp4.
- Ciclo: material novo sai primeiro; quando acaba, repete-se o publicado há mais tempo, que recebe a data nova e volta para o fim.

## Prévias dos sites das revendas
- `public_html/previas/<revenda>/`: prévia do site novo de uma revenda, para ela aprovar. Fica em `https://zeloprotege.com/previas/<revenda>/`. Como a fila, não é gerada: o `postprocess.py` preserva a pasta, não acrescenta Tag Manager nem canonical e deixa fora do `sitemap.xml`.
- Cada prévia é um `index.html` único (as páginas trocam pelo menu) com a sua pasta `assets/`, a faixa "Prévia para aprovação" no topo e `<meta name="robots" content="noindex, nofollow">`. Nunca tire essa meta: a prévia não pode aparecer no Google.
- Depois que a revenda aprovar e publicar o site dela, apague a pasta da prévia.
- As revendas são empresas independentes da Zelo: a Zelo não aparece no rodapé nem em elementos que se repetem em todas as páginas do site da revenda, só nas partes que tratam do Zelo Smart Gate.
