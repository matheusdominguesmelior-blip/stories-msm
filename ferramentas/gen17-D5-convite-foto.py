# D5 'convite com foto real' (gravado a pedido do Matheus em 05/12). Saida em ../saida-d4/
import base64,io,os
from playwright.sync_api import sync_playwright
from PIL import Image
os.chdir(os.path.dirname(os.path.abspath(__file__)));os.makedirs('../saida-d4',exist_ok=True)
exec(open('gen11-modelos-D.py').read().split('# D1:')[0].split('os.chdir(os.path.dirname(os.path.abspath(__file__)))')[1])
H=page('''.ph{left:0;top:0;width:1080px;height:1920px}.g{left:0;top:0;width:1080px;height:1920px;background:linear-gradient(rgba(0,0,0,.65),rgba(0,0,0,.4) 40%,rgba(0,0,0,0) 52%,rgba(0,0,0,0) 72%,rgba(0,0,0,.5))}
h1,p,.at{text-shadow:0 3px 18px rgba(0,0,0,.75)}h1{left:0;width:1080px;text-align:center}p{left:0;width:1080px;text-align:center}''',
f'''<img class=ph src="{b("fotos/cafe-melior-vertical.jpg")}"><div class=g></div>
<h1 style="top:470px;font-size:138px;line-height:1.04">Bora tomar<br>um <em>café?</em></h1><p style="top:790px;font-size:46px;font-weight:600">Traz tua dúvida sobre consórcio.</p>''')
with sync_playwright() as p:
    br=p.chromium.launch();pg=br.new_page(viewport={'width':1080,'height':1920})
    pg.set_content(H);pg.evaluate('document.fonts.ready')
    Image.open(io.BytesIO(pg.screenshot())).convert('RGB').save('../saida-d4/D5 convite.png')
    br.close()
