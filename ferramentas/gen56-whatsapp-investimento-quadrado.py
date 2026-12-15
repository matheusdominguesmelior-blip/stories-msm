# Imagem avulsa WhatsApp quadrada 1080x1080: "Casa ou carro nos seus planos?" + patrimonio (decisao do Matheus 15/12).
import base64,io,os
from playwright.sync_api import sync_playwright
from PIL import Image
d=os.path.dirname(os.path.abspath(__file__))+'/'
b=lambda f:f'data:image/{"png" if f.endswith("png") else "jpeg"};base64,'+base64.b64encode(open(d+f,'rb').read()).decode()
H=f'''<html><meta charset="utf-8"><style>*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1080px;overflow:hidden;position:relative;font-family:Inter,sans-serif;color:#fff;background:#0a1f4d}}
div,img,h1{{position:absolute}}.a{{left:0;top:0;width:1080px;height:600px;object-fit:cover;object-position:50% 60%}}.c{{left:0;top:480px;width:1080px;height:600px;object-fit:cover;object-position:50% 58%}}
.g{{left:0;top:0;width:1080px;height:1080px;background:linear-gradient(rgba(10,31,77,.5),rgba(10,31,77,0) 18%,rgba(10,31,77,0) 22%,rgba(10,31,77,.92) 42%,rgba(10,31,77,.92) 56%,rgba(10,31,77,0) 72%,rgba(10,31,77,0) 82%,rgba(10,31,77,.85))}}
.logo{{width:110px;left:60px;top:50px}}.at{{right:60px;top:80px;font-size:26px;font-weight:600;text-shadow:0 2px 12px rgba(0,0,0,.7)}}
h1{{left:60px;width:960px;top:300px;font-size:84px;white-space:nowrap;line-height:1.04;font-weight:900;letter-spacing:-3px}}em{{font-style:normal;color:#ff3b47}}
.bar{{left:60px;top:268px;width:100px;height:8px;background:#d5101f}}
.s{{left:60px;top:496px;font-size:46px;font-weight:800;letter-spacing:-1px;color:#ffd9dc}}
.p{{left:60px;width:960px;top:564px;font-size:30px;font-weight:600;color:#e3e9fa}}
.cta{{left:60px;width:960px;top:930px;height:96px;border-radius:20px;background:#d5101f;display:flex;align-items:center;justify-content:center;gap:24px;font-size:30px}}.cta b{{font-size:42px}}</style><body>
<img class=a src="{b('fotos/banco/imoveis/casa-moderna-sobrado-03.jpg')}"><img class=c src="{b('fotos/banco/veiculos/carro-estrada-terra-05.jpg')}"><div class=g></div>
<img class=logo src="{b('logo-melior.png')}"><div class=at>@msm.domingues</div>
<div class=bar></div><h1><em>Casa</em> ou <em>carro</em><br>nos seus planos?</h1>
<div class=s>Invista no seu patrimônio.</div>
<div class=p>Consórcio: pague mês a mês, sem juros.</div>
<div class=cta>WhatsApp<b>(53) 99945-8225</b></div></body></html>'''
with sync_playwright() as p:
    br=p.chromium.launch();pg=br.new_page(viewport={'width':1080,'height':1080})
    pg.set_content(H);pg.evaluate('document.fonts.ready')
    Image.open(io.BytesIO(pg.screenshot())).convert('RGB').save(d+'../fila/avulsos/whatsapp-investimento-patrimonio/03-quadrado.jpg',quality=92)
    br.close()
