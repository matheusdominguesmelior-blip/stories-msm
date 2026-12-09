# Post LinkedIn (1200x1200), estilo A (creme, serifa, dourado) sobre foto do banco. Publicacao 2026-12-10.
import base64,io,os
from playwright.sync_api import sync_playwright
from PIL import Image
d=os.path.dirname(os.path.abspath(__file__))+'/'
b=lambda f:f'data:image/{"png" if f.endswith("png") else "jpeg"};base64,'+base64.b64encode(open(d+f,'rb').read()).decode()
SERIF='"Noto Serif CJK SC",serif'
H=f'''<html><meta charset="utf-8"><style>*{{margin:0;box-sizing:border-box}}body{{width:1200px;height:1200px;overflow:hidden;position:relative;font-family:Inter,sans-serif;color:#fff}}
div,img{{position:absolute}}.ph{{left:0;top:0;width:1200px;height:1200px;object-fit:cover;object-position:50% 45%}}
.g{{left:0;top:0;width:1200px;height:1200px;background:linear-gradient(rgba(0,0,0,.5),rgba(0,0,0,.15) 45%,rgba(0,0,0,.55))}}
.logo{{width:130px;left:96px;top:70px}}.at{{right:96px;top:117px;font-size:30px;font-weight:600;letter-spacing:.04em;text-shadow:0 2px 12px rgba(0,0,0,.7)}}
.card{{left:96px;top:230px;width:1008px;background:#F4EEE1;border-radius:12px;padding:56px 64px;color:#0B1240}}
.k{{position:static;font-size:24px;letter-spacing:.3em;font-weight:700;color:#A8820C;margin-bottom:26px}}
h1{{font-family:{SERIF};font-weight:700;font-size:76px;line-height:1.08}}em{{font-style:normal;color:#A8820C}}
.s{{position:static;margin-top:28px;border-top:3px solid #0B1240;padding-top:24px;font-size:34px;line-height:1.4}}
.f{{left:96px;top:915px;background:rgba(0,0,0,.6);padding:8px 16px;border-radius:8px;font-size:24px;color:#fff;text-shadow:0 2px 10px rgba(0,0,0,.8)}}
.cta{{left:96px;width:1008px;top:990px;height:110px;background:#F4EEE1;color:#0B1240;border-radius:24px;display:flex;align-items:center;justify-content:center;gap:26px;font-size:32px}}.cta b{{font-size:42px}}</style><body>
<img class=ph src="{b('fotos/banco/imoveis/casa-moderna-jardim-06.jpg')}"><div class=g></div>
<img class=logo src="{b('logo-melior.png')}"><div class=at>@msm.domingues</div>
<div class=card><div class=k>FINANCIAMENTO X CONSÓRCIO</div><h1>Financiar R$ 500 mil em 20 anos: <em>R$ 807 mil</em> só de juros</h1>
<div class=s>Simulação a 12,49% ao ano, tabela Price, sem seguros e tarifas. No consórcio de imóvel não há juros.</div></div>
<div class=f>Fonte da taxa: Gazeta Brasil, 12/11/2026</div>
<div class=cta>WhatsApp<b>(53) 99945-8225</b></div></body></html>'''
os.makedirs(d+'../fila/2026-12-10/linkedin',exist_ok=True)
with sync_playwright() as p:
    br=p.chromium.launch();pg=br.new_page(viewport={'width':1200,'height':1200})
    pg.set_content(H);pg.evaluate('document.fonts.ready')
    Image.open(io.BytesIO(pg.screenshot())).convert('RGB').save(d+'../fila/2026-12-10/linkedin/01.jpg',quality=92)
    br.close()
