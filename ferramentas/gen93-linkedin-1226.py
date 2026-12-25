# Post LinkedIn (1200x1200), estilo C (escuro com dourado) sobre foto do banco. Publicacao 2026-12-26 (sem botao: contato em texto).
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
.f{{left:96px;top:900px;width:1008px;font-size:23px;line-height:1.5;color:#c9cbe0}}
.c1{{left:96px;top:1030px;font-size:22px;font-weight:700;letter-spacing:.3em;color:#E8C547}}.c2{{left:96px;top:1065px;font-size:48px;font-weight:800;color:#e9ebfb}}</style><body>
<img class=ph src="{b('fotos/banco/imoveis/apartamento-predio-moderno-07.jpg')}"><div class=g></div>
<img class=logo src="{b('logo-melior.png')}"><div class=at>@msm.domingues</div>
<div class=k>FINANCIAMENTO HOJE</div>
<h1>Acima de 12% ao ano, o financiamento <em>deixa de aceitar o FGTS</em></h1>
<div class=s>Grandes bancos passaram a cobrar taxas mínimas de 12,49% a 15% ao ano, mais TR. R$&nbsp;250 mil financiados em 30 anos a 12,49% pagam cerca de R$&nbsp;664 mil só em juros.</div>
<div class=f>Fontes: Exame (05/11/2026) e CBIC (Selic 13,75%, 09/12/2026). Simulação em tabela Price, sem TR, seguros e taxas; cada banco tem a sua tabela.</div>
<div class=c1>CHAMA NO WHATSAPP</div><div class=c2>(53) 99945-8225</div></body></html>'''
os.makedirs(d+'../fila/2026-12-26/linkedin',exist_ok=True)
with sync_playwright() as p:
    br=p.chromium.launch();pg=br.new_page(viewport={'width':1200,'height':1200})
    pg.set_content(H);pg.evaluate('document.fonts.ready')
    Image.open(io.BytesIO(pg.screenshot())).convert('RGB').save(d+'../fila/2026-12-26/linkedin/01.jpg',quality=92)
    br.close()
