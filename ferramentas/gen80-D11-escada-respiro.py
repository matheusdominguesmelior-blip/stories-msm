# D11 (modelo, 21/12/2026): ESTRUTURA nova. Foto de fundo inteiro e NITIDA no terco superior (o respiro e a propria foto: espaco macro vazio);
# titulo em ESCADA (cada linha recuada 64px a mais que a anterior, a ultima em vermelho) descendo ate o botao; fio vermelho vertical na margem
# liga logo, titulo e botao (espaco ativo que guia o olho). Licao: DESIGN.md, estudo de 21/12 (respiro ativo, macro x micro).
# CTA sem balao (pedido do Matheus, 21/12): so texto no mesmo eixo do titulo, rotulo vermelho em caixa alta + numero grande branco; o fio vermelho desce ate ele.
# uso: python3 gen80-D11-escada-respiro.py [saida.png] [linha1] [linha2] [linha3 vermelha] [apoio] [foto]
import base64,io,os,sys
from playwright.sync_api import sync_playwright
from PIL import Image
os.chdir(os.path.dirname(os.path.abspath(__file__)))
A=sys.argv+[None]*6
OUT=A[1] or 'Modelo D11.png'
L1=A[2] or 'Um plano'; L2=A[3] or 'para o teu'; L3=A[4] or 'imóvel.'
APOIO=A[5] or 'Escolhe o crédito e o prazo que cabem no teu bolso.'
FOTOARQ=A[6] or 'fotos/banco/imoveis/casa-moderna-sobrado-03.jpg'
b=lambda f:f'data:image/{"png" if f.endswith("png") else "jpeg"};base64,'+base64.b64encode(open(f,'rb').read()).decode()
LOGO=b('logo-melior.png');FOTO=b(FOTOARQ)
CSS='''*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;position:relative;background:#0a1f4d;color:#fff;font-family:Inter,sans-serif}
div,img,p{position:absolute}
.ph{left:0;top:0;width:1080px;height:1920px;object-fit:cover;object-position:50% 30%}
.g{left:0;top:0;width:1080px;height:1920px;background:linear-gradient(rgba(10,31,77,.9) 0,rgba(10,31,77,.55) 13%,rgba(10,31,77,0) 26%,rgba(10,31,77,0) 36%,rgba(10,31,77,.78) 50%,rgba(10,31,77,.94) 64%,rgba(10,31,77,.97) 100%)}
.logo{width:150px;left:96px;top:250px}.at{right:96px;top:305px;font-size:30px;font-weight:600;letter-spacing:.04em}
.fio{left:96px;top:880px;width:8px;height:760px;background:#d5101f}
.t{left:168px;font-size:122px;font-weight:900;letter-spacing:-3.5px;line-height:1.05;white-space:nowrap;text-shadow:0 3px 22px rgba(0,0,0,.45)}
.t3{color:#ff3b47}
.ap{left:232px;top:1270px;width:700px;font-size:42px;line-height:1.32;color:#c9d3ee}
.cta{left:168px;top:1520px;width:760px}.cta small{display:block;font-size:30px;font-weight:700;letter-spacing:.22em;color:#ff3b47;margin-bottom:10px}.cta b{display:block;font-size:76px;font-weight:900;letter-spacing:-2px;line-height:1.05;text-shadow:0 3px 22px rgba(0,0,0,.45)}'''
html=f'''<html><meta charset="utf-8"><style>{CSS}</style><body><img class=ph src="{FOTO}"><div class=g></div><img class=logo src="{LOGO}"><div class=at>@msm.domingues</div>
<div class=fio></div><div class=t style="top:880px;left:168px">{L1}</div><div class=t style="top:1010px;left:232px">{L2}</div><div class="t t3" style="top:1140px;left:296px">{L3}</div>
<p class=ap style="top:1300px;left:168px">{APOIO}</p><div class=cta><small>CHAMA NO WHATSAPP</small><b>(53) 99945-8225</b></div></body></html>'''
with sync_playwright() as p:
    br=p.chromium.launch();pg=br.new_page(viewport={'width':1080,'height':1920})
    pg.set_content(html);pg.evaluate('document.fonts.ready');pg.wait_for_timeout(400)
    Image.open(io.BytesIO(pg.screenshot())).convert('RGB').save(OUT)
    pg.add_style_tag(content='.t,.ap,.at,.logo,.cta{visibility:hidden}');pg.wait_for_timeout(200)
    bg=Image.open(io.BytesIO(pg.screenshot())).convert('RGB')
    def lum(c):
        f=lambda v:(v/255/12.92) if v/255<=.03928 else ((v/255+.055)/1.055)**2.4
        return .2126*f(c[0])+.7152*f(c[1])+.0722*f(c[2])
    def worst(box,fg):
        mx=max(lum(px) for px in bg.crop(box).resize((60,60)).getdata());return (lum(fg)+.05)/(mx+.05)
    print('@ branco:',round(worst((690,290,990,350),(255,255,255)),1))
    print('titulo branco (l1):',round(worst((168,880,900,1000),(255,255,255)),1))
    print('titulo vermelho (l3):',round(worst((296,1140,900,1260),(255,59,71)),1))
    print('cta numero:',round(worst((168,1560,928,1650),(255,255,255)),1));print('cta rotulo:',round(worst((168,1520,700,1555),(255,59,71)),1))
    print('apoio:',round(worst((168,1300,868,1440),(0xc9,0xd3,0xee)),1))
    br.close()
