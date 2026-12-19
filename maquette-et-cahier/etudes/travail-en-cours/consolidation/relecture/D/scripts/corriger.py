import json
R='/tmp/claude-0/s/776445562285/scratchpad/consolidation/'
def lire(f): return open(R+'nouveau/'+f,encoding='utf-8').read().split('\n')
def ecrire(f,l): open(R+'nouveau/'+f,'w',encoding='utf-8').write('\n'.join(l))
def jl(f): return json.load(open(R+'journal/'+f+'.json',encoding='utf-8'))
def jw(f,j): json.dump(j,open(R+'journal/'+f+'.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)

# 1. inscription l.18 : la clôture de l'inscription libère le SIREN
f='inscription-et-verification.md'; L=lire(f)
old="- Vérification de la société : un SIREN n'appartient qu'à une seule société dans tout PILIQI, parmi les sociétés qui ne sont ni effacées ni révoquées (index unique partiel) (décision de Claude, option recommandée, 19/12/2026, S094, question posée à l'éditeur)."
new="- Vérification de la société : un SIREN n'appartient qu'à une seule société dans tout PILIQI, parmi les sociétés dont l'inscription n'est pas close et qui ne sont ni effacées ni révoquées (index unique partiel ; une inscription close libère son SIREN, ci-dessous, « Clôture de l'inscription ») (décision de Claude, option recommandée, 19/12/2026, S094, question posée à l'éditeur)."
assert L[17]==old; L[17]=new; ecrire(f,L)
j=jl(f)
for e in j['anciennes']:
    if e['ligne']==18: e['disparait']="l'unicité du SIREN parmi les sociétés effacées ou révoquées (une inscription close le libérait déjà)"
jw(f,j)

# 2. administration : S133 (isolation de la formule propre) et S101 (compte limité à l'approbation)
f='administration-de-l-editeur.md'; L=lire(f)
assert L[30].startswith("  - Un seul opérateur suffit pour noter un virement reçu")
ins="  - Une formule propre à une société (voir « Abonnements · formules ») porte l'identifiant de cette société ; la page publique, l'écran « Changer votre formule et vos options » et la facturation des autres sociétés ne la lisent jamais, par un filtre explicite et testé ; elle ne se lit que dans l'espace de sa société et dans la fiche de l'éditeur (décision de Claude, option recommandée, 19/12/2026, S133)."
L.insert(31,ins)
k=[i for i,x in enumerate(L) if x.startswith("- De l'abonnement d'une société, la fiche montre")]
assert len(k)==1; k=k[0]
a="ils se lisent dans « Factures de PILIQI », par tout opérateur, avec leurs lignes"
b="ils se lisent dans « Factures de PILIQI », par tout opérateur, jamais par un compte limité à l'approbation (ci-dessus, « L'éditeur a toujours deux personnes »), avec leurs lignes"
assert L[k].count(a)==1; L[k]=L[k].replace(a,b); ecrire(f,L)
j=jl(f)
def dec(s):
    if not s: return s
    fn,n=s.rsplit(':',1); n=int(n)
    return f'{fn}:{n+1}' if fn==f and n>=32 else s
for e in j['anciennes']: e['nouvelle']=dec(e.get('nouvelle'))
for e in j['nouvelles_sans_ancienne']: e['nouvelle']=dec(e['nouvelle'])
j['nouvelles_sans_ancienne'].append({'nouvelle':f+':32','S':['S133']})
j['nouvelles_sans_ancienne'].sort(key=lambda e:int(e['nouvelle'].rsplit(':',1)[1]))
jw(f,j)

# 3. comptes-et-equipe : journal de l'ancienne l. 104 (S175)
f='comptes-et-equipe.md'; j=jl(f)
for e in j['anciennes']:
    if e['ligne']==104:
        e['disparait']="la ligne « Attestations », en double : la signature du volet 2 de l'attestation dans l'application par le seul propriétaire qui a saisi le code du courrier, et à la main sinon (transmission, validation par l'invitation d'un cabinet), reste dite dans caisse-et-clotures.md, « Le volet 2 de chacune », et cabinets.md, « il signe les attestations à la main »"
jw(f,j)
print('ok')
