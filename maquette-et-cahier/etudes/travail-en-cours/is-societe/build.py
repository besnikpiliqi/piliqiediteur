import re,html
B='maquette/maquette-et-cahier/en-cours/'
D=B+'images-module-1d/'
OUT='is-societe/images-module-10-N10.12-'
s=open(D+'images-module-26-N26.23-aide-societe.html').read()
r18=open(B+'images-module-18/R18.1-conseil-et-is-estimation-preparee.html').read()
flashsrc=open(D+'images-module-2-P3-profil-adresse-lien-envoye.html').read()

# En-tête : on garde toutes les feuilles sauf celle propre à l'aide, puis les règles de l'historique.
head=s[:s.index('<body')]
last=list(re.finditer(r'<style[^>]*>.*?</style>',head,re.S))[-1]
assert '.ai{' in last.group()[:400]
head=head[:last.start()]+head[last.end():]
hist=[x for x in re.findall(r'<style[^>]*>(.*?)</style>',r18,re.S) if x.startswith('.tabp .kv li.kvd')]
assert len(hist)==1
head=head.replace('</head>','<style>'+hist[0]+'</style></head>')

body=s[s.index('<body'):]
top=body[:body.index('<main')]
top=top.replace(' class="p26-tronque"','')
top=top.replace(' aria-current="page" data-a="go" type="button"',' data-a="go" type="button"')
def drop(label,t):
    t2,n=re.subn(r'<button class="ni[^"]*"[^>]*>(?:(?!</button>).)*?<span class="nl">'+label+r'</span></button>','',t,flags=re.S)
    assert n==1,label
    return t2
top=drop('Mon expert-comptable',top)
top=drop('Échanges',top)
i=top.index('<span class="nl">Impôts et taxes</span>'); j=top.rindex('<button class="ni"',0,i)
top=top[:j]+'<button aria-current="page" class="ni on"'+top[j+len('<button class="ni"'):]
flash=re.search(r'<div class="flash" role="status"><span class="flash__icone">.*?</svg></span>',flashsrc,re.S).group()
flash+='<div class="flash__corps" style="align-self:center"><p class="flash__titre">Estimation enregistrée.</p></div></div>'

def typo(frag):
    def t(x):
        x=x.replace("'",'’').replace('S. Haddad','S.\u00a0Haddad')
        x=re.sub(r'(?<=\d) (?=\d{3}(?!\d))','\u202f',x)
        x=re.sub(r' (?=[€%:;?»])','\u00a0',x)
        x=x.replace('« ','«\u00a0').replace('n° ','n°\u00a0')
        return x
    frag=re.sub(r'>([^<]+)<',lambda m:'>'+t(m[1])+'<',frag)
    return re.sub(r'value="([^"]*)"',lambda m:'value="'+t(m[1])+'"',frag)

PH='<header class="ph"><div class="pht"><h1>Impôts et taxes</h1><p class="sub">Les impôts de la société, leurs échéances et leur estimation.</p></div></header>'
CFE=re.search(r'<div class="co info">.*?</div></div>(?=</main>)',open(D+'images-module-10-F10.12-impots-et-taxes-quatrieme-acompte.html').read(),re.S).group()

def li(j,m,t,small,amt,chip,cls=''):
    return (f'<li><span class="edt"><b>{j}</b><small>{m}</small></span><span class="et"><b>{t}</b>'
      +(f'<small>{small}</small>' if small else '')+'</span><span class="ea">'
      +(f'<b class="amt">{amt}</b>' if amt else '')+f'<span class="chip{cls}">{chip}</span></span></li>')
def echeances(estime):
    a4=li('15','déc.','Acompte d’impôt sur les sociétés n° 4','Quart de l’impôt 2026' if estime else 'Montant donné par votre estimation','2 850 €' if estime else '','Dans 12 jours',' warn')
    return ('<section class="card"><div class="ch"><h3>Échéances fiscales</h3><button class="fi-btn gray sm" type="button">Noter une échéance</button></div><ul class="ech">'
      +a4
      +li('15','déc.','CFE 2027 (solde)','Échéance notée par la société · avis-cfe-2027.pdf','2 940 €','Notée',' warn')
      +li('20','déc.','TVA de novembre (CA3)','Estimation · déclarée par vous hors de PILIQI, puis notée','10 922,73 €','Dans 17 jours')
      +li('19','janv. 2028','TVA de décembre (CA3)','À déclarer par vous','','Planifié')
      +li('03','mai 2028','Liasse fiscale 2027 (2065 et annexes)','À déposer par vous, hors de PILIQI, puis à noter','','Planifié')
      +li('15','mai 2028','Solde de l’impôt sur les sociétés 2027','Impôt estimé moins les quatre acomptes' if estime else 'Montant donné par votre estimation','26 487 €' if estime else '','Planifié')
      +'</ul><div><div class="acts"><button class="b p s" type="button">Noter un dépôt</button></div></div></section>')

p1=(PH+'<div><section class="card"><div class="ch"><h3>Impôt sur les sociétés 2027</h3></div>'
  '<p><b>Aucune estimation pour 2027.</b></p><p class="muted">PILIQI calcule votre impôt, le prochain acompte et le solde sur votre comptabilité. Vous relisez, puis vous enregistrez.</p>'
  '<div class="acts"><a class="bouton bouton--principal" href="#">Estimer l’impôt</a></div></section>'
  +echeances(False)+'</div>'+CFE)

