# D4 'foto e o fundo' (aprovado pelo Matheus em 04/12): 3 modelos. Exemplo com a oferta avulsa CNP (status, fora da fila). Saida em ../saida-d4/
import base64,io,os
from playwright.sync_api import sync_playwright
from PIL import Image,ImageFilter
os.chdir(os.path.dirname(os.path.abspath(__file__)));os.makedirs('../saida-d4',exist_ok=True)
exec(open('gen11-modelos-D.py').read().split('# D1:')[0].split('os.chdir(os.path.dirname(os.path.abspath(__file__)))')[1])
im=Image.open('fotos/casa-moderna-piscina.jpg').convert('RGB');W=int(1200*1920/675)
def bg(f):
    x=int(W*f-540); x=max(0,min(W-1080,x))
    p='../saida-d4/bg%d.jpg'%int(f*100)
    im.resize((W,1920),Image.LANCZOS).crop((x,0,x+1080,1920)).filter(ImageFilter.UnsharpMask(2.5,80,2)).save(p,quality=95);return b(p)
C='''.ph{left:0;top:0;width:1080px;height:1920px}.g{left:0;top:0;width:1080px;height:1920px}p,span,b,s{white-space:nowrap;line-height:1}h1,p,.at{text-shadow:0 3px 18px rgba(0,0,0,.85)}.c{left:0;width:1080px;text-align:center}.il{right:30px;font-size:20px;top:1685px}'''
def mk(f,shade,css,body): return page(C+'.g{background:%s}'%shade+css,f'<img class=ph src="{bg(f)}"><div class=g></div>{body}<p class=il>Imagem ilustrativa</p>')
# 1: cartao de vidro
M1=mk(.40,'linear-gradient(rgba(0,0,0,.5),rgba(0,0,0,0) 45%,rgba(0,0,0,.4))',
'''.card{left:64px;top:940px;width:952px;height:530px;border-radius:40px;background:rgba(0,0,0,.58);backdrop-filter:blur(16px);border:2px solid rgba(255,255,255,.25)}''',
'''<h1 style="top:450px;font-size:130px">Pra <em>bancar!</em></h1><p style="left:96px;top:610px;font-size:34px;font-weight:700;letter-spacing:.3em">IMÓVEL CNP</p><div class=card></div>
<p class=c style="top:985px;font-size:34px">Crédito de <b style="font-size:56px">R$ 158.312,00</b></p>
<p class=c style="top:1085px;font-size:36px">Entrada de <s>R$ 58.409,00</s> por</p><p class=c style="top:1140px;font-size:150px;font-weight:900;letter-spacing:-6px;color:#ff3b47">R$ 46.409</p>
<p class=c style="top:1320px;font-size:34px">+ 95 parcelas de <b style="font-size:52px">R$ 2.038,00</b></p><p class=c style="top:1405px;font-size:30px;font-weight:700">R$ 12 mil de desconto na entrada</p>''')
# 2: entrada gigante no topo
M2=mk(.60,'linear-gradient(rgba(0,0,0,.65),rgba(0,0,0,.4) 38%,rgba(0,0,0,0) 52%,rgba(0,0,0,0) 62%,rgba(0,0,0,.65) 76%,rgba(0,0,0,.5))','',
'''<p class=c style="top:455px;font-size:34px;font-weight:700;letter-spacing:.3em">IMÓVEL CNP</p><p class=c style="top:530px;font-size:44px">Entrada de <s>R$ 58.409</s> por</p>
<p class=c style="top:600px;font-size:178px;font-weight:900;letter-spacing:-8px">R$ 46.409</p><div style="left:190px;top:810px;width:700px;height:86px;background:#d5101f;border-radius:50px;text-align:center;font-size:40px;font-weight:900;line-height:86px">R$ 12 MIL DE DESCONTO</div>
<p class=c style="top:1300px;font-size:36px">Crédito</p><p class=c style="top:1348px;font-size:72px;font-weight:900">R$ 158.312,00</p><p class=c style="top:1440px;font-size:40px">95 parcelas de <b>R$ 2.038,00</b></p>''')
# 3: faixa vermelha lateral
M3=mk(.50,'linear-gradient(90deg,rgba(0,0,0,.72),rgba(0,0,0,.35) 60%,rgba(0,0,0,.05))',
'.l{left:130px;font-size:36px}.v{left:130px;font-size:80px;font-weight:900;letter-spacing:-2px}',
'''<div style="left:96px;top:700px;width:10px;height:740px;background:#d5101f"></div><h1 style="top:450px;font-size:108px">Pra <em>bancar!</em></h1><p style="left:96px;top:590px;font-size:32px;font-weight:700;letter-spacing:.3em">IMÓVEL CNP</p>
<p class=l style="top:710px">Crédito</p><p class=v style="top:760px">R$ 158.312,00</p><p class=l style="top:920px">Entrada de <s>R$ 58.409,00</s> por</p><p class=v style="top:975px;font-size:140px;letter-spacing:-6px;color:#ff3b47">R$ 46.409</p>
<p class=l style="top:1140px;font-weight:700">R$ 12 mil de desconto</p><p class=l style="top:1270px">Parcelas</p><p class=v style="top:1320px;font-size:68px">95x R$ 2.038,00</p>''')
with sync_playwright() as p:
    br=p.chromium.launch();pg=br.new_page(viewport={'width':1080,'height':1920})
    for n,h in enumerate((M1,M2,M3),1):
        pg.set_content(h);pg.evaluate('document.fonts.ready')
        Image.open(io.BytesIO(pg.screenshot())).convert('RGB').save(f'../saida-d4/status CNP modelo {n}.png')
    br.close()
s=Image.new('RGB',(1620,960))
for i in range(3): s.paste(Image.open(f'../saida-d4/status CNP modelo {i+1}.png').resize((540,960)),(i*540,0))
s.save('../saida-d4/contato.png')
