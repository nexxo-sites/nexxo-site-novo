import sys,os,json,subprocess,wave,base64
import numpy as np, cv2
from playwright.sync_api import sync_playwright
im=cv2.imread('cat.png'); im=cv2.resize(im,None,fx=4,fy=4,interpolation=cv2.INTER_LANCZOS4); cv2.imwrite('cat4.jpg',im,[1,88])
CAT='data:image/jpeg;base64,'+base64.b64encode(open('cat4.jpg','rb').read()).decode()
CK='<svg viewBox="0 0 18 11" width="34" style="margin-left:6px;vertical-align:-2px"><path d="M1 6l3.2 3.5L11 1.5M7.5 8.6l.9.9L15.5 1.5" fill="none" stroke="#53bdeb" stroke-width="1.6"/></svg>'
# w: c=recebida n=enviada d=dia a=audio ; (w,texto,hora,espera antes)
V={
'tomada':dict(cap='O suporte de TI na segunda-feira, 8h da manhã:',nome='Financeiro 2º andar',m=[('d','Hoje','',0),('c','bom dia, urgente','08:01',.3),('c','meu computador não liga','08:01',1.0),('n','bom dia! tá na tomada?','08:02',1.3),('c','claro que tá né','08:02',1.3),('c','eu não sou bobo','08:02',.9),('c','…','08:06',1.7),('c','não tava','08:06',1.4)],fim='eu, 5 anos de faculdade',r=2.8),
'pago-depois':dict(cap='O cliente que tem a proposta “irrecusável”:',nome='Cliente Novo (site)',m=[('d','Hoje','',0),('c','faz o site primeiro','14:20',.3),('c','aí quando começar a vender eu te pago','14:20',1.2),('n','boa','14:21',1.4),('n','vou tentar isso no mercado','14:21',1.0),('d','40 minutos depois','',1.4),('n','não deixaram','15:01',1.3)],fim='o moço do caixa me olhando',r=2.8),
'audio':dict(cap='“Vou ser bem rápido”',nome='Cliente Site',m=[('d','Hoje','',0),('c','oi, vou ser bem rápido','10:12',.3),('a','7:42','10:20',1.3),('n','consegue resumir por escrito?','10:21',1.6),('c','consigo sim','10:21',1.1),('a','9:15','10:31',1.4),('c','entendeu?','10:31',1.2)],fim='entendi tudo sim 👍',r=2.8),
'sitezinho':dict(cap='Eu ouvindo o cliente falar “é só um sitezinho simples, igual o do Mercado Livre”:',m=[],fim='',r=7.6)}
def wav(ev,D,f):
    sr=44100; x=np.zeros(int(sr*D)+sr)
    for k,t in ev:
        i=int(t*sr)
        if k=='boom': n=int(sr*1.1);q=np.arange(n)/sr;s=.75*np.sin(2*np.pi*(48*q+ (60/9)*(1-np.exp(-9*q))))*np.exp(-3.4*q)
        else:
            n=int(sr*.11);q=np.arange(n)/sr;a,b=(620,980) if k=='in' else (900,560);s=.22*np.sin(2*np.pi*(a*q+(b-a)*q*q/.22))*np.sin(np.pi*q/.11)**2
        x[i:i+n]+=s
    x=np.clip(x[:int(sr*D)],-1,1); w=wave.open(f,'wb'); w.setparams((1,2,sr,0,'NONE',''));w.writeframes((x*32000).astype('<i2').tobytes());w.close()
