"""Contrôle d'un groupe : python3 -I verifier.py G1 [brut|relu]. Dit ce qui manque, est trop long, interdit, inventé, ou quel bouton n'est expliqué nulle part."""
import json,re,sys,os,glob
os.chdir('/tmp/claude-0/s/776445562285/scratchpad/aide-logiciel')
g=sys.argv[1]; d=sys.argv[2] if len(sys.argv)>2 else 'brut'
N=lambda s:re.sub(r'\s+',' ',s.replace('’',"'").replace('\u202f',' ').replace('\xa0',' ')).strip().lower()
noms=N(open('noms.txt',encoding='utf-8').read().replace('\n',' | ')); P=json.load(open('parties.json'))
noms+=' | '+' | '.join(N(b['b']) for x in P.values() for b in x['boutons'])+' | '+' | '.join(N(x['titre']) for x in P.values())
R='/home/user/piliqiediteur/.claude/rules/'; ids=set(re.findall(r'\[([A-Z]{3}\d+)\]',''.join(open(f,encoding='utf-8').read() for f in glob.glob(R+'*/*.md'))))
G=json.load(open(f'groupes/{g}.json')); A={x['id']:x for x in json.load(open(f'{d}/{g}.json'))}; EX=json.load(open(f'{d}/{g}-ecartes.json')) if os.path.exists(f'{d}/{g}-ecartes.json') else {}
INT=r"certifi|certificat|magasin|gagne|aucun autre logiciel|le seul logiciel|intelligence artificielle|\bClaude\b|\bPiliqi\b|\bpiliqi\b|assistance (comprise|gratuite|payante)|SIREN déjà|isol(é|ation)|double opérateur|\bUTC\b|jeton|\bCSV\b.*\btable\b|foyer fiscal|en général|\bserveur\b"
ETAB=r"autres? établissements?|vos établissements|chaque établissement|plusieurs établissements|un autre établissement|espace de la société"
n=0
def dit(i,m):
    global n; n+=1; print(' -',i,':',m)
for p in G:
    couverts=set()
    ou=p['questions'][0]['ou'] if p['questions'] else p['partie'].split('/')[0]; prevues={q['id'] for q in p['questions']}
    for q in p['questions']+[{'id':x['id'],'ou':ou,'q':x['q']} for x in A.values() if x['partie']==p['partie'] and x['id'] not in prevues]:
        a=A.get(q['id'])
        if not a: dit(q['id'],'ABSENTE'); continue
        t=' '.join(a['r']+a['pas']); m=len(re.findall(r"[\wÀ-ÿ’'%€-]+",t)); couverts|=set(a.get('gestes',[]))
        if not 12<=m<=95: dit(q['id'],f'{m} mots (12 à 95)')
        for k in re.findall(INT,t): dit(q['id'],f'mot interdit « {k if isinstance(k,str) else k[0]} »')
        if re.search(INT,t) and not re.findall(INT,t)[0]: dit(q['id'],'mot interdit')
        if q['ou']=='etablissement' and re.search(ETAB,t+q['q'],re.I): dit(q['id'],'parle d’un autre établissement ou de l’espace de la société : '+re.search(ETAB,t+q['q'],re.I).group(0))
        for c in re.findall(r'« ([^»]+?) »',t.replace('\u202f',' ').replace('\xa0',' ')):
            if N(c) not in noms: dit(q['id'],f'« {c} » : ce nom ne se lit sur aucun écran')
        if '"' in t or "'" in t: dit(q['id'],'guillemet ou apostrophe droit')
        if not a['regles']: dit(q['id'],'aucune règle')
        for k in a['regles']:
            if k not in ids: dit(q['id'],k+' n’existe pas')
    for b in p['boutons']:
        if b not in couverts and b not in EX.get(p['partie'],{}): dit(p['partie'],f'bouton « {b} » : aucune réponse ne le porte dans « gestes » et il n’est pas écarté')
    for b in couverts-set(p['boutons']): dit(p['partie'],f'geste « {b} » absent de la liste des boutons de cette partie')
print(g,len(A),'réponses,',n,'à voir')
