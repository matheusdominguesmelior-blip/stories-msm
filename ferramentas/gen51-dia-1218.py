# Dia 2026-12-18: mescla D, A, D (D6), C, D preto, com fotos do banco.
import base64,io,os,sys
from playwright.sync_api import sync_playwright
from PIL import Image
d=os.path.dirname(os.path.abspath(__file__))+'/'
out=sys.argv[1] if len(sys.argv)>1 else d+'../fila/2026-12-18'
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
itens=[
 D('imoveis/apartamento-predio-moderno-07.jpg','60% 100%','Sair da casa<br>dos pais:<br>planeja teu<br>primeiro <em>imóvel</em>','Com o consórcio de imóvel,<br>tu paga por mês e compra<br>à vista com a carta. Sem juros.',size=108,grad='linear-gradient(rgba(0,0,0,.78),rgba(0,0,0,.72) 56%,rgba(0,0,0,0) 72%,rgba(0,0,0,.6))'),
 A('veiculos/barco-lancha-branca-12.jpg','50% 50%','NÁUTICA','Lancha também<br>entra no consórcio<br>de <em>veículo</em>','Compra planejada, mês a mês, sem juros.').replace('top:430px;width:888px','top:970px;width:888px').replace('font-size:92px','font-size:82px').replace('class=ph ','class=ph style="top:-130px;height:2050px;object-position:50% 50%" data-x '),
 D6('imoveis/casa-fachada-amarela-05.jpg','50% 50%','Imóvel de<br>R$ 400 mil:<br>meia parcela<br>de <em>R$ 1.230</em>','Até a contemplação. Grupo de 200 meses.<br>Parcela cheia: R$ 2.460.').replace('top:925px','top:825px').replace('h1{top:970px;font-weight:900;font-size:104px','h1{top:865px;font-weight:900;font-size:96px').replace('top:1350px','top:1320px'),
 C('imoveis/casas-rua-residencial-04.jpg','50% 100%','ENTENDA A PARCELA','Como se calcula<br>a parcela do<br><em>consórcio</em>','Crédito + taxa de administração<br>+ fundo de reserva,<br>divididos pelo número de meses.',stop=900,ov='rgba(7,11,36,.9),rgba(7,11,36,.82) 52%,rgba(7,11,36,.35) 66%,rgba(7,11,36,.75)').replace('font-size:104px','font-size:96px'),
 T('Daqui a um ano,<br>tu vai querer ter<br>começado o plano<br>da <em>casa própria</em>','O tempo passa com ou sem plano.<br>Melhor que passe com um.',108),
]
with sync_playwright() as p:
    br=p.chromium.launch();pg=br.new_page(viewport={'width':1080,'height':1920})
    for n,h in enumerate(itens,1):
        pg.set_content(h);pg.evaluate('document.fonts.ready')
        Image.open(io.BytesIO(pg.screenshot())).convert('RGB').save(f'{out}/0{n}.jpg',quality=92)
    br.close()
