# Peca de captacao: imovel de R$ 500 mil (story 1080x1920 e feed 1080x1350). Pedido do Matheus em 08/12.
import base64,io,os
from playwright.sync_api import sync_playwright
from PIL import Image
d=os.path.dirname(os.path.abspath(__file__))+'/'
out=d+'../fila/avulsos/imovel-500mil';os.makedirs(out,exist_ok=True)
b=lambda f,m:f'data:image/{m};base64,'+base64.b64encode(open(d+f,'rb').read()).decode()
def page(H,top,foto_top,foto_h,bottom):
    return f'''<html><meta charset="utf-8"><style>*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:{H}px;overflow:hidden;position:relative;background:#06102b;color:#fff;font-family:Inter,sans-serif}}
div,img{{position:absolute}}em{{font-style:normal;color:#ff3b47}}</style><body>
<img src="{b('fotos/banco/imoveis/casa-moderna-sobrado-03.jpg','jpeg')}" style="left:0;top:{foto_top}px;width:1080px;height:{foto_h}px;object-fit:cover;object-position:50% 55%">
<div style="left:0;top:{foto_top}px;width:1080px;height:{foto_h}px;background:linear-gradient(#06102b,rgba(6,16,43,0) 26%,rgba(6,16,43,0) 70%,#06102b)"></div>
<img src="{b('logo-melior.png','png')}" style="left:96px;top:{top}px;width:130px">
<div style="right:96px;top:{top+48}px;font-size:30px;font-weight:600">@msm.domingues</div>
<div style="left:96px;top:{top+168}px;font-weight:900;font-size:96px;line-height:1.04;letter-spacing:-3px">Teu imóvel de<br><em style="font-size:150px;letter-spacing:-6px">R$ 500 mil</em><br>sem juros.</div>
<div style="left:96px;width:888px;top:{bottom}px;background:#fff;color:#0a1f4d;border-radius:28px;padding:34px 44px">
<div style="position:static;font-size:30px;font-weight:700">Começa pagando meia parcela de</div>
<div style="position:static;font-size:92px;font-weight:900;letter-spacing:-3px;line-height:1.15">R$ 1.397,73</div>
<div style="position:static;font-size:28px;color:#4a5578;font-weight:500">Consórcio em 220 meses, com taxa de administração<br>Parcela cheia: R$ 2.795,45</div></div>
<div style="left:96px;width:888px;top:{bottom+312}px;height:132px;border-radius:24px;background:#d5101f;display:flex;align-items:center;justify-content:center;gap:26px;font-size:34px;font-weight:600">Simula comigo<b style="font-size:46px">(53) 99945-8225</b></div></body></html>'''
with sync_playwright() as p:
    br=p.chromium.launch()
    for nome,args in (('story',(1920,250,720,800,1220)),('feed',(1350,60,500,480,850))):
        pg=br.new_page(viewport={'width':1080,'height':args[0]});pg.set_content(page(*args));pg.evaluate('document.fonts.ready')
        Image.open(io.BytesIO(pg.screenshot())).convert('RGB').save(f'{out}/Imovel 500 mil {nome}.jpg',quality=92)
    br.close()
