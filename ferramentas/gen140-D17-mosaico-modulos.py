# D17 (modelo, 01/01/2027): ESTRUTURA nova. GRADE MODULAR: titulo no alto sobre marinho liso e um MOSAICO de modulos (foto grande 2x2, modulo vazio de respiro,
# foto pequena) com vao de 24px; fotos diferentes em cada modulo, etiqueta vermelha so com texto curto. Sem foto de fundo inteiro. Licao: DESIGN.md, estudo de 01/01/2027.
# Contato so texto (ESTILOS.md, 21/12). So modelo: nao vai para a fila.
# uso: python3 gen140-D17-mosaico-modulos.py [saida.png] [linha1] [linha2 vermelha] [apoio] [fotoGrande] [fotoPequena]
import base64,io,os,sys
from playwright.sync_api import sync_playwright
from PIL import Image
os.chdir(os.path.dirname(os.path.abspath(__file__)))
A=sys.argv+[None]*6
OUT=A[1] or 'Modelo-D17-mosaico-modulos.png'
T1=A[2] or 'Imóvel ou'
T2=A[3] or 'veículo?'
APOIO=A[4] or 'Cada um no seu plano, no teu ritmo.'
F1=A[5] or 'fotos/banco/imoveis/casa-fachada-azul-01.jpg'
F2=A[6] or 'fotos/banco/veiculos/agricola-trator-arando-14.jpg'
def b(f):
    m='png' if f.endswith('png') else 'jpeg'
    return f'data:image/{m};base64,'+base64.b64encode(open(f,'rb').read()).decode()
G=24;M=280;X0=96;Y0=840          # modulo 280px, vao 24px, 3 colunas = 888px
big=2*M+G
CSS=f'''*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;overflow:hidden;position:relative;background:#0a1f4d;color:#fff;font-family:Inter,sans-serif}}
div,img,p,h1{{position:absolute}}
.logo{{width:150px;left:96px;top:250px}}.at{{right:96px;top:276px;font-size:30px;font-weight:600;letter-spacing:.04em}}
h1{{left:96px;top:450px;font-weight:900;font-size:120px;line-height:1.04;letter-spacing:-3px;white-space:nowrap}}em{{font-style:normal;color:#ff3b47}}
.ap{{left:96px;top:712px;width:888px;font-size:40px;line-height:1.3;color:#c9d3ee}}
.m{{overflow:hidden;background:#061233;border-radius:14px}}.m img{{position:absolute;left:0;top:0;width:100%;height:100%;object-fit:cover}}
.vz{{background:#12296a}}
.tag{{background:#d5101f;color:#fff;font-size:24px;font-weight:800;letter-spacing:.2em;padding:12px 20px 12px 24px;border-radius:8px;white-space:nowrap}}
.fio{{left:96px;top:1490px;width:120px;height:10px;background:#d5101f}}
.k{{left:96px;top:1536px;font-size:28px;font-weight:700;letter-spacing:.22em;color:#ff3b47;white-space:nowrap}}
.num{{left:96px;top:1580px;font-size:86px;font-weight:900;letter-spacing:-3px;line-height:1;white-space:nowrap}}'''
html=f'''<html><meta charset="utf-8"><style>{CSS}</style><body>
<img class=logo src="{b('logo-melior.png')}"><div class=at>@msm.domingues</div>
<h1>{T1}<br><em>{T2}</em></h1><p class=ap>{APOIO}</p>
<div class=m style="left:{X0}px;top:{Y0}px;width:{big}px;height:{big}px"><img src="{b(F1)}" style="object-position:50% 55%"></div>
<div class="m vz" style="left:{X0+big+G}px;top:{Y0}px;width:{M}px;height:{M}px"></div>
<div class=m style="left:{X0+big+G}px;top:{Y0+M+G}px;width:{M}px;height:{M}px"><img src="{b(F2)}" style="object-position:32% 58%"></div>
<div class=tag style="left:{X0+24}px;top:{Y0+big-24-50}px">IMÓVEL</div>
<div class=tag style="left:{X0+big+G+16}px;top:{Y0+M+G+16}px">VEÍCULO</div>
<div class=fio></div><div class=k>CHAMA NO WHATSAPP</div><div class=num>(53) 99945-8225</div></body></html>'''
with sync_playwright() as p:
    br=p.chromium.launch();pg=br.new_page(viewport={'width':1080,'height':1920})
    pg.set_content(html);pg.evaluate('document.fonts.ready');pg.wait_for_timeout(300)
    Image.open(io.BytesIO(pg.screenshot())).convert('RGB').save(OUT)
    def lum(c):
        f=lambda v:(v/255/12.92) if v/255<=.03928 else ((v/255+.055)/1.055)**2.4
        return .2126*f(c[0])+.7152*f(c[1])+.0722*f(c[2])
    pg.add_style_tag(content='h1,.k,.ap,.num,.at,.tag{visibility:hidden!important}');pg.wait_for_timeout(300)
    bg=Image.open(io.BytesIO(pg.screenshot())).convert('RGB')
    r=pg.evaluate("['h1','.k','.ap','.num','.at'].map(c=>{const e=document.querySelector(c).getBoundingClientRect();return [c,e.left,e.top,e.right,e.bottom]})")
    fgs={'h1':(255,255,255),'.k':(255,59,71),'.ap':(0xc9,0xd3,0xee),'.num':(255,255,255),'.at':(255,255,255)}
    for c,l,t,rr,bt in r:
        L=max(lum(px) for px in bg.crop((int(l),int(t),int(rr),int(bt))).getdata());print(c,'pior fundo',round((lum(fgs[c])+.05)/(L+.05),1),'caixa',int(l),int(t),int(rr),int(bt))
    print('etiqueta: branco sobre #d5101f',round(1.05/(lum((213,16,31))+.05),1))
    br.close()
