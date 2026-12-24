import re
F='/home/claude/src/f/fontsource-variable-archivo-5.3.1/package/files/archivo-latin-wdth-normal.woff2'
P=re.findall(r'<polygon[^>]*/>',open('/home/claude/ig/project/Main.dc.html').read())
O,OD,N,D,C,CS,S,B='#EBA15A','#D9914A','#16304F','#0B1A2C','#F3E6D6','#E4D3BE','#1B3F63','#2E6690'
RUST='#A85A1C'
def g(ps): return '<g stroke-width=".35" stroke-linejoin="round">'+''.join(ps)+'</g>'
def fox(w,st='',ps=None): return f'<svg viewBox="7 5 86 90" style="width:{w}px;height:{w*90/86:.0f}px;display:block;{st}">{g(ps or P)}</svg>'
M={'#B86E2F':'#0B1A2C','#C9793A':'#122A46','#16304F':'#C27634','#C27634':'#0B1A2C','#D9914A':'#16304F','#EBA15A':'#1E4268','#0B1A2C':'#F3E6D6'}
DARK=[re.sub('#[0-9A-F]{6}',lambda m:M.get(m[0],m[0]),p) for p in P]
W='<polygon points="{}" fill="none" stroke="#8FC1EA" stroke-width=".9"/>'
def build(n,w,st=''):  # raposa se montando: n faces prontas de 12
    order=[11,7,8,5,6,4,0,1,2,3,9,10]
    done=set(order[:n]); a=[W.format(re.search('points="([^"]+)',p)[1]) for i,p in enumerate(P) if i not in done]
    return fox(w,st,a+[P[i] for i in sorted(done)])
BG={'rich':'radial-gradient(circle at 50% 40%,#2E6690 0,#1B3F63 45%,#0F2540 85%)','navy':'linear-gradient(180deg,#1D4468 0,#0B1A2C 85%)','deep':D,'orange':'#E3984E','cream':C,'blue':B}
LIGHT={'orange','cream'}
def slide(bg,html):
    ink='#07111F' if bg in LIGHT else C
    ac={'orange':'#FFF4E6','cream':RUST}.get(bg,O)
    return f'<div class="s" style="background:{BG[bg]};color:{ink};--ac:{ac}">{html}</div>'
def H(t,z=130,y=88,x=88,w=904,st=''): return f'<h1 style="position:absolute;left:{x}px;top:{y}px;width:{w}px;font-size:{z}px;{st}">{t}</h1>'
def T(t,z=46,y=0,x=88,w=880,st=''): return f'<p style="position:absolute;left:{x}px;top:{y}px;width:{w}px;font-size:{z}px;{st}">{t}</p>'
def A(html,x,y,w=None,h=None,st=''): return f'<div style="position:absolute;left:{x}px;top:{y}px;{f"width:{w}px;" if w else ""}{f"height:{h}px;" if h else ""}{st}">{html}</div>'
def browser(html,x,y,w,h,url='',bg='#FFF8EE',st=''): return A(f'<div style="height:64px;background:{CS};display:flex;align-items:center;gap:12px;padding:0 26px;color:#4a3c2c;font:500 26px Inter"><i class="d" style="background:#B86E2F"></i><i class="d" style="background:{OD}"></i><i class="d" style="background:{B}"></i><span style="margin-left:16px">{url}</span></div><div style="position:relative;height:{h-64}px;background:{bg};color:#07111F">{html}</div>',x,y,w,h,f'border-radius:28px;overflow:hidden;{st}')
def phone(html,x,y,w=440,h=880,bg='#FFF8EE',st=''): return A(f'<div style="position:relative;width:100%;height:100%;border-radius:46px;overflow:hidden;background:{bg};color:#07111F">{html}</div>',x,y,w,h,f'box-sizing:border-box;padding:14px;border-radius:60px;background:#07111F;{st}')
def btn(t,bg=O,fg='#07111F',z=34,st=''): return f'<span style="display:inline-block;background:{bg};color:{fg};font:600 {z}px/1 Inter;padding:{z*.75:.0f}px {z*1.2:.0f}px;border-radius:999px;white-space:nowrap;{st}">{t}</span>'
CSS=f'''@font-face{{font-family:Archivo;src:url(file://{F});font-weight:100 900;font-stretch:62% 125%}}
*{{box-sizing:border-box;margin:0}}body{{margin:0}}.s{{position:relative;width:1080px;height:1350px;overflow:hidden;font-family:Inter}}
h1{{white-space:nowrap}}h1,.a{{font-family:Archivo;font-weight:850;font-stretch:88%;letter-spacing:-.025em;line-height:.93;text-transform:uppercase}}
h1 b,.ac{{color:var(--ac);font-weight:850}}p{{font-weight:500;line-height:1.35}}.d{{width:16px;height:16px;border-radius:50%;display:block}}img{{display:block}}'''
def cta(bg,big,small,z=150): return slide(bg,H(big,z)+T(small,48,1080,w=470)+fox(600,'position:absolute;right:-90px;top:700px',DARK if bg=='orange' else None))
