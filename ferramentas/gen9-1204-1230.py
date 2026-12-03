# Story 2026-12-04 12:30, estilo A Claro
import base64,io,os
from playwright.sync_api import sync_playwright
from PIL import Image
os.chdir(os.path.dirname(os.path.abspath(__file__)))
L='data:image/png;base64,'+base64.b64encode(open('logo-melior-azul.png','rb').read()).decode()
art='''<svg width="888" height="460" viewBox="0 0 888 460" font-family="Inter" font-weight="700" font-size="36">
<path d="M0 430 H888" stroke="#0B1240" stroke-width="3"/>
<g fill="none" stroke-width="10" stroke-linejoin="round" stroke-linecap="round">
<path stroke="#0B1240" d="M20 220 H300 V150 H580 V80 H850"/><path stroke="#A8820C" d="M20 380 H300 V330 H580 V280 H850"/></g>
<text x="20" y="190" fill="#0B1240">Crédito</text><text x="20" y="350" fill="#A8820C">Parcela</text></svg>'''
H=f'''<html><meta charset="utf-8"><style>*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;position:relative;overflow:hidden;background:#F4EEE1;color:#0B1240;font-family:Inter,sans-serif;padding:220px 96px}}
.s{{font-family:"Noto Serif CJK SC",serif}}.q{{font-size:46px;color:#A8820C;font-weight:700;margin-bottom:36px}}h1{{font-weight:700;font-size:100px;line-height:1.2;margin-bottom:56px}}
.t{{font-size:44px;line-height:1.4;margin-top:48px}}.c{{border-top:3px solid #0B1240;margin-top:44px;padding-top:36px;font-size:42px;line-height:1.4}}
.foot{{position:absolute;left:96px;bottom:180px;display:flex;align-items:center;gap:24px;font-weight:600;font-size:38px}}.foot img{{width:120px;height:120px}}</style><body>
<div class=q>“Mas o consórcio aumenta.”</div><h1 class=s>A parcela sobe.<br>O crédito<br>também.</h1>{art}
<div class=t>O reajuste existe para o teu crédito não ficar para trás no preço do bem.</div>
<div class=c>Ficou com dúvida? Me chama no WhatsApp:<br><b>(53) 99945-8225</b></div>
<div class=foot><img src="{L}">@msm.domingues</div>'''
with sync_playwright() as p:
    br=p.chromium.launch();pg=br.new_page(viewport={'width':1080,'height':1920})
    pg.set_content(H);pg.evaluate('document.fonts.ready')
    print(pg.evaluate("[document.querySelector('.c').getBoundingClientRect().bottom,document.querySelector('.foot').getBoundingClientRect().top]"))
    Image.open(io.BytesIO(pg.screenshot())).convert('RGB').save('../fila/2026-12-04/04.jpg',quality=92)
    br.close()