def champ(i,lab,val,aide,plein=False):
    st=' style="grid-column:1/-1"' if plein else ''
    return f'<label class="fl" for="f{i}"{st}><span>{lab}</span><input id="f{i}" type="text" inputmode="decimal" value="{val}"><small class="muted">{aide}</small></label>'
def case(t): return f'<label class="case13"><input checked type="checkbox"><span>{t}</span></label>'
def kv(l,v,tot=False): return f'<li{" class=\"tot\"" if tot else ""}><span>{l}</span><b>{v}</b></li>'
p2=('<nav class="petit13" aria-label="Fil d’Ariane" style="margin-bottom:10px"><a class="lien-discret" href="#">Impôts et taxes</a> › Estimer l’impôt</nav>'
 '<header class="ph"><div class="pht"><h1>Estimer l’impôt sur les sociétés 2027</h1><p class="sub">PILIQI calcule, vous vérifiez. Rien n’est envoyé aux impôts.</p></div></header>'
 '<div class="grid g2"><section class="card"><div class="ch"><h3>Ce que vous vérifiez</h3></div><div class="stack"><div class="fgrid">'
 +champ(1,'Résultat estimé de décembre (€)','14 975,95','Par défaut : moyenne des 11 premiers mois')
 +champ(2,'Amortissements de l’année (€)','11 162,42','Lus dans le tableau des immobilisations')
 +champ(3,'Réintégrations fiscales (€)','0,00','Amendes, part non déductible…')
 +champ(4,'Déductions fiscales (€)','0,00','Ce que la loi permet de retirer')
 +champ(5,'Impôt de l’exercice 2026 (€)','11 400,00','Lu dans la comptabilité, compte 695 : chaque acompte en est le quart',True)
 +'</div><p class="petit13"><b>Conditions du taux réduit</b> · le taux réduit ne s’applique que si les trois sont cochées</p><div class="cond18">'
 +case('Chiffre d’affaires de l’exercice, ramené à douze mois, d’au plus 10 millions d’euros')
 +case('Capital entièrement libéré')
 +case('Capital détenu de manière continue pour 75 % au moins par des personnes physiques, ou par une société qui remplit les mêmes conditions')
 +'</div></div></section><section class="card"><div class="ch"><h3>Le calcul</h3></div><div class="isres"><ul class="kv">'
 +kv('Résultat comptable au 30/11','164 735,47 €')+kv('+ Résultat estimé de décembre','14 975,95 €')+kv('− Amortissements de l’année','11 162,42 €')
 +kv('+ Réintégrations fiscales','0,00 €')+kv('− Déductions fiscales','0,00 €')+kv('Bénéfice fiscal estimé','168 549,00 €',True)
 +kv('Impôt : 15 % jusqu’à 42 500 €, 25 % au-delà','37 887,00 €')
 +kv('Acomptes déjà versés (mars, juin, septembre), lus dans la comptabilité, compte 444','8 550,00 €')
 +kv('4e acompte du 15/12','2 850,00 €')+kv('Solde estimé au 15/05/2028','26 487,00 €',True)
 +'</ul></div><div class="clair"><span class="clair-k">En clair</span><span>Le 15 décembre, vous versez 2 850 €. Au 15 mai 2028, il restera environ 26 487 € à payer.</span></div>'
 '<p class="muted small">Taux de la table de l’exercice 2027 · CGI, art. 219.</p>'
 '<div class="acts"><a class="bouton bouton--principal" href="#">Enregistrer l’estimation</a><a class="bouton bouton--secondaire" href="#">Annuler</a></div></section></div>')

est=('<section class="card"><div class="ch"><h3>Impôt sur les sociétés 2027</h3></div><div class="big-amt"><small>Estimation de S. Haddad du 03/12/2027</small><b>37 887 €</b></div><ul class="kv">'
 +kv('Bénéfice fiscal estimé','168 549 €')+kv('Acomptes déjà versés','8 550 €')+kv('4e acompte du 15/12','2 850 €')
 +'</ul><div class="clair"><span class="clair-k">En clair</span><span>Estimation de S. Haddad du 03/12/2027 : impôt 37 887 €, acomptes versés 8 550 €, solde estimé 26 487 € au 15/05/2028.</span></div>'
 '<div class="acts"><a class="bouton bouton--secondaire" href="#">Préparer une nouvelle estimation</a></div></section>')
histo=('<div class="tabp" style="margin:0;padding:0"><section class="card"><div class="ch"><h3>Historique des estimations</h3></div><ul class="kv"><li class="kvd"><span class="kvd-t"><b>Estimation du 03/12/2027</b> par S. Haddad</span><span class="chip info s">En cours</span></li></ul></section></div>')
p3=(PH+'<div class="grid g2"><div style="min-width:0">'+est+histo+'</div>'+echeances(True)+'</div>'+CFE)

for name,main,title,fl in [('impots-et-taxes-a-estimer',p1,'Impôts et taxes',''),('estimer-l-impot',p2,'Estimer l’impôt',''),('impots-et-taxes-estimation-enregistree',p3,'Impôts et taxes',flash)]:
    h=re.sub(r'<title>.*?</title>',f'<title>{title}</title>',head)
    h,n=re.subn(r'<meta content="Aide et contact · société" name="description"/>',f'<meta content="{title} · société" name="description"/>',h); assert n==1
    t=top.replace('</header><div class="shell">','</header>'+fl+'<div class="shell">',1) if fl else top
    open(OUT+name+'.html','w').write(h+t+'<main class="main" id="main">'+typo(main)+'</main></div></div></body></html>')
