# Oferta avulsa enviada pelo Matheus (imovel CNP). Nao vai para a fila.
import base64,io,os
from playwright.sync_api import sync_playwright
from PIL import Image
d=os.path.dirname(os.path.abspath(__file__))+'/'
out=d+'../fila/avulsos/oferta-cnp-158mil';os.makedirs(out,exist_ok=True)
b=lambda f,m:f'data:image/{m};base64,'+base64.b64encode(open(d+f,'rb').read()).decode()
def page(H,top,y,gap):
    card='left:96px;width:888px;background:#fff;color:#0a1f4d;border-radius:28px;padding:26px 44px'
    return f'''<html><meta charset="utf-8"><style>*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:{H}px;overflow:hidden;position:relative;font-family:Inter,sans-serif;color:#fff}}div,img{{position:absolute}}p{{font-size:34px;font-weight:700}}b{{display:block;font-weight:900;letter-spacing:-2px;line-height:1.15}}</style><body>
<img src="{b('fotos/banco/imoveis/casa-moderna-branca-02.jpg','jpeg')}" style="left:0;top:0;width:1080px;height:{H}px;object-fit:cover">
<div style="left:0;top:0;width:1080px;height:{H}px;background:linear-gradient(rgba(6,16,43,.92),rgba(6,16,43,.72) 40%,rgba(6,16,43,.15) 62%,rgba(6,16,43,.85))"></div>
<img src="{b('logo-melior.png','png')}" style="left:96px;top:{top}px;width:130px">
<div style="right:96px;top:{top+48}px;font-size:30px;font-weight:600">@msm.domingues</div>
<div style="left:96px;top:{top+165}px;font-size:122px;font-weight:900;letter-spacing:-4px;color:#ff3b47">PRA BANCAR!</div>
<div style="left:96px;top:{top+320}px;font-size:36px;font-weight:700;letter-spacing:.12em">IMÓVEL CNP · CRÉDITO</div>
<div style="left:96px;top:{top+372}px;font-size:132px;font-weight:900;letter-spacing:-5px">R$ 158.312</div>
<div style="{card};top:{y}px"><p>Entrada de <s style="color:#8a93ad">R$ 58.409</s> por</p><b style="font-size:104px;color:#d5101f">R$ 46.409</b></div>
<div style="{card};top:{y+gap}px"><p>Parcelas</p><b style="font-size:76px">95x de R$ 2.038</b></div>
<div style="left:96px;width:888px;top:{y+gap+195}px;height:132px;border-radius:24px;background:#d5101f;display:flex;align-items:center;justify-content:center;gap:28px;font-size:34px;font-weight:600">WhatsApp<span style="font-size:48px;font-weight:800">(53) 99945-8225</span></div></body></html>'''
with sync_playwright() as p:
    br=p.chromium.launch()
    for nome,a in (('story',(1920,250,1050,255)),('feed',(1350,60,650,250))):
        pg=br.new_page(viewport={'width':1080,'height':a[0]});pg.set_content(page(*a));pg.evaluate('document.fonts.ready')
        Image.open(io.BytesIO(pg.screenshot())).convert('RGB').save(f'{out}/Oferta CNP {nome}.jpg',quality=92)
    br.close()
