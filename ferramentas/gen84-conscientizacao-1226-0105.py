# Dias de conscientizacao (so texto, fundo preto, estilo D): 26/12, 28 a 31/12, 02, 04 e 05/01. Sem parcela, sem venda, sem WhatsApp.
# Roteiro: ../roteiros-conscientizacao-1224-0105.md. Uso: python3 gen84-conscientizacao-1226-0105.py
import base64,io,os
from playwright.sync_api import sync_playwright
from PIL import Image
d=os.path.dirname(os.path.abspath(__file__))+'/'
root=d+'../fila/'
LB='data:image/png;base64,'+base64.b64encode(open(d+'logo-melior.png','rb').read()).decode()
BASE='''*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;position:relative;font-family:Inter,sans-serif;color:#fff;background:#000}
div,img,h1,p{position:absolute}.logo{width:150px;left:96px;top:250px}.at{right:96px;top:305px;font-size:30px;font-weight:600;letter-spacing:.04em}
.box{left:96px;width:888px}.box h1,.box p{position:static;margin:0}h1{font-weight:900;line-height:1.05}em{font-style:normal;color:#ff3b47}h1,p{text-wrap:balance}
.sup{font-weight:600;color:#c9c9c9;line-height:1.4}'''
def size(t,big=False):
    import re
    n=len(re.sub('<[^>]+>','',t))
    s=132 if n<=30 else 120 if n<=45 else 108 if n<=60 else 98 if n<=75 else 90
    return int(s*(1.12 if big else 1))
def page(n,t,a,lay):
    fs=size(t,lay=='F')
    al={'A':'left','B':'right','C':'center','D':'left','E':'right','F':'center'}[lay]
    top={'A':470,'B':520,'C':700,'D':620,'E':470,'F':640}[lay]
    ap=f'<p class=sup style="font-size:42px;margin-top:44px">{a}</p>' if a else ''
    h=f'<h1 style="font-size:{fs}px;letter-spacing:-{int(fs/26)}px">{t}</h1>'
    if lay=='A' and a:  # apoio pequeno em cima, titulo embaixo
        inner=f'<p class=sup style="font-size:40px;margin-bottom:36px">{a}</p>{h}'
    elif lay=='E' and a:
        inner=f'<p class=sup style="font-size:38px;margin-bottom:34px">{a}</p>{h}'
    else: inner=h+ap
    return f'<html><meta charset="utf-8"><style>{BASE}</style><body><div class=box style="top:{top}px;text-align:{al}">{inner}</div><img class=logo src="{LB}"><div class=at>@msm.domingues</div></body></html>'
