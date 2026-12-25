import sys,re; sys.path.insert(0,'/home/claude/ig')
from lib import *
from semana1 import chk,lupa,rows,card,gauge
import extra
from extra import box2,lin,info
X={}; CAP={}
INK='#07111F'; W1='#FFF8EE'; GR='#1f7a45'; RD='#a8431c'
def lista(bg,it,y,s,gap):
    c=INK if bg in LIGHT else O
    if not all(re.match(r'^\d: ',i) for i in it): return rows(it,y,s,gap,c=c)
    return A(''.join(f'<div style="display:flex;gap:34px;align-items:center;font:500 {s}px/1.25 Inter"><b style="font:850 {s+34}px/1 Archivo;color:{c};width:60px">{i[0]}</b><span>{i[3:]}</span></div>' for i in it),88,y,900,None,f'display:grid;gap:{gap-14}px')
def li(bg,t,it,foot='',z=130,y=470,s=54,gap=52): return slide(bg,H(t,z)+lista(bg,it,y,s,gap)+(T(foot,48,1150) if foot else ''))
def big(bg,t,foot='',z=165,fx=True): return slide(bg,H(t,z)+(T(foot,52,1120,w=560 if fx else 880) if foot else '')+(fox(560,'position:absolute;right:-90px;top:730px',DARK if bg=='orange' else None) if fx else ''))
def tw(bg,t,vis='',y=760): return slide(bg,A(f'<div style="display:flex;gap:26px;align-items:center;margin-bottom:44px"><div style="width:104px;height:104px;border-radius:50%;background:{BG["rich"]};display:grid;place-items:center">{fox(70)}</div><div style="font:700 42px/1.2 Inter">Nexxo<div style="font:500 34px Inter;opacity:.7">@nexxosites</div></div></div><div style="font:600 74px/1.22 Inter;letter-spacing:-.02em">{t}</div>',88,130,904)+vis)
def vs(bg,t,a,ha,b,hb,foot='',z=124,y=430,h=640):
    f=lambda x,l,c,fg,ht:A(f'<div style="height:{h-96}px;position:relative;overflow:hidden">{ht}</div><div style="height:96px;background:{c};color:{fg};display:grid;place-items:center;font:600 38px Inter">{l}</div>',x,y,436,h,f'border-radius:32px;overflow:hidden;background:{W1};color:{INK}')
    return slide(bg,H(t,z)+f(88,a,RD,'#fff',ha)+f(556,b,GR,'#fff',hb)+(T(foot,48,1140) if foot else ''))
def item(bg,n,d,big_,sub=''): return slide(bg,H(n,150)+(T(sub,46,H2(n),st='font-weight:600;color:var(--ac)') if sub else '')+A(big_,88,500,904,480,f'background:{W1};color:{INK};border-radius:32px;overflow:hidden;display:grid;place-items:center')+T(d,54,1070))
H2=lambda n:88+150*.93*(n.count('<br>')+1)+22
big2=lambda t,c=INK,z=150,f='Archivo':f'<div style="font:850 {z}px/1 {f};letter-spacing:-.03em;color:{c};text-align:center">{t}</div>'
def mini(tit,bt,c1,c2=INK,fg=INK,bgc=W1,f='Archivo'): return f'<div style="position:absolute;inset:0;background:{bgc}"></div><div style="position:absolute;left:34px;top:40px;width:370px;font:800 56px/1 {f};letter-spacing:-.02em;color:{fg}">{tit}</div><div style="position:absolute;left:34px;bottom:44px">{btn(bt,c1,c2,28)}</div>'
bad=lambda tit:f'<div style="position:absolute;inset:0;background:repeating-linear-gradient(45deg,#ffe04a 0 30px,#ff9ac0 30px 60px)"></div><div style="position:absolute;left:10px;right:10px;top:20px;text-align:center;font:700 54px/1 Pacifico;color:#d3122a">{tit}</div><div style="position:absolute;left:20px;top:210px;background:#1532d6;color:#fff;font:700 34px Inter;padding:12px 16px;transform:rotate(-7deg)">PROMOÇÃO!!!</div><div style="position:absolute;right:14px;top:310px;background:#0a8f2f;color:#ff0;font:700 32px Inter;padding:12px;transform:rotate(6deg)">LIGUE JÁ</div><div style="position:absolute;left:24px;bottom:24px;font:500 26px/1.2 Inter;color:#111;background:#fff;padding:8px">Clique aqui, aqui ou aqui</div>'
def se(ramo,cap_bg,frase,bt,cor,extra_t,extra_items,t3,it3,vis=''):
    return [big(cap_bg,f'Se eu<br>fizesse o<br>site da<br><b>{ramo}</b>' if not ramo.startswith('*') else f'Se eu<br>fizesse o<br>site do<br><b>{ramo[1:]}</b>','',160),
     slide('orange' if cap_bg!='orange' else 'blue',H('A primeira<br>tela',130)+phone(f'<div style="position:absolute;inset:0;background:{cor}"></div><div class="a" style="position:absolute;left:36px;top:110px;font-size:68px;color:{C};line-height:1">{frase}</div><div style="position:absolute;left:36px;top:560px">{btn(bt,O,INK,34)}</div>{vis}',300,400,480,860)),
     li('deep',extra_t,extra_items),
     slide('rich',H(t3,130)+A(''.join(f'<div style="display:flex;justify-content:space-between;padding:34px 0;border-bottom:3px solid {CS}"><span>{a}</span><b style="font-weight:600">{b}</b></div>' for a,b in it3),88,470,904,None,f'background:{W1};color:{INK};border-radius:32px;padding:20px 52px;font:500 48px Inter')),
     cta('orange','Qual o<br>próximo?','Comenta o seu ramo.',180)]
