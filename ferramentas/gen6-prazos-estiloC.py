import asyncio,base64
from playwright.async_api import async_playwright
W='data:image/png;base64,'+base64.b64encode(open('logo-melior.png','rb').read()).decode()
H=f'''<html><style>*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:Inter,sans-serif;background:#070b24;color:#e9ebfb;padding:100px 96px}}
.k{{font-size:28px;letter-spacing:.3em;font-weight:600;color:#E8C547;margin-bottom:50px}}
h1{{font-family:"Noto Serif CJK SC",serif;font-weight:700;font-size:88px;line-height:1.05;margin-bottom:70px}}
.b{{border-left:8px solid #E8C547;padding-left:44px;margin-bottom:56px}}.l{{font-size:36px;letter-spacing:.2em;color:#E8C547;font-weight:600;margin-bottom:6px}}
.n{{font-family:"Noto Serif CJK SC",serif;font-weight:900;font-size:130px;line-height:1}}.n span{{font-size:56px;font-weight:600;color:#c5c9ee;margin-left:14px}}
.s{{font-size:40px;color:#c5c9ee}}
.foot{{position:absolute;left:96px;bottom:70px;display:flex;align-items:center;gap:24px;font-weight:600;font-size:38px}}.foot img{{width:120px;height:120px}}</style><body>
<div class=k>PRAZOS</div><h1>Qual o prazo certo pra ti?</h1>
<div class=b><div class=l>VEÍCULO</div><div class=n>36–140<span>meses</span></div></div>
<div class=b><div class=l>IMÓVEL</div><div class=n>180–240<span>meses</span></div></div>
<div class=s>O prazo se adapta ao teu objetivo.</div>
<div class=foot><img src="{W}">@msm.domingues</div></body></html>'''
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch();pg=await br.new_page(viewport={'width':1080,'height':1350})
        await pg.set_content(H);await pg.screenshot(path='feed/feed-2-C.png');await br.close()
asyncio.run(main())
from PIL import Image
Image.open('feed/feed-2-C.png').convert('RGB').save('feed/feed-2-C.jpg',quality=92)
Image.open('var/A-claro.png').convert('RGB').save('feed/feed-1-A.jpg',quality=92)
