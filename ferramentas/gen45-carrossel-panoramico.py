# Carrossel panoramico (sem costura) 8 telas 1080x1350, v2: fotos grandes de imoveis atravessando as divisas.
# Tema: imovel em 2027. Avulso, nao vai para a fila.
import base64,io,os
from playwright.sync_api import sync_playwright
from PIL import Image
d=os.path.dirname(os.path.abspath(__file__))+'/'
out=d+'../fila/avulsos/carrossel-2027';os.makedirs(out,exist_ok=True)
b=lambda f:f'data:image/{"png" if f.endswith("png") else "jpeg"};base64,'+base64.b64encode(open(d+f,'rb').read()).decode()
LB,LA=b('logo-melior.png'),b('logo-melior-azul.png')
NAVY,RED,CREAM='#0a1f4d','#d5101f','#f4eee1'
W,H=1080,1350
bg=[NAVY,NAVY,CREAM,CREAM,NAVY,NAVY,CREAM,CREAM]
# fotos que atravessam as divisas 1|2 (embaixo), 3|4 (em cima), 5|6 (embaixo), 7|8 (em cima)
PH=[(1,'imoveis/apartamento-predios-ceu-08.jpg','50% 88%','bottom'),(3,'imoveis/casa-moderna-sobrado-03.jpg','50% 62%','top'),
    (5,'imoveis/casa-fachada-azul-01.jpg','50% 45%','bottom'),(7,'imoveis/rural-fazenda-paisagem-13.jpg','50% 55%','top')]
PW=1000;PHH=480
T=[ # kicker, titulo, apoio, nota, zona do texto, largura
('IMÓVEL EM 2027','Imóvel em 2027: o que tu precisa saber <em>antes</em>','Arrasta pro lado e vê os números.','','top',888),
('SELIC','Selic parada em <em>13,75%</em>','Em 9/12 o Copom manteve a taxa pela segunda vez seguida e não disse quando os cortes voltam.','Fonte: Agência Brasil, 09/12/2026','top',760),
('FINANCIAMENTO','Financiamento: taxas de <em>10,26% a 15%</em> ao ano','É a faixa das taxas mínimas dos grandes bancos, mais TR.','Fonte: MySide, tabela de 11/2026','bot',888),
('A CONTA','De <em>R$&nbsp;643&nbsp;mil</em> a <em>R$&nbsp;997&nbsp;mil</em> só de juros','Financiar R$ 500 mil em 20 anos, com taxas de 10,26% a 15% ao ano.','Simulação própria: tabela Price, sem TR, seguros e tarifas','bot',760),
('CONSÓRCIO DE IMÓVEL','No consórcio de imóvel <em>não tem juros</em>','O custo é a taxa de administração (22% nos grupos de 180 a 220 meses) e 1% de fundo de reserva, que volta no fim do grupo.','','top',888),
('MEIA PARCELA','Comece pagando <em>meia parcela</em>','Carta de R$ 100 mil, 180 meses: parcela cheia de R$ 683. Meia parcela até a contemplação: R$ 341,50.','Exemplo do plano de 180 meses','top',760),
('REAJUSTE','Reajustou a parcela, <em>reajustou o crédito</em>','Uma vez por ano, 5% fixo: parcela e crédito sobem juntos, acompanhando o preço do bem.','','bot',888),
('TEU PLANO','Qual é o teu plano para <em>2027?</em>','Me chama que eu faço a tua simulação.','','bot',888),
]
P=[]
for i in range(8): P.append(f'<div style="left:{i*W}px;top:0;width:{W}px;height:{H}px;background:{bg[i]}"></div>')
# circulos vermelhos nas divisas sem foto (2|3, 4|5, 6|7), atravessando as telas
for k,cy in ((2,560),(4,1050),(6,560)):
    P.append(f'<div style="left:{k*W-200}px;top:{cy-200}px;width:400px;height:400px;border-radius:50%;background:{RED}"></div>')
    P.append(f'<div style="left:{k*W-110}px;top:{cy-110}px;width:220px;height:220px;border-radius:50%;border:6px solid {"#fff" if False else (CREAM if bg[k]!=CREAM else NAVY)};opacity:.9"></div>')
# fotos grandes atravessando a divisa
for k,f,pos,zona in PH:
    y=780 if zona=='bottom' else 250
    P.append(f'<div style="left:{k*W-PW//2}px;top:{y}px;width:{PW}px;height:{PHH+ (0 if zona=="bottom" else 0)}px;border-radius:40px;background:url({b("fotos/banco/"+f)}) {pos}/cover;box-shadow:0 14px 36px rgba(0,0,0,.35);border:10px solid {RED}"></div>')
for i in range(8):
    x=i*W;dark=bg[i]==NAVY
    tc,em,bc,atc=('#fff','#ff3b47','#c9d3ee','#fff') if dark else (NAVY,RED,NAVY,NAVY)
    t=T[i]
    P.append(f'<img src="{LB if dark else LA}" style="left:{x+96}px;top:90px;width:130px">')
    P.append(f'<div style="left:{x+W-96-500}px;width:500px;text-align:right;top:140px;font-size:30px;font-weight:600;letter-spacing:.04em;color:{atc}">@msm.domingues</div>')
    top=270 if t[4]=='top' else 790
    P.append(f'<div style="left:{x+96}px;top:{top}px;width:{t[5]}px;display:flex;flex-direction:column;gap:26px"><div style="position:static;font-size:26px;letter-spacing:.3em;font-weight:700;color:{em}">{t[0]}</div><div class=h style="position:static;color:{tc};--em:{em}">{t[1]}</div><div class=p style="position:static;color:{bc}">{t[2]}</div></div>')
    if t[3]:P.append(f'<div style="left:{x+96}px;top:1298px;width:700px;font-size:24px;color:{bc};opacity:.85">{t[3]}</div>')
    P.append(f'<div style="left:{x+W-96-200}px;width:200px;text-align:right;top:1298px;font-size:26px;font-weight:700;color:{atc}">{i+1:02d}/08</div>')
# botao no ultimo slide
P.append(f'<div style="left:{7*W+96}px;top:1120px;width:888px;height:130px;background:{RED};border-radius:24px;display:flex;align-items:center;justify-content:center;gap:24px;font-size:32px;color:#fff">WhatsApp<b style="font-size:44px">(53) 99945-8225</b></div>')
html=f'''<html><meta charset="utf-8"><style>*{{margin:0;box-sizing:border-box}}body{{width:{8*W}px;height:{H}px;position:relative;overflow:hidden;font-family:Inter,sans-serif}}
div,img{{position:absolute}}.h{{font-size:86px;line-height:1.04;font-weight:900;letter-spacing:-3px}}.h em{{font-style:normal;color:var(--em)}}.p{{font-size:40px;line-height:1.38;font-weight:500}}</style><body>{''.join(P)}</body></html>'''
with sync_playwright() as p:
    br=p.chromium.launch();pg=br.new_page(viewport={'width':8*W,'height':H})
    pg.set_content(html);pg.evaluate('document.fonts.ready');pg.wait_for_timeout(600)
    im=Image.open(io.BytesIO(pg.screenshot())).convert('RGB')
    for i in range(8): im.crop((i*W,0,(i+1)*W,H)).save(f'{out}/Carrossel {i+1}.jpg',quality=92)
    im.resize((8*W//4,H//4)).save(out+'/panorama-previa.jpg',quality=85)
    br.close()
