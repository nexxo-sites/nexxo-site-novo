import sys,os; sys.path.insert(0,'/home/claude/ig')
from semana1 import *
import extra
from playwright.sync_api import sync_playwright
import json
sc=json.loads(os.environ.get('SC','[[100,"Desempenho"],[100,"Acessibilidade"],[100,"Práticas"],[100,"SEO"]]'))
V['multi-acessorios']=multi(sc)
only=sys.argv[1:] or list(V)
over=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    pg=b.new_page(viewport={'width':1080,'height':1350})
    for k in only:
        for i,h in enumerate(V[k],1):
            open('tmp/p.html','w').write(f'<meta charset=utf-8><style>{CSS}</style>{h}')
            pg.goto('file:///home/claude/ig/tmp/p.html');pg.evaluate('document.fonts.ready');pg.wait_for_timeout(60)
            pg.evaluate('''()=>{for(const e of document.querySelectorAll('h1')){const w=Math.min(e.offsetWidth,1080-e.offsetLeft-70);let k=1;const q=()=>{const r=document.createRange();r.selectNodeContents(e);return r.getBoundingClientRect().width};const sp=[...e.querySelectorAll('span')].filter(x=>x.style.fontSize);const ts=sp.length?sp:[e];const z=ts.map(x=>parseFloat(getComputedStyle(x).fontSize));while(q()>w&&k>.5){k-=.02;ts.forEach((x,i)=>x.style.fontSize=z[i]*k+'px')}}}''')
            r=pg.evaluate('''()=>[...document.querySelectorAll('h1,p')].map(e=>{const r=document.createRange();r.selectNodeContents(e);const q=r.getBoundingClientRect();return [Math.round(q.right),Math.round(q.top),Math.round(q.bottom),e.textContent.slice(0,30)]})''')
            for q in r:
                if q[0]>1010 or q[2]>1310: over.append((k,i,q))
            pg.screenshot(path=f'posts/nexxo-{k}-{i}.jpg',type='jpeg',quality=88)
print(sum(len(V[k]) for k in only),over)