DIAS={
'2026-12-26':[("Ninguém muda de vida em janeiro, muda em <em>hábitos.</em>","A virada de ano ajuda, a repetição é que faz."),
("Hábito financeiro é repetir uma <em>decisão simples.</em>","Separar uma parte do que entra, sempre no mesmo dia."),
("O que é <em>automático</em> pede menos força de vontade.","Quanto menos tu precisa decidir, mais fácil de manter."),
("Começar <em>pequeno</em> vence esperar o momento perfeito.","O momento perfeito quase nunca chega."),
("Um hábito pequeno e <em>constante</em> pesa mais que um plano enorme parado.","")],
'2026-12-28':[("Renda é o que entra; patrimônio é o que <em>fica.</em>","São duas coisas diferentes."),
("Quem ganha bem pode ter <em>pouco patrimônio.</em>","Renda alta com gasto alto deixa pouco no fim."),
("Patrimônio é o que te sustenta quando a <em>renda para.</em>","Reserva, imóvel, bens que continuam teus."),
("Construir patrimônio é <em>processo,</em> não evento.","Acontece em anos, em passos."),
("Renda paga o mês. <em>Patrimônio</em> protege os anos.","")],
'2026-12-29':[("Dinheiro sem destino <em>escorre.</em>","Sem direção, ele vai para onde der."),
("Dar <em>nome</em> ao dinheiro muda como tu usa.","Moradia, segurança, sonhos."),
("Três destinos simples: o <em>mês,</em> o imprevisto e o futuro.","Cada real tem uma gaveta."),
("Quem define o destino gasta com <em>menos culpa.</em>","Gastar dentro do plano também é liberdade."),
("Dinheiro com nome tem <em>direção.</em> Sem nome, some.","")],
'2026-12-30':[("Dinheiro se recupera, <em>tempo</em> não.","Perder um ano pesa mais que perder um valor."),
("O mesmo objetivo pede <em>mais esforço</em> a quem começa depois.","Começar cedo alivia o caminho."),
("Quem começa cedo pode começar <em>pequeno.</em>","O tempo ajuda quem chega primeiro."),
("Esperar o momento ideal também <em>tem custo.</em>","O custo é o tempo que passa."),
("O tempo é o único bem que ninguém <em>compra de volta.</em>","")],
'2026-12-31':[("Meta vaga não vira <em>plano.</em>","“Ter uma casa um dia” não diz quando nem como."),
("Meta boa responde três perguntas: <em>o quê, quanto, até quando.</em>","Sem as três, vira só desejo."),
("Meta grande se divide em <em>etapas pequenas.</em>","Cada etapa cabe na vida de verdade."),
("Escrever a meta a deixa <em>visível.</em>","O que está no papel é mais fácil de acompanhar."),
("Último dia do ano: escolhe uma meta e dá a ela <em>nome, valor e prazo.</em>","")],
'2027-01-02':[("Nem todo desejo é urgência, nem toda urgência é <em>essencial.</em>","Separar os dois muda o mês."),
("O <em>essencial</em> protege a base.","Moradia, alimentação, saúde, segurança."),
("Desejo planejado vira <em>conquista;</em> sem plano, vira impulso.","Querer não é errado, é questão de ordem."),
("Antes de gastar, pergunta: isso me <em>aproxima</em> ou afasta da meta?","Uma pergunta basta."),
("Quem separa essencial de desejo gasta com <em>mais paz.</em>","")],
'2027-01-04':[("Antes de qualquer meta grande, uma <em>base segura.</em>","Sem base, o plano balança na primeira surpresa."),
("Imprevisto sem reserva pode virar <em>dívida.</em>","A reserva é o que impede isso."),
("Reserva não é gasto, é <em>proteção</em> do plano.","Ela segura o resto de pé."),
("Quem tem base não abandona o plano na <em>primeira surpresa.</em>",""),
("Primeiro a <em>base,</em> depois a altura.","")],
'2027-01-05':[("Plano financeiro simples cabe em <em>três perguntas.</em>","Nada de planilha complicada."),
("Primeira pergunta: <em>onde estou</em> hoje?","Clareza vem antes de tudo."),
("Segunda pergunta: para <em>onde quero ir,</em> e até quando?","Meta com nome e prazo."),
("Terceira pergunta: o que eu faço <em>neste mês?</em>","Um passo pequeno e concreto."),
("Quem sabe onde está, para onde vai e o primeiro passo já <em>começou o plano.</em>","")],
}
ORD=['A','B','C','D','E']
with sync_playwright() as p:
    br=p.chromium.launch();pg=br.new_page(viewport={'width':1080,'height':1920})
    for di,(dia,st) in enumerate(DIAS.items()):
        out=root+dia;os.makedirs(out,exist_ok=True)
        for n,(t,a) in enumerate(st,1):
            lay='F' if n==5 else ORD[(di+n)%5 if ORD[(di+n)%5] not in('F',) else 0]
            pg.set_content(page(n,t,a,lay));pg.evaluate('document.fonts.ready')
            Image.open(io.BytesIO(pg.screenshot())).convert('RGB').save(f'{out}/0{n}.jpg',quality=92)
    br.close()
