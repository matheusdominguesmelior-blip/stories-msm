# Stories 2026-12-05, estilo D: D1 (quitar financiamento), lista tipografica (nautico/linha amarela), horizontes com foto
import base64,io,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from playwright.sync_api import sync_playwright
from PIL import Image
exec(open('gen11-modelos-D.py').read().split('# D1:')[0].split('os.chdir(os.path.dirname(os.path.abspath(__file__)))')[1])
def num(n,top): return f'<div class=bar style="top:{top}px"></div><p style="left:240px;top:{top-14}px;font-size:30px;font-weight:700;letter-spacing:.12em;color:#c9d3ee">{n} / 3</p>'
S='.s{left:96px;width:888px;font-size:40px;line-height:1.4;color:#c9d3ee}'
A=page(S+'''.ph{top:0;left:0;width:1080px;height:1060px;object-fit:cover;object-position:17% 50%}.g{left:0;top:0;width:1080px;height:1070px;background:linear-gradient(rgba(10,31,77,.9),rgba(10,31,77,.35) 34%,rgba(10,31,77,0) 52%,rgba(10,31,77,0) 72%,#0a1f4d)}''',
f'<img class=ph src="{b("fotos/casa-carro-trator.jpg")}"><div class=g></div>{num(1,995)}<h1 style="top:1035px">Já financiou<br>teu imóvel?<br>Dá pra <em>quitar.</em></h1><p class=s style="top:1415px">Com a carta de crédito do consórcio.</p>')
B=page(S+'''.r{left:96px;width:888px;height:170px;border-top:3px solid rgba(201,211,238,.28);font-size:72px;font-weight:800;letter-spacing:-2px;line-height:170px}.r i{position:absolute;right:0;top:75px;width:20px;height:20px;background:#d5101f;transform:rotate(45deg)}''',
f'{num(2,470)}<h1 style="top:520px">Não é só<br>casa e <em>carro.</em></h1><p class=s style="top:785px">A carta de veículo também vale para:</p><div class=r style="top:910px">Náutico<i></i></div><div class=r style="top:1080px;border-bottom:3px solid rgba(201,211,238,.28);height:173px">Linha amarela<i></i></div><p class=s style="top:1335px">Qual é o teu objetivo? Me conta.</p>')
C=page(S+'''.ph{top:975px;left:96px;width:888px;height:405px;object-fit:cover;border-radius:24px}.t{top:860px;width:296px;font-size:36px;font-weight:800;text-align:center;padding:18px 0;border-bottom:6px solid #d5101f}''',
f'{num(3,450)}<h1 style="top:485px">Teu objetivo<br>tem qual<br><em>prazo?</em></h1><div class=t style="left:96px">Curto</div><div class=t style="left:392px">Médio</div><div class=t style="left:688px">Longo</div><img class=ph src="{b("fotos/chaves.jpg")}"><p class=s style="top:1420px">A gente monta o plano contigo.</p>')
with sync_playwright() as p:
    br=p.chromium.launch();pg=br.new_page(viewport={'width':1080,'height':1920})
    os.makedirs('../fila/2026-12-05',exist_ok=True)
    for n,h in enumerate((A,B,C),1):
        pg.set_content(h);pg.evaluate('document.fonts.ready')
        Image.open(io.BytesIO(pg.screenshot())).convert('RGB').save(f'../fila/2026-12-05/0{n}.jpg',quality=92)
    br.close()
