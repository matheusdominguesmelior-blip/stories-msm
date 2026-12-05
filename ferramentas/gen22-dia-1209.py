# Stories 2026-12-09 (5), padrao 05/12: foto como fundo ou fundo preto e so texto
d=__file__.replace('gen22-dia-1209.py','')
exec(open(d+'gen18-dia-1207.py').read().split('A=page')[0])
exec('def foto('+open(d+'gen20-extras-1205-1208.py').read().split('def foto(')[1].split('A=foto')[0])
def texto(titulo,apoio,tam=124):
    return page('body{background:#000}.cta{background:none}h1,p{left:0;width:1080px;text-align:center}',
    f'<h1 style="top:600px;font-size:{tam}px;line-height:1.1">{titulo}</h1><p style="top:1160px;font-size:46px;line-height:1.45">{apoio}</p>')
itens=(foto('casa-moderna-piscina.jpg','48% 50%','Já tem a<br>casa <em>própria?</em>','Qual é o próximo passo<br>do teu patrimônio?'),
 texto('Teu trabalho<br>roda sobre<br><em>quatro rodas?</em>','Planeja a troca do veículo<br>antes de ela virar urgência.',116),
 foto('cafe-melior-vertical.jpg','50% 50%','Quanto <em>sobra</em><br>no teu mês?','Anota o que entra e o que sai<br>antes de escolher a parcela.'),
 foto('casa-noite-varanda.jpg','70% 50%','Pra quem é<br>o teu <em>plano?</em>','Pra ti, pro casal, pra família:<br>começa sabendo o porquê.'),
 texto('Daqui a<br>dez anos,<br><em>onde tu mora?</em>','A resposta ajuda a decidir<br>o que planejar agora.',120))
with sync_playwright() as p:
    br=p.chromium.launch();pg=br.new_page(viewport={'width':1080,'height':1920})
    os.makedirs('../fila/2026-12-09',exist_ok=True)
    for n,h in enumerate(itens,1):
        pg.set_content(h);pg.evaluate('document.fonts.ready')
        Image.open(io.BytesIO(pg.screenshot())).convert('RGB').save(f'../fila/2026-12-09/0{n}.jpg',quality=92)
    br.close()
