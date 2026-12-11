# Avulso (11/12): fundo para o Matheus colar a caixinha de perguntas do Instagram e publicar manualmente.
# Nao desenha caixinha: so deixa o espaco livre. Fora do fila.json.
import base64,io,os
from playwright.sync_api import sync_playwright
from PIL import Image
os.chdir(os.path.dirname(os.path.abspath(__file__)))
out='../fila/avulsos/caixinha-perguntas';os.makedirs(out,exist_ok=True)
b=lambda f:f'data:image/{"png" if f.endswith("png") else "jpeg"};base64,'+base64.b64encode(open(f,'rb').read()).decode()
L=b('logo-melior.png')
CSS='''*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;position:relative;background:#000;color:#fff;font-family:Inter,sans-serif}
div,img,h1,p{position:absolute}em{font-style:normal;color:#ff3b47}.logo{width:150px;left:96px;top:250px}.at{right:96px;top:305px;font-size:30px;font-weight:600;letter-spacing:.04em;text-shadow:0 2px 12px rgba(0,0,0,.8)}
h1,p{left:0;width:1080px;text-align:center;text-shadow:0 3px 18px rgba(0,0,0,.8)}h1{font-weight:900;letter-spacing:-3px;line-height:1.08}p{font-weight:600}
.w{left:0;width:1080px;text-align:center;font-size:36px;text-shadow:0 2px 12px rgba(0,0,0,.9)}.w b{font-size:44px;margin-left:18px}'''
def page(css,body): return f'<html><meta charset="utf-8"><style>{CSS}{css}</style><body>{body}<img class=logo src="{L}"><div class=at>@msm.domingues</div><div class=w>WhatsApp<b>(53) 99945-8225</b></div></body></html>'
itens={
 'cafe':page('.ph{left:0;top:0;width:1080px;height:1920px}.g{left:0;top:0;width:1080px;height:1920px;background:linear-gradient(rgba(0,0,0,.8),rgba(0,0,0,.65) 32%,rgba(0,0,0,0) 44%,rgba(0,0,0,0) 68%,rgba(0,0,0,.7) 90%)}h1{top:430px;font-size:92px}p{top:652px;font-size:40px}.w{top:1625px}',
   f'<img class=ph src="{b("fotos/cafe-melior-vertical.jpg")}"><div class=g></div><h1>Qual a tua dúvida<br>sobre <em>consórcio?</em></h1><p>Manda na caixinha.</p>'),
 'preto':page('h1{top:500px;font-size:112px}p{top:910px;font-size:44px}.w{top:1580px}',
   '<h1>Qual a tua<br>dúvida sobre<br><em>consórcio?</em></h1><p>Manda na caixinha.</p>'),
}
with sync_playwright() as p:
    br=p.chromium.launch();pg=br.new_page(viewport={'width':1080,'height':1920})
    for n,h in itens.items():
        pg.set_content(h);pg.evaluate('document.fonts.ready');pg.wait_for_timeout(300)
        Image.open(io.BytesIO(pg.screenshot())).convert('RGB').save(f'{out}/{n}.jpg',quality=92)
    br.close()
