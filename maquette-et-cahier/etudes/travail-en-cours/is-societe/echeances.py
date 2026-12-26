EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/images-module-1d/images-module-10-'
def li(j,m,t,s,c,mt='',w=False): return f'<li><span class="edt"><b>{j}</b><small>{m}</small></span><span class="et"><b>{t}</b><small>{s}</small></span><span class="ea">'+(f'<b class="amt">{mt}</b>' if mt else '')+f'<span class="chip{" warn" if w else ""}">{c}</span></span></li>'
P={'E10.5-impots-et-taxes':(('<ul class="ech">','<ul class="ech">'+li('15','déc.','Acompte d’impôt sur les sociétés n° 4','À payer par vous sur impots.gouv.fr : le quart de l’impôt de 2026','Dans 12 jours',w=True)),
 ('</li></ul><p class="phrase-grise"','</li>'+li('19','janv. 2028','TVA de décembre (CA3)','À déclarer par vous, hors de PILIQI, puis à noter','Planifié')+li('03','mai 2028','Liasse fiscale 2027 (2065 et annexes)','À déposer par vous, hors de PILIQI, puis à noter','Planifié')+li('15','mai 2028','Solde de l’impôt sur les sociétés 2027','À payer par vous sur impots.gouv.fr','Planifié')+'</ul><p class="phrase-grise"')),
'E10.5-impots-et-taxes-cabinet':(('Acompte d’impôt sur les sociétés n°4</b><small>Échéance notée par Claire D., Cabinet Exemple · avis-acompte-4.pdf','Acompte d’impôt sur les sociétés n° 4</b><small>Montant donné par l’estimation de Claire D., Cabinet Exemple'),
 ('</li></ul><p class="phrase-grise"','</li>'+li('19','janv. 2028','TVA de décembre (CA3)','Préparée par votre expert-comptable, télétransmise après votre accord','Planifié')+li('03','mai 2028','Liasse fiscale 2027 (2065 et annexes)','Préparée par votre expert-comptable, déposée hors de PILIQI, puis notée','Planifié')+li('15','mai 2028','Solde de l’impôt sur les sociétés 2027','Montant donné par l’estimation de votre expert-comptable','Planifié')+'</ul><p class="phrase-grise"'))}
for p,L in P.items():
    s=open(EC+p+'.html',encoding='utf-8').read()
    for a,b in L: assert s.count(a)==1,(p,a,s.count(a)); s=s.replace(a,b)
    open(EC+p+'.html','w',encoding='utf-8').write(s); print(p,'ok')
