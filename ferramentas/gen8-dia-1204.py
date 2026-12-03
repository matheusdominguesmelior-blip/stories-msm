# Stories 2026-12-04: 1 A Claro, 2 B Dourado, 3 C Poster (1080x1920)
import base64,io,os
from playwright.sync_api import sync_playwright
from PIL import Image
os.chdir(os.path.dirname(os.path.abspath(__file__)))
def logo(f): return 'data:image/png;base64,'+base64.b64encode(open(f,'rb').read()).decode()
def page(css,body,img):
    return f'''<html><meta charset="utf-8"><style>*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;position:relative;overflow:hidden;font-family:Inter,sans-serif;padding:220px 96px}}
.s{{font-family:"Noto Serif CJK SC",serif}}.foot{{position:absolute;left:96px;bottom:180px;display:flex;align-items:center;gap:24px;font-weight:600;font-size:38px}}.foot img{{width:120px;height:120px}}{css}</style>
<body>{body}<div class=foot><img src="{logo(img)}">@msm.domingues</div></body></html>'''

# A: cartas empilhadas se juntando + duas colunas de numeros
cards=''.join(f'<rect x="{184+i*44}" y="{30+i*34}" width="388" height="220" rx="24" fill="{"#0B1240" if i==4 else "#F4EEE1"}" stroke="#0B1240" stroke-width="4"/>' for i in range(5))
art=f'<svg width="888" height="330" viewBox="0 0 888 400">{cards}<rect x="400" y="212" width="72" height="52" rx="8" fill="#A8820C"/></svg>'
A=page('''body{background:#F4EEE1;color:#0B1240}.k{font-size:30px;letter-spacing:.3em;font-weight:700;color:#A8820C;margin-bottom:40px}
h1{font-weight:700;font-size:100px;line-height:1.2;margin-bottom:36px}.sub{font-size:44px;line-height:1.4;margin-bottom:44px}
.g{display:flex;border-top:3px solid #0B1240;border-bottom:3px solid #0B1240;margin-top:30px}.col{flex:1;text-align:center;padding:30px 0 40px}.col+.col{border-left:3px solid #0B1240}
.col small{display:block;font-size:34px;font-weight:600}.col b{display:block;font-size:170px;line-height:1.15;color:#A8820C;font-weight:700}''',
f'''<div class=k>1 / 3</div><h1 class=s>Uma carta<br>é pouco?<br>Dá para juntar.</h1><div class=sub>A junção de cartas soma créditos para o teu objetivo.</div>{art}
<div class=g><div class=col><small>IMÓVEL: até</small><b class=s>8</b><small>cartas</small></div><div class=col><small>VEÍCULO: até</small><b class=s>5</b><small>cartas</small></div></div>''','logo-melior-azul.png')

# B: titulo enorme + bloco FGTS -> casa
st='fill="none" stroke="#E8C547" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"'
art2=f'''<svg width="808" height="250" viewBox="0 0 808 250"><g {st}><rect x="40" y="60" width="240" height="150" rx="22"/><path d="M70 60 L220 24 L236 60"/><rect x="200" y="110" width="80" height="52" rx="14"/>
<path d="M350 135 H455 M425 105 L458 135 L425 165"/><path d="M540 118 L650 30 L760 118"/><path d="M565 105 V215 H735 V105"/><path d="M625 215 V150 H675 V215"/></g></svg>'''
B=page('''body{background:#E8C547;color:#0B1240;padding:220px 96px}.k{display:inline-block;background:#0B1240;color:#E8C547;padding:14px 32px;border-radius:40px;font-size:30px;letter-spacing:.2em;font-weight:700;margin-bottom:48px}
h1{font-weight:900;font-size:128px;line-height:1.08;margin-bottom:60px;letter-spacing:-2px}
.art{background:#0B1240;border-radius:36px;padding:44px 40px;margin-bottom:24px}.p{background:#0B1240;color:#fff;border-radius:32px;padding:38px 44px;font-size:42px;line-height:1.35;margin-bottom:24px}.p b{color:#E8C547}''',
f'''<div class=k>2 / 3</div><h1 class=s>Teu FGTS<br>pode entrar<br>no plano.</h1><div class=art>{art2}</div>
<div class=p>No consórcio de <b>imóvel</b>, dá para usar o FGTS.</div><div class=p>Quer ver como fica no teu caso?<br><b>WhatsApp: (53) 99945-8225</b></div>''','logo-melior-azul.png')

# C: zero gigante em contorno
C=page('''body{background:#070b24;color:#e9ebfb}.k{font-size:30px;letter-spacing:.3em;font-weight:600;color:#E8C547;margin-bottom:44px}
.q{font-size:52px;color:#c5c9ee;margin-bottom:30px}.z{font-weight:900;font-size:600px;line-height:1;color:transparent;-webkit-text-stroke:6px #E8C547;text-align:center;height:560px}
h1{font-weight:700;font-size:112px;line-height:1.1;text-align:center;margin:10px 0 70px}
.t{font-size:42px;line-height:1.4;margin-bottom:30px;padding-left:36px;border-left:6px solid #E8C547}.c{font-size:42px;line-height:1.4;margin-top:48px}.c b{color:#E8C547}''',
'''<div class=k>3 / 3</div><div class=q>“Mas e os juros do consórcio?”</div><div class="z s">0</div><h1 class=s>juros.</h1>
<div class=t>O custo está na taxa de administração.</div><div class=t>Há também o fundo de reserva.</div><div class=c>Compara comigo no WhatsApp:<br><b>(53) 99945-8225</b></div>''','logo-melior.png')

os.makedirs('../fila/2026-12-04',exist_ok=True)
with sync_playwright() as p:
    br=p.chromium.launch();pg=br.new_page(viewport={'width':1080,'height':1920})
    for n,h in enumerate((A,B,C),1):
        pg.set_content(h);pg.evaluate('document.fonts.ready')
        # nada pode invadir o rodape
        end=pg.evaluate("Math.max(...[...document.body.children].filter(e=>!e.matches('.foot,style,meta')).map(e=>e.getBoundingClientRect().bottom))")
        top=pg.evaluate("document.querySelector('.foot').getBoundingClientRect().top")
        print(n,end,top)
        Image.open(io.BytesIO(pg.screenshot())).convert('RGB').save(f'../fila/2026-12-04/{n:02d}.jpg',quality=92)
    br.close()
