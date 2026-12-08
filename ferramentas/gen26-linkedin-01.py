# Primeiro post de LinkedIn (1200x1200), estilo D com foto de fundo (banco). Excecao pedida pelo Matheus em 08/12.
import base64,io,os
from playwright.sync_api import sync_playwright
from PIL import Image
d=os.path.dirname(os.path.abspath(__file__))+'/'
b=lambda f:f'data:image/{"png" if f.endswith("png") else "jpeg"};base64,'+base64.b64encode(open(d+f,'rb').read()).decode()
H=f'''<html><meta charset="utf-8"><style>*{{margin:0;box-sizing:border-box}}body{{width:1200px;height:1200px;overflow:hidden;position:relative;font-family:Inter,sans-serif;color:#fff}}
div,img,h1,p{{position:absolute}}.ph{{left:0;top:0;width:1200px;height:1200px;object-fit:cover;object-position:50% 38%}}
.g{{left:0;top:0;width:1200px;height:1200px;background:linear-gradient(rgba(5,15,40,.82),rgba(5,15,40,.55) 42%,rgba(5,15,40,.1) 62%,rgba(5,15,40,.45))}}
.logo{{width:130px;left:96px;top:80px}}.at{{right:96px;top:127px;font-size:30px;font-weight:600;letter-spacing:.04em;text-shadow:0 2px 12px rgba(0,0,0,.7)}}
h1{{left:96px;top:300px;font-weight:900;font-size:112px;line-height:1.06;letter-spacing:-3px;text-shadow:0 3px 18px rgba(0,0,0,.6)}}em{{font-style:normal;color:#ff3b47}}
.p{{left:96px;top:650px;width:1008px;padding:34px 44px;background:rgba(5,15,40,.82);border-left:10px solid #d5101f;border-radius:16px;font-size:44px;line-height:1.35;font-weight:700}}
.cta{{left:96px;width:1008px;top:1000px;height:120px;background:#d5101f;border-radius:24px;display:flex;align-items:center;justify-content:center;gap:28px;font-size:34px}}.cta b{{font-size:46px}}</style><body>
<img class=ph src="{b('fotos/banco/comercial/predio-comercial-vidro-05.jpg')}"><div class=g></div>
<img class=logo src="{b('logo-melior.png')}"><div class=at>@msm.domingues</div>
<h1>Consultório ou<br>escritório <em>próprio?</em></h1>
<div class=p>Compra planejada de imóvel, sem juros.<br>Créditos de R$ 100 mil a R$ 1,5 milhão.</div>
<div class=cta>WhatsApp<b>(53) 99945-8225</b></div></body></html>'''
os.makedirs(d+'../fila/2026-12-08/linkedin',exist_ok=True)
with sync_playwright() as p:
    br=p.chromium.launch();pg=br.new_page(viewport={'width':1200,'height':1200})
    pg.set_content(H);pg.evaluate('document.fonts.ready')
    Image.open(io.BytesIO(pg.screenshot())).convert('RGB').save(d+'../fila/2026-12-08/linkedin/01.jpg',quality=92)
    br.close()
