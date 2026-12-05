# Stories extras 12:30/19:30 de 05 a 08/12, estilo D
exec(open(__file__.replace('gen20-extras-1205-1208.py','gen18-dia-1207.py')).read().split('A=page')[0])
bar=lambda t:f'<div class=bar style="top:{t}px"></div>'
G='.g{left:0;top:0;width:1080px;height:1130px;background:linear-gradient(rgba(10,31,77,.9),rgba(10,31,77,.35) 34%,rgba(10,31,77,0) 52%,rgba(10,31,77,0) 70%,#0a1f4d)}'
# 05 19:30 - D1
A=page(S+G+'.ph{top:0;left:0;width:1080px;height:1120px;object-fit:cover;object-position:70% 50%}',
f'<img class=ph src="{b("fotos/casa-rural.jpg")}"><div class=g></div>{bar(1045)}<h1 style="top:1090px">Ainda no<br><em>aluguel?</em></h1><p class=s style="top:1350px">Começa a planejar a tua casa<br>com o consórcio de imóvel.</p>')
# 06 12:30 - faixa de foto
B=page(S+'.ph{top:945px;left:0;width:1080px;height:485px;object-fit:cover;object-position:60% 50%;-webkit-mask-image:linear-gradient(transparent,#000 18%,#000 84%,transparent)}',
f'{bar(470)}<h1 style="top:525px;font-size:128px">Pensando em<br>trocar de<br><em>carro?</em></h1><img class=ph src="{b("fotos/casa-carro-trator.jpg")}"><p class=s style="top:1415px;font-size:44px">Coloca a troca no teu plano.</p>')
# 07 19:30 - tipografico centralizado
C=page('h1,p{left:0;width:1080px;text-align:center}.k{left:480px;width:120px;height:10px;background:#d5101f;top:1130px}',
'<h1 style="top:560px;font-size:138px;line-height:1.1">Já<br>conversaram<br><em>em casa?</em></h1><div class=k></div><p style="top:1210px;font-size:46px;line-height:1.45;color:#c9d3ee">Plano de imóvel ou veículo<br>fica melhor decidido junto.</p>')
# 08 12:30 - apresentacao com objeto
D=page(S+'.ph{top:990px;left:96px;width:888px;height:430px;object-fit:cover;border-radius:24px}',
f'{bar(500)}<h1 style="top:550px">Prazer,<br>sou o <em>Matheus.</em></h1><p class=s style="top:820px;font-size:46px">Trabalho com consórcio na Melior<br>Investimentos, em Pelotas.</p><img class=ph src="{b("fotos/chaves.jpg")}">')
with sync_playwright() as p:
    br=p.chromium.launch();pg=br.new_page(viewport={'width':1080,'height':1920})
    for f,h in (('2026-12-05/04',A),('2026-12-06/04',B),('2026-12-07/04',C),('2026-12-08/04',D)):
        pg.set_content(h);pg.evaluate('document.fonts.ready')
        Image.open(io.BytesIO(pg.screenshot())).convert('RGB').save(f'../fila/{f}.jpg',quality=92)
    br.close()
