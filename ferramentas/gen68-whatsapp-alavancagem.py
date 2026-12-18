# Imagem avulsa para WhatsApp (1080x1920): investimento e alavancagem patrimonial e financeira. Estilo D, duas fotos do banco (mesmo layout do casa-ou-carro).
import base64,io,os
from playwright.sync_api import sync_playwright
from PIL import Image
d=os.path.dirname(os.path.abspath(__file__))+'/'
b=lambda f:f'data:image/{"png" if f.endswith("png") else "jpeg"};base64,'+base64.b64encode(open(d+f,'rb').read()).decode()
H=f'''<html><meta charset="utf-8"><style>*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;overflow:hidden;position:relative;font-family:Inter,sans-serif;color:#fff;background:#0a1f4d}}
div,img,h1{{position:absolute}}.a{{left:0;top:0;width:1080px;height:1010px;object-fit:cover;object-position:50% 40%}}.c{{left:0;top:910px;width:1080px;height:1010px;object-fit:cover;object-position:50% 50%}}
.g{{left:0;top:0;width:1080px;height:1920px;background:linear-gradient(rgba(10,31,77,.55),rgba(10,31,77,0) 20%,rgba(10,31,77,0) 28%,rgba(10,31,77,.9) 43%,rgba(10,31,77,.9) 53%,rgba(10,31,77,0) 63%,rgba(10,31,77,0) 80%,rgba(10,31,77,.85))}}
.logo{{width:150px;left:96px;top:120px}}.at{{right:96px;top:175px;font-size:30px;font-weight:600;letter-spacing:.04em;text-shadow:0 2px 12px rgba(0,0,0,.7)}}
h1{{left:96px;width:888px;top:780px;font-size:92px;white-space:nowrap;line-height:1.04;font-weight:900;letter-spacing:-3px}}em{{font-style:normal;color:#ff3b47}}
.bar{{left:96px;top:745px;width:120px;height:10px;background:#d5101f}}
.p{{left:96px;width:888px;top:1010px;font-size:42px;line-height:1.4;font-weight:600;color:#e3e9fa}}
.cta{{left:96px;width:888px;top:1650px;height:130px;border-radius:24px;background:#d5101f;display:flex;align-items:center;justify-content:center;gap:28px;font-size:36px}}.cta b{{font-size:48px}}</style><body>
<img class=a src="{b('fotos/banco/imoveis/apartamento-predio-moderno-07.jpg')}"><img class=c src="{b('fotos/banco/comercial/predio-comercial-torre-03.jpg')}"><div class=g></div>
<img class=logo src="{b('logo-melior.png')}"><div class=at>@msm.domingues</div>
<div class=bar></div><h1>Investir e <em>alavancar</em><br>o seu patrimônio</h1>
<div class=p>Consórcio: use a carta de crédito, sem juros, e planeje uma carta após a outra.</div>
<div class=cta>WhatsApp<b>(53) 99945-8225</b></div></body></html>'''
os.makedirs(d+'../fila/avulsos/whatsapp-alavancagem-patrimonial',exist_ok=True)
with sync_playwright() as p:
    br=p.chromium.launch();pg=br.new_page(viewport={'width':1080,'height':1920})
    pg.set_content(H);pg.evaluate('document.fonts.ready')
    Image.open(io.BytesIO(pg.screenshot())).convert('RGB').save(d+'../fila/avulsos/whatsapp-alavancagem-patrimonial/01.jpg',quality=92)
    br.close()
