# Dia 2026-12-27: dia so texto (2o do ciclo), sequencia 'prazo longo faz a parcela caber no mes' (conscientizacao).
import base64,io,os,sys
from playwright.sync_api import sync_playwright
from PIL import Image
d=os.path.dirname(os.path.abspath(__file__))+'/'
out=sys.argv[1] if len(sys.argv)>1 else d+'../fila/2026-12-27'
os.makedirs(out,exist_ok=True)
b=lambda f:f'data:image/{"png" if f.endswith("png") else "jpeg"};base64,'+base64.b64encode(open(d+f,'rb').read()).decode()
LB=b('logo-melior.png')
SERIF='"Noto Serif CJK SC",serif'
BASE='''*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;position:relative;font-family:Inter,sans-serif;color:#fff}
div,img,h1,p{position:absolute}.ph{left:0;top:0;width:1080px;height:1920px;object-fit:cover}
.logo{width:150px;left:96px;top:250px}.at{right:96px;top:305px;font-size:30px;font-weight:600;letter-spacing:.04em;text-shadow:0 2px 12px rgba(0,0,0,.7)}
.cta{left:96px;width:888px;top:1510px;height:150px;border-radius:24px;display:flex;align-items:center;justify-content:center;gap:28px;font-size:36px}.cta b{font-size:48px}
h1{left:96px;width:888px;line-height:1.06}'''
def page(css,body): return f'<html><meta charset="utf-8"><style>{BASE}{css}</style><body>{body}<img class=logo src="{LB}"><div class=at>@msm.domingues</div><div class=cta>WhatsApp<b>(53) 99945-8225</b></div></body></html>'
FOTO=lambda f,pos:f'<img class=ph src="{b("fotos/banco/"+f)}" style="object-position:{pos}">'
G=lambda a,b_,c:f'<div style="left:0;top:0;width:1080px;height:1920px;background:{a}"></div>'
TS='text-shadow:0 3px 18px rgba(0,0,0,.75)'
# ---- estilo D (azul e vermelho) ----
D_CSS=f'''h1{{font-weight:900;letter-spacing:-3px;{TS}}}em{{font-style:normal;color:#ff3b47}}.p{{left:96px;width:888px;font-size:42px;line-height:1.4;font-weight:600;{TS}}}.cta{{background:#d5101f}}'''
def D(foto,pos,titulo,apoio,top=470,ptop=None,center=False,size=112,grad=None):
    grad=grad or 'linear-gradient(rgba(0,0,0,.72),rgba(0,0,0,.45) 40%,rgba(0,0,0,0) 56%,rgba(0,0,0,0) 68%,rgba(0,0,0,.6))'
    al='text-align:center;' if center else ''
    ptop=ptop or top+(int(size*1.06*titulo.count('<br>')+size*1.06)+40)
    return page(D_CSS+f'h1{{top:{top}px;font-size:{size}px;{al}}}.p{{top:{ptop}px;{al}}}',FOTO(foto,pos)+G(grad,0,0)+f'<h1>{titulo}</h1><div class=p>{apoio}</div>')
# ---- estilo A (creme, serifa, dourado) ----
def A(foto,pos,kicker,titulo,apoio):
    return page(f'''.card{{left:96px;top:430px;width:888px;background:#F4EEE1;border-radius:12px;padding:64px 60px}}
.k{{position:static;font-size:26px;letter-spacing:.3em;font-weight:700;color:#A8820C;margin-bottom:30px}}
.card h1{{position:static;width:auto;color:#0B1240;font-family:{SERIF};font-weight:700;font-size:92px;line-height:1.05}}.card em{{font-style:normal;color:#A8820C}}
.card .s{{position:static;margin-top:34px;font-size:40px;line-height:1.4;color:#0B1240;border-top:3px solid #0B1240;padding-top:28px}}.cta{{background:#F4EEE1;color:#0B1240}}''',
FOTO(foto,pos)+G('linear-gradient(rgba(0,0,0,.45),rgba(0,0,0,.1) 40%,rgba(0,0,0,.5))',0,0)+f'<div class=card><div class=k>{kicker}</div><h1>{titulo}</h1><div class=s>{apoio}</div></div>')
# ---- estilo C (escuro com dourado) ----
def C(foto,pos,kicker,titulo,apoio,stop=830,ov='rgba(7,11,36,.88),rgba(7,11,36,.7) 50%,rgba(7,11,36,.25) 66%,rgba(7,11,36,.75)'):
    return page(f'''h1{{top:470px;color:#e9ebfb;font-family:{SERIF};font-weight:700;font-size:104px;line-height:1.05;{TS}}}em{{font-style:normal;color:#E8C547}}
.k{{left:96px;top:420px;font-size:28px;letter-spacing:.3em;font-weight:600;color:#E8C547}}
.s{{left:96px;width:860px;font-size:42px;color:#e9ebfb;padding-left:36px;border-left:6px solid #E8C547;line-height:1.35;{TS}}}.cta{{background:#E8C547;color:#070b24;font-weight:700}}''',
FOTO(foto,pos)+G(f'linear-gradient({ov})',0,0)+f'<div class=k>{kicker}</div><h1>{titulo}</h1><div class=s style="top:{stop}px">{apoio}</div>')
def T(titulo,apoio,tam=124):
    return page('body{background:#000}.cta{background:none}h1,p{left:0;width:1080px;text-align:center}.at{text-shadow:none}h1{font-weight:900;letter-spacing:-3px}em{font-style:normal;color:#ff3b47}',
    f'<h1 style="top:600px;font-size:{tam}px;line-height:1.1">{titulo}</h1><p style="top:1180px;font-size:46px;line-height:1.45;font-weight:600">{apoio}</p>')
