import asyncio,base64
from playwright.async_api import async_playwright
b=lambda f:'data:image/png;base64,'+base64.b64encode(open(f,'rb').read()).decode()
W,N=b('logo-melior.png'),b('logo-navy.png')
items=["Imóvel, urbano ou rural","Veículo, inclusive náutico e linha amarela","Construção e reforma, com liberação antecipada","Quitar financiamento de imóvel"]
base='*{margin:0;box-sizing:border-box}body{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:Inter,sans-serif}.foot{position:absolute;left:96px;bottom:70px;display:flex;align-items:center;gap:24px;font-weight:600;font-size:38px}.foot img{width:120px;height:120px}'
A=f'''<style>{base}body{{background:#F4EEE1;color:#0B1240;padding:110px 96px}}
.k{{font-size:28px;letter-spacing:.3em;font-weight:700;color:#A8820C;margin-bottom:36px}}
h1{{font-family:"Noto Serif CJK SC",serif;font-weight:700;font-size:100px;line-height:1.04;margin-bottom:56px}}
.r{{display:flex;gap:36px;align-items:baseline;padding:30px 0;border-top:3px solid #0B1240}}.r:last-of-type{{border-bottom:3px solid #0B1240}}
.n{{font-family:"Noto Serif CJK SC",serif;font-size:56px;color:#A8820C;width:70px}}.t{{font-size:44px;line-height:1.25}}
.foot{{color:#0B1240}}</style>
<div class=k>A CARTA DE CRÉDITO</div><h1>Uma carta, vários caminhos.</h1>
{''.join(f'<div class=r><span class=n>{i+1}</span><span class=t>{x}</span></div>' for i,x in enumerate(items))}
<div class=foot><img src="{N}">@msm.domingues</div>'''
B=f'''<style>{base}body{{background:#E8C547;color:#0B1240;padding:100px 80px}}
.k{{display:inline-block;background:#0B1240;color:#E8C547;padding:14px 28px;border-radius:40px;font-size:28px;letter-spacing:.25em;font-weight:700;margin-bottom:44px}}
h1{{font-family:"Noto Serif CJK SC",serif;font-weight:900;font-size:112px;line-height:1;margin-bottom:40px;letter-spacing:-2px}}
.p{{background:#0B1240;color:#fff;border-radius:28px;padding:20px 36px;font-size:38px;margin-bottom:16px;display:flex;gap:24px;align-items:center}}.p b{{color:#E8C547;font-size:44px}}
.foot{{color:#0B1240;left:80px}}</style>
<div class=k>CARTA DE CRÉDITO</div><h1>Uma carta.<br>Vários<br>caminhos.</h1>
{''.join(f'<div class=p><b>→</b>{x}</div>' for x in items)}
<div class=foot><img src="{N}">@msm.domingues</div>'''
C=f'''<style>{base}body{{background:#070b24;color:#e9ebfb;padding:100px 96px}}
.k{{font-size:28px;letter-spacing:.3em;font-weight:600;color:#E8C547;margin-bottom:70px}}
.hd{{display:flex;align-items:center;gap:30px;margin-bottom:70px}}
.big{{font-family:"Noto Serif CJK SC",serif;font-weight:900;font-size:430px;line-height:.78;color:transparent;-webkit-text-stroke:5px #E8C547;flex:none}}
h1{{font-family:"Noto Serif CJK SC",serif;font-weight:700;font-size:84px;line-height:1.05}}
.t{{font-size:42px;line-height:1.3;margin-bottom:22px;padding-left:36px;border-left:6px solid #E8C547}}
.foot{{color:#e9ebfb}}</style>
<div class=k>A CARTA DE CRÉDITO</div><div class=hd><div class=big>4</div><h1>caminhos<br>para a<br>mesma<br>carta.</h1></div>
{''.join(f'<div class=t>{x}</div>' for x in items)}
<div class=foot><img src="{W}">@msm.domingues</div>'''
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch();pg=await br.new_page(viewport={'width':1080,'height':1350})
        for n,h in (('A-claro',A),('B-dourado',B),('C-poster',C)):
            await pg.set_content('<html>'+h+'</html>');await pg.screenshot(path=f'var/{n}.png')
        await br.close()
asyncio.run(main())
