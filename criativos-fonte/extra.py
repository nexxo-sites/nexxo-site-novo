from lib import *
from semana1 import V,rows,chk,lupa,CS
def box2(t1,l1,t2,l2,y=500,h=520): return A(f'<div class="a" style="font-size:62px;margin-bottom:30px">{t1}</div>{l1}',88,y,436,h,f'background:rgba(7,17,31,.55);color:{C};border-radius:32px;padding:46px 38px;font:500 44px/1.5 Inter')+A(f'<div class="a" style="font-size:62px;margin-bottom:30px">{t2}</div>{l2}',556,y,436,h,f'background:{O};color:#07111F;border-radius:32px;padding:46px 38px;font:500 44px/1.5 Inter')
V['nexxo'][1:]=[
 slide('deep',H('O que ele olha<br><b>primeiro</b>',130)+rows(['Se você tem site','Se abre bem no celular','Se explica o que você faz','Se tem preço ou serviço','Se parece atual'],450,56,50)+T('Tudo isso antes do “oi”.',50,1150)),
 slide('blue',H('Em segundos<br><b>ele decide</b>',130)+box2('Duvidou','Ele fecha.<br>E você nem fica sabendo.','Confiou','Ele chama.<br>E já chega sabendo o que quer.')+T('Você só vê quem chamou.',50,1130)),
 slide('orange',fox(500,'position:absolute;left:290px;top:80px',DARK)+H('Prazer,<br>Nexxo.',170,640)+T('Sites e sistemas que marcam presença.',62,1030,st='font-weight:600'))]
def res(t,s,c='#07111F',dim=1): return f'<div style="padding:34px 44px;border-top:3px solid {CS};opacity:{dim}"><div style="font:600 46px/1.2 Inter;color:{c}">{t}</div><div style="font:500 36px/1.35 Inter;color:#5d5043;margin-top:10px">{s}</div></div>'
V['404'][1:]=[
 slide('blue',H('O que aparece<br><b>no seu lugar</b>',130)+A(f'<div style="display:flex;gap:26px;align-items:center;padding:36px 44px;font:500 46px Inter">{lupa}<span>sua empresa</span></div>'+res('Perfil parado','Última publicação: 2023')+res('Telefone antigo','Este número não recebe chamadas')+res('Seu concorrente','Site, horário e WhatsApp',B),88,450,904,None,'background:#FFF8EE;color:#07111F;border-radius:40px;overflow:hidden')+T('Quem procura e não te acha, acha outro.',48,1180)),
 slide('orange',H('O básico<br><b>pra ser achado</b>',124)+rows(['Site com o nome da empresa','Perfil da Empresa no Google','Telefone e horário certos','O mesmo nome em todo lugar'],470,54,56,c='#07111F')+T('Confere esses quatro ainda hoje.',46,1130)),
 cta('deep','Pesquisa<br>seu nome<br><b>agora.</b>','Conta aqui o que veio primeiro.',165)]
def bar(l,p,c): return f'<div><div style="font:600 48px Inter;margin-bottom:18px">{l}</div><div style="height:56px;border-radius:99px;background:rgba(243,230,214,.12)"><div style="height:100%;width:{p}%;border-radius:99px;background:{c}"></div></div></div>'
V['site-lento'][1:]=[
 slide('deep',H('O que<br><b>pesa</b>',170)+A(bar('Foto direto da câmera',94,O)+bar('Vídeo que toca sozinho',80,OD)+bar('Efeito em tudo',56,'#4F87B3')+bar('Texto',5,C),88,470,904,None,'display:grid;gap:44px')+T('Texto pesa quase nada. Foto pesa muito.',48,1170)),
 slide('rich',H('Como<br><b>resolver</b>',170)+rows(['Comprimir as fotos','Vídeo só quando tocar','Efeito só onde ajuda','Menos coisa na primeira tela'],500,54,56)+T('Squoosh.app comprime foto de graça.',48,1130)),
 cta('orange','Conta os<br>segundos.','Abre o seu nos dados móveis e comenta quanto deu.',170)]
info=lambda a,b:f'<div style="display:flex;justify-content:space-between;gap:20px;padding:30px 0;border-bottom:3px solid {CS}"><span style="color:#6b5b48">{a}</span><b style="font-weight:600">{b}</b></div>'
V['o-que-digitam'][1:]=[
 slide('orange',H('Achou<br>a resposta?<br><b>Ele chama.</b>',140)+browser(f'<div style="padding:16px 48px;font:500 42px Inter">{info("Horário","seg a sáb, 8h às 18h")}{info("Endereço","Rua das Flores, 100")}{info("Preço","a partir de R$ 80")}</div>',88,560,904,440,'suaempresa.com.br')+T('Tudo numa tela, sem precisar perguntar.',48,1090)),
 slide('deep',H('Não achou?<br><b>Ele volta<br>e clica no<br>próximo.</b>',150)+A(f'<div style="background:{N};border-radius:26px;padding:34px 40px;opacity:.45;text-decoration:line-through">sua empresa</div><div style="background:{O};color:#07111F;border-radius:26px;padding:34px 40px;margin-top:22px">outra empresa</div>',88,840,904,None,'font:600 50px Inter')),
 cta('orange','A sua<br>responde?','Comenta quantas das 5 o seu negócio já mostra.',170)]
tag=lambda t,ok:f'<span style="font:600 34px Inter;padding:14px 26px;border-radius:99px;background:{"#1f7a45" if ok else "#a8431c"};color:#fff">{t}</span>'
lin=lambda n,v,t,ok:f'<div style="display:flex;align-items:center;gap:24px;padding:32px 0;border-bottom:3px solid {CS}"><b style="flex:1;font-weight:600">{n}</b><span>{v}</span>{tag(t,ok)}</div>'
V['planilha'][1:]=[
 slide('blue',H('Um dia<br><b>dá ruim</b>',170)+rows(['Alguém apaga uma célula','Ninguém sabe quem pagou','Existem 3 versões do arquivo','Só uma pessoa entende'],490,54,56)+T('E sempre no dia de maior movimento.',48,1130)),
 slide('orange',H('Num sistema<br><b>você só olha</b>',124)+A('<div class="a" style="font-size:60px;padding:26px 0 14px">Hoje</div>'+lin('João','R$ 80','Pago',1)+lin('Maria','R$ 120','Pendente',0)+lin('Carlos','R$ 50','Pago',1)+f'<div style="display:flex;justify-content:space-between;padding:36px 0 24px;font-weight:700"><span>Falta receber</span><span style="color:{RUST}">R$ 120</span></div>',88,440,904,None,'background:#FFF8EE;border-radius:32px;padding:20px 48px;font:500 46px Inter')+T('Sem fórmula, sem “acho que sim”.',48,1160)),
 cta('deep','Quem<br>ainda usa<br><b>uma dessas?</b>','Marca a pessoa. Com carinho.',150)]
