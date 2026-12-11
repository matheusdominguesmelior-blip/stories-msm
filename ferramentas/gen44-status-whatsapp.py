# Avulso: status do WhatsApp (1080x1920), escassez de TEMPO. Nao entra no fila.json.
import re,os,sys
d=os.path.dirname(os.path.abspath(__file__))+'/'
src=open(d+'gen38-dia-1214.py',encoding='utf-8').read()
src=src[:src.index('itens=[')]
src=src.replace("out=sys.argv[1] if len(sys.argv)>1 else d+'../fila/2026-12-14'","out=sys.argv[1] if len(sys.argv)>1 else d+'../fila/avulsos/status-whatsapp-2026-12-11'")
exec(src)
itens=[
 D('imoveis/casa-moderna-sobrado-03.jpg','50% 60%','O ano<br>está acabando.<br>E a tua <em>casa?</em>','Cada mês sem plano é um mês a menos.<br>Começa o consórcio de imóvel<br>antes de 2027 chegar.',top=430,size=118,grad='linear-gradient(rgba(0,0,0,.78),rgba(0,0,0,.66) 45%,rgba(0,0,0,.55) 60%,rgba(0,0,0,.2) 72%,rgba(0,0,0,.65))'),
 T('2027 vai chegar<br>de qualquer jeito.<br>Tu vai chegar<br>com <em>plano?</em>','Consórcio de imóvel: o tempo passa,<br>com plano ou sem plano.',112),
]
with sync_playwright() as p:
    br=p.chromium.launch();pg=br.new_page(viewport={'width':1080,'height':1920})
    for n,h in enumerate(itens,1):
        pg.set_content(h);pg.evaluate('document.fonts.ready')
        Image.open(io.BytesIO(pg.screenshot())).convert('RGB').save(f'{out}/opcao{n}.jpg',quality=92)
    br.close()
