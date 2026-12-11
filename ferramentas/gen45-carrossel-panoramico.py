# Carrossel panoramico (sem costura) 8 telas 1080x1350. Tema: imovel em 2027. Avulso, nao vai para a fila.
import base64,io,os
from playwright.sync_api import sync_playwright
from PIL import Image
d=os.path.dirname(os.path.abspath(__file__))+'/'
out=d+'../fila/avulsos/carrossel-2027';os.makedirs(out,exist_ok=True)
b=lambda f:f'data:image/{"png" if f.endswith("png") else "jpeg"};base64,'+base64.b64encode(open(d+f,'rb').read()).decode()
LB,LA=b('logo-melior.png'),b('logo-melior-azul.png')
NAVY,RED,CREAM='#0a1f4d','#d5101f','#f4eee1'
W,H=1080,1350
bg=[NAVY,CREAM,NAVY,RED,CREAM,NAVY,CREAM,NAVY]
border={1:RED,2:RED,3:CREAM,4:NAVY,5:RED,6:RED,7:RED}
fotos=['apartamento-predio-moderno-07','terreno-lote-gramado-10','rural-casa-colina-12','obra-casa-em-construcao-14','reforma-apartamento-interior-15','terreno-campo-aberto-09','rural-casa-vermelha-campo-11']
fotos=['imoveis/'+f+'.jpg' for f in fotos]
T=[
('IMÓVEL EM 2027','Imóvel em 2027: o que tu precisa saber <em>antes</em>','Arrasta pro lado e vê os números.',''),
('SELIC','Selic parada em <em>13,75%</em>','Em 9/12 o Copom manteve a taxa pela segunda vez seguida e não disse quando os cortes voltam.','Fonte: Agência Brasil, 09/12/2026'),
('FINANCIAMENTO','Financiamento: taxas de <em>10,26% a 15%</em> ao ano','É a faixa das taxas mínimas dos grandes bancos, mais TR.','Fonte: MySide, tabela de 11/2026'),
('A CONTA','De <em>R$ 643 mil</em> a <em>R$ 997 mil</em> só de juros','Financiar R$ 500 mil em 20 anos, com taxas de 10,26% a 15% ao ano.','Simulação própria: tabela Price, sem TR, seguros e tarifas'),
('CONSÓRCIO DE IMÓVEL','No consórcio de imóvel <em>não tem juros</em>','O custo é a taxa de administração (22% nos grupos de 180 a 220 meses) e 1% de fundo de reserva, que volta no fim do grupo.',''),
('MEIA PARCELA','Comece pagando <em>meia parcela</em>','Carta de R$ 100 mil, 180 meses: parcela cheia de R$ 683. Meia parcela até a contemplação: R$ 341,50.','Exemplo do plano de 180 meses'),
('REAJUSTE','Reajustou a parcela, <em>reajustou o crédito</em>','Uma vez por ano, 5% fixo: parcela e crédito sobem juntos, acompanhando o preço do bem.',''),
('TEU PLANO','Qual é o teu plano para <em>2027?</em>','Me chama que eu faço a tua simulação.',''),
]
def slide(i):
    t=T[i];dark=bg[i]!=CREAM
    tc,em,bc=('#fff','#ff3b47','#c9d3ee') if bg[i]==NAVY else (('#fff',NAVY,'#fff') if bg[i]==RED else (NAVY,RED,NAVY))
    return t,tc,em,bc
parts=[]
for i in range(8):
    x=i*W
    parts.append(f'<div style="left:{x}px;top:0;width:{W}px;height:{H}px;background:{bg[i]}"></div>')
for k in range(1,8):
    x=k*W;r=200;bw=16
    parts.append(f'<div style="left:{x-r}px;top:{1055-r}px;width:{2*r}px;height:{2*r}px;border-radius:50%;border:{bw}px solid {border[k]};background:url({b("fotos/banco/"+fotos[k-1])}) center/cover;box-shadow:0 10px 30px rgba(0,0,0,.25)"></div>')
for i in range(8):
    x=i*W;t,tc,em,bc=slide(i);dark=bg[i]!=CREAM
    logo=LB if dark else LA;atc='#fff' if dark else NAVY
    parts.append(f'<img src="{logo}" style="left:{x+96}px;top:90px;width:130px">')
    parts.append(f'<div style="left:{x+W-96-500}px;width:500px;text-align:right;top:140px;font-size:30px;font-weight:600;letter-spacing:.04em;color:{atc}">@msm.domingues</div>')
    kc=em if bg[i]!=RED else '#fff'
    parts.append(f'<div style="left:{x+96}px;top:270px;font-size:26px;letter-spacing:.3em;font-weight:700;color:{kc}">{t[0]}</div>')
    parts.append(f'<div style="left:{x+96}px;top:325px;width:888px;display:flex;flex-direction:column;gap:34px"><div class="h{" red" if bg[i]==RED else ""}" style="position:static;color:{tc};--em:{em}">{t[1]}</div><div class=p style="position:static;color:{bc}">{t[2]}</div></div>')
    if t[3]:parts.append(f'<div style="left:{x+96}px;top:1285px;width:760px;font-size:24px;color:{bc};opacity:.85">{t[3]}</div>')
    parts.append(f'<div style="left:{x+W-96-200}px;width:200px;text-align:right;top:1285px;font-size:26px;font-weight:700;color:{atc}">{i+1:02d}/08</div>')
    if i<7:parts.append(f'<div style="left:{x+W-96-60}px;top:1230px;font-size:36px;font-weight:800;color:{atc}">→</div>' if False else '')
cta=f'<div style="left:{7*W+330}px;top:900px;width:654px;height:140px;background:{RED};border-radius:24px;display:flex;align-items:center;justify-content:center;gap:24px;font-size:32px;color:#fff">WhatsApp<b style="font-size:40px">(53) 99945-8225</b></div>'
html=f'''<html><meta charset="utf-8"><style>*{{margin:0;box-sizing:border-box}}body{{width:{8*W}px;height:{H}px;position:relative;overflow:hidden;font-family:Inter,sans-serif}}
div,img{{position:absolute}}.h{{font-size:94px;line-height:1.04;font-weight:900;letter-spacing:-3px}}.h em{{font-style:normal;color:var(--em)}}.red em{{background:#0a1f4d;color:#fff;padding:0 14px;border-radius:14px;white-space:nowrap}}.p{{font-size:42px;line-height:1.4;font-weight:500}}</style><body>{''.join(parts)}{cta}</body></html>'''
with sync_playwright() as p:
    br=p.chromium.launch();pg=br.new_page(viewport={'width':8*W,'height':H})
    pg.set_content(html);pg.evaluate('document.fonts.ready');pg.wait_for_timeout(500)
    im=Image.open(io.BytesIO(pg.screenshot())).convert('RGB')
    for i in range(8): im.crop((i*W,0,(i+1)*W,H)).save(f'{out}/Carrossel {i+1}.jpg',quality=92)
    im.resize((8*W//4,H//4)).save(out+'/panorama-previa.jpg',quality=85)
    br.close()
