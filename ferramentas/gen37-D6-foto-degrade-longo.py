# D6 (modelo, 09/12/2026): variacao do D1 aplicando a licao de texto sobre foto (DESIGN.md).
# Foto grande no topo que desce ate atras do titulo; degrade longo (floor fade) marinho; contraste medido em codigo.
import base64,io,os,sys
from playwright.sync_api import sync_playwright
from PIL import Image
os.chdir(os.path.dirname(os.path.abspath(__file__)))
OUT=sys.argv[1] if len(sys.argv)>1 else 'Modelo D6.png'
b=lambda f:f'data:image/{"png" if f.endswith("png") else "jpeg"};base64,'+base64.b64encode(open(f,'rb').read()).decode()
L=b('logo-melior.png')
FOTO=b('fotos/banco/imoveis/casa-moderna-jardim-06.jpg')
CSS='''*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;position:relative;background:#0a1f4d;color:#fff;font-family:Inter,sans-serif}
div,img,h1,p{position:absolute}em{font-style:normal;color:#ff3b47}
.ph{top:0;left:0;width:1080px;height:1500px;object-fit:cover;object-position:50% 40%}
.g{left:0;top:0;width:1080px;height:1500px;background:linear-gradient(rgba(10,31,77,.9),rgba(10,31,77,.85) 22%,rgba(10,31,77,0) 40%,rgba(10,31,77,0) 46%,rgba(10,31,77,.78) 64%,#0a1f4d 92%)}
.logo{width:150px;left:96px;top:250px}.at{right:96px;top:305px;font-size:30px;font-weight:600;letter-spacing:.04em}
.bar{left:96px;top:1010px;width:120px;height:10px;background:#d5101f}
h1{left:96px;top:1060px;font-weight:900;font-size:104px;line-height:1.06;letter-spacing:-3px}
.ap{left:96px;top:1370px;font-size:40px;color:#c9d3ee}
.cta{left:96px;width:888px;top:1510px;height:150px;background:#d5101f;border-radius:24px;display:flex;align-items:center;justify-content:center;gap:28px;font-size:36px}.cta b{font-size:48px}'''
def page(txt=True):
    t='<div class=bar></div><h1>Casa própria<br>começa no <em>plano.</em></h1><p class=ap>Créditos de R$ 100 mil a R$ 2 milhões.</p>' if txt else ''
    ident=f'<img class=logo src="{L}"><div class=at>@msm.domingues</div>' if txt else ''
    return f'<html><meta charset="utf-8"><style>{CSS}</style><body><img class=ph src="{FOTO}"><div class=g></div>{t}{ident}<div class=cta>WhatsApp<b>(53) 99945-8225</b></div></body></html>'
def lum(c):
    f=lambda v:(v/255/12.92) if v/255<=.03928 else ((v/255+.055)/1.055)**2.4
    r,g,bb=c[:3];return .2126*f(r)+.7152*f(g)+.0722*f(bb)
with sync_playwright() as p:
    br=p.chromium.launch();pg=br.new_page(viewport={'width':1080,'height':1920})
    pg.set_content(page(False));pg.wait_for_timeout(300)
    bg=Image.open(io.BytesIO(pg.screenshot())).convert('RGB')
    # pior caso: pixel mais claro atras do titulo (y 1060-1360) e do apoio (1370-1430)
    for nome,box,min_ in (('@ e logo',(96,250,984,370),4.5),('titulo',(96,1060,984,1330),3.0),('apoio',(96,1370,984,1430),4.5)):
        c=bg.crop(box);px=list(c.getdata());mx=max(lum(x) for x in px)
        txt=lum((255,255,255)) if nome in('titulo','@ e logo') else lum((0xc9,0xd3,0xee))
        r=(txt+.05)/(mx+.05);print(nome,'contraste pior caso %.1f:1 (minimo %.1f)'%(r,min_))
    pg.set_content(page(True));pg.wait_for_timeout(300)
    Image.open(io.BytesIO(pg.screenshot())).convert('RGB').save(OUT)
    br.close()