# bichos
pg=lambda pts,c:f'<polygon points="{pts}" fill="{c}" stroke="{c}" stroke-width=".3"/>'
mir=lambda pts:' '.join(f'{100-float(a.split(",")[0])},{a.split(",")[1]}' for a in pts.split())
def both(pts,c1,c2): return pg(pts,c1)+pg(mir(pts),c2)
AN={
'arara':both('50,6 22,28 50,46','#B3171E','#CF2A2A')+both('22,28 16,62 50,46','#8E1016','#B3171E')+both('16,62 50,96 50,46','#1D4FA3','#2C6BD0')+both('16,62 30,79 6,84','#F2B51D','#F7C948')+both('23,38 45,45 36,60 20,56','#F6EFE4','#FFFFFF')+'<circle cx="31" cy="48" r="3.2" fill="#111"/><circle cx="69" cy="48" r="3.2" fill="#111"/>'+pg('39,45 61,45 50,82','#1b1b1f')+pg('39,45 61,45 50,58','#F6EFE4'),
'tucano':pg('16,44 34,22 54,28 50,52 34,64','#17181d')+pg('16,44 34,64 38,97 12,92 6,66','#0f1014')+pg('34,64 50,52 54,70 38,97','#23252c')+pg('36,46 52,48 53,68 40,70','#F6EFE4')+pg('52,27 92,34 98,46 90,56 51,50','#F08A1C')+pg('52,27 92,34 74,42 51,38','#F9B233')+pg('88,33 98,46 90,56 84,45','#17181d')+'<circle cx="43" cy="36" r="6.5" fill="#2C8BD0"/><circle cx="43" cy="36" r="3" fill="#0f1014"/>',
'sapo':both('50,30 14,36 6,58 50,60','#3C9A3A','#57B94A')+both('6,58 24,84 50,60','#2C7A30','#3C9A3A')+both('24,84 50,84 50,60','#CFE58A','#E2F0A8')+both('14,36 20,16 38,14 44,31','#2C7A30','#3C9A3A')+'<circle cx="29" cy="25" r="8" fill="#F0592A"/><circle cx="71" cy="25" r="8" fill="#F0592A"/><rect x="26.6" y="19" width="4.8" height="12" rx="2.4" fill="#111"/><rect x="68.6" y="19" width="4.8" height="12" rx="2.4" fill="#111"/><path d="M18 62L50 70 82 62" fill="none" stroke="#1C5A22" stroke-width="2.4"/>',
'tartaruga':both('36,34 10,16 4,34 28,50','#1C8C86','#27A79E')+both('30,72 14,92 26,96 40,80','#1C8C86','#27A79E')+both('50,2 40,12 42,28 50,30','#1C8C86','#27A79E')+both('50,26 26,40 50,52','#C77A34','#DE9448')+both('26,40 24,66 50,52','#9A5522','#B86A2C')+both('24,66 50,88 50,52','#7A3F18','#9A5522')+pg('50,40 62,47 62,61 50,68 38,61 38,47','#EBB06A')}
PAL={'raposa':['#D9914A','#F3E6D6','#0B1A2C','#2E6690'],'arara':['#CF2A2A','#F7C948','#2C6BD0','#F6EFE4'],'tucano':['#17181D','#F08A1C','#F6EFE4','#2C8BD0'],'sapo':['#57B94A','#E2F0A8','#F0592A','#1C5A22'],'tartaruga':['#27A79E','#DE9448','#7A3F18','#F6EFE4']}
def bicho(n,fundo,uso):
    art=fox(560,'position:absolute;left:260px;top:300px') if n=='raposa' else f'<svg viewBox="0 0 100 100" style="position:absolute;left:230px;top:270px;width:620px;height:620px">{AN[n]}</svg>'
    return f'<div class="s" style="background:{fundo};color:#fff;--ac:#fff">{H(n.capitalize(),150)}{art}{A("".join(f"""<i style="width:150px;height:150px;border-radius:50%;background:{c};border:6px solid #fff;margin-left:{-26 if i else 0}px"></i>""" for i,c in enumerate(PAL[n])),88,950,None,None,"display:flex")}{T(uso,48,1160)}</div>'
