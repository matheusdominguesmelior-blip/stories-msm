# D13 (modelo, 25/12/2026): ESTRUTURA nova. Percurso em Z sobre fundo marinho liso: topo (logo + @ e titulo), diagonal (foto em MOLDURA
# deslocada para a direita, com bloco vermelho atras, no canto oposto ao titulo), base (apoio a esquerda, contato a direita).
# Licao: DESIGN.md, estudo de 25/12 (padrao de leitura em Z). Contato sem balao/botao (ESTILOS.md, 21/12). So modelo: nao vai para a fila.
# uso: python3 gen100-D13-percurso-z.py [saida.png] [kicker] [linha1] [linha2] [linha3 vermelha] [apoio] [foto]
import base64,io,os,sys
from playwright.sync_api import sync_playwright
from PIL import Image
os.chdir(os.path.dirname(os.path.abspath(__file__)))
A=sys.argv+[None]*7
OUT=A[1] or 'Modelo D13.png'
K=A[2] or 'CONSÓRCIO DE IMÓVEL'
L=[A[3] or 'Um plano',A[4] or 'para a tua',A[5] or 'casa.']
APOIO=A[6] or 'Crédito e prazo que cabem no teu bolso.'
FOTOARQ=A[7] or 'fotos/banco/imoveis/casa-moderna-jardim-06.jpg'
def b(f):
    return f'data:image/{"png" if f.endswith("png") else "jpeg"};base64,'+base64.b64encode(open(f,'rb').read()).decode()
FOTO=b(FOTOARQ);LOGO=b('logo-melior.png')
CSS='''*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;position:relative;background:#0a1f4d;color:#fff;font-family:Inter,sans-serif}
div,img,p{position:absolute}
.logo{width:150px;left:96px;top:250px}.at{right:96px;top:305px;font-size:30px;font-weight:600;letter-spacing:.04em}
.k{left:96px;top:420px;font-size:30px;font-weight:700;letter-spacing:.22em;color:#ff3b47;white-space:nowrap}
.t{left:96px;font-size:152px;letter-spacing:-5px;font-weight:900;letter-spacing:-4px;line-height:1;white-space:nowrap}
.t3{color:#ff3b47}
.blk{left:96px;top:1000px;width:700px;height:540px;background:#d5101f}
.ph{left:290px;top:940px;width:790px;height:560px;object-fit:cover;object-position:50% 50%;border:0}
.ap{left:96px;top:1576px;width:370px;font-size:32px;line-height:1.3;color:#c9d3ee}
.cta{right:96px;top:1572px;text-align:right}.cta small{display:block;font-size:28px;font-weight:700;letter-spacing:.22em;color:#ff3b47;margin-bottom:10px}.cta b{display:block;font-size:56px;font-weight:900;letter-spacing:-2px;line-height:1.05;white-space:nowrap}'''
ts=''.join(f'<div class="t{" t3" if i==2 else ""}" style="top:{468+i*150}px">{l}</div>' for i,l in enumerate(L))
html=f'''<html><meta charset="utf-8"><style>{CSS}</style><body><img class=logo src="{LOGO}"><div class=at>@msm.domingues</div>
<div class=k>{K}</div>{ts}<div class=blk></div><img class=ph src="{FOTO}"><p class=ap>{APOIO}</p><div class=cta><small>CHAMA NO WHATSAPP</small><b>(53) 99945-8225</b></div></body></html>'''
with sync_playwright() as p:
    br=p.chromium.launch();pg=br.new_page(viewport={'width':1080,'height':1920})
    pg.set_content(html);pg.evaluate('document.fonts.ready');pg.wait_for_timeout(400)
    img=Image.open(io.BytesIO(pg.screenshot())).convert('RGB');img.save(OUT)
    def lum(c):
        f=lambda v:(v/255/12.92) if v/255<=.03928 else ((v/255+.055)/1.055)**2.4
        return .2126*f(c[0])+.7152*f(c[1])+.0722*f(c[2])
    NAVY=(10,31,77)
    for nome,fg in [('@ branco',(255,255,255)),('titulo branco',(255,255,255)),('vermelho #ff3b47',(255,59,71)),('apoio',(0xc9,0xd3,0xee))]:
        print(nome,round((lum(fg)+.05)/(lum(NAVY)+.05),1),'(fundo marinho liso)')
    br.close()
