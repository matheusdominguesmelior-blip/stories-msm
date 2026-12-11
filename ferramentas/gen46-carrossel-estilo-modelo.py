# Carrossel panoramico v3, 8 telas 1080x1350, baseado na estrutura do modelo vermelho/bege enviado pelo Matheus
# (titulo condensado caixa alta, circulo de numero, padroes zigue-zague/listras, formas arredondadas atravessando as divisas).
import base64,io,os
from playwright.sync_api import sync_playwright
from PIL import Image
d=os.path.dirname(os.path.abspath(__file__))+'/'
out=d+'../fila/avulsos/carrossel-2027';os.makedirs(out,exist_ok=True)
b=lambda f:f'data:image/{"png" if f.endswith("png") else "jpeg"};base64,'+base64.b64encode(open(d+f,'rb').read()).decode()
LB,LA=b('logo-melior.png'),b('logo-melior-azul.png')
NAVY,RED,CREAM='#0a1f4d','#d5101f','#f4eee1'
W,H=1080,1350
zig="data:image/svg+xml;base64,"+base64.b64encode(b"<svg xmlns='http://www.w3.org/2000/svg' width='44' height='28'><path d='M0 8 L11 0 L22 8 L33 0 L44 8 M0 22 L11 14 L22 22 L33 14 L44 22' fill='none' stroke='#d5101f' stroke-width='5'/></svg>").decode()
P=[]
def box(x,y,w,h,style='',inner=''): P.append(f'<div style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{style}">{inner}</div>')
def photo(x,y,w,h,f,pos,rad,extra=''): box(x,y,w,h,f'background:url({b("fotos/banco/imoveis/"+f)}) {pos}/cover;border-radius:{rad};{extra}')
def text(x,y,w,html,style): P.append(f'<div style="left:{x}px;top:{y}px;width:{w}px;{style}">{html}</div>')
def num(x0,x,y,n,dark_bg=False):
    box(x0+x,y,120,120,f'background:{NAVY};border-radius:50%;display:flex;align-items:center;justify-content:center;color:#fff;font-family:Anton;font-size:52px;letter-spacing:1px',f'{n:02d}')
    if n<8: text(x0+x,y+135,120,'→',f'text-align:center;font-size:60px;font-weight:300;color:{"#fff" if dark_bg else NAVY}')
def title(x0,x,y,w,html,color,size=104):
    text(x0+x,y,w,html,f'font-family:Anton;font-size:{size}px;line-height:1.04;text-transform:uppercase;color:{color};letter-spacing:1px')
def body(x0,x,y,w,html,color,size=38):
    text(x0+x,y,w,html,f'font-family:Inter;font-size:{size}px;line-height:1.38;font-weight:500;color:{color}')
def foot(x0,note,color):
    if note: text(x0+96,1296,640,note,f'font-size:22px;color:{color};opacity:.85')
    text(x0+W-96-340,1292,340,'@msm.domingues',f'text-align:right;font-size:26px;font-weight:700;color:{color}')
