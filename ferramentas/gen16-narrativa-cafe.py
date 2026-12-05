# Narrativa em 3 telas (D4) com a foto do cafe. Rascunho: saida em ../saida-d4/
import base64,io,os
from playwright.sync_api import sync_playwright
from PIL import Image
os.chdir(os.path.dirname(os.path.abspath(__file__)));os.makedirs('../saida-d4',exist_ok=True)
exec(open('gen11-modelos-D.py').read().split('# D1:')[0].split('os.chdir(os.path.dirname(os.path.abspath(__file__)))')[1])
F=b('fotos/cafe-melior-vertical.jpg')
C='.ph{left:0;top:0;width:1080px;height:1920px}.g{left:0;top:0;width:1080px;height:1920px}h1,p,.at{text-shadow:0 3px 18px rgba(0,0,0,.7)}h1{white-space:nowrap}.s{left:96px;font-size:30px;font-weight:700;letter-spacing:.12em}.seta{right:96px;top:1530px;width:220px;height:90px;border:4px solid #fff;border-radius:50px;font-size:56px;text-align:center;line-height:76px}'
def tela(n,shade,body,cta=False):
    h=page(C+'.g{background:%s}'%shade,f'<img class=ph src="{F}"><div class=g></div><div class=bar style="top:490px"></div><p class=s style="left:240px;top:477px">{n} / 3</p>{body}')
    return h if cta else h.replace('class=cta>','class=cta style="display:none">')
S='<div class=seta>&#8594;</div>'
T=(tela(1,'rgba(0,0,0,.38)','<h1 style="top:550px;font-size:128px">Ninguém<br>sonha com<br><em>parcela.</em></h1>'+S),
   tela(2,'rgba(0,0,0,.66)','<h1 style="top:550px;font-size:86px;line-height:1.18">Mas muita gente<br>sonha com a casa<br>própria, o carro<br>novo ou a máquina<br>pra <em>trabalhar.</em></h1>'+S),
   tela(3,'rgba(0,0,0,.86)','<h1 style="top:820px;font-size:96px;line-height:1.15">E o consórcio é<br>um caminho<br><em>planejado</em><br>pra isso.</h1>',True))
with sync_playwright() as p:
    br=p.chromium.launch();pg=br.new_page(viewport={'width':1080,'height':1920})
    for n,h in enumerate(T,1):
        pg.set_content(h);pg.evaluate('document.fonts.ready')
        Image.open(io.BytesIO(pg.screenshot())).convert('RGB').save(f'../saida-d4/cafe {n}.png')
    br.close()
s=Image.new('RGB',(1620,960))
for i in range(3): s.paste(Image.open(f'../saida-d4/cafe {i+1}.png').resize((540,960)),(i*540,0))
s.save('../saida-d4/cafe-contato.png')
