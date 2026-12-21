# Post LinkedIn (1200x1200), estilo D (azul e vermelho) sobre foto do banco. Publicacao 2026-12-22.
import base64,io,os
from playwright.sync_api import sync_playwright
from PIL import Image
d=os.path.dirname(os.path.abspath(__file__))+'/'
b=lambda f:f'data:image/{"png" if f.endswith("png") else "jpeg"};base64,'+base64.b64encode(open(d+f,'rb').read()).decode()
H=f'''<html><meta charset="utf-8"><style>*{{margin:0;box-sizing:border-box}}body{{width:1200px;height:1200px;overflow:hidden;position:relative;font-family:Inter,sans-serif;color:#fff}}
div,img,h1{{position:absolute}}.ph{{left:0;top:0;width:1200px;height:1200px;object-fit:cover;object-position:50% 40%}}
.g{{left:0;top:0;width:1200px;height:1200px;background:linear-gradient(rgba(10,31,77,.93),rgba(10,31,77,.86) 55%,rgba(10,31,77,.94))}}
.logo{{width:130px;left:96px;top:60px}}.at{{right:96px;top:107px;font-size:30px;font-weight:600;letter-spacing:.04em}}
.k{{left:96px;top:250px;font-size:26px;letter-spacing:.28em;font-weight:700;color:#ff3b47}}
h1{{left:96px;top:305px;width:1008px;font-weight:900;font-size:78px;line-height:1.08;letter-spacing:-2px}}em{{font-style:normal;color:#ff3b47}}
.s{{left:96px;top:640px;width:1000px;font-size:35px;line-height:1.42;color:#e6ecff;padding-left:36px;border-left:6px solid #d5101f}}
.f{{left:96px;top:905px;width:1008px;font-size:23px;line-height:1.5;color:#c9d3ee}}
.cta{{left:96px;width:1008px;top:1020px;height:105px;background:#d5101f;font-weight:700;border-radius:24px;display:flex;align-items:center;justify-content:center;gap:26px;font-size:32px}}.cta b{{font-size:42px}}</style><body>
<img class=ph src="{b('fotos/banco/imoveis/apartamento-predios-ceu-08.jpg')}"><div class=g></div>
<img class=logo src="{b('logo-melior.png')}"><div class=at>@msm.domingues</div>
<div class=k>IMÓVEL EM PORTO ALEGRE</div>
<h1>Preço do imóvel em Porto Alegre: <em>+0,62%</em> em 12 meses. Inflação: 4,82%.</h1>
<div class=s>Cada cidade tem o seu ritmo, e acertar o melhor momento de comprar é quase aposta. O que está ao seu alcance é o plano.</div>
<div class=f>Fontes: Índice FipeZAP, informe de novembro/2026 (Porto Alegre, venda residencial); IPCA, IBGE (acumulado em 12 meses até novembro/2026).</div>
<div class=cta>WhatsApp<b>(53) 99945-8225</b></div></body></html>'''
os.makedirs(d+'../fila/2026-12-22/linkedin',exist_ok=True)
with sync_playwright() as p:
    br=p.chromium.launch();pg=br.new_page(viewport={'width':1200,'height':1200})
    pg.set_content(H);pg.evaluate('document.fonts.ready')
    Image.open(io.BytesIO(pg.screenshot())).convert('RGB').save(d+'../fila/2026-12-22/linkedin/01.jpg',quality=92)
    br.close()
