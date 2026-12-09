# Carrossel de texto (1080x1350): o que quase ninguem explica sobre consorcio. Nao vai para a fila.
import base64,io,os
from playwright.sync_api import sync_playwright
from PIL import Image
d=os.path.dirname(os.path.abspath(__file__))+'/'
out=d+'../fila/avulsos/carrossel-consorcio';os.makedirs(out,exist_ok=True)
logo='data:image/png;base64,'+base64.b64encode(open(d+'logo-melior-azul.png','rb').read()).decode()
T=[
('O que quase ninguém<br>te explica sobre<br><em>consórcio.</em>','Arrasta pro lado. 👉',118),
('Consórcio<br><em>não tem juros.</em>','O que existe é taxa de administração e fundo de reserva. Eles já entram na parcela.',100),
('A conta é<br><em>simples.</em>','Crédito + taxa + fundo, dividido pelo prazo.<br><br>Imóvel de R$ 100 mil em 180 meses: <br><b>R$&nbsp;683</b>.<br>Meia parcela no início: <b>R$ 341,50</b>.<br>Todo ano, parcela e crédito são reajustados em 5%.',100),
('O fundo de reserva<br><em>volta pra ti.</em>','Ele retorna ao cliente no fim do grupo.',92),
('Não serve só<br>pra <em>comprar casa.</em>','Terreno, construção, reforma, imóvel rural e até quitar financiamento.',92),
('Veículo não precisa<br>ser <em>zero km.</em>','Leves com até 10 anos de uso.<br>Caminhões e ônibus, até 15.',92),
('Dá pra juntar<br>cartas e chegar num<br><em>bem maior.</em>','Até 8 cartas de imóvel<br>ou 5 de veículo.',92),
('Qual é o<br><em>teu plano?</em>','Me chama que eu faço a tua simulação.<br><br><b>WhatsApp (53) 99945-8225</b>',118)]
with sync_playwright() as p:
    br=p.chromium.launch();pg=br.new_page(viewport={'width':1080,'height':1350})
    for n,(t,s,z) in enumerate(T,1):
        pg.set_content(f'''<html><meta charset="utf-8"><style>*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1350px;background:#fff;color:#111;font-family:Inter,sans-serif;padding:96px;display:flex;flex-direction:column}}
header{{display:flex;align-items:center;gap:26px}}header img{{width:112px}}header div{{font-size:36px;font-weight:700}}header span{{display:block;font-size:30px;font-weight:500;color:#6b7280}}
main{{flex:1;display:flex;flex-direction:column;justify-content:center}}h1{{font-size:{z}px;line-height:1.08;letter-spacing:-3px;font-weight:800}}em{{font-style:normal;color:#d5101f}}p{{margin-top:54px;font-size:44px;line-height:1.45;color:#222}}
footer{{display:flex;justify-content:space-between;font-size:28px;color:#6b7280;font-weight:600}}</style><body>
<header><img src="{logo}"><div>Matheus Domingues<span>@msm.domingues</span></div></header><main><h1>{t}</h1><p>{s}</p></main><footer><div>WhatsApp (53) 99945-8225</div><div>{n}/{len(T)}</div></footer></body></html>''')
        pg.evaluate('document.fonts.ready')
        Image.open(io.BytesIO(pg.screenshot())).convert('RGB').save(f'{out}/Carrossel {n}.jpg',quality=92)
    br.close()
