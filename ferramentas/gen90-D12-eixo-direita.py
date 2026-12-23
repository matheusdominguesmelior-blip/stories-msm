# D12 (modelo, 23/12/2026): ESTRUTURA nova. Tudo ALINHADO A DIREITA num unico eixo (x=984): titulo, apoio e contato presos a um fio vermelho vertical
# na margem direita; foto de fundo inteiro ESPELHADA para o assunto ficar a esquerda, degrade HORIZONTAL (da direita para a esquerda) em vez de vertical.
# Licao: DESIGN.md, estudo de 23/12 (alinhamento e eixo unico). Contato sem balao/botao (ESTILOS.md, 21/12).
# uso: python3 gen90-D12-eixo-direita.py [saida.png] [kicker] [linha1] [linha2] [linha3] [linha4 vermelha] [apoio] [foto]
# Espelha a foto: so usar foto sem texto/placa legivel.
import base64,io,os,sys
from playwright.sync_api import sync_playwright
from PIL import Image,ImageOps
os.chdir(os.path.dirname(os.path.abspath(__file__)))
A=sys.argv+[None]*8
OUT=A[1] or 'Modelo D12.png'
K=A[2] or 'CONSÓRCIO DE IMÓVEL'
L=[A[3] or 'Planeja',A[4] or 'o chão',A[5] or 'da tua',A[6] or 'casa.']
APOIO=A[7] or 'Escolhe o crédito e o prazo que cabem no teu bolso.'
FOTOARQ=A[8] or 'fotos/banco/imoveis/rural-casa-colina-12.jpg'
def b(f):
    return f'data:image/{"png" if f.endswith("png") else "jpeg"};base64,'+base64.b64encode(open(f,'rb').read()).decode()
im=ImageOps.mirror(Image.open(FOTOARQ).convert('RGB'));bio=io.BytesIO();im.save(bio,'JPEG',quality=93)
FOTO='data:image/jpeg;base64,'+base64.b64encode(bio.getvalue()).decode()
LOGO=b('logo-melior.png')
CSS='''*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;position:relative;background:#0a1f4d;color:#fff;font-family:Inter,sans-serif}
div,img,p{position:absolute}
.ph{left:0;top:0;width:1080px;height:1920px;object-fit:cover;object-position:30% 50%}
.g{left:0;top:0;width:1080px;height:1920px;background:linear-gradient(to left,rgba(10,31,77,.95) 0,rgba(10,31,77,.9) 52%,rgba(10,31,77,.45) 76%,rgba(10,31,77,0) 94%),linear-gradient(rgba(10,31,77,.85) 0,rgba(10,31,77,.4) 13%,rgba(10,31,77,0) 24%,rgba(10,31,77,0) 70%,rgba(10,31,77,.8) 100%)}
.logo{width:150px;left:96px;top:250px}.at{right:96px;top:305px;font-size:30px;font-weight:600;letter-spacing:.04em}
.fio{left:976px;top:760px;width:8px;height:890px;background:#d5101f}
.k{right:116px;top:760px;font-size:30px;font-weight:700;letter-spacing:.22em;color:#ff3b47;text-align:right;white-space:nowrap}
.t{right:116px;font-size:132px;font-weight:900;letter-spacing:-4px;line-height:1;white-space:nowrap;text-align:right;text-shadow:0 3px 22px rgba(0,0,0,.45)}
.t4{color:#ff3b47}
.ap{right:116px;top:1360px;width:520px;font-size:40px;line-height:1.32;color:#c9d3ee;text-align:right}
.cta{right:116px;top:1520px;text-align:right}.cta small{display:block;font-size:30px;font-weight:700;letter-spacing:.22em;color:#ff3b47;margin-bottom:10px}.cta b{display:block;font-size:68px;font-weight:900;letter-spacing:-2px;line-height:1.05;text-shadow:0 3px 22px rgba(0,0,0,.45);white-space:nowrap}'''
ts=''.join(f'<div class="t{" t4" if i==3 else ""}" style="top:{830+i*128}px">{l}</div>' for i,l in enumerate(L))
html=f'''<html><meta charset="utf-8"><style>{CSS}</style><body><img class=ph src="{FOTO}"><div class=g></div><img class=logo src="{LOGO}"><div class=at>@msm.domingues</div>
<div class=fio></div><div class=k>{K}</div>{ts}<p class=ap>{APOIO}</p><div class=cta><small>CHAMA NO WHATSAPP</small><b>(53) 99945-8225</b></div></body></html>'''
with sync_playwright() as p:
    br=p.chromium.launch();pg=br.new_page(viewport={'width':1080,'height':1920})
    pg.set_content(html);pg.evaluate('document.fonts.ready');pg.wait_for_timeout(400)
    Image.open(io.BytesIO(pg.screenshot())).convert('RGB').save(OUT)
    pg.add_style_tag(content='.t,.ap,.at,.logo,.cta,.k{visibility:hidden}');pg.wait_for_timeout(200)
    bg=Image.open(io.BytesIO(pg.screenshot())).convert('RGB')
    def lum(c):
        f=lambda v:(v/255/12.92) if v/255<=.03928 else ((v/255+.055)/1.055)**2.4
        return .2126*f(c[0])+.7152*f(c[1])+.0722*f(c[2])
    def worst(box,fg):
        mx=max(lum(px) for px in bg.crop(box).resize((60,60)).getdata());return (lum(fg)+.05)/(mx+.05)
    print('@ branco:',round(worst((690,290,990,350),(255,255,255)),1))
    print('kicker vermelho:',round(worst((485,760,964,795),(255,59,71)),1))
    print('titulo branco:',round(worst((505,840,964,1210),(255,255,255)),1))
    print('titulo vermelho:',round(worst((620,1240,964,1340),(255,59,71)),1))
    print('apoio:',round(worst((450,1365,964,1470),(0xc9,0xd3,0xee)),1))
    print('cta numero:',round(worst((396,1565,964,1640),(255,255,255)),1));print('cta rotulo:',round(worst((500,1522,964,1555),(255,59,71)),1))
    br.close()
