# Dia 2027-01-09 (dia com imagem): D (D12 nautico), C (grupo), D (D4 imovel R$ 800 mil), A (carro R$ 180 mil), D (D11 simular plano da casa). Contato em texto, sem botao.
import base64,io,os,sys
from playwright.sync_api import sync_playwright
from PIL import Image
d=os.path.dirname(os.path.abspath(__file__))+'/'
out=sys.argv[1] if len(sys.argv)>1 else d+'../fila/2027-01-09'
os.makedirs(out,exist_ok=True)
b=lambda f:f'data:image/{"png" if f.endswith("png") else "jpeg"};base64,'+base64.b64encode(open(d+f,'rb').read()).decode()
LB=b('logo-melior.png')
SERIF='"Noto Serif CJK SC",serif'
FOTO=lambda f,pos:f'<img class=ph src="{b("fotos/banco/"+f)}" style="object-position:{pos}">'
BASE='''*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;position:relative;font-family:Inter,sans-serif;color:#fff}
div,img,h1,p{position:absolute}.ph{left:0;top:0;width:1080px;height:1920px;object-fit:cover}
.logo{width:150px;left:96px;top:250px}.at{right:96px;top:305px;font-size:30px;font-weight:600;letter-spacing:.04em;text-shadow:0 2px 12px rgba(0,0,0,.7)}
.ct{left:96px;top:1510px;width:888px}.ct small{display:block;font-size:30px;font-weight:700;letter-spacing:.22em;margin-bottom:10px}.ct b{display:block;font-size:76px;font-weight:900;letter-spacing:-2px;line-height:1.05;text-shadow:0 3px 22px rgba(0,0,0,.5)}
h1{left:96px;width:888px;line-height:1.06}em{font-style:normal}'''
def page(css,body,ct,cc,nc):
    return f'<html><meta charset="utf-8"><style>{BASE}{css}.ct small{{color:{cc}}}.ct b{{color:{nc}}}</style><body>{body}<img class=logo src="{LB}"><div class=at>@msm.domingues</div><div class=ct style="{ct}"><small>CHAMA NO WHATSAPP</small><b>(53) 99945-8225</b></div></body></html>'
G=lambda g:f'<div style="left:0;top:0;width:1080px;height:1920px;background:{g}"></div>'
TS='text-shadow:0 3px 18px rgba(0,0,0,.75)'
# 1 D escada
def Dstair(foto,pos,ls,apoio,fs=100):
    t=''.join(f'<div class="t{" r" if i==len(ls)-1 else ""}" style="top:{880+i*130}px;left:{168+64*i}px">{l}</div>' for i,l in enumerate(ls))
    return page(f'''.ph{{object-position:{pos}}}.fio{{left:96px;top:880px;width:8px;height:760px;background:#d5101f}}
.t{{font-size:{fs}px;font-weight:900;letter-spacing:-3px;line-height:1.05;white-space:nowrap;text-shadow:0 3px 22px rgba(0,0,0,.45)}}.r{{color:#ff3b47}}
.ap{{left:168px;top:1285px;width:760px;font-size:40px;line-height:1.32;color:#dbe3f7;{TS}}}.ct{{left:168px;width:800px}}''',
    FOTO(foto,pos)+G('linear-gradient(rgba(10,31,77,.9) 0,rgba(10,31,77,.55) 13%,rgba(10,31,77,0) 26%,rgba(10,31,77,0) 36%,rgba(10,31,77,.8) 50%,rgba(10,31,77,.94) 64%,rgba(10,31,77,.97) 100%)')+f'<div class=fio></div>{t}<p class=ap>{apoio}</p>','',"#ff3b47","#fff")
# 2 A
def A(foto,pos,k,t,s):
    return page(f'''.card{{left:96px;top:430px;width:888px;background:#F4EEE1;border-radius:12px;padding:64px 60px}}
.k{{position:static;font-size:26px;letter-spacing:.3em;font-weight:700;color:#A8820C;margin-bottom:30px}}
.card h1{{position:static;width:auto;color:#0B1240;font-family:{SERIF};font-weight:700;font-size:88px;line-height:1.05}}.card em{{color:#A8820C}}
.card .s{{position:static;margin-top:34px;font-size:38px;line-height:1.4;color:#0B1240;border-top:3px solid #0B1240;padding-top:28px}}''',
    FOTO(foto,pos)+G('linear-gradient(rgba(0,0,0,.5),rgba(0,0,0,.2) 38%,rgba(0,0,0,.7) 70%,rgba(0,0,0,.78))')+f'<div class=card><div class=k>{k}</div><h1>{t}</h1><div class=s>{s}</div></div>','top:1500px',"#E8D49A","#F4EEE1")
