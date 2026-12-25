import sys,json,glob,shutil,os,subprocess
sys.path.insert(0,'/home/claude/ig')
from mes3 import CAL,CAP
from vid import VD
R='/home/claude/src/nexxo-site-novo/assets/'
os.makedirs(R+'videos',exist_ok=True)
NM={'bate-o-olho':'Seu cliente não lê o seu site','cores-dos-bichos':'A natureza já escolheu as cores do seu site','dominio-casa':'Todo mundo fala. Ninguém explica','mesmo-servico':'O mesmo café. Qual você paga mais caro?','ias-uteis':'IAs que trabalham de graça pra você','site-confeitaria':'Se eu fizesse o site da confeitaria','link-golpe':'Você clicaria nesse link?','ia-faz-site':'A IA faz um site em 5 minutos','botao':'Qual botão você apertaria?','senha':'Sua senha é assim?','sites-gratis-2':'Sites que eu quase não queria te contar','site-oficina':'Se eu fizesse o site da oficina','botao-de-comida':'Esse botão tem nome de comida','perguntas-orcamento':'5 perguntas antes de pagar por um site','mesma-loja':'Só mudei a cor','wifi':'Seu Wi-Fi não é ruim','link-labirinto':'Link da bio com 12 links','atalhos':'Fechou a aba sem querer?','nao-seguro':'É isso que aparece no seu site?','caderno':'Esse é o sistema da sua empresa?','site-salao':'Se eu fizesse o site do salão','letra-fala':'Mesma frase. Outra pessoa','celular-sumiu':'Seu celular sumiu','o-que-atrasa':'O que mais atrasa um site','nome-do-site':'Tenta falar esse site em voz alta','print-cardapio':'Print de cardápio não é cardápio','traduzindo-ti':'O que o povo de TI fala','antes-depois':'Você confiaria nesse site?','foto-perfil':'Olha de longe. Qual você lê?','site-academia':'Se eu fizesse o site da academia','responde-dormindo':'Enquanto você dormia','confere-o-pix':'Leia o nome antes de pagar','nao-vende-sozinho':'Site não vende sozinho','tira-hoje':'Apaga isso do seu site hoje','um-mes':'Agora quem manda é você','checklist':'Seu negócio tá pronto pra internet?'}
VC={'V1':('É só um sitezinho rápido','“É rapidinho” são as duas palavras mais caras do mundo. 😂\n\nSão duas? Enfim.\n\nMarca quem sempre fala isso.'),
'V2':('Tá na tomada?','90% do suporte de TI é isso. Fonte: minha cabeça. 😂\n\nManda pro seu amigo que trabalha com TI. Ele precisa de um abraço.'),
'V3':('Quando eu pergunto a senha','Ninguém descobre mesmo. 😂\n\nSe a sua é parecida, vai lá trocar. A gente espera.\n\nMarca quem usa essa.'),
'V4':('Só aumenta um pouco o logo','Só mais um pouquinho. 🦊\n\nDesigner, conta aqui: até onde o logo já cresceu?\n\nManda pra um designer que você ama.'),
'V5':('Quando o site cai pro cliente','“Aqui tá abrindo.” A frase que nunca ajudou ninguém. 😂\n\nMarca o programador da sua vida.'),
'V6':('Te pago quando começar a vender','Tenta fazer isso no mercado e volta aqui pra contar. 🛒\n\nQual foi a proposta mais doida que você já ouviu?'),
'V7':('Amanhã eu mando as fotos','O site ficou pronto. As fotos estão chegando desde setembro. 😂\n\nMarca aquele cliente. Ou melhor, não marca.'),
'V8':('Quando o cliente aprova de primeira','O resto tá perfeito. 👌😂\n\nQual foi a “mudancinha” que mais te deu trabalho?'),
'V9':('Sexta-feira, 17h58','Regra número 1 da TI: não se mexe em nada na sexta. 🚫\n\nManda pra quem vai mexer mesmo assim.'),
'V10':('Fiz meu site na IA','Só faltam uns detalhes. 😂\n\nA IA ajuda muito, a gente usa todo dia. Mas alguém precisa terminar o serviço.\n\nJá passou por isso?'),
'V11':('Cliente explicando rápido','Áudio de 7 minutos não é áudio. É podcast. 🎙️\n\nMarca quem faz isso com você.'),
'V12':('Como nasce um site','Primeiro uma conversa. Depois um rascunho. Aí a gente ajusta até ficar com a sua cara.\n\nE entra no ar. 🦊\n\nQuer ver o seu nascer? O link tá na bio.')}
sem={}
for d,a,b in CAL:
    n=int(d[:2]); w='Semana 2' if n<=8 else 'Semana 3' if n<=15 else 'Semana 4' if n<=22 else 'Fecha o mês'
    for h,k in(('12h',a),('19h',b)):
        if k[0]=='V':
            f='nexxo-'+('como-nasce-um-site' if k=='V12' else VD[k][0]); shutil.copy(f'/home/claude/ig/vid/{f}.mp4',R+'videos/')
            D=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'/home/claude/ig/vid/{f}.mp4']))
            subprocess.run(['ffmpeg','-y','-loglevel','error','-ss',str(D*.6),'-i',f'/home/claude/ig/vid/{f}.mp4','-frames:v','1','-vf','scale=540:-1','-q:v','4',R+f'videos/{f}.jpg'],check=True)
            it={"nome":VC[k][0],"quando":f'{d} · {h} · vídeo',"video":f'videos/{f}.mp4',"poster":f'videos/{f}.jpg',"fotos":[],"legenda":VC[k][1]}
        else:
            fs=sorted(glob.glob(f'/home/claude/ig/mes/nexxo-{k}-[0-9].jpg')); assert len(fs)>=2
            for f in fs: shutil.copy(f,R+'posts/m-'+os.path.basename(f))
            it={"nome":NM[k],"quando":f'{d} · {h}',"fotos":['posts/m-'+os.path.basename(f) for f in fs],"legenda":CAP[k]}
        assert len(it['legenda'])<2200; sem.setdefault(w,[]).append(it)
