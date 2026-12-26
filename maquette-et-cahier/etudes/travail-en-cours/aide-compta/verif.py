"""Contrôle des chapitres du guide. python3 -I verif.py [id…] : forme, libellés exacts, champs oubliés, écritures équilibrées, règles existantes. python3 -I verif.py --tout : aussi les champs des pages de comptabilité qu'aucun chapitre n'explique."""
import json,re,sys,os,glob,importlib.util
D='/tmp/claude-0/s/776445562285/scratchpad/aide-compta/'; R='/tmp/claude-0/s/776445562285/scratchpad/'
sp=importlib.util.spec_from_file_location('champs',D+'champs.py'); ch=importlib.util.module_from_spec(sp); sp.loader.exec_module(ch)
REG=set(); 
for r,_,fs in os.walk('/home/user/piliqiediteur/.claude/rules'):
    for f in fs: REG|=set(re.findall(r'\[([A-Z]{3}\d+)\]',open(os.path.join(r,f),encoding='utf-8').read()))
PAGE={}
for l in open(R+'plan-parties/donnees/dossiers-ecrans.tsv',encoding='utf-8'):
    c=l.rstrip('\n').split('\t')
    if len(c)>7 and c[0] in('societe','etablissement'): PAGE[(c[0],c[1])]=c[7]
n=lambda s:re.sub(r'\s+',' ',s.replace('\u00a0',' ').replace('\u202f',' ').replace("'",'’').replace('*',' ')).strip().lower()
CACHE={}
def champs(e):
    k=('etablissement',e[1:]) if e.startswith('E') else ('societe',e)
    if k not in PAGE: return None
    if PAGE[k] not in CACHE: CACHE[PAGE[k]]=[(t,n(l)) for t,l,_ in ch.page(PAGE[k])] if os.path.exists(ch.EC+PAGE[k]) else []
    return CACHE[PAGE[k]]
INTERDITS=[r'\bmagasins?\b',r'\bAPI\b',r'OCR',r'en cours de développement',r'bientôt',r'\bdésormais\b',r'nouveauté']
def un(p):
    d=[]; 
    try: x=json.load(open(p,encoding='utf-8'))
    except Exception as e: return [f'JSON illisible : {e}'],None
    for k in('id','titre','moment','but','regles','groupes'):
        if k not in x: d.append('manque la clé '+k)
    if x.get('id')!=os.path.basename(p)[:-5]: d.append('id différent du nom du fichier')
    ec=x.get('ecrans') or []; tous=[]
    for e in ec:
        c=champs(e)
        if c is None: d.append(f'écran {e} inconnu'); continue
        tous+=c
    dits=[]
    for g in x.get('groupes',[]):
        for f in g['champs']:
            dits.append(n(f['c']))
            for k in('c','q'):
                if not f.get(k): d.append(f'champ sans {k} : {f}')
            for k,m in(('q',260),('o',160),('e',90),('a',220)):
                if len(f.get(k) or '')>m: d.append(f'trop long ({k}, {len(f[k])} caractères, {m} au plus) : {f["c"]}')
            if tous and not f.get('libre') and not any(l.startswith(n(f['c'])) for _,l in tous): d.append(f'libellé absent des écrans donnés : « {f["c"]} »')
    hors=[n(h[0]) for h in x.get('hors',[])]
    man=[]
    for t,l in tous:
        if l in('?',''): continue
        if ch.JETE.search(l): continue
        if any(l.startswith(k) for k in dits+hors): continue
        if l not in man: man.append(l)
    for l in man: d.append(f'champ de l’écran pas expliqué : « {l[:110]} »')
    v=lambda s:round(float(re.sub(r'[\s\u00a0\u202f]','',s).replace(',','.'))*100) if s else 0
    for r in x.get('exemples',[]):
        e=r.get('ecriture') or []
        if e:
            try: a,b=sum(v(l[2]) for l in e),sum(v(l[3]) for l in e)
            except Exception as er: d.append(f'écriture illisible ({r["t"]}) : {er}'); continue
            if a!=b: d.append(f'écriture déséquilibrée ({r["t"]}) : {a/100} / {b/100}')
    for r in x.get('regles',[]):
        if r not in REG: d.append('règle inconnue '+r)
    t=json.dumps(x,ensure_ascii=False)
    for m in INTERDITS:
        if re.search(m,t): d.append('mot à éviter : '+m)
    return d,x
if __name__=='__main__':
    a=[i for i in sys.argv[1:] if not i.startswith('--')]; F=[D+f'chapitres/{i}.json' for i in a] or sorted(glob.glob(D+'chapitres/*.json')); tot=0; T=[]
    for p in F:
        d,x=un(p) if os.path.exists(p) else (['fichier absent'],None); tot+=len(d); T.append(x); print(os.path.basename(p)[:-5],'·',len(d),'défaut(s)'); [print('   -',i) for i in d]
    if '--tout' in sys.argv:
        dits=[n(f['c']) for x in T if x for g in x['groupes'] for f in g['champs']]+[n(h[0]) for x in T if x for h in x.get('hors',[])]
        S=json.load(open(D+'champs.json',encoding='utf-8')); m=0
        for s in S:
            if s.split('/')[1] not in 'parametres-fiscaux fournisseurs charges recettes tva declaration-ca3 credit-de-tva-et-prorata guichet-unique-oss impots-et-taxes livres-du-micro-entrepreneur tenue-de-l-exercice ecritures grand-livre-et-balance lettrage banque immobilisations remunerations associes-et-dividendes cloture-de-l-exercice controles'.split(): continue
            for l,v in S[s].items():
                if not any(n(l).startswith(k) for k in dits): m+=1; print('  sans explication ·',s,'·',l[:90],'·',','.join(v['ecrans'][:4]))
        print('champs sans explication :',m); tot+=m
    print('TOTAL',tot); sys.exit(1 if tot else 0)
