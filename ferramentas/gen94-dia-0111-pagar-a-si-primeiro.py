# Dia 2027-01-11 (segunda): so texto, conscientizacao 'pagar a si mesmo primeiro'. WhatsApp (texto, sem botao) so no ultimo story.
# Uso: python3 gen94-dia-0111-pagar-a-si-primeiro.py
import base64,io,os
from playwright.sync_api import sync_playwright
from PIL import Image
d=os.path.dirname(os.path.abspath(__file__))+'/'
root=d+'../fila/'
LB='data:image/png;base64,'+base64.b64encode(open(d+'logo-melior.png','rb').read()).decode()
BASE='''*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;position:relative;font-family:Inter,sans-serif;color:#fff;background:#000}
div,img,h1,p{position:absolute}.logo{width:150px;left:96px;top:250px}.at{right:96px;top:305px;font-size:30px;font-weight:600;letter-spacing:.04em}
.box{left:96px;width:888px}.box h1,.box p{position:static;margin:0}h1{font-weight:900;line-height:1.05}em{font-style:normal;color:#ff3b47}h1,p{text-wrap:balance}
.sup{font-weight:600;color:#c9c9c9;line-height:1.4}'''
def size(t,big=False):
    import re
    n=len(re.sub('<[^>]+>','',t))
    s=132 if n<=30 else 120 if n<=45 else 108 if n<=60 else 98 if n<=75 else 90
    return int(s*(1.12 if big else 1))
def page(n,t,a,lay):
    fs=size(t,lay=='F')
    al={'A':'left','B':'right','C':'center','D':'left','E':'right','F':'center'}[lay]
    top={'A':470,'B':520,'C':700,'D':620,'E':470,'F':640}[lay]
    ap=f'<p class=sup style="font-size:42px;margin-top:44px">{a}</p>' if a else ''
    h=f'<h1 style="font-size:{fs}px;letter-spacing:-{int(fs/26)}px">{t}</h1>'
    if lay=='A' and a:  # apoio pequeno em cima, titulo embaixo
        inner=f'<p class=sup style="font-size:40px;margin-bottom:36px">{a}</p>{h}'
    elif lay=='E' and a:
        inner=f'<p class=sup style="font-size:38px;margin-bottom:34px">{a}</p>{h}'
    else: inner=h+ap
    return f'<html><meta charset="utf-8"><style>{BASE}</style><body><div class=box style="top:{top}px;text-align:{al}">{inner}</div><img class=logo src="{LB}"><div class=at>@msm.domingues</div></body></html>'

DIA='2027-01-11'
ST=[("Pagar a si mesmo primeiro é <em>separar antes de gastar.</em>","O que sobra no fim do mês costuma ser pouco."),
("O dinheiro separado no começo do mês <em>fica.</em>","O que fica à vista vai embora."),
("O teu futuro é uma <em>conta importante</em> do mês.","A parcela do consórcio, com vencimento dia 10, é uma forma de pagar o teu futuro."),
("Separar pouco todo mês: o que conta é <em>a constância.</em>","O valor pode ser pequeno. O hábito é o que pesa."),
("O teu futuro merece ser a <em>primeira conta do mês.</em>","")]
LAYS=['C','E','A','B','D']
CONTATO='<p style="font-size:28px;font-weight:700;letter-spacing:.3em;color:#ff3b47;margin-top:90px">CHAMA NO WHATSAPP</p><p style="font-size:64px;font-weight:900;letter-spacing:-1px;margin-top:14px">(53) 99945-8225</p>'
with sync_playwright() as p:
    br=p.chromium.launch();pg=br.new_page(viewport={'width':1080,'height':1920})
    out=root+DIA;os.makedirs(out,exist_ok=True)
    for n,(t,a) in enumerate(ST,1):
        h=page(n,t,a,LAYS[n-1])
        if n==5:
            h=h.replace('</h1></div>','</h1>'+CONTATO+'</div>',1) if not a else h
        pg.set_content(h);pg.evaluate('document.fonts.ready')
        Image.open(io.BytesIO(pg.screenshot())).convert('RGB').save(f'{out}/0{n}.jpg',quality=92)
    br.close()
