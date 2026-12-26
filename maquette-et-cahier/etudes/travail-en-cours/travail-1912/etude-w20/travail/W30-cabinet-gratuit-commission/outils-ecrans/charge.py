import json,re,collections
W='/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W30-cabinet-gratuit-commission/outils-ecrans'
T='/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail'
def charge():
    d={}
    for l in open(W+'/textes.jsonl'):
        r=json.loads(l); f=r['f']
        if f.startswith('en-cours/'): f=f[9:]
        d[f]=r
    return d
rel=json.load(open(T+'/carte/releve-ecrans.json'))
anciennes={}
for a in rel['autres_versions']:
    for x in a.get('anciennes_versions_gardees_telles_quelles',[]): anciennes[x]=a['version_courante']
