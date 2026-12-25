import sys,os,json,subprocess,hashlib; sys.path.insert(0,'/home/claude/ig')
from lib import *
from playwright.sync_api import sync_playwright
c,n,s,a='c','n','s','a'
VD={
'V1':('sitezinho','É só um<br><b>sitezinho rápido</b>',[(c,'É coisa simples',1.0,'n'),(c,'Rapidinho',1.2,'n'),(c,'Igual ao da maior loja do Brasil',1.6,'w'),(c,'Até sexta dá?',1.5,'x')]),
'V2':('tomada','Suporte de TI,<br><b>segunda, 8h</b>',[(c,'Meu computador não liga',1.0,'n'),(n,'Tá na tomada?',1.3,'n'),(c,'Claro que tá né',1.4,'s'),(s,'3 minutos depois',1.2,'s'),(c,'Não tava',1.3,'z')]),
'V3':('senha','Quando eu<br><b>pergunto a senha</b>',[(n,'Qual é a senha?',1.0,'n'),(c,'É bem difícil, viu',1.4,'n'),(c,'Ninguém descobre',1.2,'s'),(c,'123456',1.6,'w'),(c,'Antes era 12345',1.7,'x')]),
'V4':('logo-maior','Só aumenta<br><b>um pouco o logo</b>',[(c,'Ficou lindo!',1.0,'n',1),(c,'Só aumenta o logo',1.4,'n',1.25),(c,'Mais um pouco',1.4,'s',1.6),(c,'Mais',1.2,'w',2.3),(c,'Agora sim',1.5,'x',3.6)]),
'V5':('minha-maquina','Quando o site<br><b>cai pro cliente</b>',[(c,'O site não abre!',1.0,'w'),(n,'Aqui tá abrindo',1.3,'n'),(c,'Aqui não',1.2,'n'),(n,'Mas aqui tá',1.2,'s'),(c,'E eu com isso???',1.4,'x')]),
'V6':('pago-depois','Te pago quando<br><b>começar a vender</b>',[(c,'Faz primeiro, aí eu pago',1.0,'n'),(n,'Gostei da ideia',1.5,'s'),(n,'Vou falar isso no mercado',1.5,'s'),(s,'10 minutos depois',1.3,'n'),(n,'Não deixaram',1.4,'z')]),
'V7':('amanha-mando','Amanhã eu<br><b>mando as fotos</b>',[(c,'Amanhã sem falta',1.0,'n'),(s,'1 semana depois',1.2,'n'),(c,'Amanhã eu mando',1.2,'s'),(s,'3 meses depois',1.2,'z'),(c,'E aí, o site tá pronto?',1.6,'w')]),
'V8':('aprovado','Quando o cliente<br><b>aprova de primeira</b>',[(c,'Aprovado!',1.0,'n'),(c,'Só muda a cor',1.4,'n'),(c,'e o texto',1.0,'s'),(c,'e as fotos',1.0,'w'),(c,'e a ideia',1.0,'w'),(c,'O resto tá perfeito',1.5,'x')]),
'V9':('sexta-feira','Sexta-feira,<br><b>17h58</b>',[(n,'Vou só mudar uma coisinha',1.0,'n'),(s,'18h01',1.2,'n'),(c,'O site sumiu',1.4,'w'),(s,'Sábado, 3h da manhã',1.3,'z'),(n,'Achei. Era uma vírgula',1.7,'x')]),
'V10':('fiz-na-ia','Fiz meu site<br><b>na IA</b>',[(c,'Só falta uns detalhes',1.0,'n'),(n,'Quais?',1.2,'n'),(c,'O botão',1.0,'n'),(c,'o texto',.9,'s'),(c,'o preço',.9,'w'),(c,'e ele abrir',1.4,'x')]),
'V11':('audio','Cliente<br><b>explicando rápido</b>',[(c,'Vou ser rápido',1.0,'n'),(a,'7:42',1.4,'w'),(n,'Consegue resumir?',1.7,'n'),(a,'9:15',1.5,'x'),(c,'Entendeu?',1.4,'z')])}
STEP=[('Conversa',0),('Rascunho',3),('Ajustes',7),('No ar',12)]
EY={'n':'<polygon points="29,47 41,52 32,55" fill="#0B1A2C"/><polygon points="71,47 59,52 68,55" fill="#0B1A2C"/>',
'w':''.join(f'<circle cx="{x}" cy="50.5" r="6.4" fill="#fff" stroke="#0B1A2C" stroke-width="1.2"/><circle cx="{x}" cy="50.5" r="2.2" fill="#0B1A2C"/>' for x in(34,66)),
's':''.join(f'<path d="M{x-6} 49h12v2.6a6 4.2 0 0 1-12 0z" fill="#fff"/><path d="M{x-7} 48.6h14" stroke="#0B1A2C" stroke-width="2"/><circle cx="{x+2.4}" cy="51.6" r="2" fill="#0B1A2C"/>' for x in(34,66)),
'z':''.join(f'<path d="M{x-6} 50q6 5 12 0" fill="none" stroke="#0B1A2C" stroke-width="2.2" stroke-linecap="round"/>' for x in(34,66)),
'x':''.join(f'<path d="M{x-4.5} 46.5l9 9m0-9l-9 9" stroke="#0B1A2C" stroke-width="2.6" stroke-linecap="round"/>' for x in(34,66))}
BASE=''.join(P[:9]+P[11:])
bgs=['rich','navy','deep']
def page(k,i):
    if k=='V12':
        inner=f'<h1 id="tt" style="position:absolute;left:0;width:1080px;top:230px;text-align:center;font-size:132px">Como nasce<br><b>um site</b></h1><div id="fx" style="position:absolute;left:190px;top:620px"></div><h1 id="st" style="position:absolute;left:0;width:1080px;top:1420px;text-align:center;font-size:120px;color:{O}"></h1>'
        B_=[build(q,700) for q in range(13)]
        js=f'const F={json.dumps(B_)};const ST={json.dumps(STEP)};window.DUR=10.4;window.draw=t=>{{let q=Math.max(0,t-1.2)/2;let i=Math.min(3,Math.floor(q));const a=i?ST[i-1][1]:0,b=ST[i][1];const f=Math.min(1,(q-i)*2.2);const m=Math.round(a+(b-a)*f);const K=[m,t<1.2?"":ST[i][0]].join("|");if(K!==window.k){{window.k=K;fx.innerHTML=F[m];st.textContent=t<1.2?"":ST[i][0]}}const z=t>7.4?1+.05*Math.min(1,(t-7.4)*3):1;fx.style.transform=`scale(${{z.toFixed(3)}})`;return K+z.toFixed(3)}}'
    else:
        _,ti,ms=VD[k]; t=.5; L=[]
        for m in ms: t+=m[2]; L.append([m[0],m[1],round(t,2),m[3],m[4] if len(m)>4 else 1])
        wave=''.join(f'<i style="width:9px;height:{h}px;border-radius:9px;background:currentColor;opacity:.75"></i>' for h in [18,34,52,30,60,42,22,48,66,38,26,54,40,20,46,30])
        def mm(w,x):
            if w=='s': return f'<div class="m" style="align-self:center;font:600 38px Inter;color:{O};padding:10px 0">{x}</div>'
            if w=='a': x=f'<div style="display:flex;gap:26px;align-items:center"><svg viewBox="0 0 24 24" style="width:58px"><path d="M6 3l15 9-15 9z" fill="currentColor"/></svg><div style="display:flex;gap:8px;align-items:center;height:70px">{wave}</div><span style="font-size:40px">{x}</span></div>'
            r=w=='n'; return f'<div class="m" style="align-self:{"flex-end" if r else "flex-start"};background:{O if r else C};color:#07111F;border-radius:{"38px 38px 10px 38px" if r else "38px 38px 38px 10px"};padding:26px 40px;font:500 52px/1.25 Inter;max-width:860px">{x}</div>'
        inner=f'<h1 style="position:absolute;left:80px;width:920px;top:190px;font-size:118px;color:{C}">{ti}</h1><div id="fx" style="position:absolute;left:300px;top:1250px;transform-origin:50% 60%"><svg viewBox="7 5 86 90" style="width:480px;height:502px;display:block">{g([BASE])}<g id="ey"></g></svg></div><div style="position:absolute;left:80px;right:80px;top:470px;display:flex;flex-direction:column;gap:20px">{"".join(mm(m[0],m[1]) for m in L)}</div>'
        js=f'''const L={json.dumps(L)},E={json.dumps(EY)},M=[...document.querySelectorAll('.m')];window.DUR={t+2.6:.2f};const e=x=>1-Math.pow(1-Math.max(0,Math.min(1,x)),3);window.draw=t=>{{let mood='n',ps=1,sc=1,hop=0;L.forEach((m,i)=>{{const p=e((t-m[2])/.28);M[i].style.opacity=p;M[i].style.transform=`translateY(${{((1-p)*40).toFixed(1)}}px)`;if(t>=m[2]){{const q=e((t-m[2])/.45);sc=ps+(m[4]-ps)*q;ps=m[4];if(m[3]!==mood||m[3]=='w')hop=(t-m[2])<.4?Math.sin((t-m[2])/.4*Math.PI):0;mood=m[3]}}}});const bl=(t%3.1)>2.98&&mood=='n';ey.innerHTML=E[bl?'z':mood];const br=Math.sin(t*2.2)*4;fx.style.transform=`translateY(${{(br-hop*46).toFixed(1)}}px) scale(${{sc.toFixed(3)}})`;return t}}'''
    return f'<meta charset=utf-8><style>{CSS}</style><div class="s" style="height:1920px;background:{BG[bgs[i%3]]};color:{C};--ac:{O}">{inner}<div style="position:absolute;left:80px;top:110px;font:600 36px Inter;opacity:.7">@nexxosites</div></div><script>{js}</script>'
