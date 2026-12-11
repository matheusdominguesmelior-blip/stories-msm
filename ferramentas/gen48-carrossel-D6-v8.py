# Carrossel panoramico v8 (estilo D6, fundo chumbo): dado gigante por tela, grafico na tela 4, menos texto,
# linha continua + indicador de progresso, grao leve. 8 telas 1080x1350. Avulso, nao vai para a fila.
import base64,io,os
from playwright.sync_api import sync_playwright
from PIL import Image
d=os.path.dirname(os.path.abspath(__file__))+'/'
out=d+'../fila/avulsos/carrossel-2027';os.makedirs(out,exist_ok=True)
b=lambda f:f'data:image/{"png" if f.endswith("png") else "jpeg"};base64,'+base64.b64encode(open(d+f,'rb').read()).decode()
LB=b('logo-melior.png')
BG,RED,EM,SOFT='#15181e','#d5101f','#ff3b47','#d5d8de'
W,H=1080,1350
PW=1662
FOTOS=[('imoveis/casa-moderna-branca-02.jpg','50% 66%'),('imoveis/casa-moderna-sobrado-03.jpg','50% 62%'),('imoveis/casa-moderna-jardim-06.jpg','50% 40%'),('imoveis/casa-fachada-azul-01.jpg','50% 45%')]
NS='&nbsp;'
noise="data:image/svg+xml;base64,"+base64.b64encode(b"<svg xmlns='http://www.w3.org/2000/svg' width='240' height='240'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='2' stitchTiles='stitch'/><feColorMatrix type='saturate' values='0'/></filter><rect width='100%' height='100%' filter='url(#n)'/></svg>").decode()
def _mask(start=0.46):
    stops=[]
    for i in range(0,25):
        t=i/24;al=(1-(6*t**5-15*t**4+10*t**3))**1.15;pos=start+(1-start)*t
        stops.append(f'rgba(0,0,0,{al:.3f}) {pos*100:.1f}%')
    return 'linear-gradient(to right,#000 0%,#000 '+f'{start*100:.1f}%,'+','.join(stops)+')'
MASK=_mask()
K=lambda t:f'<div class=k>{t}</div><div class=bar></div>'
def big(t,size,color='#fff'): return f'<div class=big style="font-size:{size}px;color:{color}">{t}</div>'
H2=lambda t,s=56:f'<div class=h2 style="font-size:{s}px">{t}</div>'
PP=lambda t:f'<div class=p>{t}</div>'
# grafico da tela 4: custo em juros de R$ 500 mil em 20 anos (tabela Price), proporcional aos valores 642.720 e 997.274
chart=f'''<div class=row><div class=lbl>Taxa de 10,26% ao ano</div><div class=barv style="width:{int(888*642720/997274)}px;background:#e9ecf1;color:#15181e">R$&nbsp;643&nbsp;mil</div></div>
<div class=row><div class=lbl>Taxa de 15% ao ano</div><div class=barv style="width:888px;background:{RED};color:#fff">R$&nbsp;997&nbsp;mil</div></div>'''
cols=f'''<div class=cols><div><div class=big style="font-size:150px;color:#fff">22%</div><div class=cl>taxa de administração, nos grupos de 180 a 220 meses</div></div><div><div class=big style="font-size:150px;color:{EM}">1%</div><div class=cl>fundo de reserva, que volta no fim do grupo</div></div></div>'''
S=[ # (html da pilha, nota de rodape)
 (K('IMÓVEL EM 2027')+big('2027',250)+H2('O que tu precisa saber <em>antes</em>',60)+PP('Arrasta pro lado e vê os números.'),''),
 (K('SELIC')+big('13,75%',210,EM)+H2('Selic parada',56)+PP('Em 9/12 o Copom manteve a taxa pela segunda vez seguida e não disse quando os cortes voltam.'),'Fonte: Agência Brasil, 09/12/2026'),
 (K('FINANCIAMENTO')+big('10,26%'+NS+'a'+NS+'15%',116)+H2('ao ano nas taxas mínimas dos grandes bancos',50)+PP('Financiamento imobiliário, mais TR.'),'Fonte: MySide, tabela de 11/2026'),
 (K('A CONTA')+H2('Financiar R$'+NS+'500&nbsp;mil em 20 anos: quanto vai só de <em>juros</em>',54)+chart,'Simulação própria: tabela Price, sem TR, seguros e tarifas'),
 (K('CONSÓRCIO DE IMÓVEL')+H2('Consórcio de imóvel: <em>não tem juros</em>',50)+cols,''),
 (K('MEIA PARCELA')+big('R$'+NS+'341,50',150)+H2('meia parcela até a contemplação',52)+PP('Carta de R$'+NS+'100&nbsp;mil, 180 meses. Parcela cheia: R$'+NS+'683.'),'Exemplo do plano de 180 meses'),
 (K('REAJUSTE')+big('5%',250,EM)+H2('ao ano, fixo: reajustou a parcela, <em>reajustou o crédito</em>',52)+PP('Os dois sobem juntos, acompanhando o preço do bem.'),''),
 (K('TEU PLANO')+H2('Qual é o teu plano para <em>2027?</em>',92)+PP('Me chama que eu faço a tua simulação.'),''),
]
L1=[];L2=[];L3=[];L4=[]
for i in range(8): L1.append(f'<div style="left:{i*W}px;top:0;width:{W}px;height:{H}px;background:{BG}"></div>')
for k,(f,pos) in enumerate(FOTOS):
    L1.append(f'<div style="left:{2*k*W}px;top:0;width:{PW}px;height:{H}px;background:url({b("fotos/banco/"+f)}) {pos}/cover;-webkit-mask-image:{MASK};mask-image:{MASK}"></div>')
