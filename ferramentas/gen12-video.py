# Video 15s 1080x1920: 4 cenas estilo D + trilha original sintetizada
import base64,os,subprocess,wave
import numpy as np
from playwright.sync_api import sync_playwright
os.chdir(os.path.dirname(os.path.abspath(__file__)))
T='/tmp/claude-0/s/vid';os.makedirs(T,exist_ok=True)
L='data:image/png;base64,'+base64.b64encode(open('logo-melior.png','rb').read()).decode()
CSS='''*{margin:0;box-sizing:border-box}html,body{width:1080px;height:1920px;overflow:hidden;background:transparent;color:#fff;font-family:Inter,sans-serif}
div,img,h1{position:absolute}.logo{width:150px;left:96px;top:250px}.at{right:96px;top:305px;font-size:30px;font-weight:600}
h1{left:96px;top:1140px;font-weight:900;font-size:100px;line-height:1.08;letter-spacing:-3px}em{font-style:normal;color:#ff3b47}
.s{left:96px;top:1400px;width:888px;font-size:44px;line-height:1.35;color:#c9d3ee}.bar{left:96px;top:1090px;width:120px;height:10px;background:#d5101f}
.cta{left:96px;top:1420px;width:888px;height:200px;background:#d5101f;border-radius:28px;text-align:center;padding-top:32px;font-size:40px}.cta b{display:block;font-size:66px}'''
S=[('casa-rural','Teu plano<br>começa <em>aqui.</em>','<div class=s>Consórcio para imóvel e veículo.</div>'),
('casa-rural','Sem taxa<br>de <em>adesão.</em>','<div class=s>E dá para pagar meia parcela.</div>'),
('casa-rural','Créditos até<br><em>R$ 2 milhões.</em>','<div class=s>A partir de R$ 100 mil.</div>'),
('casa-rural','Simula<br><em>comigo.</em>','<div class=cta>WhatsApp<b>(53) 99945-8225</b></div>')]
with sync_playwright() as p:
    br=p.chromium.launch();pg=br.new_page(viewport={'width':1080,'height':1920})
    for i,(f,h,x) in enumerate(S):
        pg.set_content(f'<html><meta charset="utf-8"><style>{CSS}</style><body><div style="left:0;top:0;width:1080px;height:1122px;background:linear-gradient(rgba(10,31,77,.85),rgba(10,31,77,0) 38%,rgba(10,31,77,0) 62%,#0a1f4d)"></div><img class=logo src="{L}"><div class=at>@msm.domingues</div><div class=bar></div><h1>{h}</h1>{x}</body>')
        pg.evaluate('document.fonts.ready');pg.screenshot(path=f'{T}/t{i}.png',omit_background=True)
    br.close()
D=3.75;N=int(D*30)+0
for i,(f,_,_) in enumerate(S):
    z=f"1+0.08*on/{N}" if i%2==0 else f"1.08-0.08*on/{N}"
    px=[0.68,0.15,0.9,0.68][i]
    fc=(f"[0:v]scale=-2:2240:flags=lanczos,crop=2160:2240:(iw-2160)*{px}:0,zoompan=z='{z}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d={N}:s=1080x1120:fps=30[ph];"
        f"color=c=0x0a1f4d:s=1080x1920:r=30:d={D}[bg];[bg][ph]overlay=0:0:shortest=1[a];"
        f"[1:v]format=rgba,fade=in:st=0.1:d=0.5:alpha=1[tx];[a][tx]overlay=0:0:shortest=1,fade=in:st=0:d=0.25:color=0x0a1f4d,fade=out:st={D-0.25}:d=0.25:color=0x0a1f4d,format=yuv420p")
    subprocess.run(['ffmpeg','-y','-v','error','-i',f'fotos/{f}.jpg','-loop','1','-framerate','30','-t',str(D),'-i',f'{T}/t{i}.png','-filter_complex',fc,'-frames:v',str(int(round(D*30))),'-c:v','libx264','-crf','18','-preset','veryfast',f'{T}/c{i}.mp4'],check=True)
# trilha original: 128 bpm (8 tempos = 3.75s por cena)
sr=44100;n=15*sr;a=np.zeros(n);beat=60/128;rng=np.random.default_rng(1)
def add(t,s):
    i=int(t*sr);s=s[:max(0,n-i)];a[i:i+len(s)]+=s
def tt(d): return np.arange(int(d*sr))/sr
hz=lambda m:440*2**((m-69)/12)
chords=[(57,60,64),(53,57,60),(48,52,55),(55,59,62)]
for c,ch in enumerate(chords):
    t=tt(D);env=np.minimum(1,t/0.2)*np.minimum(1,(D-t)/0.3)
    add(c*D,env*sum(np.sin(2*np.pi*hz(m)*t)+0.25*np.sin(4*np.pi*hz(m)*t) for m in ch)*0.05)
    for k in range(16):
        t=tt(0.22);add(c*D+k*beat/2,np.sin(2*np.pi*hz(ch[[0,1,2,1][k%4]]+12)*t)*np.exp(-t*14)*0.12)
    for k in range(8):
        t=tt(0.4);add(c*D+k*beat,np.sin(2*np.pi*np.cumsum(45+90*np.exp(-t*30))/sr)*np.exp(-t*9)*0.45)
        t=tt(0.05);add(c*D+k*beat+beat/2,np.diff(rng.standard_normal(len(t)+1))*np.exp(-t*80)*0.05)
        t=tt(beat*0.9);add(c*D+k*beat,np.sin(2*np.pi*hz(ch[0]-24)*t)*np.minimum(1,t/0.05)*np.exp(-t*3)*0.18)
a*=np.minimum(1,(15-np.arange(n)/sr)/1.2);a=a/np.abs(a).max()*0.85
w=wave.open(f'{T}/m.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((a*32767).astype('<i2').tobytes());w.close()
open(f'{T}/l.txt','w').write(''.join(f"file 'c{i}.mp4'\n" for i in range(4)))
subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',f'{T}/l.txt','-i',f'{T}/m.wav','-c:v','copy','-c:a','aac','-b:a','192k','-af','loudnorm=I=-15:TP=-1.5','-ar','44100','-shortest','-movflags','+faststart','/tmp/claude-0/s/out/Video Melior 15s.mp4'],check=True)