def page(v):
    t=.5;T=[];H=''
    for w,x,h,d in v['m']:
        t+=d;T.append(round(t,2))
        if w=='d': H+=f'<div class="m d"><span>{x}</span></div>';continue
        if w=='a':
            b=''.join(f'<i style="height:{z}px"></i>' for z in [10,22,34,18,44,30,14,38,50,26,16,40,28,12,34,46,20,30,14,24,38,18,10,8])
            x=f'<div class="au"><b></b><svg viewBox="0 0 24 24" width="50"><path d="M6 3l15 9-15 9z" fill="#54656f"/></svg><div class="wv"><div>{b}</div><small>{x}</small></div></div>'
        H+=f'<div class="m {"n" if w=="n" else "c"}"><div class="p">{x}<em>{h}{CK if w=="n" else ""}</em></div></div>'
    R=t+1.5 if v['m'] else 0; D=R+v['r']
    chat=f'''<div id="pr"><header><svg viewBox="0 0 24 24" width="44"><path d="M15 4l-8 8 8 8" fill="none" stroke="#111b21" stroke-width="2.2"/></svg><u><svg viewBox="0 0 24 24" width="86"><circle cx="12" cy="9" r="4.4" fill="#fff"/><path d="M3.5 23a8.5 8.5 0 0 1 17 0z" fill="#fff"/></svg></u><div><strong>{v.get('nome')}</strong><span id="on">online</span></div></header><main>{H}</main></div>''' if v['m'] else ''
    css='''*{box-sizing:border-box;margin:0}body{width:1080px;height:1920px;background:#fff;overflow:hidden;font-family:Roboto,'Noto Color Emoji';color:#111b21;position:relative}
#cap{position:absolute;left:64px;right:64px;bottom:1556px;font:400 60px/1.24 Roboto,'Noto Color Emoji'}
#pr{position:absolute;left:0;width:1080px;top:400px;height:1080px;background:#efeae2;overflow:hidden}
header{height:142px;background:#f0f2f5;display:flex;align-items:center;gap:22px;padding:0 26px}u{width:92px;height:92px;border-radius:50%;background:#c3cbd0;overflow:hidden;display:flex;align-items:flex-end;justify-content:center}
strong{display:block;font:500 42px Roboto}header span{font-size:30px;color:#667781}main{padding:22px 30px;display:flex;flex-direction:column;gap:12px}
.m{display:none}.m .p{display:inline-block;max-width:830px;padding:16px 22px 14px;border-radius:20px;font-size:46px;line-height:1.28;background:#fff;box-shadow:0 2px 2px #0b141a22}.n{text-align:right}.n .p{background:#d9fdd3;text-align:left}
em{font:400 27px Roboto;color:#667781;margin-left:22px;float:right;padding-top:26px}.d{text-align:center}.d span{background:#fff;border-radius:14px;padding:10px 22px;font-size:29px;color:#54656f;display:inline-block}
.au{display:flex;gap:20px;align-items:center;width:640px}.au b{width:84px;height:84px;border-radius:50%;background:#c3cbd0}.wv div{display:flex;gap:7px;align-items:center;height:54px}.wv i{width:9px;border-radius:9px;background:#8696a0}.wv small{font-size:28px;color:#667781}
#re{position:absolute;left:0;width:1080px;overflow:hidden;background:#000}#re img{position:absolute;left:0;top:0;transform-origin:62% 38%}
#fi{position:absolute;left:40px;right:40px;bottom:70px;text-align:center;font:700 66px/1.15 Roboto,'Noto Color Emoji';color:#fff;-webkit-text-stroke:12px #000;paint-order:stroke fill}
#wm{position:absolute;left:0;right:0;text-align:center;font:500 34px Roboto;color:#fff;opacity:.45;text-shadow:0 0 5px #0009}'''
    top,ht=(400,1080) if v['m'] else (400,900)
    # gato cobre a caixa
    h=max(ht,1080*300/451)*1.02; w=h*451/300; lx=-(w-1080)*.62
    re=f'<div id="re" style="top:{top}px;height:{ht}px"><img src="{CAT}" style="width:{w}px;left:{lx}px"><div id="fi">{v["fim"]}</div></div>'
    js=f'''const T={T},R={R},M=[...document.querySelectorAll('.m')],W={json.dumps([m[0] for m in v['m']])};window.D={D};
window.draw=t=>{{let k='';M.forEach((m,i)=>{{const s=t>=T[i];m.style.display=s?'block':'none';k+=+s}});const o=document.getElementById('on');if(o){{const nx=T.findIndex(x=>x>t);const d=nx>0&&W[nx]=='c'&&T[nx]-t<.75;o.textContent=d?'digitando…':'online';k+=d}}
wm.style.color=(o&&t<R)?'#111':'#fff';wm.style.textShadow=(o&&t<R)?'none':'';wm.style.opacity=(o&&t<R)?.28:.5;
const a=t>=R;re.style.display=a?'block':'none';if(a){{const q=(t-R)/({D}-R);const z={'1+.16*q+(q>.62?.55:0)+(q>.8?.6:0)' if not v['m'] else '1+.22*q'};re.firstChild.style.transform='scale('+z.toFixed(4)+')';k+=z.toFixed(4)}}return k}}'''
    ev=[('in' if w!='n' else 'out',t) for (w,*_),t in zip(v['m'],T) if w!='d']+([('boom',R)] if v['m'] else [('boom',D*.62),('boom',D*.8)])
    return f'<meta charset=utf-8><style>{css}</style><body><div id="cap">{v["cap"]}</div>{chat}{re}<div id="wm" style="top:{top+ht-52}px">@nexxosites</div><script>{js}</script>',D,ev
if __name__=='__main__':
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=b.new_page(viewport={'width':1080,'height':1920})
        for k in sys.argv[1:] or V:
            H,D,ev=page(V[k]);f=f'tmp/m-{k}.html';open(f,'w').write(H);wav(ev,D,f'tmp/{k}.wav');pg.goto('file:///home/claude/ig/'+f);pg.wait_for_timeout(200);out=f'piloto/meme-{k}.mp4'
            ov=pg.evaluate("()=>{draw(D-3.2);const m=document.querySelector('main');draw(R-.1);return m?m.scrollHeight+142:0}")
            ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate','24','-c:v','mjpeg','-i','-','-i',f'tmp/{k}.wav','-c:v','libx264','-preset','fast','-crf','20','-pix_fmt','yuv420p','-vf','scale=out_color_matrix=bt709:out_range=tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-r','30','-c:a','aac','-b:a','128k','-ac','2','-ar','44100','-movflags','+faststart',out],stdin=subprocess.PIPE);last=None
            for q in range(int(D*24)):
                z=pg.evaluate(f'draw({q/24})')
                if z!=last: s=pg.screenshot(type='jpeg',quality=90);last=z
                ff.stdin.write(s)
            ff.stdin.close();ff.wait();print(k,round(D,1),'s chat',ov,'/1080',flush=True)
            subprocess.run(['ffmpeg','-y','-loglevel','error','-ss',str((D-V[k]['r']-.3) if V[k]['m'] else 1),'-i',out,'-frames:v','1','-vf','scale=400:-1',f'tmp/{k}-a.png']);subprocess.run(['ffmpeg','-y','-loglevel','error','-ss',str(D-.4),'-i',out,'-frames:v','1','-vf','scale=400:-1',f'tmp/{k}-b.png'])
