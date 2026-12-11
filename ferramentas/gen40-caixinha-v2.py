# Avulso (11/12), 2a rodada: fundos para a caixinha de perguntas (meio livre, publicacao manual, fora do fila.json).
import base64,io,os
from playwright.sync_api import sync_playwright
from PIL import Image
os.chdir(os.path.dirname(os.path.abspath(__file__)))
out='../fila/avulsos/caixinha-perguntas'
b=lambda f:f'data:image/{"png" if f.endswith("png") else "jpeg"};base64,'+base64.b64encode(open(f,'rb').read()).decode()
LB,LA=b('logo-melior.png'),b('logo-melior-azul.png')
SERIF='"Noto Serif CJK SC",serif'
CSS='''*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;position:relative;font-family:Inter,sans-serif;color:#fff}
div,img,h1,p{position:absolute}em{font-style:normal}.ph{left:0;top:0;width:1080px;height:1920px;object-fit:cover}.g{left:0;top:0;width:1080px;height:1920px}
.logo{width:150px;left:96px;top:250px}.at{right:96px;top:305px;font-size:30px;font-weight:600;letter-spacing:.04em}
h1{left:96px;width:888px;line-height:1.05}
.cta{left:96px;width:888px;top:1510px;height:150px;border-radius:24px;display:flex;align-items:center;justify-content:center;gap:28px;font-size:36px}.cta b{font-size:48px}'''
def page(css,body,logo=LB): return f'<html><meta charset="utf-8"><style>{CSS}{css}</style><body>{body}<img class=logo src="{logo}"><div class=at>@msm.domingues</div><div class=cta>WhatsApp<b>(53) 99945-8225</b></div></body></html>'
foto=lambda f,pos:f'<img class=ph src="{b("fotos/banco/"+f)}" style="object-position:{pos}">'
itens={
 'casa':page('body{background:#0a1f4d}h1{top:460px;font-size:124px;font-weight:900;letter-spacing:-4px;text-shadow:0 3px 18px rgba(0,0,0,.7)}em{color:#ff3b47}.g{background:linear-gradient(rgba(10,31,77,.94),rgba(10,31,77,.8) 36%,rgba(10,31,77,0) 52%,rgba(10,31,77,0) 66%,rgba(10,31,77,.85))}.at{text-shadow:0 2px 12px rgba(0,0,0,.7)}.cta{background:#d5101f}',
   foto('imoveis/casa-moderna-sobrado-03.jpg','50% 100%')+'<div class=g></div><h1>Me pergunta<br>sobre<br><em>consórcio</em></h1>'),
 'creme':page('body{background:#F4EEE1;color:#0B1240}h1{top:520px;text-align:center;font-family:'+SERIF+';font-weight:700;font-size:112px}em{color:#A8820C}.l{left:480px;top:910px;width:120px;height:4px;background:#A8820C}.cta{background:#0B1240;color:#F4EEE1}',
   '<h1>Ficou alguma<br>dúvida sobre<br><em>consórcio?</em></h1><div class=l></div>',LA),
 'dourado':page('body{background:#070b24}h1{top:470px;font-family:'+SERIF+';font-weight:700;font-size:108px;color:#e9ebfb;text-shadow:0 3px 18px rgba(0,0,0,.7)}em{color:#E8C547}.g{background:linear-gradient(rgba(7,11,36,.93),rgba(7,11,36,.8) 38%,rgba(7,11,36,.45) 60%,rgba(7,11,36,.9))}.cta{background:#E8C547;color:#070b24;font-weight:700}',
   foto('veiculos/carro-branco-movimento-03.jpg','50% 50%')+'<div class=g></div><h1>Pergunta o que<br>tu quiser sobre<br><em>consórcio</em></h1>'),
}
with sync_playwright() as p:
    br=p.chromium.launch();pg=br.new_page(viewport={'width':1080,'height':1920})
    for n,h in itens.items():
        pg.set_content(h);pg.evaluate('document.fonts.ready');pg.wait_for_timeout(300)
        Image.open(io.BytesIO(pg.screenshot())).convert('RGB').save(f'{out}/{n}.jpg',quality=92)
    br.close()
