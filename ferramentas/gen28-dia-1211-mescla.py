# Previa do dia 2026-12-11 com a mescla de estilos (D, A, C) e fotos novas do banco. Mesmos temas dos itens aguardando aprovacao.
import base64,io,os,sys
from playwright.sync_api import sync_playwright
from PIL import Image
d=os.path.dirname(os.path.abspath(__file__))+'/'
out=sys.argv[1] if len(sys.argv)>1 else d+'../modelos/2026-12-11-mescla'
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
itens=[
 D('imoveis/terreno-lote-gramado-10.jpg','50% 50%','Começa pelo<br><em>terreno?</em>','Terreno também entra no consórcio<br>de imóvel. Depois vem a obra.'),
 C('veiculos/carro-suv-campo-04.jpg','50% 60%','VEÍCULO','E se for veículo,<br>não precisa ser<br><em>zero km</em>','Entram no consórcio veículos leves<br>com até 10 anos de uso.<br>Caminhões e ônibus, até 15 anos.',stop=1060,ov='rgba(7,11,36,.85),rgba(7,11,36,.6) 45%,rgba(7,11,36,.15) 62%,rgba(7,11,36,.55)'),
 A('imoveis/casa-moderna-jardim-06.jpg','50% 50%','VENCIMENTO','A parcela vence<br>todo <em>dia 10</em>','Põe no calendário e organiza o teu mês com antecedência.'),
 D('imoveis/casas-rua-residencial-04.jpg','50% 50%','Prazo longo<br><em>assusta?</em>','Prazo maior, parcela menor.<br>Tu escolhe o grupo que cabe no mês.'),
 A('imoveis/casa-moderna-sobrado-03.jpg','50% 50%','CRÉDITO DE IMÓVEL','Qual <em>crédito</em><br>cabe no plano?','Imóvel: de R$ 100 mil a R$ 1,5 milhão. Tu escolhe o valor do teu plano.'),
]
with sync_playwright() as p:
    br=p.chromium.launch();pg=br.new_page(viewport={'width':1080,'height':1920})
    for n,h in enumerate(itens,1):
        pg.set_content(h);pg.evaluate('document.fonts.ready')
        Image.open(io.BytesIO(pg.screenshot())).convert('RGB').save(f'{out}/0{n}.jpg',quality=92)
    br.close()