if __name__=='__main__':
    os.makedirs('vid',exist_ok=True); FPS=24
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); pg=b.new_page(viewport={'width':1080,'height':1920})
        for k in sys.argv[1:]:
            i=int(k[1:]); nm='como-nasce-um-site' if k=='V12' else VD[k][0]
            fn=f'tmp/{k}.html'; open(fn,'w').write(page(k,i)); pg.goto('file:///home/claude/ig/'+fn); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(150)
            pg.evaluate("()=>{for(const e of document.querySelectorAll('h1')){let z=parseFloat(getComputedStyle(e).fontSize);const w=()=>{const r=document.createRange();r.selectNodeContents(e);return r.getBoundingClientRect().width};while(w()>920&&z>50){z-=2;e.style.fontSize=z+'px'}}}")
            D=pg.evaluate('DUR'); out=f'vid/nexxo-{nm}.mp4'
            ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate',str(FPS),'-c:v','mjpeg','-i','-','-f','lavfi','-i','anullsrc=r=44100:cl=stereo','-shortest','-c:v','libx264','-preset','fast','-crf','20','-pix_fmt','yuv420p','-vf','scale=out_color_matrix=bt709:out_range=tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-r','30','-c:a','aac','-b:a','64k','-movflags','+faststart',out],stdin=subprocess.PIPE)
            last=None
            for q in range(int(D*FPS)):
                key=pg.evaluate(f'draw({q/FPS})')
                if key!=last: im=pg.screenshot(type='jpeg',quality=90); last=key
                ff.stdin.write(im)
            ff.stdin.close(); ff.wait(); print(k,out,round(D,1),os.path.getsize(out)//1024,'KB',flush=True)
