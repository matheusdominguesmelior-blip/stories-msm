# Stories extras 12:30/19:30 de 05 a 08/12. Padrao (05/12): foto como fundo; sem foto = fundo preto e so texto
exec(open(__file__.replace('gen20-extras-1205-1208.py','gen18-dia-1207.py')).read().split('A=page')[0])
def foto(f,pos,titulo,apoio):
    return page(f'''.ph{{left:0;top:0;width:1080px;height:1920px;object-fit:cover;object-position:{pos}}}.g{{left:0;top:0;width:1080px;height:1920px;background:linear-gradient(rgba(0,0,0,.72),rgba(0,0,0,.5) 36%,rgba(0,0,0,0) 52%,rgba(0,0,0,0) 68%,rgba(0,0,0,.6))}}
h1,p,.at{{text-shadow:0 3px 18px rgba(0,0,0,.8)}}h1,p{{left:0;width:1080px;text-align:center}}''',
    f'<img class=ph src="{b("fotos/"+f)}"><div class=g></div><h1 style="top:460px;font-size:112px">{titulo}</h1><p style="top:{760}px;font-size:44px;line-height:1.4;font-weight:600">{apoio}</p>')
A=foto('casa-moderna-piscina.jpg','60% 50%','Ainda no<br><em>aluguel?</em>','Começa a planejar a tua casa<br>com o consórcio de imóvel.')
B=foto('casa-carro-trator.jpg','43% 50%','Pensando em<br>trocar de <em>carro?</em>','Coloca a troca no teu plano.')
C=page('body{background:#000}.cta{background:none}h1,p{left:0;width:1080px;text-align:center}',
'<h1 style="top:620px;font-size:138px;line-height:1.1">Já<br>conversaram<br><em>em casa?</em></h1><p style="top:1180px;font-size:46px;line-height:1.45">Plano de imóvel ou veículo<br>fica melhor decidido junto.</p>')
D=foto('cafe-melior-vertical.jpg','50% 50%','Prazer,<br>sou o <em>Matheus.</em>','Consórcio na Melior Investimentos,<br>em Pelotas.')
with sync_playwright() as p:
    br=p.chromium.launch();pg=br.new_page(viewport={'width':1080,'height':1920})
    for f,h in (('2026-12-05/04',A),('2026-12-06/04',B),('2026-12-07/04',C),('2026-12-08/04',D)):
        pg.set_content(h);pg.evaluate('document.fonts.ready')
        Image.open(io.BytesIO(pg.screenshot())).convert('RGB').save(f'../fila/{f}.jpg',quality=92)
    br.close()
