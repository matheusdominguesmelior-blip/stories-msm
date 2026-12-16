# Post LinkedIn (1200x1200), estilo A (creme, serifa, dourado) sobre foto do banco. Publicacao 2026-12-17.
import base64,io,os
from playwright.sync_api import sync_playwright
from PIL import Image
d=os.path.dirname(os.path.abspath(__file__))+'/'
b=lambda f:f'data:image/{"png" if f.endswith("png") else "jpeg"};base64,'+base64.b64encode(open(d+f,'rb').read()).decode()
SERIF='"Noto Serif CJK SC",serif'
H=f'''<html><meta charset="utf-8"><style>*{{margin:0;box-sizing:border-box}}body{{width:1200px;height:1200px;overflow:hidden;position:relative;font-family:Inter,sans-serif;color:#fff}}
div,img,h1{{position:absolute}}.ph{{left:0;top:0;width:1200px;height:1200px;object-fit:cover;object-position:50% 40%}}
.g{{left:0;top:0;width:1200px;height:1200px;background:linear-gradient(rgba(0,0,0,.55),rgba(0,0,0,.4) 50%,rgba(0,0,0,.8) 78%)}}
.logo{{width:130px;left:96px;top:60px}}.at{{right:96px;top:107px;font-size:30px;font-weight:600;letter-spacing:.04em;text-shadow:0 2px 12px rgba(0,0,0,.7)}}
.card{{left:96px;top:230px;width:1008px;background:#F4EEE1;border-radius:12px;padding:56px 64px;color:#0B1240}}
.k{{position:static;font-size:24px;letter-spacing:.3em;font-weight:700;color:#A8820C;margin-bottom:26px}}
h1{{position:static;font-family:{SERIF};font-weight:700;font-size:62px;line-height:1.12}}em{{font-style:normal;color:#A8820C}}
.s{{position:static;margin-top:30px;border-top:3px solid #0B1240;padding-top:24px;font-size:32px;line-height:1.4}}
.f{{left:96px;top:925px;width:1008px;font-size:23px;line-height:1.5;color:#fff;text-shadow:0 2px 10px rgba(0,0,0,.8)}}
.cta{{left:96px;width:1008px;top:1020px;height:105px;background:#F4EEE1;color:#0B1240;font-weight:700;border-radius:24px;display:flex;align-items:center;justify-content:center;gap:26px;font-size:32px}}.cta b{{font-size:42px}}</style><body>
<img class=ph src="{b('fotos/banco/imoveis/apartamento-predio-moderno-07.jpg')}"><div class=g></div>
<img class=logo src="{b('logo-melior.png')}"><div class=at>@msm.domingues</div>
<div class=card><div class=k>ALAVANCAGEM PATRIMONIAL</div><h1>Aluguel bruto de um imóvel de R$ 400 mil em Porto Alegre: cerca de <em>R$ 2.460</em> por mês</h1>
<div class=s>Média FipeZAP: 7,39% ao ano, antes de IPTU, condomínio, vacância e imposto de renda.</div></div>
<div class=f>Fonte: FipeZAP, rentabilidade do aluguel residencial, outubro de 2026.<br>Média da cidade: não garante o resultado de um imóvel específico.</div>
<div class=cta>WhatsApp<b>(53) 99945-8225</b></div></body></html>'''
os.makedirs(d+'../fila/2026-12-17/linkedin',exist_ok=True)
with sync_playwright() as p:
    br=p.chromium.launch();pg=br.new_page(viewport={'width':1200,'height':1200})
    pg.set_content(H);pg.evaluate('document.fonts.ready')
    Image.open(io.BytesIO(pg.screenshot())).convert('RGB').save(d+'../fila/2026-12-17/linkedin/01.jpg',quality=92)
    br.close()
