# Imagem avulsa para WhatsApp (1080x1920): "Casa ou carro nos seus planos?" v2, com a ideia de investir no patrimonio (decisao do Matheus em 15/12).
import base64,io,os
from playwright.sync_api import sync_playwright
from PIL import Image
d=os.path.dirname(os.path.abspath(__file__))+'/'
b=lambda f:f'data:image/{"png" if f.endswith("png") else "jpeg"};base64,'+base64.b64encode(open(d+f,'rb').read()).decode()
H=f'''<html><meta charset="utf-8"><style>*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;overflow:hidden;position:relative;font-family:Inter,sans-serif;color:#fff;background:#0a1f4d}}
div,img,h1{{position:absolute}}.a{{left:0;top:0;width:1080px;height:1010px;object-fit:cover;object-position:50% 70%}}.c{{left:0;top:910px;width:1080px;height:1010px;object-fit:cover;object-position:60% 75%}}
.g{{left:0;top:0;width:1080px;height:1920px;background:linear-gradient(rgba(10,31,77,.55),rgba(10,31,77,0) 20%,rgba(10,31,77,0) 28%,rgba(10,31,77,.9) 43%,rgba(10,31,77,.9) 53%,rgba(10,31,77,0) 63%,rgba(10,31,77,0) 80%,rgba(10,31,77,.85))}}
.logo{{width:150px;left:96px;top:120px}}.at{{right:96px;top:175px;font-size:30px;font-weight:600;letter-spacing:.04em;text-shadow:0 2px 12px rgba(0,0,0,.7)}}
h1{{left:96px;width:888px;top:740px;font-size:100px;white-space:nowrap;line-height:1.04;font-weight:900;letter-spacing:-3px}}em{{font-style:normal;color:#ff3b47}}
.bar{{left:96px;top:700px;width:120px;height:10px;background:#d5101f}}
.p{{left:96px;width:888px;top:1060px;font-size:42px;line-height:1.4;font-weight:600;color:#e3e9fa}}
.cta{{left:96px;width:888px;top:1650px;height:130px;border-radius:24px;background:#d5101f;display:flex;align-items:center;justify-content:center;gap:28px;font-size:36px}}.cta b{{font-size:48px}}</style><body>
<img class=a src="{b('fotos/banco/imoveis/casa-moderna-sobrado-03.jpg')}"><img class=c src="{b('fotos/banco/veiculos/carro-branco-movimento-03.jpg')}"><div class=g></div>
<img class=logo src="{b('logo-melior.png')}"><div class=at>@msm.domingues</div>
<div class=bar></div><h1><em>Casa</em> ou <em>carro</em><br>nos seus planos?<br><span style="font-size:58px;letter-spacing:-1px;color:#ffd9dc">Invista no seu patrimônio.</span></h1>
<div class=p>Consórcio: planeje a conquista, pague mês a mês e construa patrimônio, sem juros.</div>
<div class=cta>WhatsApp<b>(53) 99945-8225</b></div></body></html>'''
with sync_playwright() as p:
    br=p.chromium.launch();pg=br.new_page(viewport={'width':1080,'height':1920})
    pg.set_content(H);pg.evaluate('document.fonts.ready')
    Image.open(io.BytesIO(pg.screenshot())).convert('RGB').save(d+'../fila/avulsos/whatsapp-investimento-patrimonio/01.jpg',quality=92)
    br.close()
