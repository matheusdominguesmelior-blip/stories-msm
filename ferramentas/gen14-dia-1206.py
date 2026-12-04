# Stories 2026-12-06, estilo D: D1 (mito: imovel rural), faixa de foto sangrada (plano para 2027), perguntas numeradas (antes de simular)
import base64,io,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from playwright.sync_api import sync_playwright
from PIL import Image
exec(open('gen11-modelos-D.py').read().split('# D1:')[0].split('os.chdir(os.path.dirname(os.path.abspath(__file__)))')[1])
def num(n,top): return f'<div class=bar style="top:{top}px"></div><p style="left:240px;top:{top-14}px;font-size:30px;font-weight:700;letter-spacing:.12em;color:#c9d3ee">{n} / 3</p>'
S='.s{left:96px;width:888px;font-size:40px;line-height:1.4;color:#c9d3ee}'
A=page(S+'''.ph{top:0;left:0;width:1080px;height:1060px;object-fit:cover;object-position:66% 50%}.g{left:0;top:0;width:1080px;height:1070px;background:linear-gradient(rgba(10,31,77,.9),rgba(10,31,77,.35) 34%,rgba(10,31,77,0) 52%,rgba(10,31,77,0) 70%,#0a1f4d)}''',
f'<img class=ph src="{b("fotos/casa-rural.jpg")}"><div class=g></div>{num(1,995)}<p class=s style="top:1040px;color:#fff;font-weight:600">“Consórcio de imóvel é só na cidade.”</p><h1 style="top:1125px;font-size:150px"><em>Mito.</em></h1><p class=s style="top:1330px;font-size:52px;font-weight:800;color:#fff;line-height:1.28">A carta de crédito também<br>vale para imóvel rural.</p>')
B=page(S+'''.ph{top:1000px;left:0;width:1080px;height:480px;object-fit:cover;object-position:60% 50%;-webkit-mask-image:linear-gradient(transparent,#000 18%,#000 86%,transparent)}''',
f'{num(2,470)}<h1 style="top:520px;font-size:96px">Qual é o teu<br>plano para</h1><h1 style="top:725px;font-size:250px;line-height:1;letter-spacing:-8px"><em>2027?</em></h1><p class=s style="top:990px;z-index:2">Começa a organizar agora.</p><img class=ph style="top:1020px;height:460px" src="{b("fotos/casa-carro-trator.jpg")}">')
rows=''.join(f'<div class=r style="top:{t}px"><span>{i}</span><b>{q}</b><small>{d}</small></div>' for i,t,q,d in (
 (1,850,'O que tu quer conquistar?','Imóvel ou veículo.'),
 (2,1060,'De quanto precisa?','Créditos de R$ 100 mil a R$ 2 milhões.'),
 (3,1270,'Quanto cabe no teu mês?','A parcela tem que caber no plano.')))
C=page(S+'''.r{left:96px;width:888px;height:210px;border-top:3px solid rgba(201,211,238,.28)}.r span{position:absolute;left:0;top:34px;font-size:120px;font-weight:900;color:#ff3b47;line-height:1}.r b{position:absolute;left:140px;top:52px;font-size:50px;font-weight:800;letter-spacing:-1px;white-space:nowrap}.r small{position:absolute;left:140px;top:128px;font-size:34px;color:#c9d3ee;white-space:nowrap}''',
f'{num(3,470)}<h1 style="top:525px">Antes de<br>simular, <em>pensa:</em></h1>{rows}')
with sync_playwright() as p:
    br=p.chromium.launch();pg=br.new_page(viewport={'width':1080,'height':1920})
    os.makedirs('../fila/2026-12-06',exist_ok=True)
    for n,h in enumerate((A,B,C),1):
        pg.set_content(h);pg.evaluate('document.fonts.ready')
        Image.open(io.BytesIO(pg.screenshot())).convert('RGB').save(f'../fila/2026-12-06/0{n}.jpg',quality=92)
    br.close()
