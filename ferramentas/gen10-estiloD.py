# Estilo D (azul e vermelho): story 2026-12-04 12:30
import base64,io,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from playwright.sync_api import sync_playwright
from PIL import Image
b=lambda f,m:f'data:image/{m};base64,'+base64.b64encode(open(f,'rb').read()).decode()
L=b('logo-melior.png','png');F=b('fotos/casa-rural.jpg','jpeg')
st='fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"'
def ic(p): return f'<svg width="104" height="104" viewBox="0 0 100 100"><g {st}>{p}</g></svg>'
items=[(ic('<path d="M10 40 H90 V86 H10 Z M10 63 H90 M50 40 V63 M30 63 V86 M70 63 V86 M30 40 V18 H70 V40"/>'),'Construção'),
 (ic('<path d="M14 14 H76 V38 H14 Z M76 26 H88 V54 H48 V66"/><path d="M41 66 H55 V90 H41 Z"/>'),'Reforma')]
H=f'''<html><meta charset="utf-8"><style>*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;overflow:hidden;position:relative;background:#0a1f4d;color:#fff;font-family:Inter,sans-serif;text-align:center}}
.a{{position:absolute;background:#d5101f}}.logo{{position:absolute;top:110px;left:430px;width:220px}}
h1{{position:absolute;top:370px;width:100%;font-weight:900;font-size:104px;line-height:1.12;letter-spacing:-2px}}h1 span{{display:inline-block;background:#d5101f;border-radius:24px;padding:0 34px;font-style:italic;transform:skewX(-4deg);margin-top:10px}}
.ph{{position:absolute;top:700px;left:0;width:1080px;height:470px;object-fit:cover;-webkit-mask-image:linear-gradient(transparent,#000 14%,#000 86%,transparent)}}
.row{{position:absolute;top:1190px;left:60px;width:960px;display:flex}}.it{{flex:1;font-size:36px;font-weight:600;line-height:1.25}}.it+.it{{border-left:3px solid #d5101f}}.it svg{{display:block;margin:0 auto 12px}}
.cta{{position:absolute;top:1480px;left:96px;width:888px;background:#d5101f;border:3px solid #ff5560;border-radius:80px;padding:30px;font-size:40px;font-weight:600;line-height:1.35}}.cta b{{display:block;font-size:54px;font-weight:800}}
.h{{position:absolute;top:1700px;width:100%;font-size:36px;font-weight:600}}</style><body>
<div class=a style="width:260px;height:260px;left:-130px;top:-130px;transform:rotate(45deg)"></div><div class=a style="width:260px;height:260px;right:-130px;bottom:-130px;transform:rotate(45deg)"></div>
<img class=logo src="{L}"><h1>Vai construir<br><span>ou reformar?</span></h1><img class=ph src="{F}">
<div class=row>{''.join(f'<div class=it>{i}{t}</div>' for i,t in items)}</div>
<div class=cta>Me conta teu projeto no WhatsApp<b>(53) 99945-8225</b></div><div class=h>@msm.domingues</div>'''
with sync_playwright() as p:
    br=p.chromium.launch();pg=br.new_page(viewport={'width':1080,'height':1920})
    pg.set_content(H);pg.evaluate('document.fonts.ready')
    Image.open(io.BytesIO(pg.screenshot())).convert('RGB').save('estiloD.png')
    br.close()
