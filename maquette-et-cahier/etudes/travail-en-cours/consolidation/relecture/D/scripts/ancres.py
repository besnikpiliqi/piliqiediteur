import re, json, unicodedata
R='/tmp/claude-0/s/776445562285/scratchpad/consolidation/'
F="activites-et-limites.md administration-de-l-editeur.md comptes-et-equipe.md connexion-et-securite.md donnees-personnelles.md emails-audit-fichiers.md inscription-et-verification.md societe-et-etablissements.md tableau-de-bord.md".split()
import os
titles={}
for f in os.listdir(R+'nouveau'):
    if f.endswith('.md'):
        t=open(R+'nouveau/'+f).read()
        m=re.search(r'^# (.+)$',t,re.M)
        if m: titles[m.group(1).strip()]=f
def norm(t):
    t = unicodedata.normalize('NFC', t).replace('\u2019', "'").replace('\u202f', ' ').replace('\u00a0', ' ')
    return re.sub(r'\s+', ' ', t).strip().lower()
for f in F:
    j=json.load(open(R+'journal/'+f+'.json'))
    changed=set()
    for e in j['anciennes']:
        if e['etat']=='réécrite' and e.get('nouvelle'): changed.add(int(e['nouvelle'].rsplit(':',1)[1]))
    for e in j.get('nouvelles_sans_ancienne',[]): changed.add(int(e['nouvelle'].rsplit(':',1)[1]))
    lines=open(R+'nouveau/'+f).read().split('\n')
    txt=open(R+'nouveau/'+f).read()
    for n in sorted(changed):
        l=lines[n-1]
        for m in re.finditer(r'(ci-dessus|ci-dessous), « ([^»]+) »',l):
            ok = norm(m.group(2)) in norm(txt.replace(l,''))
            print(f,n,m.group(1),repr(m.group(2)),'OK' if ok else 'INTROUVABLE')
        for m in re.finditer(r'voir « ([^»]+) »(?:, « ([^»]+) »)?',l):
            th=m.group(1); anc=m.group(2)
            tf=titles.get(th)
            if not tf:
                print(f,n,'THEME?',repr(th)); continue
            if anc:
                ok = norm(anc) in norm(open(R+'nouveau/'+tf).read())
                print(f,n,'voir',th,'->',tf,repr(anc),'OK' if ok else 'INTROUVABLE')
