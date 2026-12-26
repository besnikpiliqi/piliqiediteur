import json
R='/tmp/claude-0/s/776445562285/scratchpad/consolidation/'
N='`comptabilite-cloture-banque-et-tresorerie.md`'
def edit(f, changes):
    p=R+'nouveau/'+f
    L=open(p,encoding='utf-8').read().split('\n')
    for n,a,b in changes:
        assert L[n-1].count(a)==1,(f,n,a)
        L[n-1]=L[n-1].replace(a,b)
    open(p,'w',encoding='utf-8').write('\n'.join(L))
    jp=R+'journal/'+f+'.json'
    j=json.load(open(jp,encoding='utf-8'))
    for n,_,_ in changes:
        dest=f+':'+str(n)
        hits=[e for e in j['anciennes'] if e.get('nouvelle')==dest]
        assert len(hits)==1,(dest,hits)
        e=hits[0]
        if e['etat']=='inchangée':
            e['etat']='réécrite'; e['S']=['citation']; e['disparait']=''
        else:
            assert e['etat']=='réécrite'
            if 'citation' not in e['S']: e['S'].append('citation')
    json.dump(j,open(jp,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
CA='« Comptabilité de la société », « Comptes annuels »'
edit('missions-du-cabinet.md',[(43,'« Comptabilité de la société », « Trésorerie, impôts et taxes »',N+', « Trésorerie, impôts et taxes »')])
edit('production-comptable-du-cabinet.md',[
 (17,'« Comptabilité de la société », « Écritures », « Banque », « FEC de la société »','« Comptabilité de la société », « Écritures » et « FEC de la société », et '+N+', « Banque »'),
 (34,CA,N+', « Comptes annuels »'),
 (36,CA,N+', « Comptes annuels »'),
 (39,CA,N+', « Comptes annuels »'),
])
print('ok')
