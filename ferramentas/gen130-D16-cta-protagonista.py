# D16 (modelo, 31/12/2026): ESTRUTURA nova. A CHAMADA (WhatsApp) e a protagonista: foto em CIRCULO que sangra pela borda direita (sem texto sobre ela),
# titulo-pergunta curto, e embaixo o numero grande precedido de SETA vermelha apontando para ele. Marinho liso. Licao: DESIGN.md, estudo de 31/12 (CTA em texto).
# Contato sem balao/botao (ESTILOS.md, 21/12). So modelo: nao vai para a fila.
# uso: python3 gen130-D16-cta-protagonista.py [saida.png] [linha1] [linha2 vermelha] [apoio] [foto]
import base64,io,os,sys
from playwright.sync_api import sync_playwright
from PIL import Image
os.chdir(os.path.dirname(os.path.abspath(__file__)))
A=sys.argv+[None]*5
OUT=A[1] or 'Modelo-D16-cta-protagonista.png'
T1=A[2] or 'Dúvida sobre'
T2=A[3] or 'consórcio?'
APOIO=A[4] or 'É só mandar uma mensagem. Sem pressa.'
FOTO=A[5] or 'fotos/banco/imoveis/casa-fachada-azul-01.jpg'
def b(f):
    m='png' if f.endswith('png') else 'jpeg'
    return f'data:image/{m};base64,'+base64.b64encode(open(f,'rb').read()).decode()
D=800;CX=330;CY=340   # circulo: esquerda 330, topo 340 (sangra 50px pela direita)
CSS=f'''*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;overflow:hidden;position:relative;background:#0a1f4d;color:#fff;font-family:Inter,sans-serif}}
div,img,p,h1{{position:absolute}}
.ring{{left:{CX-46}px;top:{CY+46}px;width:{D}px;height:{D}px;border-radius:50%;border:6px solid #d5101f}}
.ph{{left:{CX}px;top:{CY}px;width:{D}px;height:{D}px;border-radius:50%;overflow:hidden;background:#061233}}.ph img{{position:absolute;left:0;top:0;width:100%;height:100%;object-fit:cover;object-position:50% 40%}}
.logo{{width:150px;left:96px;top:250px}}.at{{right:96px;top:276px;font-size:30px;font-weight:600;letter-spacing:.04em}}
h1{{left:96px;top:1190px;font-weight:900;font-size:112px;line-height:1.05;letter-spacing:-3px;white-space:nowrap}}em{{font-style:normal;color:#ff3b47}}
.ap{{left:96px;top:1442px;width:888px;font-size:40px;line-height:1.3;color:#c9d3ee}}
.k{{left:96px;top:1530px;font-size:28px;font-weight:700;letter-spacing:.22em;color:#ff3b47;white-space:nowrap}}
.num{{left:96px;top:1574px;height:90px;display:flex;align-items:center;gap:28px}}.num b{{font-size:86px;font-weight:900;letter-spacing:-3px;line-height:1;white-space:nowrap}}'''
arrow='<svg width="84" height="60" viewBox="0 0 84 60"><path d="M0 30H70M46 6L72 30L46 54" fill="none" stroke="#ff3b47" stroke-width="9" stroke-linecap="square"/></svg>'
html=f'''<html><meta charset="utf-8"><style>{CSS}</style><body><div class=ring></div><div class=ph><img src="{b(FOTO)}"></div>
<img class=logo src="{b('logo-melior.png')}"><div class=at>@msm.domingues</div>
<h1>{T1}<br><em>{T2}</em></h1><p class=ap>{APOIO}</p><div class=k>CHAMA NO WHATSAPP</div><div class=num>{arrow}<b>(53) 99945-8225</b></div></body></html>'''
with sync_playwright() as p:
    br=p.chromium.launch();pg=br.new_page(viewport={'width':1080,'height':1920})
    pg.set_content(html);pg.evaluate('document.fonts.ready');pg.wait_for_timeout(300)
    img=Image.open(io.BytesIO(pg.screenshot())).convert('RGB');img.save(OUT)
    def lum(c):
        f=lambda v:(v/255/12.92) if v/255<=.03928 else ((v/255+.055)/1.055)**2.4
        return .2126*f(c[0])+.7152*f(c[1])+.0722*f(c[2])
    pg.add_style_tag(content='h1,.k,.ap,.num,.at{visibility:hidden!important}');pg.wait_for_timeout(300)
    bg=Image.open(io.BytesIO(pg.screenshot())).convert('RGB')
    r=pg.evaluate("['h1','.k','.ap','.num','.at'].map(c=>{const e=document.querySelector(c.replace(/^(?=[a-z])/,'')).getBoundingClientRect();return [c,e.left,e.top,e.right,e.bottom]})")
    fgs={'h1':(255,255,255),'.k':(255,59,71),'.ap':(0xc9,0xd3,0xee),'.num':(255,255,255),'.at':(255,255,255)}
    for c,l,t,rr,bt in r:
        L=max(lum(px) for px in bg.crop((int(l),int(t),int(rr),int(bt))).getdata());print(c,'pior fundo',round((lum(fgs[c])+.05)/(L+.05),1),'caixa',int(l),int(t),int(rr),int(bt))
    br.close()
