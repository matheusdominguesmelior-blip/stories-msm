# Stories 2026-12-10 (5), padrao 05/12: foto como fundo ou fundo preto e so texto
d=__file__.replace('gen23-dia-1210.py','')
exec(open(d+'gen18-dia-1207.py').read().split('A=page')[0])
exec('def foto('+open(d+'gen20-extras-1205-1208.py').read().split('def foto(')[1].split('A=foto')[0])
def texto(titulo,apoio,tam=124):
    return page('body{background:#000}.cta{background:none}h1,p{left:0;width:1080px;text-align:center}',
    f'<h1 style="top:600px;font-size:{tam}px;line-height:1.1">{titulo}</h1><p style="top:1160px;font-size:46px;line-height:1.45">{apoio}</p>')
itens=(foto('chaves.jpg','74% 50%','Só compras<br><em>à vista?</em>','Dá para conquistar o bem<br>sem esvaziar a tua reserva.'),
 texto('Começa pagando<br><em>meia parcela</em>','Carta de R$ 100 mil de imóvel, 180 meses:<br>R$ 341,50 por mês no início do plano.<br>A parcela cheia é R$ 683.',112),
 foto('casa-carro-trator.jpg','82% 50%','Frota, máquina<br>ou <em>imóvel?</em>','Caminhão, ônibus, linha amarela<br>ou sala comercial da tua empresa.'),
 texto('Pressa é<br><em>vontade</em><br>ou necessidade?','Se for necessidade, compensa<br>pagar juros pela pressa?',124),
 foto('casa-rural.jpg','62% 50%','Guardar todo mês<br>vira <em>hábito</em>','A parcela mensal ajuda a manter<br>o compromisso com o teu plano.'))
with sync_playwright() as p:
    br=p.chromium.launch();pg=br.new_page(viewport={'width':1080,'height':1920})
    os.makedirs('../fila/2026-12-10',exist_ok=True)
    for n,h in enumerate(itens,1):
        pg.set_content(h);pg.evaluate('document.fonts.ready')
        Image.open(io.BytesIO(pg.screenshot())).convert('RGB').save(f'../fila/2026-12-10/0{n}.jpg',quality=92)
    br.close()
