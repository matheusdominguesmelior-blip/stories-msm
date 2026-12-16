# Oferta avulsa enviada pelo Matheus (carta contemplada de imovel Embracon, 16/12/2026). Nao vai para a fila.
# Layout novo (pedido: nao seguir o padrao da oferta CNP): foto + cartao creme, serifa e dourado.
import base64,io,os
from playwright.sync_api import sync_playwright
from PIL import Image
d=os.path.dirname(os.path.abspath(__file__))+'/'
out=d+'../fila/avulsos/oferta-embracon-160mil';os.makedirs(out,exist_ok=True)
b=lambda f,m:f'data:image/{m};base64,'+base64.b64encode(open(d+f,'rb').read()).decode()
SERIF='"Noto Serif CJK SC",serif'
def page(H,logo_top,title_top,card_top,cta_top,tsize):
    return f'''<html><meta charset="utf-8"><style>*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:{H}px;overflow:hidden;position:relative;font-family:Inter,sans-serif;color:#fff}}
div,img,h1{{position:absolute}}.s{{position:static}}
h1{{left:96px;width:888px;top:{title_top}px;font-family:{SERIF};font-weight:700;font-size:{tsize}px;line-height:1.05;color:#F4EEE1;text-shadow:0 3px 18px rgba(0,0,0,.7)}}h1 em{{font-style:normal;color:#E8C547}}
.card{{left:96px;width:888px;top:{card_top}px;background:#F4EEE1;color:#0B1240;border-radius:14px;padding:46px 56px 48px}}
.k{{position:static;font-size:25px;letter-spacing:.28em;font-weight:700;color:#A8820C}}
.big{{position:static;font-family:{SERIF};font-weight:700;font-size:112px;line-height:1.05;margin-top:6px}}
.rule{{position:static;border-top:3px solid #0B1240;margin:26px 0 24px}}
.cols{{position:static;display:flex;gap:28px}}.col{{position:static;flex:1;white-space:nowrap}}.col:last-child{{flex:1.25}}
.v{{position:static;font-family:{SERIF};font-weight:700;font-size:56px;line-height:1.1;margin-top:6px}}.n{{position:static;font-size:28px;font-weight:600;margin-top:6px;color:#3b4270}}
.tag{{position:static;margin-top:30px;background:#0B1240;color:#E8C547;border-radius:8px;padding:20px 0;text-align:center;font-size:30px;font-weight:800;letter-spacing:.1em}}
.cta{{left:96px;width:888px;top:{cta_top}px;height:132px;border-radius:24px;background:#E8C547;color:#070b24;display:flex;align-items:center;justify-content:center;gap:28px;font-size:34px;font-weight:600}}.cta b{{font-size:48px;font-weight:800}}
</style><body>
<img src="{b('fotos/banco/imoveis/casa-moderna-sobrado-03.jpg','jpeg')}" style="left:0;top:0;width:1080px;height:{H}px;object-fit:cover">
<div style="left:0;top:0;width:1080px;height:{H}px;background:linear-gradient(rgba(7,11,36,.88),rgba(7,11,36,.7) 28%,rgba(7,11,36,.2) 48%,rgba(7,11,36,.55) 70%,rgba(7,11,36,.9))"></div>
<img src="{b('logo-melior.png','png')}" style="left:96px;top:{logo_top}px;width:130px">
<div style="right:96px;top:{logo_top+48}px;font-size:30px;font-weight:600;text-shadow:0 2px 12px rgba(0,0,0,.7)">@msm.domingues</div>
<h1>Carta <em>contemplada</em><br>de imóvel</h1>
<div class=card><div class=k>CRÉDITO · EMBRACON</div><div class=big>R$ 160.000</div><div class=rule></div>
<div class=cols><div class=col><div class=k>ENTRADA</div><div class=v>R$ 40.000</div><div class=n>25% do crédito</div></div>
<div class=col><div class=k>SALDO</div><div class=v>94x R$ 2.100</div><div class=n>em 94 parcelas</div></div></div>
<div class=tag>MENOR ENTRADA DE DEZEMBRO</div></div>
<div class=cta>WhatsApp<b>(53) 99945-8225</b></div></body></html>'''
with sync_playwright() as p:
    br=p.chromium.launch()
    for nome,a in (('story',(1920,250,440,860,1450,100)),('feed',(1350,60,190,520,1105,92))):
        pg=br.new_page(viewport={'width':1080,'height':a[0]});pg.set_content(page(*a));pg.evaluate('document.fonts.ready')
        h=pg.evaluate("document.querySelector('.card').getBoundingClientRect().bottom");print(nome,'card termina em',h)
        Image.open(io.BytesIO(pg.screenshot())).convert('RGB').save(f'{out}/Oferta Embracon {nome}.jpg',quality=92)
    br.close()
