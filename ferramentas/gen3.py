import asyncio
src=open('gen2.py').read().split('async def main')[0]
exec(src)
chat=lambda: f'<g {st()}><path d="M12 18 H88 V66 H44 L24 84 V66 H12 Z"/><path d="M30 38 H70 M30 50 H56"/></g>'
qm=lambda: f'<g {st()}><circle cx="50" cy="50" r="38"/><path d="M36 40 Q36 24 50 24 Q64 24 64 38 Q64 48 50 52 V60"/><circle cx="50" cy="74" r="2" fill="{G}"/></g>'
pie=lambda: f'<g {st()}><circle cx="50" cy="50" r="36"/><path d="M50 50 V14 M50 50 L82 68"/></g>'
def parts(): 
    rows=[(coins,"Fundo comum","É o valor do bem que tu quer. É o teu crédito."),(half,"Taxa de administração","Valor destinado à administradora."),(pie,"Fundo de reserva","Cobre eventuais gastos do grupo e volta para o cliente no final do prazo do grupo.")]
    return ''.join(f'<div class="s">{badge(f)}<span class="t"><b>{a}</b><br><span style="color:#c5c9ee;font-size:38px">{b}</span></span></div>' for f,a,b in rows)
half=lambda: f'<g {st()}><circle cx="50" cy="50" r="34"/><path d="M50 16 A34 34 0 0 1 50 84 Z" fill="{G}"/></g>'
art5=f'<svg width="888" height="420" viewBox="0 0 888 420"><rect x="94" y="40" width="700" height="300" rx="36" fill="{G}" opacity=".10" stroke="{G}" stroke-width="4"/><text x="444" y="150" text-anchor="middle" font-family="Inter" font-size="46" fill="#e9ebfb" font-weight="600">Escreve aqui a tua dúvida</text><path d="M120 250 H768" stroke="{G}" stroke-width="3" stroke-dasharray="4 14"/>{ic(qm,384,230,1.2)}</svg>'
art6=f'<svg width="888" height="360" viewBox="0 0 888 360"><circle cx="444" cy="180" r="150" fill="{G}" opacity=".07"/>{ic(chat,344,60,3)}{ic(house,70,110,1.7)}{ic(car,660,120,2)}</svg>'
P2=[("story-4",page("1 / 3","Para onde vai a tua parcela?",parts(),True)),
("story-5",page("2 / 3","Qual a tua dúvida sobre consórcio?",'<p class="b">Manda na caixinha. Eu respondo aqui, sem enrolação.</p><div class="art">'+art5+'</div>',False)),
("story-6",page("3 / 3","Quer saber quanto fica pra ti?",'<p class="b">Sem taxa de adesão, meia parcela e créditos de R$&nbsp;100&nbsp;mil a R$&nbsp;2&nbsp;milhões. Me chama no WhatsApp: (53)&nbsp;99945-8225.</p><div class="art">'+art6+'</div>',True))]
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch();pg=await br.new_page(viewport={'width':1080,'height':1920})
        for n,h in P2:
            await pg.set_content(h);await pg.screenshot(path=f'stories-d2/{n}.png')
        await br.close()
asyncio.run(main())
from PIL import Image
import glob,os
for f in glob.glob('stories-v3/*.png'): Image.open(f).convert('RGB').save('jpg-d1/'+os.path.basename(f)[:-4]+'.jpg',quality=92)
for f in glob.glob('stories-d2/*.png'): Image.open(f).convert('RGB').save('jpg-d1/d2-'+os.path.basename(f)[:-4]+'.jpg',quality=92)