# D6 (modelo adotado em 09/12): foto ate atras do titulo, degrade longo marinho
def D6(foto,pos,titulo,apoio):
    return page('''body{background:#0a1f4d}.ft{left:0;top:0;width:1080px;height:1500px;object-fit:cover}em{font-style:normal;color:#ff3b47}
.g{left:0;top:0;width:1080px;height:1500px;background:linear-gradient(rgba(10,31,77,.92),rgba(10,31,77,.86) 22%,rgba(10,31,77,0) 38%,rgba(10,31,77,0) 44%,rgba(10,31,77,.84) 62%,#0a1f4d 92%)}
.bar{left:96px;top:925px;width:120px;height:10px;background:#d5101f}h1{top:970px;font-weight:900;font-size:104px;letter-spacing:-3px}
.ap{left:96px;top:1350px;font-size:40px;line-height:1.4;color:#c9d3ee}.cta{background:#d5101f}''',
f'<img class=ft src="{b("fotos/banco/"+foto)}" style="object-position:{pos}"><div class=g></div><div class=bar></div><h1>{titulo}</h1><div class=ap>{apoio}</div>')
def D8(foto,pos,titulo,apoio):
    return page(D_CSS+'.bar{left:96px;top:470px;width:10px;height:380px;background:#d5101f}h1{left:140px;top:460px;width:844px;font-size:100px}.p{left:140px;top:890px;width:844px;font-size:40px;color:#e6ecff}',
    FOTO(foto,pos)+G('linear-gradient(rgba(10,31,77,.92),rgba(10,31,77,.86) 40%,rgba(10,31,77,.72) 54%,rgba(10,31,77,.3) 64%,rgba(10,31,77,0) 72%,rgba(10,31,77,.55) 82%,rgba(10,31,77,.95) 92%)',0,0)+f'<div class=bar></div><h1>{titulo}</h1><div class=p>{apoio}</div>')
def X(body):
    return page('body{background:#000}.cta{background:none}.at{text-shadow:none}em{font-style:normal;color:#ff3b47}h1,p{margin:0;font-weight:900;letter-spacing:-3px;line-height:1.04}p.s{font-weight:600;letter-spacing:0;line-height:1.4;color:#fff}',body)
L='left:96px;width:888px;text-align:left;'
R='left:96px;width:888px;text-align:right;'
C_='left:0;width:1080px;text-align:center;'
itens=[
 X(f'<p class=s style="{L}top:470px;font-size:42px;font-weight:600;color:#c9c9c9">Poucos compram um imóvel<br>com um mês de salário.</p><h1 style="{L}top:640px;font-size:124px;letter-spacing:-5px">Patrimônio grande se divide em <em>parcelas</em> pequenas.</h1>'),
 X(f'<p style="{C_}top:520px;font-size:44px;font-weight:700;letter-spacing:0;line-height:1.3">No consórcio de imóvel,<br>o prazo longo faz a parcela caber no</p><h1 style="{C_}top:690px;font-size:290px;letter-spacing:-11px"><em>mês.</em></h1><p class=s style="{C_}top:1060px;font-size:40px;color:#c9c9c9">O crédito é dividido em mais meses,<br>então cada parcela fica menor.<br>Sem juros (tem taxa de administração).</p>'),
 X(f'<p class=s style="{R}top:470px;font-size:46px;font-weight:700;color:#c9c9c9">Imóvel de R$ 300 mil: meia parcela de</p><h1 style="{R}top:560px;font-size:176px;letter-spacing:-7px"><em>R$ 922,50</em></h1><p class=s style="{R}top:800px;font-size:50px;font-weight:700">até a contemplação, em 200 meses.</p><p class=s style="{R}top:950px;font-size:40px;color:#c9c9c9">Parcela cheia: R$ 1.845.<br>Sem juros, com taxa de administração.</p>'),
 X(f'<h1 style="{L}top:470px;font-size:112px;letter-spacing:-4px">No consórcio, tu escolhe o <em>crédito e o prazo</em> que cabem no teu mês.</h1><p class=s style="{L}top:1140px;font-size:42px;color:#c9c9c9">Imóvel em grupos de 180 a 240 meses,<br>conforme a faixa de crédito.</p>'),
 X(f'<h1 style="{L}top:470px;font-size:104px;letter-spacing:-4px">Descobre quanto cabe no teu mês e monta o plano do teu <em>imóvel.</em></h1><p class=s style="{L}top:1130px;font-size:42px;color:#c9c9c9">Conta pra gente o valor que cabe<br>e a gente monta o plano contigo.</p><div style="left:96px;top:1470px;width:888px"><div style="position:static;font-size:30px;font-weight:700;letter-spacing:.22em;color:#ff3b47;margin-bottom:12px">CHAMA NO WHATSAPP</div><div style="position:static;font-size:84px;font-weight:900;letter-spacing:-2px;line-height:1.05">(53) 99945-8225</div></div>'),
]
CTA='<div class=cta>WhatsApp<b>(53) 99945-8225</b></div>'
itens=[h.replace(CTA,'') for h in itens]
with sync_playwright() as p:
    br=p.chromium.launch();pg=br.new_page(viewport={'width':1080,'height':1920})
    for n,h in enumerate(itens,1):
        pg.set_content(h);pg.evaluate('document.fonts.ready')
        Image.open(io.BytesIO(pg.screenshot())).convert('RGB').save(f'{out}/0{n}.jpg',quality=92)
    br.close()
