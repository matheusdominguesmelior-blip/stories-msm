# D7 (modelo, 16/12/2026): variacao do D1/D6 aplicando a licao de composicao (DESIGN.md, estudo de 16/12).
# Assunto da foto (carro) num ponto de terco (direita, 2/3 em x), espaco vazio escuro em cima e a esquerda para logo e @,
# estrada como linha-guia ate o titulo. Titulo embaixo, degrade longo marinho. Mede contraste no pior pixel.
import base64,io,os,sys
from playwright.sync_api import sync_playwright
from PIL import Image
os.chdir(os.path.dirname(os.path.abspath(__file__)))
OUT=sys.argv[1] if len(sys.argv)>1 else 'Modelo D7.png'
GUIA='--guia' in sys.argv  # desenha a grade de tercos para conferir
b=lambda f:f'data:image/{"png" if f.endswith("png") else "jpeg"};base64,'+base64.b64encode(open(f,'rb').read()).decode()
L=b('logo-melior.png')
FOTO=b('fotos/banco/veiculos/carro-estrada-terra-05.jpg')
CSS='''*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;position:relative;background:#0a1f4d;color:#fff;font-family:Inter,sans-serif}
div,img,h1,p{position:absolute}em{font-style:normal;color:#ff3b47}
.cx{top:0;left:0;width:1080px;height:1500px;overflow:hidden}
.ph{left:0;top:-250px;width:1380px;transform:scaleX(-1)}
.g{left:0;top:0;width:1080px;height:1500px;background:linear-gradient(rgba(10,31,77,.88),rgba(10,31,77,.8) 20%,rgba(10,31,77,.1) 38%,rgba(10,31,77,0) 46%,rgba(10,31,77,.78) 64%,#0a1f4d 92%)}
.logo{width:150px;left:96px;top:250px}.at{right:96px;top:305px;font-size:30px;font-weight:600;letter-spacing:.04em}
.bar{left:96px;top:1010px;width:120px;height:10px;background:#d5101f}
h1{left:96px;top:1060px;font-weight:900;font-size:104px;line-height:1.06;letter-spacing:-3px}
.ap{left:96px;top:1370px;font-size:40px;color:#c9d3ee}
.cta{left:96px;width:888px;top:1510px;height:150px;background:#d5101f;border-radius:24px;display:flex;align-items:center;justify-content:center;gap:28px;font-size:36px}.cta b{font-size:48px}
.t{background:rgba(255,255,0,.7)}'''
def page(txt=True):
    t='<div class=bar></div><h1>Teu carro<br>começa no <em>plano.</em></h1><p class=ap>Planeje a compra do veículo, sem pressa.</p>' if txt else ''
    ident=f'<img class=logo src="{L}"><div class=at>@msm.domingues</div>' if txt else ''
    guia='<div class=t style="left:360px;top:0;width:2px;height:1500px"></div><div class=t style="left:720px;top:0;width:2px;height:1500px"></div><div class=t style="left:0;top:500px;width:1080px;height:2px"></div><div class=t style="left:0;top:1000px;width:1080px;height:2px"></div>' if GUIA else ''
    return f'<html><meta charset="utf-8"><style>{CSS}</style><body><div class=cx><img class=ph src="{FOTO}"></div><div class=g></div>{t}{ident}<div class=cta>WhatsApp<b>(53) 99945-8225</b></div>{guia}</body></html>'
def lum(c):
    f=lambda v:(v/255/12.92) if v/255<=.03928 else ((v/255+.055)/1.055)**2.4
    r,g,bb=c[:3];return .2126*f(r)+.7152*f(g)+.0722*f(bb)
with sync_playwright() as p:
    br=p.chromium.launch();pg=br.new_page(viewport={'width':1080,'height':1920})
    pg.set_content(page(False));pg.wait_for_timeout(300)
    bg=Image.open(io.BytesIO(pg.screenshot())).convert('RGB')
    for nome,box,min_ in (('@ e logo',(96,250,984,370),4.5),('titulo',(96,1060,984,1330),3.0),('apoio',(96,1370,984,1430),4.5)):
        c=bg.crop(box);mx=max(lum(x) for x in c.getdata())
        txt=lum((255,255,255)) if nome in('titulo','@ e logo') else lum((0xc9,0xd3,0xee))
        print(nome,'contraste pior caso %.1f:1 (minimo %.1f)'%((txt+.05)/(mx+.05),min_))
    pg.set_content(page(True));pg.wait_for_timeout(300)
    Image.open(io.BytesIO(pg.screenshot())).convert('RGB').save(OUT)
    br.close()
