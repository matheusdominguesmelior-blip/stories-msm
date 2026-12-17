# Avulso (pedido do Matheus, 16/12/2026), v2: frase grande, tipografia condensada em caixa alta, foto de banco escura ao fundo.
# Linha da referencia (desculpas do calendario + soco final), texto e layout proprios. Story 1080x1920 e feed 1080x1350.
import base64,io,os
from playwright.sync_api import sync_playwright
from PIL import Image
d=os.path.dirname(os.path.abspath(__file__))+'/'
b=lambda f:f'data:image/{"png" if f.endswith("png") else "jpeg"};base64,'+base64.b64encode(open(d+f,'rb').read()).decode()
out=d+'../fila/avulsos/frase-ano-que-vem';os.makedirs(out,exist_ok=True)
FOTO='fotos/banco/imoveis/casa-moderna-sobrado-03.jpg'
def page(W,H,k):
    s=H>1500
    return f'''<html><meta charset="utf-8"><style>*{{margin:0;box-sizing:border-box}}body{{width:{W}px;height:{H}px;overflow:hidden;position:relative;font-family:Roboto,sans-serif;font-stretch:75%;font-weight:900;text-transform:uppercase;color:#fff;background:#05060b}}
div,img{{position:absolute}}.ph{{left:0;top:0;width:{W}px;height:{H}px;object-fit:cover;object-position:50% 40%}}
.g{{left:0;top:0;width:{W}px;height:{H}px;background:linear-gradient(rgba(5,6,11,.88),rgba(5,6,11,.8) 45%,rgba(5,6,11,.9))}}
.logo{{width:150px;left:96px;top:{250 if s else 80}px}}.at{{right:96px;top:{305 if s else 135}px;font-size:32px;font-weight:700;letter-spacing:.05em;text-transform:none;font-stretch:100%}}
.t{{left:70px;width:{W-140}px;text-align:center;line-height:1.08}}
.q{{font-size:{84*k}px;letter-spacing:.01em}}.q b{{color:#E8C547;font-weight:900}}
.p{{font-size:{104*k}px;line-height:1.02;letter-spacing:-.01em}}.p em{{font-style:normal;color:#E8C547}}
.w{{left:0;width:{W}px;text-align:center;font-size:36px;font-weight:700;letter-spacing:.04em;text-transform:none;font-stretch:100%}}.w b{{color:#E8C547;font-size:44px;margin-left:16px}}</style><body>
<img class=ph src="{b(FOTO)}"><div class=g></div>
<img class=logo src="{b('logo-melior.png')}"><div class=at>@msm.domingues</div>
<div class="t q" style="top:{int(470*k) if s else 235}px">“<b>Depois</b> eu vejo.”<br>“<b>Depois</b> eu faço.”<br>“<b>Depois</b> eu começo.”</div>
<div class="t p" style="top:{int(860*k) if s else 560}px">A tua <em>casa própria</em><br>ainda mora<br>no <em>“depois”.</em></div>
<div class=w style="top:{1600 if s else 1210}px">WhatsApp<b>(53) 99945-8225</b></div></body></html>'''
with sync_playwright() as p:
    br=p.chromium.launch()
    for nome,W,H,k in [('Frase ano que vem story',1080,1920,1),('Frase ano que vem feed',1080,1350,.9)]:
        pg=br.new_page(viewport={'width':W,'height':H});pg.set_content(page(W,H,k));pg.evaluate('document.fonts.ready')
        Image.open(io.BytesIO(pg.screenshot())).convert('RGB').save(f'{out}/{nome}.jpg',quality=92)
    br.close()