D=[g for g in json.load(open(R+'lista.json')) if g['grupo'] not in sem]
for i in D[0]['itens']:
    if 'Multi' in i['nome']: i['legenda']='O Google tem um teste que dá nota pra sites. Esse aqui tirou 100 nas quatro. 📱\n\nÉ o site novo da @multiacessoriostop, assistência técnica de celular.\n\nAbre rápido, é fácil de usar no celular e com um toque já cai no WhatsApp.\n\n(Teste feito no PageSpeed, no celular, em 24/12/2026.)\n\nVarley, obrigado pela confiança. 🦊'
D[1:1]=[{"grupo":w,"itens":v} for w,v in sem.items()]
s='[\n'+',\n'.join(' {"grupo":%s,"itens":[\n  %s]}'%(json.dumps(g["grupo"],ensure_ascii=False),',\n  '.join(json.dumps(i,ensure_ascii=False) for i in g["itens"])) for g in D)+'\n]\n'
json.loads(s);open(R+'lista.json','w').write(s)
print({w:len(v) for w,v in sem.items()},'videos',sum('video' in i for v in sem.values() for i in v),'fotos',sum(len(i['fotos']) for v in sem.values() for i in v))
h=open(R+'index.html').read()
def r(a,b):
    global h; assert h.count(a)==1,(h.count(a),a[:50]); h=h.replace(a,b)
if 'x.video' not in h:
    r(".po details{",".fx video{width:220px;aspect-ratio:9/16;border-radius:10px;background:#07111F;flex:none}\n#ir{display:flex;gap:8px;overflow-x:auto;margin-top:20px;padding-bottom:4px}\n#ir a{flex:none}\n.po details{")
    r("    var s=el('button',{className:'p',textContent:x.fotos.length>1?","    var s=x.video?el('button',{className:'p',textContent:'Salvar vídeo',onclick:function(){salvarTodas({nome:x.nome,fotos:[x.video]})}}):el('button',{className:'p',textContent:x.fotos.length>1?")
    r("{type:'image/jpeg'})","{type:b.type||'image/jpeg'})")
    r("x.fotos.map(function(n,i){return el('img'","x.video?[el('video',{src:B+x.video,poster:B+x.poster,controls:true,playsInline:true,preload:'none'})]:x.fotos.map(function(n,i){return el('img'")
    r("\\$('tudo').append(el('section',{},[".replace('\\',''),"var id='g'+n;$('ir').append(el('a',{className:'b',href:'#'+id,textContent:g.grupo}));$('tudo').append(el('section',{id:id},[")
    r("(await r.json()).forEach(function(g){","$('tudo').append(el('nav',{id:'ir'}));(await r.json()).forEach(function(g,n){")
    open(R+'index.html','w').write(h)
