import json
R='/tmp/claude-0/s/776445562285/scratchpad/consolidation/'
def lire(f):
    t=open(R+'nouveau/'+f,encoding='utf-8').read()
    assert t.endswith('\n')
    return t[:-1].split('\n')
def ecrire(f,L):
    open(R+'nouveau/'+f,'w',encoding='utf-8').write('\n'.join(L)+'\n')
def remplace(L,n,old,new):
    s=L[n-1]
    assert s.count(old)==1,(n,old,s.count(old))
    L[n-1]=s.replace(old,new)

# ---------- comptabilite.md ----------
C=lire('comptabilite.md')
ANC17="  - « Tenue hors de PILIQI par mon expert-comptable » : PILIQI ne produit aucun FEC de cet exercice et ne saisit ni ne clôture rien ; il exporte ses écritures de gestion au format du FEC, sans le nom légal d'un FEC, pour cet expert-comptable."
S065=" Hors de la Complète, l'export se télécharge par le propriétaire seul, avec la double authentification, et s'inscrit au journal d'audit de la société ; rien ne se fige ni ne se clôture, et les « À faire » de la comptabilité (mois à figer, `4711`) n'existent pas ; ceux de la banque vont à qui voit la banque de la société"
# 1) S065 : du sous-point « Tenue hors de PILIQI » (sous « Dans la Complète ») vers l. 13 (« Dans les autres formules »)
assert C[17].startswith(ANC17) and S065 in C[17]
C[17]=ANC17
assert C[12].endswith("(formule : décision de l'éditeur du 18/12/2026) (décision de Claude, option recommandée, 19/12/2026, S051).")
C[12]=C[12]+S065+" (décision de Claude, option recommandée, 19/12/2026, S065)."
# 2) indemnités kilométriques d'un dirigeant non salarié (S071)
remplace(C,50,"`4216` au crédit, comme toute note de frais","`4216` au crédit, ou `4682` pour un compte que la société déclare « dirigeant non salarié », comme toute note de frais")
remplace(C,50,"(décision de Claude, option recommandée, 14/12/2026, QL6) ;","(décision de Claude, option recommandée, 14/12/2026, QL6) (décision de Claude, option recommandée, 19/12/2026, S071) ;")
# 3) écart de la liquidation : même définition que declaration-de-tva.md « Arrondi » ; signe d'un crédit
remplace(C,52,"l'écart d'arrondi à l'euro va en `658` quand la TVA déclarée est la plus haute, en `758` sinon (voir « Déclaration de TVA », « Arrondi »), tant qu'il",
              "l'écart (arrondi à l'euro et taxe portée à la base × le taux, voir « Déclaration de TVA », « Arrondi ») va en `658` quand la TVA déclarée est la plus haute, un crédit comptant en négatif, en `758` sinon, tant qu'il")
# 4) renvoi vers la section « Banque », passée dans le fichier né du partage
remplace(C,62,"rapprochée comme le dit « Banque »","rapprochée comme le dit `comptabilite-cloture-banque-et-tresorerie.md`, « Banque »")
ecrire('comptabilite.md',C)

# ---------- charges-et-tva.md ----------
H=lire('charges-et-tva.md')
remplace(H,32,"(voir « Comptabilité de la société », « Travaux d'inventaire »)","(voir `comptabilite-cloture-banque-et-tresorerie.md`, « Travaux d'inventaire »)")
remplace(H,131,"qui a « Charges : voir, ajouter, saisir et valider », lui seul valide (décision de l'éditeur du 16/12/2026) (décision de Claude, option recommandée, 19/12/2026, S047).",
               "qui a « Charges : voir, ajouter, saisir et valider », lui seul valide, sauf un cabinet lié sans signataire valable, qui ne compte pas comme comptable qui valide (décision de l'éditeur du 16/12/2026) (décision de Claude, option recommandée, 19/12/2026, S047, S064).")
ecrire('charges-et-tva.md',H)

# ---------- declaration-de-tva.md ----------
D=lire('declaration-de-tva.md')
remplace(D,30,"voir « Comptabilité de la société », « Liasse fiscale »","voir `comptabilite-cloture-banque-et-tresorerie.md`, « Liasse fiscale »")
remplace(D,73,"en `658` quand la TVA déclarée est la plus haute, en `758` sinon","en `658` quand la TVA déclarée est la plus haute, un crédit comptant en négatif, en `758` sinon")
ecrire('declaration-de-tva.md',D)

# ---------- journaux ----------
def journal(f):
    return json.load(open(R+'journal/'+f+'.json',encoding='utf-8'))
def sauver(f,j):
    json.dump(j,open(R+'journal/'+f+'.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
def ent(j,n):
    for e in j['anciennes']:
        if e['ligne']==n: return e
    raise KeyError(n)

j=journal('comptabilite.md')
e=ent(j,17); e.update({'etat':'inchangée','nouvelle':'comptabilite.md:18','S':[],'disparait':''})
for a in j['nouvelles_sans_ancienne']:
    if a['nouvelle']=='comptabilite.md:13': a['S']=['S051','S065']
e=ent(j,48); assert e['etat']=='inchangée'; e.update({'etat':'réécrite','nouvelle':'comptabilite.md:50','S':['S071'],'disparait':''})
e=ent(j,50); e['disparait']+=" ; l'écart nommé « écart d'arrondi à l'euro » : il compte aussi la taxe portée à la base × le taux"
e=ent(j,53); e['S']=e['S']+['citation']
sauver('comptabilite.md',j)

j=journal('charges-et-tva.md')
e=ent(j,32); assert e['etat']=='inchangée'; e.update({'etat':'réécrite','nouvelle':'charges-et-tva.md:32','S':['citation'],'disparait':''})
e=ent(j,132); e['S']=['S047','S064']
sauver('charges-et-tva.md',j)

j=journal('declaration-de-tva.md')
e=ent(j,30); assert e['etat']=='inchangée'; e.update({'etat':'réécrite','nouvelle':'declaration-de-tva.md:30','S':['citation'],'disparait':''})
sauver('declaration-de-tva.md',j)
print('ok')