# 3 D numerico
def Dnum(foto,pos,t,s,top=440,size=104):
    return page(f'''h1{{top:{top}px;font-size:{size}px;font-weight:900;letter-spacing:-3px;{TS}}}em{{color:#ff3b47}}.p{{left:96px;top:{top+int(size*1.06*4)+50}px;width:888px;font-size:42px;line-height:1.4;font-weight:600;{TS}}}''',
    FOTO(foto,pos)+G('linear-gradient(rgba(0,0,0,.72),rgba(0,0,0,.66) 40%,rgba(0,0,0,.62) 62%,rgba(0,0,0,.8))')+f'<h1>{t}</h1><div class=p>{s}</div>','',"#ff3b47","#fff")
# 4 C
def C(foto,pos,k,t,s,stop=900):
    return page(f'''h1{{top:470px;color:#e9ebfb;font-family:{SERIF};font-weight:700;font-size:92px;line-height:1.05;{TS}}}em{{color:#E8C547}}
.k{{left:96px;top:420px;font-size:28px;letter-spacing:.3em;font-weight:600;color:#E8C547}}
.s{{left:96px;width:860px;top:{stop}px;font-size:40px;color:#e9ebfb;padding-left:36px;border-left:6px solid #E8C547;line-height:1.35;{TS}}}''',
    FOTO(foto,pos)+G('linear-gradient(rgba(7,11,36,.9),rgba(7,11,36,.8) 52%,rgba(7,11,36,.4) 66%,rgba(7,11,36,.82))')+f'<div class=k>{k}</div><h1>{t}</h1><div class=s>{s}</div>','',"#E8C547","#e9ebfb")
# 5 D centrado
def Dc(foto,pos,t,s):
    return page(f'''h1{{top:520px;font-size:92px;font-weight:900;letter-spacing:-3px;text-align:center;{TS}}}em{{color:#ff3b47}}.p{{left:96px;width:888px;top:960px;text-align:center;font-size:42px;line-height:1.4;font-weight:600;{TS}}}.ct{{text-align:center}}''',
    FOTO(foto,pos)+G('linear-gradient(rgba(0,0,0,.7),rgba(0,0,0,.58) 40%,rgba(0,0,0,.6) 62%,rgba(0,0,0,.8))')+f'<h1>{t}</h1><div class=p>{s}</div>','',"#ff3b47","#fff")
itens=[
 None,
 C('imoveis/casas-rua-residencial-04.jpg','50% 50%','COMO FUNCIONA','Consórcio é um<br>grupo de pessoas<br>com o <em>mesmo</em><br>objetivo','Todos pagam parcelas mensais e cada um recebe a carta de crédito para comprar o bem à vista, sem juros.',stop=1010),
 Dnum('imoveis/casa-moderna-branca-02.jpg','50% 50%','Imóvel de<br>R$ 800 mil:<br><em>meia parcela</em><br>de R$ 2.236,36','Até a contemplação.<br>Grupo de 220 meses.<br>Parcela cheia: R$ 4.472,73.',size=100),
 A('veiculos/carro-branco-movimento-03.jpg','50% 50%','CONSÓRCIO DE VEÍCULO','Carro de<br>R$ 180 mil:<br><em>meia parcela</em><br>de R$ 870','Até a contemplação. Grupo de 120 meses. Parcela cheia: R$ 1.740.'),
 None,
]
with sync_playwright() as p:
    br=p.chromium.launch();pg=br.new_page(viewport={'width':1080,'height':1920})
    for n,h in enumerate(itens,1):
        if h is None: continue
        pg.set_content(h);pg.evaluate('document.fonts.ready');pg.wait_for_timeout(300)
        Image.open(io.BytesIO(pg.screenshot())).convert('RGB').save(f'{out}/0{n}.jpg',quality=92)
    br.close()
import subprocess
subprocess.run(['python3',d+'gen90-D12-eixo-direita.py',out+'/01.png','CONSÓRCIO · NÁUTICO','Jet ski','e barco','no','consórcio.','Vale para bens de até 5 anos de uso.','fotos/banco/veiculos/barco-pesca-mar-11.jpg'],check=True)
subprocess.run(['python3',d+'gen80-D11-escada-respiro.py',out+'/05.png','Simula o','plano da','tua casa.','Neste sábado, chama no WhatsApp e vê o crédito e o prazo que cabem no teu bolso.','fotos/banco/imoveis/casa-moderna-jardim-06.jpg'],check=True)
for n in ('01','05'):
    Image.open(f'{out}/{n}.png').convert('RGB').save(f'{out}/{n}.jpg',quality=92);os.remove(f'{out}/{n}.png')
