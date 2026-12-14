# Post LinkedIn (1200x1200), estilo D (azul e vermelho) sobre foto do banco. Publicacao 2026-12-15.
import base64,io,os
from playwright.sync_api import sync_playwright
from PIL import Image
d=os.path.dirname(os.path.abspath(__file__))+'/'
b=lambda f:f'data:image/{"png" if f.endswith("png") else "jpeg"};base64,'+base64.b64encode(open(d+f,'rb').read()).decode()
SERIF='"Noto Serif CJK SC",serif'
H=f'''<html><meta charset="utf-8"><style>*{{margin:0;box-sizing:border-box}}body{{width:1200px;height:1200px;overflow:hidden;position:relative;font-family:Inter,sans-serif;color:#fff}}
div,img,h1{{position:absolute}}.ph{{left:0;top:0;width:1200px;height:1200px;object-fit:cover;object-position:50% 30%}}
.g{{left:0;top:0;width:1200px;height:1200px;background:linear-gradient(rgba(10,31,77,.93),rgba(10,31,77,.86) 55%,rgba(10,31,77,.84))}}
.logo{{width:130px;left:96px;top:70px}}.at{{right:96px;top:117px;font-size:30px;font-weight:600;letter-spacing:.04em}}
.bar{{left:96px;top:262px;width:120px;height:10px;background:#d5101f}}
h1{{left:96px;top:310px;width:1008px;font-weight:900;font-size:78px;letter-spacing:-2px;line-height:1.1}}em{{font-style:normal;color:#ff3b47}}
.s{{left:96px;top:570px;width:1008px;font-size:40px;line-height:1.45;font-weight:600}}
.f{{left:96px;top:905px;font-size:24px;line-height:1.5;color:#c9d3ee}}
.cta{{left:96px;width:1008px;top:1020px;height:105px;background:#d5101f;font-weight:700;border-radius:24px;display:flex;align-items:center;justify-content:center;gap:26px;font-size:32px}}.cta b{{font-size:42px}}</style><body>
<img class=ph src="{b('fotos/banco/imoveis/apartamento-predios-ceu-08.jpg')}"><div class=g></div>
<img class=logo src="{b('logo-melior.png')}"><div class=at>@msm.domingues</div>
<div class=bar></div><h1>Aluguel em Porto Alegre:<br><em>+9,51%</em> em 12 meses</h1>
<div class=s>No mesmo período, o IPCA foi de 4,63%.<br>Em Pelotas, o índice mostrou queda de 2,61%.<br><em>Já pensou em planejar o seu imóvel?</em></div>
<div class=f>Aluguel residencial: índice FipeZAP, 12 meses até outubro de 2026.<br>IPCA: IBGE, 12 meses até outubro de 2026.</div>
<div class=cta>WhatsApp<b>(53) 99945-8225</b></div></body></html>'''
os.makedirs(d+'../fila/2026-12-15/linkedin',exist_ok=True)
with sync_playwright() as p:
    br=p.chromium.launch();pg=br.new_page(viewport={'width':1200,'height':1200})
    pg.set_content(H);pg.evaluate('document.fonts.ready')
    Image.open(io.BytesIO(pg.screenshot())).convert('RGB').save(d+'../fila/2026-12-15/linkedin/01.jpg',quality=92)
    br.close()
