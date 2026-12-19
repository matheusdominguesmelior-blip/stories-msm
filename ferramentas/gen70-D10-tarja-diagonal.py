# D10 (modelo, 19/12/2026): ESTRUTURA nova. Foto de fundo inteiro; uma TARJA VERMELHA inclinada (-5 graus) cruza a tela com o titulo em branco
# dentro dela (a cor em AREA, ~10% da tela, em vez de so numa palavra); segunda linha do titulo fora da tarja; apoio e botao embaixo.
# Licao: regra 60-30-10 (DESIGN.md, 19/12): marinho/foto escura ~60%, branco/apoio ~30%, vermelho ~10% e so no foco.
import base64,io,os,sys
from playwright.sync_api import sync_playwright
from PIL import Image
os.chdir(os.path.dirname(os.path.abspath(__file__)))
# uso: python3 gen70-D10-tarja-diagonal.py [saida.png] [LINHA NA TARJA] [linha fora] [apoio] [foto]
A=sys.argv+[None]*6
OUT=A[1] or 'Modelo D10.png'
T1=A[2] or 'TEU IMÓVEL'
T2=A[3] or 'no teu plano.'
APOIO=A[4] or 'Escolhe o crédito e o prazo que cabem no teu bolso.'
FOTOARQ=A[5] or 'fotos/banco/imoveis/casa-moderna-branca-02.jpg'
b=lambda f:f'data:image/{"png" if f.endswith("png") else "jpeg"};base64,'+base64.b64encode(open(f,'rb').read()).decode()
L=b('logo-melior.png');FOTO=b(FOTOARQ)
CSS='''*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;position:relative;background:#0a1f4d;color:#fff;font-family:Inter,sans-serif}
div,img,p{position:absolute}em{font-style:normal;color:#ff3b47}
.ph{left:0;top:0;width:1080px;height:1920px;object-fit:cover;object-position:50% 50%}
.g{left:0;top:0;width:1080px;height:1920px;background:linear-gradient(rgba(10,31,77,.95) 0,rgba(10,31,77,.8) 14%,rgba(10,31,77,.4) 30%,rgba(10,31,77,.62) 48%,rgba(10,31,77,.85) 66%,rgba(10,31,77,.95) 85%)}
.logo{width:150px;left:96px;top:250px}.at{right:96px;top:305px;font-size:30px;font-weight:600;letter-spacing:.04em}
.grp{left:-100px;top:520px;width:1280px;height:520px;transform:rotate(-5deg);transform-origin:center}
.tarja{left:0;top:40px;width:1280px;height:210px;background:#d5101f}
.t1{left:196px;top:62px;font-size:140px;font-weight:900;letter-spacing:-4px;line-height:1.15;white-space:nowrap}
.t2{left:196px;top:290px;font-size:130px;font-weight:900;letter-spacing:-4px;line-height:1.1;white-space:nowrap;text-shadow:0 4px 24px rgba(0,0,0,.5)}
.ap{left:96px;top:1235px;width:760px;font-size:44px;line-height:1.3;color:#c9d3ee}
.cta{left:96px;width:888px;top:1510px;height:150px;background:#d5101f;border-radius:24px;display:flex;align-items:center;justify-content:center;gap:28px;font-size:36px}.cta b{font-size:48px}'''
html=f'<html><meta charset="utf-8"><style>{CSS}</style><body><img class=ph src="{FOTO}"><div class=g></div><img class=logo src="{L}"><div class=at>@msm.domingues</div><div class=grp><div class=tarja></div><div class=t1>{T1}</div><div class=t2>{T2}</div></div><p class=ap>{APOIO}</p><div class=cta>WhatsApp<b>(53) 99945-8225</b></div></body></html>'
with sync_playwright() as p:
    br=p.chromium.launch();pg=br.new_page(viewport={'width':1080,'height':1920})
    pg.set_content(html);pg.evaluate('document.fonts.ready');pg.wait_for_timeout(400)
    Image.open(io.BytesIO(pg.screenshot())).convert('RGB').save(OUT)
    # medicao de contraste no PIOR pixel atras do texto (sem texto)
    pg.add_style_tag(content='.t1,.t2,.ap,.at,.logo{visibility:hidden}');pg.wait_for_timeout(200)
    bg=Image.open(io.BytesIO(pg.screenshot())).convert('RGB')
    def lum(c):
        f=lambda v:(v/255/12.92) if v/255<=.03928 else ((v/255+.055)/1.055)**2.4
        return .2126*f(c[0])+.7152*f(c[1])+.0722*f(c[2])
    def worst(box,fg):
        reg=bg.crop(box);mx=max(lum(px) for px in reg.resize((60,60)).getdata());lf=lum(fg)
        return (lf+.05)/(mx+.05)
    print('@ (branco):',round(worst((690,290,990,350),(255,255,255)),1))
    print('apoio (#c9d3ee):',round(worst((96,1235,856,1385),(0xc9,0xd3,0xee)),1))
    print('titulo na tarja (branco):',round(worst((196,590,980,680),(255,255,255)),1))
    br.close()
