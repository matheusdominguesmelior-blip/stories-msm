# D15 (modelo, 29/12/2026): ESTRUTURA nova. Foto numa JANELA em ARCO (topo redondo) sobre marinho liso; contorno vermelho FINO deslocado atras (camada 1),
# foto (camada 2), palavra gigante na FRENTE cruzando a borda inferior do arco (camada 3). Licao: DESIGN.md, estudo de 29/12 (camadas e sobreposicao).
# Contato sem balao/botao (ESTILOS.md, 21/12). So modelo: nao vai para a fila.
# uso: python3 gen120-D15-janela-camadas.py [saida.png] [kicker] [palavra] [apoio] [foto]
import base64,io,os,sys
from playwright.sync_api import sync_playwright
from PIL import Image
os.chdir(os.path.dirname(os.path.abspath(__file__)))
A=sys.argv+[None]*5
OUT=A[1] or 'Modelo-D15-janela-camadas.png'
K=A[2] or 'CONSÓRCIO DE IMÓVEL'
P=A[3] or 'CASA'
APOIO=A[4] or 'Planeja hoje o imóvel de amanhã.'
FOTO=A[5] or 'fotos/banco/imoveis/casa-moderna-jardim-06.jpg'
def b(f):
    m='png' if f.endswith('png') else 'jpeg'
    return f'data:image/{m};base64,'+base64.b64encode(open(f,'rb').read()).decode()
WX,WY,WW,WH=150,330,780,1060   # janela em arco
CSS=f'''*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;overflow:hidden;position:relative;background:#0a1f4d;color:#fff;font-family:Inter,sans-serif}}
div,img,p{{position:absolute}}
.out{{left:{WX+44}px;top:{WY+40}px;width:{WW}px;height:{WH-40}px;border:6px solid #d5101f;border-radius:{WW//2}px {WW//2}px 0 0;border-bottom:none}}
.win{{left:{WX}px;top:{WY}px;width:{WW}px;height:{WH}px;border-radius:{WW//2}px {WW//2}px 0 0;overflow:hidden;background:#061233}}
.win img{{left:0;top:0;width:100%;height:100%;object-fit:cover;object-position:40% 50%}}
.sh{{left:0;top:{WH-520}px;width:{WW}px;height:520px;background:linear-gradient(rgba(6,18,51,0),rgba(6,18,51,.88) 70%,#061233)}}
.logo{{width:150px;left:96px;top:250px}}
.at{{right:96px;top:276px;font-size:30px;font-weight:600;letter-spacing:.04em}}
.pal{{left:96px;top:1160px;font-weight:900;line-height:1;white-space:nowrap;letter-spacing:-6px;color:#fff}}
.k{{left:96px;top:1466px;font-size:28px;font-weight:700;letter-spacing:.22em;color:#ff3b47;white-space:nowrap}}
.ap{{left:96px;top:1510px;width:880px;font-size:40px;line-height:1.3;color:#c9d3ee}}
.cta{{left:96px;top:1574px}}.cta small{{display:block;font-size:26px;font-weight:700;letter-spacing:.22em;color:#ff3b47;margin-bottom:8px}}.cta b{{display:block;font-size:54px;font-weight:900;letter-spacing:-2px;line-height:1.05;white-space:nowrap}}'''
html=f'''<html><meta charset="utf-8"><style>{CSS}</style><body><div class=out></div><div class=win><img src="{b(FOTO)}"><div class=sh></div></div>
<img class=logo src="{b('logo-melior.png')}"><div class=at>@msm.domingues</div>
<div class=pal id=pal>{P}</div><div class=k>{K}</div><p class=ap>{APOIO}</p></body></html>'''
# layout: palavra ajustada a 888px; apoio a esquerda, contato abaixo (sem choque)
html=html.replace('</body>','<div class=cta><small>CHAMA NO WHATSAPP</small><b>(53) 99945-8225</b></div></body>')
with sync_playwright() as p:
    br=p.chromium.launch();pg=br.new_page(viewport={'width':1080,'height':1920})
    pg.set_content(html);pg.evaluate('document.fonts.ready');pg.wait_for_timeout(300)
    w=pg.evaluate("(()=>{const e=document.getElementById('pal');e.style.fontSize='200px';return e.getBoundingClientRect().width})()")
    fs=min(300,int(200*888/w));pg.evaluate(f"document.getElementById('pal').style.fontSize='{fs}px'");pg.wait_for_timeout(300)
    img=Image.open(io.BytesIO(pg.screenshot())).convert('RGB');img.save(OUT);print('palavra',fs,'px')
    def lum(c):
        f=lambda v:(v/255/12.92) if v/255<=.03928 else ((v/255+.055)/1.055)**2.4
        return .2126*f(c[0])+.7152*f(c[1])+.0722*f(c[2])
    pg.add_style_tag(content='.pal,.k,.ap,.cta,.at{visibility:hidden!important}');pg.wait_for_timeout(300)
    bg=Image.open(io.BytesIO(pg.screenshot())).convert('RGB')
    r=pg.evaluate("['pal','k','ap','cta','at'].map(c=>{const e=document.querySelector(c=='pal'?'#pal':'.'+c).getBoundingClientRect();return [c,e.left,e.top,e.right,e.bottom]})")
    fgs={'pal':(255,255,255),'k':(255,59,71),'ap':(0xc9,0xd3,0xee),'cta':(255,255,255),'at':(255,255,255)}
    for c,l,t,rr,bt in r:
        L=max(lum(px) for px in bg.crop((int(l),int(t),int(rr),int(bt))).getdata());print(c,'pior fundo',round((lum(fgs[c])+.05)/(L+.05),1),'caixa',int(l),int(t),int(rr),int(bt))
    br.close()