def logo(x0,x,y,dark): P.append(f'<img src="{LB if dark else LA}" style="left:{x0+x}px;top:{y}px;width:118px">')
X=[i*W for i in range(8)]
for i in range(8): box(X[i],0,W,H,f'background:{CREAM if i in (0,1,3,4,6) else RED}')
# ---------- Tela 1: bloco vermelho + foto atravessando 1|2
box(X[0],0,760,860,f'background:{RED};border-radius:0 0 90px 0')
logo(X[0],96,90,True)
title(X[0],96,250,640,'Imóvel em 2027: o que tu precisa saber <span style="color:#ffd6a5">antes</span>','#fff',96)
body(X[0],96,760,560,'Arrasta pro lado e vê os números.','#fff',34)
num(X[0],850,90,1)
box(X[0]-130,1030,260,260,f'background:{NAVY};border-radius:50%')
box(X[0]+300,1262,36,36,f'background:{RED};border-radius:50%')
photo(X[0]+420,860,1000,380,'apartamento-predios-ceu-08.jpg','50% 78%','70px',f'box-shadow:0 12px 30px rgba(0,0,0,.25)')
foot(X[0],'',NAVY)
# ---------- Tela 2: cream + faixa zigue-zague
box(X[1]+800,300,280,540,f"background-color:{CREAM};background-image:url('{zig}');border-radius:90px 0 0 90px;border:5px solid {RED};border-right:none")
logo(X[1],96,90,False)
title(X[1],96,250,640,'Selic parada em <span style="color:'+RED+'">13,75%</span>',NAVY,104)
body(X[1],96,500,620,'Em 9/12 o Copom manteve a taxa pela segunda vez seguida e não disse quando os cortes voltam.',NAVY,36)
num(X[1],850,90,2)
box(X[1]+700,880,40,40,f'background:{RED};border-radius:50%')
foot(X[1],'Fonte: Agência Brasil, 09/12/2026',NAVY)
# ---------- Tela 3: vermelha, foto no topo atravessando 3|4
logo(X[2],96,90,True)
num(X[2],96,250,3,True)
photo(X[2]+520,80,1000,560,'casa-moderna-sobrado-03.jpg','50% 62%','80px','box-shadow:0 12px 30px rgba(0,0,0,.3)')
title(X[2],96,720,888,'Financiamento: taxas de <span style="color:#ffd6a5">10,26% a 15%</span> ao ano','#fff',104)
body(X[2],96,1060,800,'É a faixa das taxas mínimas dos grandes bancos, mais TR.','#fff',38)
box(X[2]+W-90,1180,180,180,f'background:{NAVY};border-radius:50%')
foot(X[2],'Fonte: MySide, tabela de 11/2026','#fff')
# ---------- Tela 4: cream, listras diagonais
box(X[3]+700,1010,380,250,f'background:repeating-linear-gradient(115deg,{RED} 0 14px,{CREAM} 14px 34px);border-radius:120px 0 0 0')
logo(X[3],700,90,False)
num(X[3],850,250,4)
title(X[3],96,720,888,'De <span style="color:'+RED+'">R$&nbsp;643&nbsp;mil</span> a <span style="color:'+RED+'">R$&nbsp;997&nbsp;mil</span> só de juros',NAVY,96)
body(X[3],96,1062,560,'Financiar R$ 500 mil em 20 anos, com taxas de 10,26% a 15% ao ano.',NAVY,36)
foot(X[3],'Simulação própria: tabela Price, sem TR, seguros e tarifas',NAVY)
# ---------- Tela 5: cream, circulo com foto atravessando 5|6
logo(X[4],96,90,False)
num(X[4],96,250,5)
photo(X[4]+W-310,120,640,640,'casa-fachada-azul-01.jpg','50% 45%','50%',f'border:26px solid {RED};box-shadow:0 12px 30px rgba(0,0,0,.25)')
title(X[4],96,820,888,'No consórcio de imóvel <span style="color:'+RED+'">não tem juros</span>',NAVY,92)
body(X[4],96,1110,888,'Taxa de administração (22% nos grupos de 180 a 220 meses) e 1% de fundo de reserva, que volta no fim do grupo.',NAVY,32)
box(X[4]-100,470,200,200,f'background:{NAVY};border-radius:50%')
foot(X[4],'',NAVY)
# ---------- Tela 6: vermelha
logo(X[5],700,90,True)
num(X[5],850,90,6,True)
title(X[5],96,820,888,'Comece pagando <span style="color:#ffd6a5">meia parcela</span>','#fff',92)
body(X[5],96,1045,888,'Carta de R$ 100 mil, 180 meses: parcela cheia de R$ 683. Meia parcela até a contemplação: R$ 341,50.','#fff',32)
box(X[5]+560,420,360,360,f'background:{NAVY};border-radius:50%;opacity:0')
foot(X[5],'Exemplo do plano de 180 meses','#fff')
# ---------- Tela 7: cream, foto no topo atravessando 7|8
logo(X[6],96,90,False)
num(X[6],96,250,7)
photo(X[6]+480,80,1000,560,'rural-fazenda-paisagem-13.jpg','50% 55%','80px','box-shadow:0 12px 30px rgba(0,0,0,.25)')
title(X[6],96,720,888,'Reajustou a parcela, <span style="color:'+RED+'">reajustou o crédito</span>',NAVY,96)
body(X[6],96,1070,860,'Uma vez por ano, 5% fixo: parcela e crédito sobem juntos, acompanhando o preço do bem.',NAVY,38)
foot(X[6],'',NAVY)
# ---------- Tela 8: vermelha, CTA
logo(X[7],860,90,True)
title(X[7],96,720,888,'Qual é o teu plano para <span style="color:#ffd6a5">2027?</span>','#fff',110)
body(X[7],96,1000,888,'Me chama que eu faço a tua simulação.','#fff',40)
box(X[7]+96,1100,888,120,f'background:{NAVY};border-radius:60px;display:flex;align-items:center;justify-content:center;gap:24px;color:#fff;font-size:30px','WhatsApp <b style="font-size:42px">(53) 99945-8225</b>')
text(X[7]+96,1296,500,'@msm.domingues','font-size:26px;font-weight:700;color:#fff')
html=f'''<html><meta charset="utf-8"><style>*{{margin:0;box-sizing:border-box}}body{{width:{8*W}px;height:{H}px;position:relative;overflow:hidden;font-family:Inter,sans-serif}}div,img{{position:absolute}}</style><body>{''.join(P)}</body></html>'''
with sync_playwright() as p:
    br=p.chromium.launch();pg=br.new_page(viewport={'width':8*W,'height':H})
    pg.set_content(html);pg.evaluate('document.fonts.ready');pg.wait_for_timeout(800)
    im=Image.open(io.BytesIO(pg.screenshot())).convert('RGB')
    for i in range(8): im.crop((i*W,0,(i+1)*W,H)).save(f'{out}/Carrossel {i+1}.jpg',quality=92)
    im.resize((8*W//4,H//4)).save(out+'/panorama-previa.jpg',quality=85)
    br.close()
