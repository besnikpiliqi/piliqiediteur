import re, sys
P='/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
O=P+'/travail/tableau-de-bord-correction-2/avant-origine/tableau-de-bord.ecrans.md'
N=[P+'/sortie/etablissement/tableau-de-bord.ecrans.md', P+'/sortie/etablissement/tableau-de-bord.ecrans-2.md']
def ecrans(txt):
    d={}; cur=None
    for l in txt.split('\n'):
        m=re.match(r'^### (\S+) · ', l)
        if m: cur=m.group(1); d[cur]={'titre':l,'lignes':[]}; continue
        if l.startswith('## '): cur=None; continue
        if cur and l.strip(): d[cur]['lignes'].append(l)
    return d
o=ecrans(open(O,encoding='utf-8').read())
n={}
for f in N: n.update(ecrans(open(f,encoding='utf-8').read()))
print('écrans origine',len(o),'après',len(n))
print('manquants', set(o)-set(n), 'nouveaux', set(n)-set(o))
for k in o:
    if k not in n: continue
    if o[k]['titre']!=n[k]['titre']: print('TITRE',k,'\n  ',o[k]['titre'],'\n  ',n[k]['titre'])
    so=o[k]['lignes']; sn=n[k]['lignes']
    for l in so:
        if l not in sn: print('ORIG SEUL',k,':',l[:400])
    for l in sn:
        if l not in so: print('NOUV SEUL',k,':',l[:400])
