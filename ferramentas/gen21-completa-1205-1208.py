# Completa 12:30/19:30 de 05 a 08/12: foto como fundo ou fundo preto
src=open(__file__.replace('gen21-completa-1205-1208.py','gen20-extras-1205-1208.py')).read()
g20=__file__.replace('gen21-completa-1205-1208.py','gen20-extras-1205-1208.py')
exec(open(g20.replace('gen20-extras-1205-1208.py','gen18-dia-1207.py')).read().split('A=page')[0])
exec('def foto('+src.split('def foto(')[1].split('A=foto')[0])
def texto(titulo,apoio):
    return page('body{background:#000}.cta{background:none}h1,p{left:0;width:1080px;text-align:center}',
    f'<h1 style="top:640px;font-size:132px;line-height:1.1">{titulo}</h1><p style="top:1180px;font-size:46px;line-height:1.45">{apoio}</p>')
itens=(('2026-12-05/05',foto('casa-rural.jpg','72% 50%','Não tem o<br>valor <em>todo?</em>','Divide a conquista em parcelas,<br>com um plano.')),
 ('2026-12-06/05',texto('Semana<br>nova,<br><em>passo novo.</em>','Qual é o próximo objetivo<br>que tu vai tirar do papel?')),
 ('2026-12-07/05',foto('casa-moderna-piscina.jpg','35% 50%','Sonho sem plano<br>fica pra <em>depois.</em>','Escolhe o objetivo<br>e dá o primeiro passo.')),
 ('2026-12-08/05',foto('cafe-melior-vertical.jpg','50% 50%','E o teu<br><em>13º?</em>','Antes de gastar, pensa também<br>nos teus planos de longo prazo.')))
with sync_playwright() as p:
    br=p.chromium.launch();pg=br.new_page(viewport={'width':1080,'height':1920})
    for f,h in itens:
        pg.set_content(h);pg.evaluate('document.fonts.ready')
        Image.open(io.BytesIO(pg.screenshot())).convert('RGB').save(f'../fila/{f}.jpg',quality=92)
    br.close()
