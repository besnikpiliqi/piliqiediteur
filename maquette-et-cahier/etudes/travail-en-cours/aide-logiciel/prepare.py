"""Corpus des noms visibles (noms.txt), anciennes réponses relues par id (anciennes.json) et dossiers des groupes (groupes/G*.json)."""
import json,os,re,csv,html,collections
from concurrent.futures import ProcessPoolExecutor
S='/tmp/claude-0/s/776445562285/scratchpad/'; E=S+'maquette/maquette-et-cahier/en-cours/'
def tous(p):
    t=open(E+p,encoding='utf8',errors='replace').read(); h=t[t.find('<body'):]
    h=re.sub(r'<svg.*?</svg>','',h,flags=re.S); h=re.sub(r'<(style|script)\b.*?</\1>','',h,flags=re.S); a=' | '.join(re.findall(r'(?:placeholder|aria-label|title)="([^"]+)"',h))
    h=re.sub(r'</?(?:b|i|em|strong|span|u|small)\b[^>]*>','',h); h=re.sub(r'<[^>]+>','|',h); return {re.sub(r'\s+',' ',html.unescape(x)).strip() for x in (h+'|'+a).split('|')}
if __name__=='__main__':
    L=[r['chemin'] for r in csv.DictReader(open(S+'plan-parties/donnees/dossiers-ecrans.tsv',encoding='utf-8'),delimiter='\t') if r['dossier'] in('etablissement','societe','connexion')]
    s=set()
    with ProcessPoolExecutor() as ex:
        for x in ex.map(tous,L,chunksize=30): s|=x
    s={x for x in s if 1<len(x)<400}; open('noms.txt','w',encoding='utf-8').write('\n'.join(sorted(s))); print(len(L),'pages',len(s),'textes')
    A={}
    for i in range(1,6):
        for x in json.load(open(S+f'site-bleu/questions/relu/G{i}.json')): A[x['id']]={k:x[k] for k in('r','pas','mots','regles','doute')}
    for x in json.load(open(S+'site-bleu/src/questions.json'))['questions']:
        if x['id'] not in A: A[x['id']]={'r':x.get('r') or [re.sub(r'<[^>]+>','',x.get('html',''))],'pas':x.get('pas',[]),'mots':x['mots'],'regles':x['regles'],'doute':''}
    json.dump(A,open('anciennes.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
    T=json.load(open('titres.json')); P=json.load(open('parties.json'))
    poids=collections.Counter(); nb=collections.Counter(x['partie'] for x in T)
    for p in P:
        b='/home/user/piliqiediteur/.claude/rules/'+p; poids[p]=nb[p]*1500+sum(os.path.getsize(b+s+'.md') for s in('','.regles-2') if os.path.exists(b+s+'.md'))+os.path.getsize('ecrans/'+p.replace('/','-')+'.txt')
    ordre=[p for p in dict.fromkeys(x['partie'] for x in T)]; N=8; cible=sum(poids[p] for p in ordre)/N; G=[[]]; c=0
    for p in ordre:
        if c+poids[p]/2>cible and len(G)<N: G.append([]); c=0
        G[-1].append(p); c+=poids[p]
    os.makedirs('groupes',exist_ok=True)
    for i,g in enumerate(G,1):
        d=[{'partie':p,'titre':P[p]['titre'],'regles':[p+s+'.md' for s in('','.ecrans','.regles-2') if os.path.exists('/home/user/piliqiediteur/.claude/rules/'+p+s+'.md')],'ecrans':'ecrans/'+p.replace('/','-')+'.txt','boutons':sorted({b['b'] for b in P[p]['boutons'] if not b['q'].startswith(('Bouton de la page du fond','Carte de la page du fond','Bouton du profil'))}),'questions':[dict(x,ancienne=A.get(x['id'])) if 'reprise' in x else x for x in T if x['partie']==p]} for p in g]
        json.dump(d,open(f'groupes/G{i}.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
        print(f'G{i}',sum(len(x['questions']) for x in d),'questions',sum(len(x['boutons']) for x in d),'boutons',round(sum(poids[p] for p in g)/1000),'k',', '.join(p.split('/')[1] for p in g))
