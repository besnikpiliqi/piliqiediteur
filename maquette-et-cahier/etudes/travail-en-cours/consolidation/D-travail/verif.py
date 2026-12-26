import json, subprocess, re
BASE='/tmp/claude-0/s/776445562285/scratchpad/consolidation'
FICH=['connexion-et-securite.md','comptes-et-equipe.md','emails-audit-fichiers.md','administration-de-l-editeur.md','donnees-personnelles.md','inscription-et-verification.md','societe-et-etablissements.md','activites-et-limites.md','tableau-de-bord.md']
syn=json.load(open('/tmp/claude-0/s/776445562285/scratchpad/consolidation/audit-regles/synthese.json')) if False else None
sel=json.load(open(BASE+'/D-travail/sel.json'))
appl={}
tot={'réécrite':0,'supprimée':0,'inchangée':0,'déplacée':0,'nsa':0}
for fn in FICH:
    j=json.load(open(f'{BASE}/journal/{fn}.json'))
    assert j['fichier']==fn
    orig=open(f'{BASE}/D-travail/orig-{fn}',encoding='utf-8').read()[:-1].split('\n')
    new=open(f'{BASE}/nouveau/{fn}',encoding='utf-8').read()
    assert new.endswith('\n')
    newl=new[:-1].split('\n')
    lignes=[a['ligne'] for a in j['anciennes']]
    assert lignes==list(range(1,len(orig)+1)),fn
    used=set()
    for a in j['anciennes']:
        tot[a['etat']]+=1
        for s in a['S']: appl.setdefault(s,set()).add(fn)
        if a['nouvelle'] is None:
            assert a['etat'] in ('supprimée',),a
            continue
        f2,n=a['nouvelle'].split(':'); n=int(n)
        assert f2==fn
        assert n not in used; used.add(n)
        if a['etat']=='inchangée':
            assert newl[n-1]==orig[a['ligne']-1],(fn,a)
        else:
            assert newl[n-1]!=orig[a['ligne']-1],(fn,a)
            for s in a['S']:
                pass
    for x in j['nouvelles_sans_ancienne']:
        tot['nsa']+=1
        f2,n=x['nouvelle'].split(':'); n=int(n)
        assert n not in used,(fn,x); used.add(n)
        for s in x['S']: appl.setdefault(s,set()).add(fn)
        assert any(s in newl[n-1] for s in x['S']) or newl[n-1].startswith('      ') or newl[n-1].startswith('    -'), (fn,n,newl[n-1][:100])
    assert used==set(range(1,len(newl)+1)),(fn,set(range(1,len(newl)+1))-used)
    # mention present on réécrite lines
    for a in j['anciennes']:
        if a['etat']=='réécrite':
            n=int(a['nouvelle'].split(':')[1])
            assert all(s in newl[n-1] for s in a['S']),(fn,a['ligne'],newl[n-1][-200:])
    nb=int(subprocess.run(['wc','-m',f'{BASE}/nouveau/{fn}'],capture_output=True,text=True,env={'LC_ALL':'C.UTF-8'}).stdout.split()[0])
    nbo=int(subprocess.run(['wc','-m',f'{BASE}/D-travail/orig-{fn}'],capture_output=True,text=True,env={'LC_ALL':'C.UTF-8'}).stdout.split()[0])
    bad=[ (i+1,m.group(0)) for i,l in enumerate(newl) for m in re.finditer(r"\bl\. ?\d+|\blignes? \d+|Si l'API est acceptée|Si le paiement en ligne est accepté",l)]
    print(f'{fn}: {len(orig)} -> {len(newl)} lignes ; {nbo} -> {nb} car. {"OK" if nb<40000 else "TROP"} ; citations restantes: {bad}')
print(tot)
# elements to apply
for e in sel:
    for o in e['ou']:
        if o['fichier'] in FICH and e['classe']!='loi-a-relire':
            if o['fichier'] not in appl.get(e['id'],set()):
                print('NON APPLIQUE', e['id'], e['classe'], o['fichier'], o['mode'], o.get('ligne'))
print('appliqués:', sorted(appl))
