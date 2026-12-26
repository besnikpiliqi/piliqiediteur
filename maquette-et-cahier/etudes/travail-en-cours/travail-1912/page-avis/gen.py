import html,json,re
exec(open('questions.py',encoding='utf-8').read())
e=lambda t:html.escape(t,quote=True)
def art(q):
    i,g,_,t,f,x,o,c,a=q
    b=''
    for n,tx in o:
        m=[]
        if n==c:m.append('<em class="cons">Mon conseil</em>')
        if n==a.rstrip('!'):m.append('<em class="app">S’applique aujourd’hui'+(' : votre décision' if '!' in a else '')+'</em>')
        b+=f'<button type="button" class="opt" id="o-{i}-{n}" data-q="{i}" data-n="{n}" aria-pressed="false"><b>{n}</b><span>{"<span class=m>"+"".join(m)+"</span>" if m else ""}{e(tx)}</span></button>'
    return (f'<article id="{i}"><h3><i>{i}</i>{e(t)}</h3><div class="corps"><div><p>{e(f)}</p><p class="ex"><strong>Exemple.</strong> {e(x)}</p></div>'
      f'<div class="opts" role="group" aria-label="Choix de {i}">{b}<label for="r-{i}">Votre remarque, si vous voulez</label><textarea id="r-{i}" data-r="{i}" rows="2"></textarea></div></div>'
      +(f'<div class="vues">'+''.join(f'<figure><img src="fenetres/{e(p)}" alt="{e(c2)}" loading="lazy"><figcaption><b>{k}</b> {e(c2)}</figcaption></figure>' for k,(p,c2) in enumerate(IMG[i],1))+'</div>' if i in IMG else '')+'</article>')
sec=''.join(f'<section><h2>{e(n)}</h2>'+''.join(art(q) for q in Q if q[1]==k)+'</section>' for n,k in G)
tu=''.join(f'<li><a href="#{q[0]}" data-t="{q[0]}"><i>{q[0]}</i><span>{e(q[2])}</span><small data-e="{q[0]}"></small></a></li>' for q in Q)
plan=json.dumps([{"id":q[0],"court":q[2],"n":[o[0] for o in q[6]],"c":q[7],"a":q[8]} for q in Q],ensure_ascii=False).replace('<','\\u003c')
s=open('gabarit.html',encoding='utf-8').read().replace('@@SEC@@',sec).replace('@@TU@@',tu).replace('@@PLAN@@',plan).replace('@@NB@@',str(len(Q))).replace('@@TITRE@@','Une question, à votre avis' if len(Q)==1 else f'{len(Q)} questions, à votre avis')
a,b=s.split('<script type="application/json"',1)
h,c=a.split('</style>',1)
c=c.replace('« ','«\u00a0').replace(' »','\u00a0»')
c=re.sub(r' ([:;?!€%])','\u00a0\\1',c)
s=h+'</style>'+c+'<script type="application/json"'+b
assert '@@' not in s
open('index.html','w',encoding='utf-8').write(s);print(len(Q),len(s))
