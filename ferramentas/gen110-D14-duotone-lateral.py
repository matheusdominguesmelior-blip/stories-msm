# D14 (modelo, 27/12/2026): ESTRUTURA nova. Foto em DUOTONE marinho (sombras #061233, luzes #c9d3ee) numa coluna de altura total a direita;
# coluna marinha lisa a esquerda com o TITULO GIRADO 90 graus (le de baixo para cima), ultima palavra em vermelho. Contato sobre a base escura da foto.
# Licao: DESIGN.md, estudo de 27/12 (duotone / tratamento de cor da foto). Contato sem balao/botao (ESTILOS.md, 21/12). So modelo: nao vai para a fila.
# uso: python3 gen110-D14-duotone-lateral.py [saida.png] [kicker] [palavra1] [palavra2 vermelha] [apoio] [foto]
import base64,io,os,sys
from playwright.sync_api import sync_playwright
from PIL import Image,ImageOps
os.chdir(os.path.dirname(os.path.abspath(__file__)))
A=sys.argv+[None]*6
OUT=A[1] or 'Modelo-D14-duotone-lateral.png'
K=A[2] or 'CONSÓRCIO DE IMÓVEL'
P1=A[3] or 'TUA';P2=A[4] or 'CASA'
APOIO=A[5] or 'Crédito e prazo que cabem no teu bolso.'
FOTOARQ=A[6] or 'fotos/banco/imoveis/casa-moderna-jardim-06.jpg'
PX,PW=380,700  # coluna da foto
def duotone(f):
    im=Image.open(f).convert('RGB');w,h=im.size;s=max(PW/w,1920/h)
    im=im.resize((round(w*s),round(h*s)),Image.LANCZOS);l=(im.width-PW)//2;im=im.crop((l,0,l+PW,1920))
    g=ImageOps.autocontrast(ImageOps.grayscale(im),cutoff=1)
    d=ImageOps.colorize(g,black=(6,18,51),mid=(31,63,143),white=(201,211,238),midpoint=128)
    bio=io.BytesIO();d.save(bio,'JPEG',quality=93);return 'data:image/jpeg;base64,'+base64.b64encode(bio.getvalue()).decode()
def b(f): return 'data:image/png;base64,'+base64.b64encode(open(f,'rb').read()).decode()
CSS=f'''*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;overflow:hidden;position:relative;background:#0a1f4d;color:#fff;font-family:Inter,sans-serif}}
div,img,p{{position:absolute}}
.ph{{left:{PX}px;top:0;width:{PW}px;height:1920px}}
.top{{left:{PX}px;top:0;width:{PW}px;height:560px;background:linear-gradient(#061233,rgba(6,18,51,.75) 55%,rgba(6,18,51,0))}}
.bot{{left:{PX}px;top:1060px;width:{PW}px;height:860px;background:linear-gradient(rgba(6,18,51,0),rgba(6,18,51,.93) 30%,#061233 55%)}}
.fio{{left:{PX}px;top:250px;width:8px;height:1420px;background:#d5101f}}
.logo{{width:150px;left:96px;top:250px}}
.at{{left:{PX+56}px;top:305px;font-size:30px;font-weight:600;letter-spacing:.04em}}
.k{{left:{PX+56}px;top:1318px;font-size:28px;font-weight:700;letter-spacing:.22em;color:#ff3b47;white-space:nowrap}}
.ap{{left:{PX+56}px;top:1372px;width:560px;font-size:38px;line-height:1.3;color:#c9d3ee}}
.cta{{left:{PX+56}px;top:1540px}}.cta small{{display:block;font-size:28px;font-weight:700;letter-spacing:.22em;color:#ff3b47;margin-bottom:10px}}.cta b{{display:block;font-size:60px;font-weight:900;letter-spacing:-2px;line-height:1.05;white-space:nowrap}}
.rot{{left:0;top:0;width:1420px;height:260px;transform-origin:0 0;transform:translate(96px,1670px) rotate(-90deg);font-weight:900;font-size:236px;letter-spacing:-8px;line-height:1;white-space:nowrap}}
.rot em{{font-style:normal;color:#ff3b47}}'''
html=f'''<html><meta charset="utf-8"><style>{CSS}</style><body><img class=ph src="{duotone(FOTOARQ)}"><div class=top></div><div class=bot></div>
<div class=fio></div><img class=logo src="{b('logo-melior.png')}"><div class=at>@msm.domingues</div>
<div class=rot>{P1} <em>{P2}</em></div>
<div class=k>{K}</div><p class=ap>{APOIO}</p><div class=cta><small>CHAMA NO WHATSAPP</small><b>(53) 99945-8225</b></div></body></html>'''
with sync_playwright() as p:
    br=p.chromium.launch();pg=br.new_page(viewport={'width':1080,'height':1920})
    pg.set_content(html);pg.evaluate('document.fonts.ready');pg.wait_for_timeout(400)
    img=Image.open(io.BytesIO(pg.screenshot())).convert('RGB');img.save(OUT)
    def lum(c):
        f=lambda v:(v/255/12.92) if v/255<=.03928 else ((v/255+.055)/1.055)**2.4
        return .2126*f(c[0])+.7152*f(c[1])+.0722*f(c[2])
    def worst(box,fg):  # pior pixel (mais claro) na caixa, sem o texto: mede o fundo da arte sem texto
        pass
    NAVY=(10,31,77)
    for nome,fg in [('titulo branco/marinho',(255,255,255)),('vermelho #ff3b47/marinho',(255,59,71)),('apoio/marinho',(0xc9,0xd3,0xee))]:
        print(nome,round((lum(fg)+.05)/(lum(NAVY)+.05),1))
    # fundo atras do texto sobre a foto: mede o pixel mais claro da regiao sem texto (pg sem textos)
    pg.set_content(html.replace('<div class=k>','<div class=k style="display:none">').replace('<p class=ap','<p style="display:none" class=ap').replace('<div class=cta>','<div style="display:none" class=cta>').replace('<div class=at>','<div style="display:none" class=at>'))
    pg.wait_for_timeout(300);bg=Image.open(io.BytesIO(pg.screenshot())).convert('RGB')
    for nome,box,fg in [('@ (topo foto)',(PX+56,300,PX+56+260,345),(255,255,255)),('kicker',(PX+56,1318,PX+56+560,1353),(255,59,71)),('apoio',(PX+56,1372,PX+56+560,1480),(0xc9,0xd3,0xee)),('numero',(PX+56,1590,PX+56+500,1655),(255,255,255))]:
        L=max(lum(px) for px in bg.crop(box).getdata());print(nome,'pior fundo',round((lum(fg)+.05)/(L+.05),1))
    br.close()