L2.append(f'<div style="left:0;top:0;width:{8*W}px;height:{H}px;background:url({noise});opacity:.22;mix-blend-mode:overlay"></div>')
for i in range(8):
    x=i*W
    L2.append(f'<div style="left:{x}px;top:0;width:{W}px;height:{H}px;background:linear-gradient(rgba(21,24,30,.22),rgba(21,24,30,0) 12%,rgba(21,24,30,0) 52%,rgba(21,24,30,.24) 62%,rgba(21,24,30,.5) 76%,rgba(21,24,30,.68) 90%,rgba(21,24,30,.74) 100%)"></div>')
    html,note=S[i]
    L3.append(f'<img src="{LB}" style="left:{x+96}px;top:90px;width:112px">')
    L3.append(f'<div style="left:{x+W-96-500}px;width:500px;text-align:right;top:132px;font-size:28px;font-weight:600;letter-spacing:.04em;color:#fff;text-shadow:0 2px 12px rgba(0,0,0,.6)">@msm.domingues</div>')
    L3.append(f'<div class=stack style="left:{x+96}px;width:888px;bottom:{H-(1190 if i<7 else 1050)}px">{html}</div>')
    if note: L3.append(f'<div style="left:{x+96}px;top:1292px;width:640px;font-size:22px;color:{SOFT};opacity:.9">{note}</div>')
    dots=''.join(f'<div style="position:static;height:10px;border-radius:5px;width:{34 if j==i else 10}px;background:{RED if j==i else "rgba(255,255,255,.45)"}"></div>' for j in range(8))
    L3.append(f'<div style="left:{x+W-96-200}px;width:200px;top:1296px;height:10px;display:flex;gap:8px;justify-content:flex-end">{dots}</div>')
# linha continua que atravessa todas as divisas
L3.append(f'<div style="left:96px;top:1236px;width:{8*W-192}px;height:3px;background:{RED};opacity:.9"></div>')
L3.append(f'<div style="left:{7*W+96}px;top:1075px;width:888px;height:110px;background:{RED};border-radius:24px;display:flex;align-items:center;justify-content:center;gap:24px;font-size:30px;color:#fff">WhatsApp<b style="font-size:42px">(53) 99945-8225</b></div>')
css=f'''*{{margin:0;box-sizing:border-box}}body{{width:{8*W}px;height:{H}px;position:relative;overflow:hidden;background:{BG};font-family:Inter,sans-serif;color:#fff}}div,img{{position:absolute}}
.stack div{{position:static}}.k{{font-size:24px;letter-spacing:.3em;font-weight:700;color:#fff;text-shadow:0 2px 12px rgba(0,0,0,.85);margin-bottom:18px}}.bar{{width:120px;height:10px;background:{RED};margin-bottom:22px}}
.big{{font-weight:900;line-height:.95;letter-spacing:-6px;text-shadow:0 3px 8px rgba(0,0,0,.55),0 6px 30px rgba(0,0,0,.6);margin-bottom:14px}}
.h2{{font-weight:800;line-height:1.1;letter-spacing:-1.5px;text-shadow:0 2px 8px rgba(0,0,0,.6),0 4px 22px rgba(0,0,0,.55)}}.h2 em{{font-style:normal;color:{EM}}}
.p{{margin-top:22px;font-size:36px;line-height:1.38;color:#eceef2;font-weight:500;text-shadow:0 2px 8px rgba(0,0,0,.7),0 3px 18px rgba(0,0,0,.5)}}
.row{{margin-top:26px}}.lbl{{font-size:28px;font-weight:600;color:{SOFT};margin-bottom:10px}}.barv{{height:78px;border-radius:14px;display:flex;align-items:center;padding:0 26px;font-size:44px;font-weight:900;letter-spacing:-1px}}
.cols{{display:flex;gap:48px;margin-top:20px}}.cols>div{{width:420px}}.cl{{font-size:28px;line-height:1.3;color:{SOFT};font-weight:500}}'''
html=f'<html><meta charset="utf-8"><style>{css}</style><body>{"".join(L1+L2+L3)}</body></html>'
with sync_playwright() as p:
    br=p.chromium.launch();pg=br.new_page(viewport={'width':8*W,'height':H})
    pg.set_content(html);pg.evaluate('document.fonts.ready');pg.wait_for_timeout(900)
    im=Image.open(io.BytesIO(pg.screenshot())).convert('RGB')
    for i in range(8): im.crop((i*W,0,(i+1)*W,H)).save(f'{out}/Carrossel {i+1}.jpg',quality=92)
    im.resize((8*W//4,H//4)).save(out+'/panorama-previa.jpg',quality=85)
    br.close()
