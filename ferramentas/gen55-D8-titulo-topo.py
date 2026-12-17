# D8 (modelo, 17/12/2026): estrutura INVERTIDA em relacao ao D1/D6/D7. Titulo grande no topo sobre area escura da foto,
# foto de fundo inteiro, assunto (carro) no terco inferior direito, botao no pe. Licao de composicao (DESIGN.md, 16/12).
import base64,io,os,sys
from playwright.sync_api import sync_playwright
from PIL import Image
os.chdir(os.path.dirname(os.path.abspath(__file__)))
OUT=sys.argv[1] if len(sys.argv)>1 else 'Modelo D8.png'
b=lambda f:f'data:image/{"png" if f.endswith("png") else "jpeg"};base64,'+base64.b64encode(open(f,'rb').read()).decode()
L=b('logo-melior.png')
FOTO=b('fotos/banco/veiculos/carro-suv-campo-04.jpg')
CSS='''*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;position:relative;background:#0a1f4d;color:#fff;font-family:Inter,sans-serif}
div,img,h1,p{position:absolute}em{font-style:normal;color:#ff3b47}
.ph{left:-520px;top:-390px;width:1776px}.pl{left:830px;top:1272px;width:100px;height:48px;backdrop-filter:blur(14px);border-radius:6px}
.g{left:0;top:0;width:1080px;height:1920px;background:linear-gradient(rgba(10,31,77,.92),rgba(10,31,77,.8) 30%,rgba(10,31,77,.15) 50%,rgba(10,31,77,0) 58%,rgba(10,31,77,.55) 78%,rgba(10,31,77,.95) 90%)}
.logo{width:150px;left:96px;top:250px}.at{right:96px;top:305px;font-size:30px;font-weight:600;letter-spacing:.04em}
.bar{left:96px;top:470px;width:10px;height:330px;background:#d5101f}
h1{left:140px;top:460px;font-weight:900;font-size:112px;line-height:1.05;letter-spacing:-3px}
.ap{left:140px;top:830px;font-size:40px;color:#c9d3ee}
.cta{left:96px;width:888px;top:1510px;height:150px;background:#d5101f;border-radius:24px;display:flex;align-items:center;justify-content:center;gap:28px;font-size:36px}.cta b{font-size:48px}'''
def page(txt=True):
    t='<div class=bar></div><h1>Carro novo<br>ou usado?<br><em>Planeje.</em></h1><p class=ap>Consórcio de veículo, no teu ritmo.</p>' if txt else ''
    ident=f'<img class=logo src="{L}"><div class=at>@msm.domingues</div>' if txt else ''
    return f'<html><meta charset="utf-8"><style>{CSS}</style><body><img class=ph src="{FOTO}"><div class=g></div><div class=pl></div>{t}{ident}<div class=cta>WhatsApp<b>(53) 99945-8225</b></div></body></html>'
def lum(c):
    f=lambda v:(v/255/12.92) if v/255<=.03928 else ((v/255+.055)/1.055)**2.4
    r,g,bb=c[:3];return .2126*f(r)+.7152*f(g)+.0722*f(bb)
with sync_playwright() as p:
    br=p.chromium.launch();pg=br.new_page(viewport={'width':1080,'height':1920})
    pg.set_content(page(False));pg.wait_for_timeout(300)
    bg=Image.open(io.BytesIO(pg.screenshot())).convert('RGB')
    for nome,box,min_ in (('@ e logo',(96,250,984,370),4.5),('titulo',(140,460,984,800),3.0),('apoio',(140,830,984,890),4.5)):
        c=bg.crop(box);mx=max(lum(x) for x in c.get_flattened_data())
        txt=lum((255,255,255)) if nome in('titulo','@ e logo') else lum((0xc9,0xd3,0xee))
        print(nome,'contraste pior caso %.1f:1 (minimo %.1f)'%((txt+.05)/(mx+.05),min_))
    pg.set_content(page(True));pg.wait_for_timeout(300)
    Image.open(io.BytesIO(pg.screenshot())).convert('RGB').save(OUT)
    br.close()
