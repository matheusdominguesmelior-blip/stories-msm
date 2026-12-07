# Stories 2026-12-11 (5), padrao 05/12: foto como fundo ou fundo preto e so texto
d=__file__.replace('gen24-dia-1211.py','')
exec(open(d+'gen18-dia-1207.py').read().split('A=page')[0])
exec('def foto('+open(d+'gen20-extras-1205-1208.py').read().split('def foto(')[1].split('A=foto')[0])
def texto(titulo,apoio,tam=124):
    return page('body{background:#000}.cta{background:none}h1,p{left:0;width:1080px;text-align:center}',
    f'<h1 style="top:600px;font-size:{tam}px;line-height:1.1">{titulo}</h1><p style="top:1160px;font-size:46px;line-height:1.45">{apoio}</p>')
itens=(foto('casa-rural.jpg','62% 50%','Começa pelo<br><em>terreno?</em>','Terreno também entra no consórcio<br>de imóvel. Depois vem a obra.'),
 texto('E se for veículo,<br>não precisa ser<br><em>zero km</em>','Entram no consórcio veículos leves<br>com até 10 anos de uso.<br>Caminhões e ônibus, até 15 anos.',112),
 texto('A parcela vence<br>todo <em>dia 10</em>','Põe no calendário e organiza<br>o teu mês com antecedência.',118),
 foto('casa-noite-varanda.jpg','74% 50%','Prazo longo<br><em>assusta?</em>','Prazo maior, parcela menor.<br>Tu escolhe o grupo que cabe no mês.'),
 foto('casa-moderna-piscina.jpg','60% 50%','Qual <em>crédito</em><br>cabe no plano?','Imóvel: de R$ 100 mil a R$ 1,5 milhão.<br>Tu escolhe o valor do teu plano.'))
with sync_playwright() as p:
    br=p.chromium.launch();pg=br.new_page(viewport={'width':1080,'height':1920})
    os.makedirs('../fila/2026-12-11',exist_ok=True)
    for n,h in enumerate(itens,1):
        pg.set_content(h);pg.evaluate('document.fonts.ready')
        Image.open(io.BytesIO(pg.screenshot())).convert('RGB').save(f'../fila/2026-12-11/0{n}.jpg',quality=92)
    br.close()
