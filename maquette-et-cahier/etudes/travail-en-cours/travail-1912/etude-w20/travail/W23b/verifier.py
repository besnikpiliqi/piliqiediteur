import re,os,sys
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/images-module-14/'
AV='/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W23b/avant/'
PAGES=['R14.1-journal-ventes','R14.1-mois-par-mois']
pb=0
def pbl(m):
    global pb; pb+=1; print('  PROBLÈME :',m)
def norm(s): return s.replace('\u202f',' ').replace('\u00a0',' ')
def sans(t):
    t=re.sub(r'<aside class="annotation".*?</aside>','',t,flags=re.S)
    t=re.sub(r'<style id="w23b">.*?</style>','',t,flags=re.S)
    return t
def euros(t): return set(norm(x) for x in re.findall(r'\d[\d\u202f]*,\d\d\u00a0€',t))
def pieces(t): return set(re.findall(r'\b[A-Z]{1,3}-[A-Z]{3}-2027-\d+',t))
def val(s): 
    s=norm(s).replace('−','-').replace('€','').replace(' ','').replace(',','.'); return round(float(s)*100)
for n in PAGES:
    print(n)
    a=open(AV+n+'.html',encoding='utf-8').read(); b=open(EC+n+'.html',encoding='utf-8').read()
    ta=re.search(r'<title>(.*?)</title>',a).group(1); tb=re.search(r'<title>(.*?)</title>',b).group(1)
    if ta!=tb: pbl('titre différent')
    sa,sb=sans(a),sans(b)
    k='<div class="bar14">'
    ia,ib=sa.index(k),sb.index(k)
    if sa[:ia]!=sb[:ib]: pbl('HTML avant le choix de l’exercice différent')
    m='class="mois14"'
    ja=sa.index('</div>',sa.index(m)); jb=sb.index('</div>',sb.index(m))
    if sa[ia:ja]!=sb[ib:jb]: pbl('choix de l’exercice et mois différents')
    ea,eb=euros(sa),euros(sb)
    for x in sorted(ea-eb): pbl('montant perdu '+x)
    pa,pn=pieces(sa),pieces(sb)
    for x in sorted(pa-pn): pbl('pièce perdue '+x)
    print('  montants avant',len(ea),'pièces avant',len(pa),'| après',len(eb),len(pn))
    corps=re.sub(r'<aside class="annotation".*?</aside>','',b,flags=re.S)
    corps=re.sub(r'<style.*?</style>','',corps,flags=re.S)
    for mot in ['ajout','correction','data-etiquette','marque','class="ajout','Correction proposée']:
        if re.search(r'class="[^"]*\b(ajout|ajout-col|ajout-ligne|correction[\w-]*|marque[\w-]*)\b',corps) or 'data-etiquette' in corps: pbl('marque de travail à l’écran'); break
    if 'Corrigé le 20/12/2026' not in b: pbl('ligne Corrigé absente')
    pg=os.path.getmtime(EC+n+'.html')
    for v in ['clair','sombre']:
        for w in ['1280','390']:
            f=EC+f'{n}-{v}-{w}.webp'
            if not os.path.exists(f) or os.path.getmtime(f)<pg: pbl('image plus ancienne que la page : '+os.path.basename(f))
    if n=='R14.1-journal-ventes':
        for x in ['Ventes','Achats','Encaissements','Clôtures de caisse']:
            if f'{x}<span class="n">' not in b: pbl('onglet '+x)
        if 'Avoirs<span class="n">' in b: pbl('onglet Avoirs')
        for x in ['Préparer le ZIP du mois','Exporter','Afficher les 40 lignes suivantes de la page','Page 1 sur 2','Total</b> · 60 lignes','Établissement','Nom sur la pièce']:
            if x not in b: pbl('absent : '+x)
        if b.count('<tr><td data-l="Date">')!=10: pbl('10 lignes attendues')
        if len(re.findall(r'<table class="cpt-t',b))!=1 or b.count('<section class="cpt-card"')!=1: pbl('une seule carte attendue')
    else:
        kp={}
        for l,v in re.findall(r'<span class="l">([^<]*?)(?:<details.*?</details>)?</span><span class="v">([^<]*)</span>',b,re.S): kp[l]=v
        for l in ['Ventes HT','TVA collectée','Achats HT','TVA déductible','Écart de TVA','Encaissé','Stock à la fin du mois','Marge à 20 %']:
            if l not in kp: pbl('chiffre absent : '+l)
        if not pb or True:
            try:
                if val(kp['Écart de TVA'])!=val(kp['TVA collectée'])-val(kp['TVA déductible']): pbl('écart faux')
                nov=re.findall(r'<td class="r" data-l="Achats HT">([^<]*)</td>',b)[-1]
                if val(nov)!=val(kp['Achats HT']): pbl('Achats HT ≠ ligne novembre')
                # somme des cartes
                i0=b.index('class="cpt-etabs-g"'); cards=b[i0:b.index('<p class="petit13">',i0)]
                ht=[val(x) for x in re.findall(r'<span class="v">([^<]*)HT</span>',cards.replace('\u00a0HT',' HT'))]
                ven=[val(x.replace(' HT','')) for x in re.findall(r'<span class="v">([^<]* HT)</span>',cards.replace('\u00a0HT',' HT'))]
                print('  lignes HT carte:',len(ven))
                if sum(ven[:3])!=val(kp['Ventes HT']): pbl('cartes ventes ≠ Ventes HT')
                if sum(ven[3:5])!=val(kp['Achats HT']): pbl('cartes achats ≠ Achats HT')
                modes=[val(x) for x in re.findall(r'<span class="l">(?:Carte bancaire|Espèces|Virement|Chèque)</span><span class="v">([^<]*)</span>',cards)]
                if sum(modes)!=val(kp['Encaissé']): pbl('modes ≠ Encaissé')
                tv=[val(x) for x in re.findall(r'<span>(?:20|5,5) %\u00a0?<b>([^<]*)</b></span>',cards)] or [val(x) for x in re.findall(r'<b>([^<]*€)</b></span>',cards)]
                print('  TVA par taux dans la carte :',tv)
                if tv[:2] and sum(tv[:2])!=val(kp['TVA collectée']): pbl('TVA collectée par taux ≠ tuile')
                if len(tv)>=4 and sum(tv[2:4])!=val(kp['TVA déductible']): pbl('TVA déductible par taux ≠ tuile')
                if val(re.search(r'cpt-mt">([^<]*) <small',cards).group(1))!=val(kp['Ventes HT']): pbl('HT vendus ≠ Ventes HT')
            except Exception as e: pbl('contrôle des sommes : '+repr(e))
        if 'Rien à vérifier' not in b: pbl('Rien à vérifier absent')
        for x in ['Voir l’état du stock à une date','Mois par mois · exercice 2027']:
            if x not in b: pbl('absent : '+x)
print('FIN :',pb,'problème(s)')
