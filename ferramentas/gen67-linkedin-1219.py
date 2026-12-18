# Post LinkedIn (1200x1200), estilo C (escuro com dourado) sobre foto do banco. Publicacao 2026-12-19.
import base64,io,os
from playwright.sync_api import sync_playwright
from PIL import Image
d=os.path.dirname(os.path.abspath(__file__))+'/'
b=lambda f:f'data:image/{"png" if f.endswith("png") else "jpeg"};base64,'+base64.b64encode(open(d+f,'rb').read()).decode()
SERIF='"Noto Serif CJK SC",serif'
H=f'''<html><meta charset="utf-8"><style>*{{margin:0;box-sizing:border-box}}body{{width:1200px;height:1200px;overflow:hidden;position:relative;font-family:Inter,sans-serif;color:#e9ebfb}}
div,img,h1{{position:absolute}}.ph{{left:0;top:0;width:1200px;height:1200px;object-fit:cover;object-position:50% 45%}}
.g{{left:0;top:0;width:1200px;height:1200px;background:linear-gradient(rgba(7,11,36,.9),rgba(7,11,36,.78) 55%,rgba(7,11,36,.9))}}
.logo{{width:130px;left:96px;top:60px}}.at{{right:96px;top:107px;font-size:30px;font-weight:600;letter-spacing:.04em}}
.k{{left:96px;top:270px;font-size:26px;letter-spacing:.3em;font-weight:600;color:#E8C547}}
h1{{left:96px;top:325px;width:1008px;font-family:{SERIF};font-weight:700;font-size:76px;line-height:1.1}}em{{font-style:normal;color:#E8C547}}
.s{{left:96px;top:650px;width:1000px;font-size:36px;line-height:1.4;padding-left:36px;border-left:6px solid #E8C547}}
.f{{left:96px;top:915px;width:1008px;font-size:23px;line-height:1.5;color:#c9cbe0}}
.cta{{left:96px;width:1008px;top:1020px;height:105px;background:#E8C547;color:#070b24;font-weight:700;border-radius:24px;display:flex;align-items:center;justify-content:center;gap:26px;font-size:32px}}.cta b{{font-size:42px}}</style><body>
<img class=ph src="{b('fotos/banco/imoveis/casa-moderna-sobrado-03.jpg')}"><div class=g></div>
<img class=logo src="{b('logo-melior.png')}"><div class=at>@msm.domingues</div>
<div class=k>ERROS AO COMPRAR IMÓVEL</div>
<h1>Na compra de um imóvel, o preço do imóvel <em>não é o único custo</em></h1>
<div class=s>Em Porto Alegre, o ITBI tem alíquota geral de 3%, paga pelo comprador antes da escritura. Em um imóvel de R$&nbsp;300 mil, são R$&nbsp;9 mil.</div>
<div class=f>Fonte: Prefeitura de Porto Alegre, página do ITBI (atualizada em 16/04/2026). Há condições com alíquota reduzida; confirme o seu caso. Escritura e registro são cobrados à parte.</div>
<div class=cta>WhatsApp<b>(53) 99945-8225</b></div></body></html>'''
os.makedirs(d+'../fila/2026-12-19/linkedin',exist_ok=True)
with sync_playwright() as p:
    br=p.chromium.launch();pg=br.new_page(viewport={'width':1200,'height':1200})
    pg.set_content(H);pg.evaluate('document.fonts.ready')
    Image.open(io.BytesIO(pg.screenshot())).convert('RGB').save(d+'../fila/2026-12-19/linkedin/01.jpg',quality=92)
    br.close()
