# Post LinkedIn (1200x1200), estilo A (creme, serifa, dourado) sobre foto de obra do banco. Publicacao 2026-12-31 (tema: custo da construcao, INCC).
import base64,io,os
from playwright.sync_api import sync_playwright
from PIL import Image
d=os.path.dirname(os.path.abspath(__file__))+'/'
b=lambda f:f'data:image/{"png" if f.endswith("png") else "jpeg"};base64,'+base64.b64encode(open(d+f,'rb').read()).decode()
H=f'''<html><meta charset="utf-8"><style>*{{margin:0;box-sizing:border-box}}body{{width:1200px;height:1200px;overflow:hidden;position:relative;font-family:Inter,sans-serif;color:#fff}}
div,img,h1{{position:absolute}}.ph{{left:0;top:0;width:1200px;height:1200px;object-fit:cover;object-position:50% 50%}}
.g{{left:0;top:0;width:1200px;height:1200px;background:linear-gradient(rgba(0,0,0,.55),rgba(0,0,0,.35) 50%,rgba(0,0,0,.7))}}
.logo{{width:130px;left:96px;top:60px}}.at{{right:96px;top:107px;font-size:30px;font-weight:600;letter-spacing:.04em;text-shadow:0 2px 12px rgba(0,0,0,.7)}}
.card{{left:96px;top:240px;width:1008px;background:#F4EEE1;border-radius:12px;padding:54px 60px}}
.k{{font-size:24px;letter-spacing:.3em;font-weight:700;color:#A8820C;margin-bottom:24px;position:static}}
h1{{position:static;width:auto;color:#0B1240;font-family:"Noto Serif CJK SC",serif;font-weight:700;font-size:70px;line-height:1.08}}em{{font-style:normal;color:#A8820C}}
.s{{position:static;margin-top:28px;font-size:30px;line-height:1.4;color:#0B1240;border-top:3px solid #0B1240;padding-top:22px}}
.f{{left:96px;top:915px;width:1008px;font-size:22px;line-height:1.5;color:#e9e4d6;text-shadow:0 2px 10px rgba(0,0,0,.8)}}
.ct{{left:96px;top:1020px}}.ct small{{display:block;font-size:24px;font-weight:700;letter-spacing:.22em;color:#E8D49A;margin-bottom:6px}}.ct b{{display:block;font-size:56px;font-weight:900;letter-spacing:-1px;color:#F4EEE1}}</style><body>
<img class=ph src="{b('fotos/banco/imoveis/obra-casa-em-construcao-14.jpg')}"><div class=g></div>
<img class=logo src="{b('logo-melior.png')}"><div class=at>@msm.domingues</div>
<div class=card><div class=k>CONSTRUÇÃO E REFORMA</div><h1>Custo da construção: <em>+6,78%</em> em 2026. IPCA em 12 meses: 4,82%.</h1>
<div class=s>Construir ou reformar também é decisão de patrimônio, e começa no plano.</div></div>
<div class=f>Fontes: INCC-M, FGV (dezembro/2026, alta de 6,78% no ano, via InfoMoney, 23/12/2026); IPCA, IBGE (novembro/2026, 4,82% em 12 meses).</div>
<div class=ct><small>CHAMA NO WHATSAPP</small><b>(53) 99945-8225</b></div></body></html>'''
os.makedirs(d+'../fila/2026-12-31/linkedin',exist_ok=True)
with sync_playwright() as p:
    br=p.chromium.launch();pg=br.new_page(viewport={'width':1200,'height':1200})
    pg.set_content(H);pg.evaluate('document.fonts.ready');pg.wait_for_timeout(300)
    Image.open(io.BytesIO(pg.screenshot())).convert('RGB').save(d+'../fila/2026-12-31/linkedin/01.jpg',quality=92)
    br.close()
