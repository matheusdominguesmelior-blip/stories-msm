# Versões story (1080x1920) das artes que eram de feed
import base64,io,os
from playwright.sync_api import sync_playwright
from PIL import Image
os.chdir(os.path.dirname(os.path.abspath(__file__)))
def logo(f): return 'data:image/png;base64,'+base64.b64encode(open(f,'rb').read()).decode()
def page(css,body,img):
    return f'''<html><style>*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;position:relative;overflow:hidden;font-family:Inter,sans-serif;padding:220px 96px}}
.s{{font-family:"Noto Serif CJK SC",serif}}.foot{{position:absolute;left:96px;bottom:180px;display:flex;align-items:center;gap:24px;font-weight:600;font-size:38px}}.foot img{{width:120px;height:120px}}{css}</style>
<body>{body}<div class=foot><img src="{logo(img)}">@msm.domingues</div></body></html>'''
items=["Imóvel, urbano ou rural","Veículo, inclusive náutico e linha amarela","Construção e reforma, com liberação antecipada","Quitar financiamento de imóvel"]
A=page('''body{background:#F4EEE1;color:#0B1240}.k{font-size:30px;letter-spacing:.3em;font-weight:700;color:#A8820C;margin-bottom:40px}
h1{font-weight:700;font-size:104px;line-height:1.08;margin-bottom:64px}.r{display:flex;gap:30px;align-items:baseline;padding:38px 0;border-top:3px solid #0B1240}
.n{font-size:56px;color:#A8820C;width:70px;flex:none}.t{font-size:46px;line-height:1.25}.c{border-top:3px solid #0B1240;padding-top:48px;font-size:42px;line-height:1.4}''',
'<div class=k>A CARTA DE CRÉDITO</div><h1 class=s>Uma carta,<br>vários caminhos.</h1>'+''.join(f'<div class=r><span class="n s">{i+1}</span><span class=t>{x}</span></div>' for i,x in enumerate(items))+'<div class=c>Me chama no WhatsApp:<br><b>(53) 99945-8225</b></div>','logo-melior-azul.png')
C=page('''body{background:#070b24;color:#e9ebfb}.k{font-size:30px;letter-spacing:.3em;font-weight:600;color:#E8C547;margin-bottom:60px}
h1{font-weight:700;font-size:104px;line-height:1.1;margin-bottom:90px}.b{border-left:8px solid #E8C547;padding-left:44px;margin-bottom:70px}
.l{font-size:38px;letter-spacing:.2em;color:#E8C547;font-weight:600;margin-bottom:12px}.n{font-weight:900;font-size:130px;line-height:1.1}.n span{font-size:56px;font-weight:600;color:#c5c9ee;margin-left:14px}
.t{font-size:42px;color:#c5c9ee;line-height:1.4;margin-bottom:50px}.c{font-size:42px;line-height:1.4}.c b{color:#E8C547}''',
'''<div class=k>PRAZOS</div><h1 class=s>Qual o prazo<br>certo pra ti?</h1><div class=b><div class=l>VEÍCULO</div><div class="n s">36–140<span>meses</span></div></div>
<div class=b><div class=l>IMÓVEL</div><div class="n s">180–240<span>meses</span></div></div><div class=t>O prazo se adapta ao teu objetivo.</div><div class=c>Me chama no WhatsApp:<br><b>(53) 99945-8225</b></div>''','logo-melior.png')
with sync_playwright() as p:
    br=p.chromium.launch();pg=br.new_page(viewport={'width':1080,'height':1920})
    for nome,h in (('2026-12-02-1230',A),('2026-12-03-1930',C)):
        pg.set_content(h)
        Image.open(io.BytesIO(pg.screenshot())).convert('RGB').save(f'../fila/feed/{nome}-story.jpg',quality=92)
    br.close()
