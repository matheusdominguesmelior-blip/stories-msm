# Carrossel panoramico v4 (estilo D6): foto como fundo, degrade longo marinho, 65% da foto numa tela e 35% na seguinte.
# 8 telas 1080x1350. Tema: imovel em 2027. Avulso, nao vai para a fila.
import base64,io,os
from playwright.sync_api import sync_playwright
from PIL import Image
d=os.path.dirname(os.path.abspath(__file__))+'/'
out=d+'../fila/avulsos/carrossel-2027';os.makedirs(out,exist_ok=True)
b=lambda f:f'data:image/{"png" if f.endswith("png") else "jpeg"};base64,'+base64.b64encode(open(d+f,'rb').read()).decode()
LB=b('logo-melior.png')
NAVY,RED,EM,SOFT='#15181e','#d5101f','#ff3b47','#d5d8de'  # NAVY = chumbo escuro (pedido do Matheus)
W,H=1080,1350
PW=1662   # largura da foto: 65% (1080) na tela A e 35% (582) na tela B
FOTOS=[('comercial/predio-comercial-vidro-05.jpg','50% 62%'),('comercial/predio-comercial-fachada-moderna-04.jpg','50% 45%'),('comercial/predio-comercial-torre-03.jpg','50% 55%'),('comercial/predio-comercial-ceu-azul-01.jpg','50% 100%')]
T=[
('IMÓVEL EM 2027','Imóvel em 2027: o que tu precisa saber <em>antes</em>','Arrasta pro lado e vê os números.',''),
('SELIC','Selic parada em <em>13,75%</em>','Em 9/12 o Copom manteve a taxa pela segunda vez seguida e não disse quando os cortes voltam.','Fonte: Agência Brasil, 09/12/2026'),
('FINANCIAMENTO','Financiamento: taxas de <em>10,26% a 15%</em> ao ano','É a faixa das taxas mínimas dos grandes bancos, mais TR.','Fonte: MySide, tabela de 11/2026'),
('A CONTA','De <em>R$&nbsp;643&nbsp;mil</em> a <em>R$&nbsp;997&nbsp;mil</em> só de juros','Financiar R$&nbsp;500 mil em 20 anos, com taxas de 10,26% a 15% ao ano.','Simulação própria: tabela Price, sem TR, seguros e tarifas'),
('CONSÓRCIO DE IMÓVEL','No consórcio de imóvel <em>não tem juros</em>','Taxa de administração (22% nos grupos de 180 a 220 meses) e 1% de fundo de reserva, que volta no fim do grupo.',''),
('MEIA PARCELA','Comece pagando <em>meia parcela</em>','Carta de R$&nbsp;100 mil, 180 meses: parcela cheia de R$&nbsp;683. Meia parcela até a contemplação: R$&nbsp;341,50.','Exemplo do plano de 180 meses'),
('REAJUSTE','Reajustou a parcela, <em>reajustou o crédito</em>','Uma vez por ano, 5% fixo: parcela e crédito sobem juntos, acompanhando o preço do bem.',''),
('TEU PLANO','Qual é o teu plano para <em>2027?</em>','Me chama que eu faço a tua simulação.',''),
]
P=[]
for i in range(8): P.append(f'<div style="left:{i*W}px;top:0;width:{W}px;height:{H}px;background:{NAVY}"></div>')
# fotos: comecam na borda esquerda da tela A (65% nela) e terminam 582px dentro da tela B (35%), com a ponta final esfumada
for k,(f,pos) in enumerate(FOTOS):
    x=2*k*W
    P.append(f'<div style="left:{x}px;top:0;width:{PW}px;height:{H}px;background:url({b("fotos/banco/"+f)}) {pos}/cover;-webkit-mask-image:linear-gradient(to right,#000 80%,transparent 100%);mask-image:linear-gradient(to right,#000 80%,transparent 100%)"></div>')
for i in range(8):
    x=i*W
    # degrade longo (floor fade) + escurecimento no topo para logo e @
    P.append(f'<div style="left:{x}px;top:0;width:{W}px;height:{H}px;background:linear-gradient(rgba(21,24,30,.7),rgba(21,24,30,.3) 10%,rgba(21,24,30,0) 20%,rgba(21,24,30,0) 38%,rgba(21,24,30,.45) 50%,rgba(21,24,30,.78) 60%,{NAVY} 84%)"></div>')
    t=T[i]
    P.append(f'<img src="{LB}" style="left:{x+96}px;top:90px;width:130px">')
    P.append(f'<div style="left:{x+W-96-500}px;width:500px;text-align:right;top:140px;font-size:30px;font-weight:600;letter-spacing:.04em;color:#fff;text-shadow:0 2px 12px rgba(0,0,0,.6)">@msm.domingues</div>')
    P.append(f'<div style="left:{x+96}px;width:888px;bottom:{H-(1230 if i<7 else 1060)}px"><div style="position:static;font-size:24px;letter-spacing:.3em;font-weight:700;color:#fff;text-shadow:0 2px 12px rgba(0,0,0,.85);margin-bottom:22px">{t[0]}</div><div style="position:static;width:120px;height:10px;background:{RED};margin-bottom:28px"></div><div class=h>{t[1]}</div><div class=p>{t[2]}</div></div>')
    if t[3]: P.append(f'<div style="left:{x+96}px;top:1290px;width:700px;font-size:22px;color:{SOFT};opacity:.9">{t[3]}</div>')
    P.append(f'<div style="left:{x+W-96-200}px;width:200px;text-align:right;top:1288px;font-size:26px;font-weight:700;color:#fff">{i+1:02d}/08{"  →" if i<7 else ""}</div>')
P.append(f'<div style="left:{7*W+96}px;top:1100px;width:888px;height:110px;background:{RED};border-radius:24px;display:flex;align-items:center;justify-content:center;gap:24px;font-size:30px;color:#fff">WhatsApp<b style="font-size:42px">(53) 99945-8225</b></div>')
html=f'''<html><meta charset="utf-8"><style>*{{margin:0;box-sizing:border-box}}body{{width:{8*W}px;height:{H}px;position:relative;overflow:hidden;background:{NAVY};font-family:Inter,sans-serif;color:#fff}}div,img{{position:absolute}}
.h{{position:static;font-size:92px;font-weight:900;line-height:1.05;letter-spacing:-3px;text-shadow:0 3px 18px rgba(0,0,0,.5)}}.h em{{font-style:normal;color:{EM}}}.p{{position:static;margin-top:26px;font-size:38px;line-height:1.38;color:{SOFT};font-weight:500}}</style><body>{''.join(P)}</body></html>'''
with sync_playwright() as p:
    br=p.chromium.launch();pg=br.new_page(viewport={'width':8*W,'height':H})
    pg.set_content(html);pg.evaluate('document.fonts.ready');pg.wait_for_timeout(800)
    im=Image.open(io.BytesIO(pg.screenshot())).convert('RGB')
    for i in range(8): im.crop((i*W,0,(i+1)*W,H)).save(f'{out}/Carrossel {i+1}.jpg',quality=92)
    im.resize((8*W//4,H//4)).save(out+'/panorama-previa.jpg',quality=85)
    br.close()
