# Modelos do estilo D (1080x1920). Area segura: nada importante acima de 250px nem abaixo de 1670px.
import base64,io,os
from playwright.sync_api import sync_playwright
from PIL import Image
os.chdir(os.path.dirname(os.path.abspath(__file__)))
b=lambda f:f'data:image/{"png" if f.endswith("png") else "jpeg"};base64,'+base64.b64encode(open(f,'rb').read()).decode()
L=b('logo-melior.png')
BASE='''*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;position:relative;background:#0a1f4d;color:#fff;font-family:Inter,sans-serif}
div,img,h1,p{position:absolute}h1{left:96px;font-weight:900;font-size:108px;line-height:1.06;letter-spacing:-3px}em{font-style:normal;color:#ff3b47}
.logo{width:150px;left:96px;top:250px}.at{right:96px;top:305px;font-size:30px;font-weight:600;letter-spacing:.04em}
.bar{left:96px;width:120px;height:10px;background:#d5101f}
.cta{left:96px;width:888px;top:1510px;height:150px;background:#d5101f;border-radius:24px;display:flex;align-items:center;justify-content:center;gap:28px;font-size:36px}.cta b{font-size:48px}'''
def page(css,body): return f'<html><meta charset="utf-8"><style>{BASE}{css}</style><body>{body}<img class=logo src="{L}"><div class=at>@msm.domingues</div><div class=cta>WhatsApp<b>(53) 99945-8225</b></div></body></html>'
# D1: foto grande em cima do titulo
D1=page('''.ph{top:0;left:0;width:1080px;height:1120px;object-fit:cover;object-position:68% 50%}.g{left:0;top:0;width:1080px;height:1130px;background:linear-gradient(rgba(10,31,77,.85),rgba(10,31,77,0) 38%,rgba(10,31,77,0) 62%,#0a1f4d)}''',
f'<img class=ph src="{b("fotos/casa-rural.jpg")}"><div class=g></div><div class=bar style="top:1090px"></div><h1 style="top:1140px">Teu imóvel,<br>no teu <em>plano.</em></h1><p style="left:96px;top:1400px;font-size:40px;color:#c9d3ee">Créditos de R$ 100 mil a R$ 2 milhões.</p>')
# D2: titulo, faixa de foto, dois dados
D2=page('''.ph{top:800px;left:0;width:1080px;height:430px;object-fit:cover}.n{top:1262px;width:440px;font-size:34px;color:#c9d3ee}.n b{display:block;font-size:112px;color:#fff;letter-spacing:-3px;line-height:1.15}''',
f'<div class=bar style="top:480px"></div><h1 style="top:530px">Quanto tempo<br>cabe <em>pra ti?</em></h1><img class=ph src="{b("fotos/casa-carro-trator.jpg")}"><div class=n style="left:96px">Veículo, até<b>140</b>meses</div><div class=n style="left:590px;border-left:4px solid #d5101f;padding-left:50px">Imóvel, até<b>240</b>meses</div>')
# D3: objeto em destaque, muito respiro
D3=page('''.ph{top:900px;left:96px;width:888px;height:520px;object-fit:cover;border-radius:24px}''',
f'<div class=bar style="top:500px"></div><h1 style="top:550px">Começa sem<br>taxa de <em>adesão.</em></h1><p style="left:96px;top:810px;font-size:42px;color:#c9d3ee">E dá para pagar meia parcela.</p><img class=ph src="{b("fotos/chaves.jpg")}">')
with sync_playwright() as p:
    br=p.chromium.launch();pg=br.new_page(viewport={'width':1080,'height':1920})
    os.makedirs('/tmp/claude-0/s/out',exist_ok=True)
    for n,h in enumerate((D1,D2,D3),1):
        pg.set_content(h);pg.evaluate('document.fonts.ready')
        Image.open(io.BytesIO(pg.screenshot())).convert('RGB').save(f'/tmp/claude-0/s/out/Modelo D{n}.png')
    br.close()
