import sys,os; sys.path.insert(0,'/home/claude/ig')
from mes3 import *
from playwright.sync_api import sync_playwright
f='/home/claude/src/f/'
EX=''.join(f'@font-face{{font-family:"{n}";src:url(file://{f}{p});font-weight:{w}}}' for n,p,w in [('Pacifico','fontsource-pacifico-6.0.0/package/files/pacifico-latin-400-normal.woff2','100 900'),('Playfair Display','fontsource-variable-playfair-display-6.0.0/package/files/playfair-display-latin-wght-normal.woff2','400 900'),('Space Mono','fontsource-space-mono-5.3.1/package/files/space-mono-latin-700-normal.woff2','100 900')])
FIT=open('render.py').read().split("pg.evaluate('''()=>{for")[1].split("''')")[0]
only=sys.argv[1:] or list(X); ov=[]
os.makedirs('mes',exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); pg=b.new_page(viewport={'width':1080,'height':1350})
    for k in only:
        for i,h in enumerate(X[k],1):
            open('tmp/m.html','w').write(f'<meta charset=utf-8><style>{CSS}{EX}</style>{h}')
            pg.goto('file:///home/claude/ig/tmp/m.html');pg.evaluate('document.fonts.ready');pg.wait_for_timeout(50)
            pg.evaluate('()=>{for'+FIT)
            r=pg.evaluate('''()=>{const q=[...document.querySelectorAll('h1,p')].map(e=>{const r=document.createRange();r.selectNodeContents(e);return [e,r.getBoundingClientRect()]});const o=[];q.forEach(([e,a],i)=>{if(a.right>1020||a.bottom>1310)o.push('fora:'+e.textContent.slice(0,25)+' '+Math.round(a.right)+','+Math.round(a.bottom));q.slice(i+1).forEach(([f,c])=>{if(a.left<c.right&&c.left<a.right&&a.top<c.bottom-6&&c.top<a.bottom-6)o.push('sobre:'+e.textContent.slice(0,18)+'/'+f.textContent.slice(0,18))});if(e.tagName=='H1')for(const d of document.querySelectorAll('.s>div')){const c=d.getBoundingClientRect();if(c.width<1000&&a.left<c.right&&c.left<a.right&&a.top<c.bottom&&c.top<a.bottom-14)o.push('caixa:'+e.textContent.slice(0,20)+' '+Math.round(a.bottom)+'>'+Math.round(c.top))}});return o}''')
            if r: ov.append((k,i,r))
            pg.screenshot(path=f'mes/nexxo-{k}-{i}.jpg',type='jpeg',quality=86)
for o in ov: print(o)
