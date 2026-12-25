import sys,json,glob,shutil,os
sys.path.insert(0,'/home/claude/ig')
from legendas import L
R='/home/claude/src/nexxo-site-novo/assets/'
os.makedirs(R+'posts',exist_ok=True)
D=[g for g in json.load(open(R+'lista.json')) if g['grupo']!='Semana 1']
its=[]
for k,q,n,t in L:
    fs=sorted(glob.glob(f'/home/claude/ig/posts/nexxo-{k}-[0-9].jpg')); assert fs,k
    B1={'nexxo','multi-acessorios','site-catalogo-sistema'}  # capas trocadas: nome novo por causa do cache
    nm=lambda f:os.path.basename(f).replace('-1.jpg','-1b.jpg') if k in B1 else os.path.basename(f)
    for f in fs: shutil.copy(f,R+'posts/'+nm(f))
    its.append({"nome":n,"quando":q,"fotos":['posts/'+nm(f) for f in fs],"legenda":t}); assert len(t)<2200
bio="Sites e sistemas que marcam presença 🦊\nInstitucional · Catálogo · Sistema\nRápido no celular, pronto pro Google e pras IAs\nOrçamento no WhatsApp 👇"
print('bio',len(bio),'posts',len(its),'fotos',sum(len(i['fotos']) for i in its)); assert len(bio)<=150
for g in D:
    for i in g['itens']:
        if i['nome']=='Bio': i['texto']=bio
        if i['nome']=='Nome': i['texto']='Nexxo | Criação de Sites e Sistemas'
D.insert(0,{"grupo":"Semana 1","itens":its})
s='[\n'+',\n'.join(' {"grupo":%s,"itens":[\n  %s]}'%(json.dumps(g["grupo"],ensure_ascii=False),',\n  '.join(json.dumps(i,ensure_ascii=False) for i in g["itens"])) for g in D)+'\n]\n'
json.loads(s);open(R+'lista.json','w').write(s)
h=open(R+'index.html').read()
def r(a,b):
    global h; assert h.count(a)==1,(h.count(a),a); h=h.replace(a,b)
if 'cartaoPost' not in h:
    r("#aviso{position",""".po{border:1px solid var(--line);border-radius:18px;background:var(--navy);padding:16px 0;margin-bottom:16px}
.po>div,.po>b,.po>small{margin-left:16px;margin-right:16px;display:block}
.po small{color:var(--orange-hi);font-weight:600;font-size:14px}
.po>b{font-size:18px;line-height:1.3;margin-top:2px}
.po>.fx{display:flex;gap:8px;overflow-x:auto;scroll-snap-type:x proximity;margin:14px 0;padding:0 16px;scroll-padding:0 16px}
.po>.a{display:flex}
@media(min-width:760px){.po>.a>*{flex:none}}
.fx img{width:180px;aspect-ratio:4/5;border-radius:10px;flex:none;scroll-snap-align:start}
.po details{margin:12px 16px 0;color:var(--muted)}
.po summary{min-height:44px;display:flex;align-items:center;cursor:pointer;color:var(--cream);font-weight:500}
.po details p{white-space:pre-line;max-width:65ch}
#aviso{position""")
    r("  function cartaoTexto(x){","""  var pronto={};
  async function salvarTodas(x){
    if(!(toque&&navigator.canShare)){x.fotos.forEach(function(n,i){setTimeout(function(){var a=el('a',{href:B+n,download:n.split('/').pop()});document.body.append(a);a.click();a.remove()},i*350)});avisa('Baixando '+x.fotos.length);return}
    try{
      if(!pronto[x.nome]){avisa('Preparando');pronto[x.nome]=await Promise.all(x.fotos.map(async function(n){var b=await(await fetch(B+n)).blob();return new File([b],n.split('/').pop(),{type:'image/jpeg'})}))}
      await navigator.share({files:pronto[x.nome]})
    }catch(e){if(e.name!=='AbortError')avisa(e.name==='NotAllowedError'?'Pronto. Toque de novo':'Segure em cada foto para salvar')}
  }
  function cartaoPost(x){
    var s=el('button',{className:'p',textContent:x.fotos.length>1?'Salvar '+x.fotos.length+' fotos':'Salvar foto',onclick:function(){salvarTodas(x)}}),c=el('button',{textContent:'Copiar legenda',onclick:function(){copiaTexto(x.legenda)}});
    s.setAttribute('aria-label',s.textContent+': '+x.nome);c.setAttribute('aria-label','Copiar legenda: '+x.nome);
    return el('article',{className:'po'},[el('small',{textContent:x.quando}),el('b',{textContent:x.nome}),el('div',{className:'fx',tabIndex:0},x.fotos.map(function(n,i){return el('img',{src:B+n,alt:x.nome+', foto '+(i+1),loading:'lazy',decoding:'async'})})),el('div',{className:'a'},[s,c]),el('details',{},[el('summary',{textContent:'Ver legenda'}),el('p',{textContent:x.legenda})])])}
  function cartaoTexto(x){""")
    r("className:g.itens[0].texto?'gt':'g'}","className:g.itens[0].texto?'gt':g.itens[0].fotos?'':'g'}")
    r("if(x.texto)return cartaoTexto(x);","if(x.texto)return cartaoTexto(x);if(x.fotos)return cartaoPost(x);")
    open(R+'index.html','w').write(h)
