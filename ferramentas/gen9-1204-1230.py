# Story 2026-12-04 12:30, estilo A Claro
import base64,io,os
from playwright.sync_api import sync_playwright
from PIL import Image
os.chdir(os.path.dirname(os.path.abspath(__file__)))
L='data:image/png;base64,'+base64.b64encode(open('logo-melior-azul.png','rb').read()).decode()
art='''<svg width="888" height="520" viewBox="0 0 888 520" fill="none" stroke="#0B1240" stroke-width="9" stroke-linecap="round" stroke-linejoin="round">
<path d="M0 480 H888" stroke-width="4"/>
<path d="M150 480 V250 H540 V480 M110 270 L345 100 L580 270"/><path d="M300 480 V360 H390 V480"/>
<path d="M200 300 H260 V360 H200 Z M430 300 H490 V360 H430 Z"/>
<g stroke="#A8820C"><path d="M700 480 V50 M760 480 V50 M700 120 L760 180 M700 240 L760 300 M700 360 L760 420"/><path d="M810 50 H400 M730 10 L420 50 M730 10 V50 M450 50 V120"/><path d="M420 120 H480 V160 H420 Z"/></g></svg>'''
H=f'''<html><meta charset="utf-8"><style>*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;position:relative;overflow:hidden;background:#F4EEE1;color:#0B1240;font-family:Inter,sans-serif;padding:220px 96px}}
.s{{font-family:"Noto Serif CJK SC",serif}}.q{{font-size:46px;color:#A8820C;font-weight:700;margin-bottom:36px}}h1{{font-weight:700;font-size:100px;line-height:1.2;margin-bottom:56px}}
.t{{font-size:44px;line-height:1.4;margin-top:48px}}.c{{border-top:3px solid #0B1240;margin-top:44px;padding-top:36px;font-size:42px;line-height:1.4}}
.foot{{position:absolute;left:96px;bottom:180px;display:flex;align-items:center;gap:24px;font-weight:600;font-size:38px}}.foot img{{width:120px;height:120px}}</style><body>
<div class=q>CONSTRUÇÃO E REFORMA</div><h1 class=s>Vai construir<br>ou reformar?</h1>{art}
<div class=t>Com o consórcio dá, e com liberação antecipada para a tua obra.</div>
<div class=c>Me conta o teu projeto no WhatsApp:<br><b>(53) 99945-8225</b></div>
<div class=foot><img src="{L}">@msm.domingues</div>'''
with sync_playwright() as p:
    br=p.chromium.launch();pg=br.new_page(viewport={'width':1080,'height':1920})
    pg.set_content(H);pg.evaluate('document.fonts.ready')
    print(pg.evaluate("[document.querySelector('.c').getBoundingClientRect().bottom,document.querySelector('.foot').getBoundingClientRect().top]"))
    Image.open(io.BytesIO(pg.screenshot())).convert('RGB').save('../fila/2026-12-04/04.jpg',quality=92)
    br.close()
