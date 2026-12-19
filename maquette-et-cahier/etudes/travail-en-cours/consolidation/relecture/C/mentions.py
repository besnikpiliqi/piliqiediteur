import json,re
R='/tmp/claude-0/s/776445562285/scratchpad/'
S={s['id']:s for s in json.load(open(R+'audit-regles/synthese.json'))}
F="cabinets.md cabinet-hors-des-etablissements.md equipe-du-cabinet.md isolation-cabinets.md isolation-et-lectures.md isolation-espace-de-la-societe.md missions-du-cabinet.md production-comptable-du-cabinet.md echanges-cabinet-client.md".split()
def nl(dest):
    df,dl=dest.rsplit(':',1)
    return open(R+'consolidation/nouveau/'+df,encoding='utf-8').read().split('\n')[int(dl)-1]
for f in F:
    j=json.load(open(R+'consolidation/journal/'+f+'.json'))
    items=[(e.get('nouvelle'),e.get('S') or [],e['etat']) for e in j['anciennes'] if e['etat']=='réécrite']+[(e['nouvelle'],e.get('S') or [],'ajout') for e in j.get('nouvelles_sans_ancienne',[])]
    for dest,ss,et in items:
        t=nl(dest)
        for s in ss:
            if s=='citation': continue
            c=S[s]['classe']
            if c=='loi-fausse':
                if '19/12/2026, S' in t and s in t: print('LOI avec mention',dest,s)
                continue
            m=re.search(r'\(décision de Claude, option recommandée, 19/12/2026, ([^)]*)\)',t)
            if not m or s not in m.group(1): print('MANQUE',dest,s,c)
            elif c=='editeur' and 'question posée' not in m.group(1): print('EDITEUR sans question',dest,s)
        # end punctuation
        if not re.search(r'[.;:]$',t.rstrip()): print('PONCT',dest,repr(t[-30:]))
