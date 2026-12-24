import re,os,cv2,numpy as np
from playwright.sync_api import sync_playwright
F='/home/claude/src/f/fontsource-variable-archivo-5.3.1/package/files/archivo-latin-wdth-normal.woff2'
P=re.findall(r'<polygon[^>]*/>',open('project/Main.dc.html').read())
G='<g stroke-width=".35" stroke-linejoin="round">'+''.join(P)+'</g>'
def fox(w,extra=''): return f'<svg viewBox="7 5 86 90" style="width:{w}px;height:{w*90/86:.0f}px;display:block;{extra}">{G}</svg>'
WA='<svg viewBox="0 0 24 24" style="width:96px;height:96px;flex:none">'+re.search(r'<symbol id="wa"[^>]*>(.*?)</symbol>',open('/home/claude/src/nexxo-site-novo/index.html').read(),re.S)[1]+'</svg>'
O,N,C,S='#EBA15A','#0B1A2C','#F3E6D6','#1B3F63'
T='font-family:Archivo;font-weight:850;font-stretch:88%;letter-spacing:-.025em;text-transform:uppercase;line-height:.93;white-space:nowrap;'
def pill(t,bg,fg,ic='',rot=0,r=999): return f'<div style="{T}display:flex;align-items:center;gap:30px;background:{bg};color:{fg};font-size:104px;padding:44px 64px;border-radius:{r}px;transform:rotate({rot}deg)">{ic}<span>{t}</span></div>'
arrow='<svg viewBox="0 0 24 24" style="width:100px;height:100px;flex:none"><path fill="none" stroke="currentColor" stroke-width="3.4" stroke-linecap="square" d="M12 4v15M5 12.5l7 7 7-7"/></svg>'
seal=f'''<svg viewBox="0 0 900 900" style="width:900px;height:900px;display:block"><defs><radialGradient id="z" cx=".5" cy=".42" r=".75"><stop offset="0" stop-color="#2E6690"/><stop offset=".5" stop-color="{S}"/><stop offset="1" stop-color="#0F2540"/></radialGradient><path id="c1" d="M450 450m-338 0a338 338 0 1 1 676 0"/><path id="c2" d="M450 450m-398 0a398 398 0 0 0 796 0"/></defs>
<circle cx="450" cy="450" r="450" fill="{O}"/><circle cx="450" cy="450" r="300" fill="url(#z)"/>
<g style="font-family:Archivo;font-weight:900;font-stretch:100%;font-size:92px;letter-spacing:.06em" fill="{N}"><text text-anchor="middle"><textPath href="#c1" startOffset="50%">NEXXO SITES</textPath></text><text text-anchor="middle" style="font-size:66px"><textPath href="#c2" startOffset="50%">CRIAÇÃO DE SITES</textPath></text></g>
<g transform="translate(215 222) scale(4.7)">{G}</g></svg>'''
bub=f'<div style="display:flex;flex-direction:column;align-items:center"><div style="{T}position:relative;background:{C};color:{N};font-size:150px;padding:54px 64px;border-radius:60px;text-align:center">Cadê<br><span style="color:#A85A1C">seu site?</span><svg viewBox="0 0 80 60" style="position:absolute;left:50%;margin-left:-50px;bottom:-68px;width:100px;height:75px"><path d="M0 0h80L40 60z" fill="{C}"/></svg></div>{fox(460,"margin-top:50px")}</div>'
st={
'raposa':(fox(900),C),
'raposa-espiando':(f'<div style="height:640px;overflow:hidden">{fox(960)}</div>','flat'),
'selo-nexxo':(seal,C),
'cade-seu-site':(bub,N),
'sites-que-marcam-presenca':(f'<div style="{T}font-size:190px;color:{C};background:{S};padding:56px 64px;border-radius:52px;transform:rotate(-4deg)">Sites que<br>marcam<br><span style="color:{O}">presença.</span></div>',C),
'peca-seu-orcamento':(pill('Peça seu<br>orçamento',O,N,WA),C),
'toca-no-link':(pill('Toca no link',C,N,arrow),N),
'site-novo-no-ar':(pill('Site novo<br><span style="color:'+O+'">no ar</span>',N,C,fox(200),-3,56),C),
'post-novo':(pill('Post novo',O,N,'',-5,40),N),
'antes':(pill('Antes','#5B6B7D','#FFFFFF','',0,40),C),
'depois':(pill('Depois',O,N,'',0,40),C),
'arroba':(pill('<span style="text-transform:none;font-stretch:100%">@nexxosites</span>',S,C,fox(130)),C),
}
def hexc(h): return [int(h[i:i+2],16) for i in(5,3,1)]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    pg=b.new_page(viewport={'width':1500,'height':1300})
    for n,(h,o) in st.items():
        open('tmp/s.html','w').write(f'<style>@font-face{{font-family:Archivo;src:url(file://{F});font-weight:100 900;font-stretch:62% 125%}}body{{margin:0;padding:110px;background:transparent}}body>div,body>svg{{width:max-content}}</style>{h}')
        pg.goto('file:///home/claude/ig/tmp/s.html'); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(200)
        im=cv2.imdecode(np.frombuffer(pg.screenshot(omit_background=True),np.uint8),-1)
        if o!='flat':
            r=22; k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1))
            m=cv2.GaussianBlur(cv2.dilate(im[...,3],k),(0,0),1.2)
            a=im[...,3:].astype(np.float32)/255; m1=m[...,None].astype(np.float32)/255
            out=a+m1*(1-a); rgb=(im[...,:3]*a+np.array(hexc(o),np.float32)*m1*(1-a))/np.maximum(out,1e-4)
            im=np.dstack([rgb,out*255]).round().clip(0,255).astype(np.uint8)
        y,x=np.where(im[...,3]>0); im=im[y.min():y.max()+1,x.min():x.max()+1]
        cv2.imwrite(f'st/nexxo-{n}.png',im); print(n,im.shape,os.path.getsize(f'st/nexxo-{n}.png')//1024)
from PIL import Image
W=Image.new('RGB',(1600,1200),'#6f8f7a')
for i,n in enumerate(st):
    im=Image.open(f'st/nexxo-{n}.png'); im.thumbnail((370,370)); W.paste(im,(i%4*400+15,i//4*400+15),im)
W.save('png/_st.png')
