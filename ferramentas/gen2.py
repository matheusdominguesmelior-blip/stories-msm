import asyncio
from playwright.async_api import async_playwright
G='#E8C547'
def st(w=5): return f'fill="none" stroke="{G}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"'
house=lambda: f'<g {st()}><path d="M10 52 L50 16 L90 52"/><path d="M20 46 V90 H80 V46"/><path d="M42 90 V64 H58 V90"/></g>'
car=lambda: f'<g {st()}><path d="M8 62 L16 40 Q18 34 26 34 H64 Q72 34 78 42 L92 52 Q96 56 96 62 V70 H8 Z"/><path d="M26 34 L22 50 H80"/><circle cx="28" cy="72" r="9" fill="#0b1240"/><circle cx="76" cy="72" r="9" fill="#0b1240"/></g>'
key=lambda: f'<g {st()}><circle cx="30" cy="50" r="18"/><path d="M48 50 H96 M82 50 V64 M94 50 V60"/></g>'
people=lambda: f'<g {st()}><circle cx="50" cy="30" r="12"/><path d="M28 70 Q28 48 50 48 Q72 48 72 70"/><circle cx="20" cy="40" r="8"/><path d="M6 66 Q6 52 20 52"/><circle cx="80" cy="40" r="8"/><path d="M94 66 Q94 52 80 52"/></g>'
coins=lambda: f'<g {st()}><ellipse cx="50" cy="78" rx="30" ry="10"/><path d="M20 78 V64 M80 78 V64"/><ellipse cx="50" cy="64" rx="30" ry="10"/><path d="M20 64 V50 M80 64 V50"/><ellipse cx="50" cy="50" rx="30" ry="10"/></g>'
ticket=lambda: f'<g {st()}><circle cx="50" cy="50" r="34"/><path d="M50 50 L50 26 M50 50 L66 58"/><path d="M50 12 V18 M50 82 V88 M12 50 H18 M82 50 H88"/></g>'
hour=lambda: f'<g {st()}><path d="M26 12 H74 M26 88 H74 M32 12 Q32 44 50 50 Q68 44 68 12 M32 88 Q32 56 50 50 Q68 56 68 88"/><path d="M42 80 H58" /></g>'
cal=lambda: f'<g {st()}><rect x="12" y="20" width="76" height="68" rx="8"/><path d="M12 42 H88 M32 10 V28 M68 10 V28"/><path d="M30 60 H38 M46 60 H54 M62 60 H70 M30 74 H38 M46 74 H54"/></g>'
def ic(f,x,y,s=1): return f'<g transform="translate({x},{y}) scale({s})">{f()}</g>'
# story1 art: ascending bars + icons
bars=''.join(f'<rect x="{40+i*150}" y="{330-i*52}" width="110" height="{40+i*52+ (0)}" rx="10" fill="{G}" opacity="{0.12+i*0.12}"/>' for i in range(5))
art1=f'<svg width="888" height="420" viewBox="0 0 888 420">{bars}<path d="M60 260 Q300 230 460 150 T800 40" {st(4)} stroke-dasharray="4 14"/><path d="M780 30 L806 38 L792 62" {st(5)}/>{ic(car,40,150,1.5)}{ic(house,700,-6,1.7)}{ic(key,330,60,1.3)}</svg>'
def badge(f): return f'<svg width="200" height="200" viewBox="0 0 100 100" style="flex:none;background:rgba(232,197,71,.10);border:3px solid {G};border-radius:50%;padding:34px">{f()}</svg>'
art3=f'<svg width="888" height="360" viewBox="0 0 888 360"><circle cx="444" cy="190" r="150" fill="{G}" opacity=".07"/>{ic(hour,344,50,3)}{ic(cal,60,120,1.8)}{ic(car,650,130,2)}<path d="M240 230 H320 M570 230 H640" {st(4)} stroke-dasharray="4 14"/></svg>'
CSS='''*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;background:radial-gradient(ellipse at 50% 25%,#1c2670 0%,#0f1650 35%,#070b24 100%);color:#e9ebfb;font-family:Inter,sans-serif;padding:250px 96px 0;position:relative}
.k{display:flex;align-items:center;gap:22px;color:#E8C547;letter-spacing:.35em;font-weight:600;font-size:30px;margin-bottom:40px}.k:before{content:"";width:64px;height:3px;background:#E8C547}
h1{font-family:"Noto Serif CJK SC",serif;font-weight:700;font-size:104px;line-height:1.05;margin-bottom:70px}
.b{font-size:44px;line-height:1.4;color:#c5c9ee}.s{display:flex;gap:48px;align-items:center;margin-bottom:70px}.t{font-size:46px;line-height:1.35;flex:1}
.art{margin-top:50px}.f{position:absolute;left:96px;top:1500px;display:flex;align-items:center;gap:28px;font-weight:600;font-size:40px}.f img{width:130px;height:130px}.d{position:absolute;left:96px;top:1660px;font-size:28px;color:#8f94c0}'''
import base64
LOGO='data:image/png;base64,'+base64.b64encode(open('logo-melior.png','rb').read()).decode()
def page(k,h,body,disc): return f'<html><style>{CSS}</style><body><div class="k">{k}</div><h1>{h}</h1>{body}<div class="f"><img src="{LOGO}">@msm.domingues</div>{"<div class=d>Condições conforme contrato da administradora.</div>" if disc else ""}</body></html>'
half=lambda: f'<g {st()}><circle cx="50" cy="50" r="34"/><path d="M50 16 A34 34 0 0 1 50 84 Z" fill="{G}"/></g>'
steps=[(coins,"Sem taxa de adesão."),(half,"Pague somente meia parcela do seu consórcio."),(house,"Créditos de R$&nbsp;100&nbsp;mil a R$&nbsp;2&nbsp;milhões, para veículo ou imóvel.")]
P=[("story-1",page("1 / 3","Consórcio: o jeito planejado de comprar.",'<p class="b">Hoje eu explico, sem enrolação, como ele funciona. Acompanha os próximos stories.</p><div class="art">'+art1+'</div>',False)),
("story-2",page("2 / 3","Mais leve do que parece.",''.join(f'<div class="s">{badge(f)}<span class="t">{x}</span></div>' for f,x in steps),True)),
("story-3",page("3 / 3","“Mas demora para ser contemplado.”",'<p class="b">Não existe data garantida. Consórcio é para quem planeja, não para quem tem pressa. E começar agora, com meia parcela, cabe no teu mês.</p><div class="art">'+art3+'</div>',True))]
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch();pg=await br.new_page(viewport={'width':1080,'height':1920})
        for n,h in P:
            await pg.set_content(h);await pg.screenshot(path=f'stories-v3/{n}.png')
        await br.close()
asyncio.run(main())
