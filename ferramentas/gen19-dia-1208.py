# Stories 2026-12-08, estilo D: D1 (como funciona o grupo), aspas (historia de cliente), lista com marcadores (o que perguntar)
exec(open(__file__.replace('gen19-dia-1208.py','gen18-dia-1207.py')).read().split('A=page')[0])
A=page(S+'''.ph{top:0;left:0;width:1080px;height:1060px;object-fit:cover;object-position:68% 50%}.g{left:0;top:0;width:1080px;height:1070px;background:linear-gradient(rgba(10,31,77,.9),rgba(10,31,77,.35) 34%,rgba(10,31,77,0) 52%,rgba(10,31,77,0) 72%,#0a1f4d)}''',
f'<img class=ph src="{b("fotos/casa-noite-varanda.jpg")}"><div class=g></div>{num(1,995)}<h1 style="top:1030px">Um grupo,<br>vários <em>planos.</em></h1><p class=s style="top:1300px;font-size:42px;color:#fff">No consórcio, cada pessoa do grupo<br>contribui todo mês para um fundo<br>comum, usado nas compras.</p>')
B=page(S+'.q{left:80px;top:620px;font-size:420px;line-height:1;font-weight:900;color:#d5101f}',
f'{num(2,470)}<div class=q>“</div><h1 style="top:880px">Já fez teu<br>consórcio<br><em>comigo?</em></h1><p class=s style="top:1250px;font-size:46px">Me conta como foi. Só compartilho<br>com a tua autorização.</p>')
rows=''.join(f'<div class=r style="top:{t}px"><i></i>{q}</div>' for t,q in ((860,'Taxa de administração'),(1000,'Fundo de reserva'),(1140,'Seguro prestamista'),(1280,'Prazo do plano')))
C=page(S+'.r{left:96px;width:888px;height:140px;line-height:140px;border-top:3px solid rgba(201,211,238,.28);font-size:56px;font-weight:800;padding-left:70px;letter-spacing:-1px}.r i{position:absolute;left:6px;top:57px;width:26px;height:26px;background:#d5101f;transform:rotate(45deg)}',
f'{num(3,470)}<h1 style="top:525px">Antes de entrar,<br><em>entende:</em></h1><p class=s style="top:780px">Pergunta sobre cada um destes pontos.</p>{rows}')
with sync_playwright() as p:
    br=p.chromium.launch();pg=br.new_page(viewport={'width':1080,'height':1920})
    os.makedirs('../fila/2026-12-08',exist_ok=True)
    for n,h in enumerate((A,B,C),1):
        pg.set_content(h);pg.evaluate('document.fonts.ready')
        Image.open(io.BytesIO(pg.screenshot())).convert('RGB').save(f'../fila/2026-12-08/0{n}.jpg',quality=92)
    br.close()
