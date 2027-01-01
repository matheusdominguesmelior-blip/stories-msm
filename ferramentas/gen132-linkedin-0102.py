# Post LinkedIn (1200x1200), estilo D (azul e vermelho) sobre foto do banco. Publicacao 2027-01-02. Tema: esperar a Selic cair x comecar o plano. Contato em texto.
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
h1{{left:96px;top:305px;width:1008px;font-weight:900;font-size:84px;line-height:1.08;letter-spacing:-2px}}em{{font-style:normal;color:#ff3b47}}
.s{{left:96px;top:580px;width:1000px;font-size:35px;line-height:1.42;color:#e6ecff;padding-left:36px;border-left:6px solid #d5101f}}
.f{{left:96px;top:870px;width:1008px;font-size:22px;line-height:1.5;color:#c9d3ee}}
.c1{{left:96px;top:1030px;font-size:22px;font-weight:700;letter-spacing:.3em;color:#ff3b47}}.c2{{left:96px;top:1065px;font-size:48px;font-weight:800;color:#fff}}</style><body>
<img class=ph src="{b('fotos/banco/imoveis/casa-moderna-jardim-06.jpg')}"><div class=g></div>
<img class=logo src="{b('logo-melior.png')}"><div class=at>@msm.domingues</div>
<div class=k>JUROS E IMÓVEL</div>
<h1>Esperar a Selic cair é <em>plano</em> ou aposta?</h1>
<div class=s>Mesmo com 1 ponto a menos no financiamento, R$&nbsp;300&nbsp;mil em 30 anos ainda somam cerca de <b>R$&nbsp;722 mil</b> de juros.</div>
<div class=f>Simulação: 12,49% para 11,49% ao ano, tabela Price, sem TR, seguros e tarifas. Fontes: Agência Brasil (Selic 13,75%, 09/12/2026), Bloomberg Línea (Focus de 28/12/2026: Selic 12,75% em 2027) e Exame (05/11/2026).</div>
<div class=c1>CHAMA NO WHATSAPP</div><div class=c2>(53) 99945-8225</div></body></html>'''
os.makedirs(d+'../fila/2027-01-02/linkedin',exist_ok=True)
with sync_playwright() as p:
    br=p.chromium.launch();pg=br.new_page(viewport={'width':1200,'height':1200})
    pg.set_content(H);pg.evaluate('document.fonts.ready');pg.wait_for_timeout(300)
    Image.open(io.BytesIO(pg.screenshot())).convert('RGB').save(d+'../fila/2027-01-02/linkedin/01.jpg',quality=92)
    br.close()
