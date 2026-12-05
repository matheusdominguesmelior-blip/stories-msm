# Stories 2026-12-07, estilo D: D1 (seguro prestamista), cartao sobre foto (carta de credito), D5 (cafe)
import base64,io,os
from playwright.sync_api import sync_playwright
from PIL import Image
os.chdir(os.path.dirname(os.path.abspath(__file__)))
exec(open('gen11-modelos-D.py').read().split('# D1:')[0].split('os.chdir(os.path.dirname(os.path.abspath(__file__)))')[1])
def num(n,top): return f'<div class=bar style="top:{top}px"></div><p style="left:240px;top:{top-14}px;font-size:30px;font-weight:700;letter-spacing:.12em;color:#c9d3ee">{n} / 3</p>'
S='.s{left:96px;width:888px;font-size:40px;line-height:1.4;color:#c9d3ee}'
A=page(S+'''.ph{top:0;left:0;width:1080px;height:1060px;object-fit:cover;object-position:62% 50%}.g{left:0;top:0;width:1080px;height:1070px;background:linear-gradient(rgba(10,31,77,.9),rgba(10,31,77,.35) 34%,rgba(10,31,77,0) 52%,rgba(10,31,77,0) 72%,#0a1f4d)}''',
f'<img class=ph src="{b("fotos/casa-moderna-piscina.jpg")}"><div class=g></div>{num(1,995)}<h1 style="top:1030px">E se vier um<br><em>imprevisto?</em></h1><p class=s style="top:1290px;font-size:44px;color:#fff;font-weight:700">O consórcio conta com<br>seguro prestamista.</p><p class=s style="top:1424px;font-size:36px">Proteção para o teu plano e a tua família.</p>')
B=page(S+'''.ph{top:870px;left:0;width:1080px;height:600px;object-fit:cover;object-position:76% 50%;-webkit-mask-image:linear-gradient(#000 80%,transparent)}
.g{left:0;top:868px;width:1080px;height:300px;background:linear-gradient(#0a1f4d,rgba(10,31,77,0))}
.c{left:96px;width:888px;top:1215px;height:230px;background:#fff;color:#0a1f4d;border-radius:24px;border-left:16px solid #d5101f;padding:48px 48px;font-size:46px;font-weight:800;line-height:1.35;letter-spacing:-1px}''',
f'<img class=ph src="{b("fotos/casa-noite-varanda.jpg")}"><div class=g></div>{num(2,470)}<h1 style="top:525px">Carta de crédito:<br><em>o que é?</em></h1><p class=s style="top:790px;z-index:2">O nome aparece muito. A ideia é simples.</p><div class=c>É o valor que tu usa para<br>comprar o bem que planejou.</div>')
C=page('''.ph{left:0;top:0;width:1080px;height:1920px}.g{left:0;top:0;width:1080px;height:1920px;background:linear-gradient(rgba(0,0,0,.65),rgba(0,0,0,.4) 40%,rgba(0,0,0,0) 52%,rgba(0,0,0,0) 72%,rgba(0,0,0,.5))}
h1,p,.at{text-shadow:0 3px 18px rgba(0,0,0,.75)}h1{left:0;width:1080px;text-align:center}p{left:0;width:1080px;text-align:center}''',
f'''<img class=ph src="{b("fotos/cafe-melior-vertical.jpg")}"><div class=g></div>
<h1 style="top:430px;font-size:138px;line-height:1.04">Bora tomar<br>um <em>café?</em></h1><p style="top:748px;font-size:46px;font-weight:600">Traz tua dúvida sobre consórcio.</p>''')
with sync_playwright() as p:
    br=p.chromium.launch();pg=br.new_page(viewport={'width':1080,'height':1920})
    os.makedirs('../fila/2026-12-07',exist_ok=True)
    for n,h in enumerate((A,B,C),1):
        pg.set_content(h);pg.evaluate('document.fonts.ready')
        Image.open(io.BytesIO(pg.screenshot())).convert('RGB').save(f'../fila/2026-12-07/0{n}.jpg',quality=92)
    br.close()
