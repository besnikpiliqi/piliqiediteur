# corrections de texte des écrans, dans le texte visible seulement : ecrans.py [--ecrit]
import sys,re,glob,html,pathlib,concurrent.futures as cf
EC=pathlib.Path('/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours'); W='--ecrit' in sys.argv
SP='[ \u00a0\u202f]'; NB='\u00a0'; NN='\u202f'
def eu(c,sep):
    e,d=divmod(c,100); s=f'{e:,}'.replace(',',sep); return s+(f',{d:02d}')
def ttc(m,garde):
    brut=re.sub(SP,'',m); dec=',' in brut; c=round(float(brut.replace(',','.'))*100); t=c*12//10
    sep=next((x for x in m if x in ' \u00a0\u202f'),NN); r=eu(t,sep)
    return r if dec else r[:-3]
A=re.compile(rf'(\d{{1,3}}(?:{SP}\d{{3}})*(?:,\d\d)?)({SP}€{SP})HT(?={SP}par{SP}mois|{SP}:|{SP}depuis|{SP}restant)')
def nodes(t): return re.split(r'((?s:<(?:style|script)\b.*?</(?:style|script)>)|<[^>]+>)',t)
LIST={'890,00 €','1 200,00 €','780,00 €','598,00 €','600,00 €','450,00 €'}
def norm(s): return re.sub(r'\s+',' ',re.sub(SP,' ',html.unescape(s))).strip()
def un(f):
    t=open(f,encoding='utf-8').read(); b=pathlib.Path(f).name; o=t; n=nodes(t)
    hono=bool(re.search(r'N17\.5-honoraires|WC7-ajouter-des-honoraires',b)); mis=('R17.4-' in b)
    if not(hono or mis or re.search('(?:780|890|1.100)(?:,00)?.€.HT.par',t)) and 'annuler-une-cession' not in b and 'liste-des-procedures' not in b and 'rembourser-le-credit' not in b: return None
    prev=''; tete=False
    for i in range(0,len(n),2):
        s=n[i]
        if not s.strip(): continue
        x=html.unescape(s) if '&nbsp;' in s or '&#' in s else s
        y=A.sub(lambda m:(ttc(m[1],0)+m[2]+'TTC') if mis or re.sub(SP,'',m[1]).split(',')[0] in('780','890','1100') else m[0],x)
        v=norm(y)
        if hono or mis:
            suite=next((norm(n[k]) for k in range(i+2,len(n),2) if n[k].strip()),'')
            if v=='Montant HT' and (suite in('État','Motif') or 'WC7-' in b): y=y.replace('HT','TTC')
            if v in LIST and prev!='Montant HT': y=re.sub(rf'\d{{1,3}}(?:{SP}\d{{3}})*,\d\d',lambda m:ttc(m[0],0),y)
            if 'h à 92,00' in v: y=y.replace('92,00','110,40')
            y=y.replace('Montants hors taxe','Montants TTC').replace('Les montants saisis sont hors taxe','Les montants saisis sont TTC')
        if 'annuler-une-cession' in b:
            if v.startswith('Question ouverte'): y='Une cession enregistrée par erreur s’annule sur la demande écrite du propriétaire, par deux opérateurs, tant que rien n’a été fait ensuite dans l’établissement : aucun document, aucun paiement, aucun mouvement de stock.'
            if v.startswith('Courrier recommandé revenu'): y='Demande écrite du propriétaire du 02/12/2027 : « Cession » choisie au lieu de « Fermeture temporaire » ; dossier de l’éditeur 2027-114.'
            y=y.replace('avis-de-retour-2027-114.pdf','demande-du-proprietaire-2027-114.pdf')
            if v=='Cession annulée.': y='Cession annulée : l’établissement est de nouveau ouvert, son stock revient à la même quantité et à la même valeur.'
        if y!=x: n[i]=y
        if v: prev=v
    r=''.join(n)
    if 'liste-des-procedures' in b: r=re.sub(r'\s*<(\w+)\b[^>]*>\s*Question ouverte\s*</\1>','',r)
    if r==o: return None
    if W: open(f,'w',encoding='utf-8').write(r)
    a,c=nodes(o),nodes(r); d=[(norm(p),norm(q)) for p,q in zip(a[::2],c[::2]) if p!=q] if len(a)==len(c) else [('nœuds',str(len(a)-len(c)))]
    return b,f,d
if __name__=='__main__':
    fs=[f for f in glob.glob(str(EC/'images-module*/*.html')) if not pathlib.Path(f).name.startswith('depart-')]
    with cf.ProcessPoolExecutor(8) as ex: R=[x for x in ex.map(un,fs,chunksize=30) if x]
    print(len(R),'pages')
    for b,f,d in R: print(b[:80],'|',' ; '.join(f'{p[:60]} → {q[:70]}' for p,q in d[:9]))
    open('/dev/shm/ecrans-changes.txt','w').write('\n'.join(f.split('en-cours/')[1] for b,f,d in R))
