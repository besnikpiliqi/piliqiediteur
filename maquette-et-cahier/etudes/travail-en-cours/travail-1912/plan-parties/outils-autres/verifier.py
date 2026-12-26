"""Contrôle de decoupage/autres.json, à la manière de outils/appliquer_decoupage.py, limité aux anciennes
parties de ce groupe (acces, editeur, site-public, communs)."""
import csv, json, re
from collections import defaultdict, Counter
P='/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
H='/tmp/claude-0/s/776445562285/scratchpad/historique/parties'
d=json.load(open(f'{P}/decoupage/autres.json',encoding='utf-8'))
assert set(d)=={'groupe','parties','parties_d_autres_espaces','communs_proposes','ecrans','regles','remarques'}, set(d)
pb=[]
parties={}
for p in d['parties']:
    assert set(p)=={'id','titre','espace','boutons','vient_de','description','paths','communs','lots'}, p['id']
    if p['id'] in parties: pb.append('double '+p['id'])
    if not re.fullmatch(r'(acces|etablissement|societe|cabinet|editeur|site-public|commun)/[a-z0-9-]+',p['id']): pb.append('mal formé '+p['id'])
    if p['espace']!=p['id'].split('/')[0]: pb.append('espace '+p['id'])
    for b in p['boutons']:
        assert set(b)=={'libelle','sorte','comptes'}
        if b['sorte'] not in ('entrée de menu','onglet du dossier','étape','sous-menu','page hors menu','page publique','sans bouton'): pb.append('sorte '+b['sorte'])
    for l in p['lots']:
        if not re.fullmatch(r'L\d+',l): pb.append('lot '+l)
    parties[p['id']]=p
communs={}
for c in d['communs_proposes']:
    assert set(c)=={'id','sujet','vient_de','paths','taille_estimee'}
    communs[c['id']]=c
    if c['taille_estimee']>=40000: pb.append('commun trop grand '+c['id'])
    if c['id'] in parties: pb.append('commun et partie de même id '+c['id'])
tout=dict(parties); tout.update(communs)
for p in d['parties']:
    for c in p['communs']:
        if c not in communs: pb.append(f"{p['id']} : commun inconnu {c}")
anc=defaultdict(set)
for pid,p in tout.items():
    for v in p['vient_de']:
        anc[v.replace('commun/','commun:') if v.startswith('commun/') else v].add(pid); anc[v].add(pid)
mien=lambda a: a.startswith(('acces/','editeur/','site-public/','commun:','commun/'))
for v in anc:
    if not mien(v): pb.append('vient_de hors du groupe : '+v)
rr={}; re_={}
for r in d['regles']:
    if r['id'] in rr: pb.append('ligne deux fois '+r['id'])
    rr[r['id']]=r['partie']
    if r['partie'] not in tout: pb.append('partie inconnue '+r['partie'])
for e in d['ecrans']:
    if e['chemin'] in re_: pb.append('écran deux fois '+e['chemin'])
    re_[e['chemin']]=e['partie']
    if e['partie'] not in tout: pb.append('partie inconnue '+e['partie'])
lignes=list(csv.DictReader(open(f'{P}/donnees/lignes-regles.tsv',encoding='utf-8'),delimiter='\t'))
ids={l['id'] for l in lignes}
for i in rr:
    if i not in ids: pb.append('ligne inconnue '+i)
ecr=list(csv.DictReader(open(f'{H}/ecrans-par-partie.tsv',encoding='utf-8'),delimiter='\t'))
chem={e['chemin'] for e in ecr}
for c in re_:
    if c not in chem: pb.append('écran inconnu '+c)
def nouvelle(a,expl,quoi):
    if expl: return expl
    c=anc.get(a,set())
    if len(c)==1: return next(iter(c))
    pb(f'{quoi} : {a} -> {sorted(c)}') if False else pb.append(f'{quoi} : {a} -> {sorted(c)}')
    return ''
part={}
for l in lignes:
    a=l['partie_etude']
    if l['id'] in rr: part[l['id']]=rr[l['id']]; continue
    if a=='en-tête' or not mien(a): continue
    part[l['id']]=nouvelle(a,None,'ligne '+l['id'])
pe={}
for e in ecr:
    a=e['partie proposée']
    if e['chemin'] in re_: pe[e['chemin']]=re_[e['chemin']]; continue
    if not mien(a): continue
    pe[e['chemin']]=nouvelle(a,None,'écran '+e['chemin'])
anciennes={l['partie_etude'] for l in lignes if mien(l['partie_etude'])}|{e['partie proposée'] for e in ecr if mien(e['partie proposée'])}
for a in sorted(anciennes):
    if a not in anc: pb.append('ancienne sans suite '+a)
# changee
for l in lignes:
    if l['etat']=='changee' and mien(l['partie_etude']) and l['id'] not in rr: pb.append('changee non listée '+l['id'])
# vides
nr=Counter(part.values()); ne=Counter(pe.values())
for pid in parties:
    if not nr[pid] and not ne[pid]: pb.append('partie vide '+pid)
# sous-puces
src={}
def L(f):
    if f not in src: src[f]=open(f'/home/user/piliqiediteur/.claude/rules/{f}',encoding='utf-8').read().split('\n')
    return src[f]
allp={l['id']:l['partie_etude'] for l in lignes}
sous=[]
for i,p in part.items():
    f,n=i.rsplit(':',1); s=L(f); n=int(n); t=s[n-1]; ind=len(t)-len(t.lstrip(' '))
    if ind==0 or not t.lstrip().startswith(('- ','* ')): continue
    for k in range(n-2,-1,-1):
        if s[k].strip() and len(s[k])-len(s[k].lstrip(' '))<ind:
            m=f'{f}:{k+1}'; pm=part.get(m,'(autre groupe : '+allp.get(m,'?')+')')
            if pm!=p: sous.append(f'{i} [{p}] mère {m} [{pm}]')
            break
# mères ici, filles ailleurs
for l in lignes:
    i=l['id']
    if i in part: continue
    f,n=i.rsplit(':',1); s=L(f); n=int(n); t=s[n-1]; ind=len(t)-len(t.lstrip(' '))
    if ind==0 or not t.lstrip().startswith(('- ','* ')): continue
    for k in range(n-2,-1,-1):
        if s[k].strip() and len(s[k])-len(s[k].lstrip(' '))<ind:
            m=f'{f}:{k+1}'
            if m in part: sous.append(f'{i} [autre groupe : {l["partie_etude"]}] mère {m} [{part[m]}]')
            break
print(len(pb),'problème(s)'); print('\n'.join(pb[:50]))
print('sous-puces séparées de leur mère :',len(sous)); print('\n'.join(sous))
print('lignes par partie :'); 
for pid in list(parties)+list(communs): print(f'  {pid}\t{nr[pid]}\t{ne[pid]}')
