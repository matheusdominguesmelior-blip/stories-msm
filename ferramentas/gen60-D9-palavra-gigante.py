# D9 (modelo, 17/12/2026): ESTRUTURA nova. Uma palavra GIGANTE (o assunto) cruza o meio da tela, ajustada a largura das margens;
# kicker em caixa alta com espacamento acima, frase de apoio pequena abaixo; foto de fundo inteiro escurecida por igual.
# Licao: hierarquia tipografica (DESIGN.md, 17/12): 3 niveis, salto de escala ~4x, vermelho so no foco. Mede contraste ao gerar.
import base64,io,os,sys
from playwright.sync_api import sync_playwright
from PIL import Image
os.chdir(os.path.dirname(os.path.abspath(__file__)))
# uso: python3 gen60-D9-palavra-gigante.py [saida.png] [PALAVRA] [KICKER] [apoio com <em>destaque</em>] [foto em fotos/]
A=sys.argv+[None]*6
OUT=A[1] or 'Modelo D9.png'
PALAVRA=A[2] or 'IMÓVEL'
KICKER=A[3] or 'CONSÓRCIO DE'
APOIO=A[4] or 'Começa com um <em>plano</em>, no teu ritmo.'
FOTOARQ=A[5] or 'fotos/banco/imoveis/apartamento-predio-moderno-07.jpg'
b=lambda f:f'data:image/{"png" if f.endswith("png") else "jpeg"};base64,'+base64.b64encode(open(f,'rb').read()).decode()
L=b('logo-melior.png')
FOTO=b(FOTOARQ)
CSS='''*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;position:relative;background:#0a1f4d;color:#fff;font-family:Inter,sans-serif}
div,img,h1,p,span{position:absolute}em{font-style:normal;color:#ff3b47}
.ph{left:-200px;top:0;width:1480px;height:1920px;object-fit:cover}
.g{left:0;top:0;width:1080px;height:1920px;background:linear-gradient(rgba(10,31,77,.9) 0,rgba(10,31,77,.8) 20%,rgba(10,31,77,.86) 38%,rgba(10,31,77,.88) 55%,rgba(10,31,77,.82) 72%,rgba(10,31,77,.96) 92%)}
.logo{width:150px;left:96px;top:250px}.at{right:96px;top:305px;font-size:30px;font-weight:600;letter-spacing:.04em}
.k{left:96px;top:770px;font-size:34px;font-weight:700;letter-spacing:.32em;color:#ff3b47;white-space:nowrap}
.rule{left:96px;top:840px;width:888px;height:4px;background:#d5101f}
#w{left:90px;top:895px;font-weight:900;letter-spacing:-8px;line-height:1;white-space:nowrap;color:#fff}
.ap{left:96px;top:1175px;width:888px;font-size:46px;line-height:1.3;color:#c9d3ee}
.cta{left:96px;width:888px;top:1510px;height:150px;background:#d5101f;border-radius:24px;display:flex;align-items:center;justify-content:center;gap:28px;font-size:36px}.cta b{font-size:48px}'''
def page(txt=True,size=300):
    t=f'<div class=k>{KICKER}</div><div class=rule></div><div id=w style="font-size:{size}px">{PALAVRA}</div><p class=ap>{APOIO}</p><img class=logo src="{L}"><div class=at>@msm.domingues</div>' if txt else ''
    return f'<html><meta charset="utf-8"><style>{CSS}</style><body><img class=ph src="{FOTO}"><div class=g></div>{t}<div class=cta>WhatsApp<b>(53) 99945-8225</b></div></body></html>'
def lum(c):
    f=lambda v:(v/255/12.92) if v/255<=.03928 else ((v/255+.055)/1.055)**2.4
    r,g,bb=c[:3];return .2126*f(r)+.7152*f(g)+.0722*f(bb)
with sync_playwright() as p:
    br=p.chromium.launch();pg=br.new_page(viewport={'width':1080,'height':1920})
    # ajusta o tamanho da palavra para ocupar exatamente a largura das margens (888px)
    pg.set_content(page(True,300));pg.evaluate('document.fonts.ready');pg.wait_for_timeout(300)
    w=pg.evaluate('document.getElementById("w").getBoundingClientRect().width')
    size=min(int(300*888/w),330);print('tamanho da palavra',size,'px (largura medida',round(w),')')
    pg.set_content(page(False));pg.wait_for_timeout(300)
    bg=Image.open(io.BytesIO(pg.screenshot())).convert('RGB')
    red=lum((0xff,0x3b,0x47));wh=lum((255,255,255));ap=lum((0xc9,0xd3,0xee))
    for nome,box,t,mn in (('@ e logo',(96,250,984,370),wh,4.5),('kicker (vermelho)',(96,770,700,830),red,4.5),('palavra',(90,910,990,1150),wh,3.0),('apoio',(96,1175,984,1300),ap,4.5)):
        mx=max(lum(x) for x in bg.crop(box).get_flattened_data())
        print(nome,'contraste pior caso %.1f:1 (minimo %.1f)'%((t+.05)/(mx+.05),mn))
    pg.set_content(page(True,size));pg.evaluate('document.fonts.ready');pg.wait_for_timeout(300)
    Image.open(io.BytesIO(pg.screenshot())).convert('RGB').save(OUT)
    br.close()
