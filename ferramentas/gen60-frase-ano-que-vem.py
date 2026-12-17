# Avulso (pedido do Matheus, 16/12/2026): arte de frase, linha "desculpas do calendario + soco final", visual proprio (estilo C: escuro + dourado, serifa no soco).
# Foto real dele (cafe com caneca Melior) escurecida ao fundo. Story 1080x1920 e feed 1080x1350.
import base64,io,os
from playwright.sync_api import sync_playwright
from PIL import Image
d=os.path.dirname(os.path.abspath(__file__))+'/'
b=lambda f:f'data:image/{"png" if f.endswith("png") else "jpeg"};base64,'+base64.b64encode(open(d+f,'rb').read()).decode()
out=d+'../fila/avulsos/frase-ano-que-vem';os.makedirs(out,exist_ok=True)
SERIF='"Noto Serif CJK SC",serif'
def page(W,H,top,sub_top,pos):
    return f'''<html><meta charset="utf-8"><style>*{{margin:0;box-sizing:border-box}}body{{width:{W}px;height:{H}px;overflow:hidden;position:relative;font-family:Inter,sans-serif;color:#e9ebfb;background:#07080f}}
div,img,h2,h1,p{{position:absolute}}.ph{{left:0;top:0;width:{W}px;height:{H}px;object-fit:cover;object-position:{pos}}}
.g{{left:0;top:0;width:{W}px;height:{H}px;background:rgba(7,8,15,.64)}}
.logo{{width:150px;left:96px;top:{250 if H>1500 else 90}px}}.at{{right:96px;top:{305 if H>1500 else 145}px;font-size:30px;font-weight:600;letter-spacing:.04em}}
.q{{left:60px;width:{W-120}px;text-align:center;font-weight:800;font-size:{40 if W==1080 else 40}px;letter-spacing:.01em;line-height:1.3;text-transform:uppercase}}.q b{{color:#E8C547;font-weight:800}}
.r{{left:{W//2-60}px;width:120px;height:6px;background:#E8C547}}
h1{{left:60px;width:{W-120}px;text-align:center;font-family:{SERIF};font-weight:700;font-size:{96 if H>1500 else 90}px;line-height:1.08;text-shadow:0 3px 18px rgba(0,0,0,.7)}}em{{font-style:normal;color:#E8C547}}
.w{{left:0;width:{W}px;text-align:center;font-size:34px;font-weight:600;letter-spacing:.03em}}.w b{{color:#E8C547;font-size:42px;margin-left:16px}}</style><body>
<img class=ph src="{b('fotos/cafe-melior-vertical.jpg')}"><div class=g></div>
<img class=logo src="{b('logo-melior.png')}"><div class=at>@msm.domingues</div>
<div class=q style="top:{top}px"><b>Janeiro:</b> “esse ano eu começo.”<br><b>Dezembro:</b> “ano que vem eu começo.”</div>
<div class=r style="top:{top+190}px"></div>
<h1 style="top:{top+250}px">A tua casa própria<br>não sai do<br><em>“ano que vem.”</em></h1>
<div class=w style="top:{sub_top}px">WhatsApp<b>(53) 99945-8225</b></div></body></html>'''
with sync_playwright() as p:
    br=p.chromium.launch()
    for nome,W,H,top,sub,pos in [('Frase ano que vem story',1080,1920,520,1540,'50% 50%'),('Frase ano que vem feed',1080,1350,300,1190,'50% 50%')]:
        pg=br.new_page(viewport={'width':W,'height':H});pg.set_content(page(W,H,top,sub,pos));pg.evaluate('document.fonts.ready')
        Image.open(io.BytesIO(pg.screenshot())).convert('RGB').save(f'{out}/{nome}.jpg',quality=92)
    br.close()
