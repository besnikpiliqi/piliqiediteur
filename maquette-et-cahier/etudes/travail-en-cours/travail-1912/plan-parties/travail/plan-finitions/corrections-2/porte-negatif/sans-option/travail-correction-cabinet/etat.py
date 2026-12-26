"""Calcule la destination actuelle de chaque ligne et écran (tous groupes), comme appliquer_decoupage.py."""
import csv, json, glob, os
from collections import defaultdict
P='/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
H='/tmp/claude-0/s/776445562285/scratchpad/historique/parties'
def charger(remplacer=None):
    groupes={}
    for f in sorted(glob.glob(f'{P}/decoupage/*.json')):
        g=os.path.basename(f)[:-5]
        groupes[g]=json.load(open(f,encoding='utf-8'))
    if remplacer:
        for g,f in remplacer.items(): groupes[g]=json.load(open(f,encoding='utf-8'))
    anc=defaultdict(set); parties={}
    for g,d in groupes.items():
        for p in d['parties']:
            parties[p['id']]=(g,p)
            for v in p['vient_de']: anc[v].add(p['id'])
        for c in d.get('communs_proposes',[]):
            parties[c['id']]=(g,c)
            for v in c.get('vient_de',[]): anc[v].add(c['id'])
    rr={};re_={}
    rrg={};reg={}
    for g,d in groupes.items():
        for r in d.get('regles',[]): rr[r['id']]=r['partie']; rrg.setdefault(r['id'],[]).append((g,r['partie']))
        for e in d.get('ecrans',[]): re_[e['chemin']]=e['partie']; reg.setdefault(e['chemin'],[]).append((g,e['partie']))
    L=list(csv.DictReader(open(f'{P}/donnees/lignes-regles.tsv',encoding='utf-8'),delimiter='\t'))
    E=list(csv.DictReader(open(f'{H}/ecrans-par-partie.tsv',encoding='utf-8'),delimiter='\t'))
    def dest(old,expl):
        if expl: return expl
        s=anc.get(old,set())
        if len(s)==1: return next(iter(s))
        return '?'+'|'.join(sorted(s))
    DL={};DE={}
    for l in L:
        if l['partie_etude']=='en-tête' and l['id'] not in rr: DL[l['id']]='en-tête'; continue
        DL[l['id']]=dest(l['partie_etude'],rr.get(l['id']))
    for e in E:
        DE[e['chemin']]=dest(e['partie proposée'],re_.get(e['chemin']))
    return dict(groupes=groupes,anc=anc,parties=parties,rr=rr,re=re_,rrg=rrg,reg=reg,L=L,E=E,DL=DL,DE=DE)
