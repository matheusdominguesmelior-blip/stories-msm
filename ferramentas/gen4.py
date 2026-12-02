import asyncio
src=open('gen2.py').read().split('async def main')[0]
exec(src)
ig=lambda: f'<g {st()}><path d="M12 58 H88 M50 20 V58"/><path d="M30 58 V82 H70 V58"/></g>'
CSS4=CSS.replace('height:1920px','height:1350px').replace('padding:250px 96px 0','padding:120px 96px 0').replace('font-size:104px','font-size:92px')+'.f{top:1150px!important}.row{display:flex;gap:36px;align-items:center;margin-bottom:34px}.row .t{font-size:42px}.big{font-family:"Noto Serif CJK SC",serif;font-weight:700;font-size:96px;color:#E8C547;line-height:1}.card{background:rgba(232,197,71,.09);border:3px solid #E8C547;border-radius:36px;padding:40px 48px;margin-bottom:34px}.card .l{font-size:36px;color:#c5c9ee;margin-bottom:8px}'
def badge2(f): return f'<svg width="140" height="140" viewBox="0 0 100 100" style="flex:none;background:rgba(232,197,71,.10);border:3px solid {G};border-radius:50%;padding:24px">{f()}</svg>'
def page4(k,h,body): return f'<html><style>{CSS4}</style><body><div class="k">{k}</div><h1>{h}</h1>{body}<div class="f"><img src="{LOGO}">@msm.domingues</div></body></html>'
rows=[(house,"Imóvel, urbano ou rural."),(car,"Veículo, inclusive náutico e linha amarela."),(key,"Construção e reforma, com liberação antecipada."),(coins,"Quitar financiamento de imóvel.")]
b1=''.join(f'<div class="row">{badge2(f)}<span class="t">{x}</span></div>' for f,x in rows)
b2='<div class="card"><div class="l">Veículo</div><div class="big">36 a 140 meses</div></div><div class="card"><div class="l">Imóvel</div><div class="big">180 a 240 meses</div></div><p class="b" style="font-size:40px">O prazo se adapta ao teu objetivo.</p>'
P4=[("feed-1",page4("A CARTA DE CRÉDITO","Uma carta, vários caminhos.",b1)),("feed-2",page4("PRAZOS","Qual o prazo certo pra ti?",b2))]
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch();pg=await br.new_page(viewport={'width':1080,'height':1350})
        for n,h in P4:
            await pg.set_content(h);await pg.screenshot(path=f'feed/{n}.png')
        await br.close()
asyncio.run(main())
from PIL import Image
for n in ('feed-1','feed-2'): Image.open(f'feed/{n}.png').convert('RGB').save(f'feed/{n}.jpg',quality=92)
