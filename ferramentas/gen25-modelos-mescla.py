# Modelos de teste da mescla de estilos (A, B, C, D), todos com foto de fundo, 1080x1920. Nao vao para a fila.
import base64,io,os,sys
from playwright.sync_api import sync_playwright
from PIL import Image
d=os.path.dirname(os.path.abspath(__file__))+'/'
out=sys.argv[1] if len(sys.argv)>1 else d+'../modelos'
os.makedirs(out,exist_ok=True)
b=lambda f:f'data:image/{"png" if f.endswith("png") else "jpeg"};base64,'+base64.b64encode(open(d+f,'rb').read()).decode()
LB,LA=b('logo-melior.png'),b('logo-melior-azul.png')
SERIF='"Noto Serif CJK SC",serif'
BASE=f'''*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;overflow:hidden;position:relative;font-family:Inter,sans-serif;color:#fff}}
div,img,h1,p{{position:absolute}}.ph{{left:0;top:0;width:1080px;height:1920px;object-fit:cover}}
.logo{{width:150px;left:96px;top:250px}}.at{{right:96px;top:305px;font-size:30px;font-weight:600;letter-spacing:.04em}}
.cta{{left:96px;width:888px;top:1510px;height:150px;border-radius:24px;display:flex;align-items:center;justify-content:center;gap:28px;font-size:36px}}.cta b{{font-size:48px}}
h1{{left:96px;width:888px;line-height:1.06}}'''
def page(css,body,logo=LB): return f'<html><meta charset="utf-8"><style>{BASE}{css}</style><body>{body}<img class=logo src="{logo}"></body></html>'
FOTO=lambda f,pos:f'<img class=ph src="{b("fotos/"+f)}" style="object-position:{pos}">'
SOMBRA='<div style="left:0;top:0;width:1080px;height:1920px;background:linear-gradient(rgba(0,0,0,.72),rgba(0,0,0,.45) 40%,rgba(0,0,0,0) 56%,rgba(0,0,0,0) 70%,rgba(0,0,0,.6))"></div>'
# D: azul e vermelho (favorito)
D=page('''h1{top:470px;font-weight:900;font-size:116px;letter-spacing:-3px;text-shadow:0 3px 18px rgba(0,0,0,.8)}em{font-style:normal;color:#ff3b47}
.p{left:96px;top:800px;font-size:42px;color:#fff;font-weight:600;text-shadow:0 3px 18px rgba(0,0,0,.8)}.cta{background:#d5101f}''',
FOTO('casa-moderna-piscina.jpg','60% 50%')+SOMBRA+'<h1>Tua casa<br>no teu <em>plano.</em></h1><div class=p>Compra planejada, sem juros.</div><div class=at>@msm.domingues</div><div class=cta>WhatsApp<b>(53) 99945-8225</b></div>')
# A: creme, serifa e dourado (cartao creme sobre a foto)
A=page(f'''.card{{left:96px;top:430px;width:888px;height:520px;background:#F4EEE1;border-radius:12px;padding:70px 64px}}
.k{{position:static;font-size:28px;letter-spacing:.3em;font-weight:700;color:#A8820C;margin-bottom:34px}}
.card h1{{position:static;width:auto;color:#0B1240;font-family:{SERIF};font-weight:700;font-size:96px;line-height:1.05}}
.card h1 em{{font-style:normal;color:#A8820C}}.card .s{{position:static;margin-top:36px;font-size:40px;color:#0B1240;border-top:3px solid #0B1240;padding-top:28px}}
.cta{{background:#F4EEE1;color:#0B1240}}''',
FOTO('casa-rural.jpg','62% 50%')+'<div style="left:0;top:0;width:1080px;height:1920px;background:linear-gradient(rgba(0,0,0,.45),rgba(0,0,0,.1) 40%,rgba(0,0,0,.5))"></div><div class=card><div class=k>COMPRA PLANEJADA</div><h1>Tua casa<br>no teu <em>plano.</em></h1><div class=s>Sem juros, com meia parcela no início.</div></div><div class=at>@msm.domingues</div><div class=cta>WhatsApp<b>(53) 99945-8225</b></div>')
# B: amarelo e marinho (faixa amarela sobre a foto)
B=page(f'''.band{{left:0;top:440px;width:1080px;height:600px;background:#E8C547;padding:70px 96px}}
.k{{position:static;display:inline-block;background:#0B1240;color:#E8C547;padding:14px 28px;border-radius:40px;font-size:26px;letter-spacing:.25em;font-weight:700;margin-bottom:36px}}
.band h1{{position:static;width:auto;color:#0B1240;font-family:{SERIF};font-weight:900;font-size:110px;line-height:1;letter-spacing:-2px}}
.band .s{{position:static;margin-top:30px;font-size:40px;color:#0B1240;font-weight:600}}.cta{{background:#0B1240;color:#E8C547}}''',
FOTO('casa-carro-trator.jpg','43% 50%')+'<div style="left:0;top:0;width:1080px;height:1920px;background:linear-gradient(rgba(0,0,0,.4),rgba(0,0,0,0) 40%,rgba(0,0,0,.55))"></div><div class=band><div class=k>CARTA DE CRÉDITO</div><h1>Tua casa<br>no teu plano.</h1><div class=s>Sem juros e sem taxa de adesão.</div></div><div class=at>@msm.domingues</div><div class=cta>WhatsApp<b>(53) 99945-8225</b></div>',LB)
B=B.replace('class=at','class=at style="color:#fff;text-shadow:0 2px 12px rgba(0,0,0,.8)"')
# C: escuro e dourado (foto escurecida, titulo creme e dourado)
C=page(f'''h1{{top:470px;color:#e9ebfb;font-family:{SERIF};font-weight:700;font-size:112px;line-height:1.05;text-shadow:0 3px 20px rgba(0,0,0,.8)}}em{{font-style:normal;color:#E8C547}}
.k{{left:96px;top:420px;font-size:28px;letter-spacing:.3em;font-weight:600;color:#E8C547}}
.s{{left:96px;top:790px;font-size:42px;color:#e9ebfb;padding-left:36px;border-left:6px solid #E8C547;line-height:1.3}}.cta{{background:#E8C547;color:#070b24;font-weight:700}}''',
FOTO('casa-noite-varanda.jpg','88% 50%')+'<div style="left:0;top:0;width:1080px;height:1920px;background:linear-gradient(rgba(7,11,36,.85),rgba(7,11,36,.6) 45%,rgba(7,11,36,.15) 62%,rgba(7,11,36,.7))"></div><div class=k>PLANEJAMENTO</div><h1>Tua casa<br>no teu <em>plano.</em></h1><div class=s>Imóvel ou veículo,<br>sem juros.</div><div class=at>@msm.domingues</div><div class=cta>WhatsApp<b>(53) 99945-8225</b></div>')
with sync_playwright() as p:
    br=p.chromium.launch();pg=br.new_page(viewport={'width':1080,'height':1920})
    for n,h in (('D',D),('A',A),('B',B),('C',C)):
        pg.set_content(h);pg.evaluate('document.fonts.ready')
        Image.open(io.BytesIO(pg.screenshot())).convert('RGB').save(f'{out}/Modelo estilo {n}.jpg',quality=92)
    br.close()
