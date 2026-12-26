import json
R='/tmp/claude-0/s/776445562285/scratchpad/consolidation/'
AB=R+'nouveau/abonnements.md'; FO=R+'nouveau/abonnements-formules.md'
JA=R+'journal/abonnements.md.json'; JF=R+'journal/abonnements-formules.md.json'

def lire(p):
    return open(p,encoding='utf-8').read()
def remplace_une(t, old, new):
    assert t.count(old)==1, (t.count(old), old[:80])
    return t.replace(old,new)

ab=lire(AB); fo=lire(FO)

# 1. abonnements l.64 : gestes de la formule (S131, G3-45)
ab=remplace_une(ab,
 "  - Ajouter, changer ou retirer le moyen de paiement, régler une facture due, résilier, annuler une résiliation à venir et réactiver : le propriétaire seul,",
 "  - Ajouter, changer ou retirer le moyen de paiement, régler une facture due, changer la formule, les options, le nombre de factures ou le paiement (chaque mois ou à l'année), annuler une baisse à venir, résilier, annuler une résiliation à venir et réactiver : le propriétaire seul,")
ab=remplace_une(ab,
 "« E-mails, journal d'audit, téléchargements, fichiers reçus ») (décision de Claude du 13/12/2026).\n  - Une notification du prestataire",
 "« E-mails, journal d'audit, téléchargements, fichiers reçus ») ; pour la formule, les options et le paiement, voir aussi « Abonnements · formules », « Changer la formule, les options » (décision de Claude du 13/12/2026 ; formule, options et paiement : décision de Claude, option recommandée, 19/12/2026, S131).\n  - Une notification du prestataire")

# 2. abonnements l.71 : reste dû des factures échues (S182)
ab=remplace_une(ab,
 "et que tout reprend le jour même du paiement du reste dû (décision de Claude, option recommandée, 15/12/2026).",
 "et que tout reprend le jour même du paiement du reste dû des factures échues (décision de Claude, option recommandée, 15/12/2026 ; reste dû des factures échues : décision de Claude, option recommandée, 19/12/2026, S182).")

# 3. abonnements l.34 : mention S139
ab=remplace_une(ab,
 "(voir « Abonnements · formules », « À l'année, l'abonnement paie ») (décision de Claude du 13/12/2026 ; décision de Claude, option recommandée, 19/12/2026, S119).",
 "(voir « Abonnements · formules », « À l'année, l'abonnement paie ») (décision de Claude du 13/12/2026 ; décision de Claude, option recommandée, 19/12/2026, S119, S139).")

# 4. formules l.29 : bouton d'une demande reçue hors de la Complète (S095, cabinets.md)
fo=remplace_une(fo,
 "une société hors de la Complète qui reçoit une demande de rattachement ou veut désigner un cabinet voit « Le lien avec un cabinet est dans la Complète. » et « Passer à la Complète » ; la demande reste ouverte pendant son délai (décision de Claude, option recommandée, 19/12/2026, S184).",
 "une société hors de la Complète qui veut désigner un cabinet voit « Le lien avec un cabinet est dans la Complète. » et « Passer à la Complète » ; une demande de rattachement qu'elle reçoit propose « Passer à la Complète et accepter », un seul geste (voir « Cabinets d'expertise comptable », « Une demande de rattachement reçue ») ; la demande reste ouverte pendant son délai (décision de Claude, option recommandée, 19/12/2026, S184, S095).")

# 5. formules : formule propre à une société (S133), après « Devis de 500 factures »
l34 = [l for l in fo.split('\n') if l.startswith('- Devis de 500 factures ou plus par mois')]
assert len(l34)==1
nouvelle = ("- Une formule propre à une société porte l'identifiant de cette société ; la page publique, l'écran « Changer votre formule et vos options » "
            "et la facturation des autres sociétés ne la lisent jamais, par un filtre explicite et testé ; elle ne se lit que dans l'espace de sa société "
            "et dans la fiche de l'éditeur ; l'écrire, la changer et la retirer sont des gestes à deux (voir « Administration de l'éditeur », "
            "« Gestes à deux personnes ») (décision de Claude, option recommandée, 19/12/2026, S133).")
fo=remplace_une(fo, l34[0]+'\n', l34[0]+'\n'+nouvelle+'\n')

open(AB,'w',encoding='utf-8').write(ab); open(FO,'w',encoding='utf-8').write(fo)

# position de la nouvelle ligne
fl=fo.split('\n'); pos=fl.index(nouvelle)+1
print('nouvelle ligne S133 en formules', pos)

# journaux : décaler les lignes de formules >= pos
def decale(ref):
    if not ref: return ref
    f,l=ref.rsplit(':',1); l=int(l)
    if f=='abonnements-formules.md' and l>=pos: l+=1
    return f'{f}:{l}'
ja=json.load(open(JA,encoding='utf-8')); jf=json.load(open(JF,encoding='utf-8'))
for j in (ja,jf):
    for a in j['anciennes']:
        a['nouvelle']=decale(a.get('nouvelle'))
    for n in j['nouvelles_sans_ancienne']:
        n['nouvelle']=decale(n['nouvelle'])
for a in ja['anciennes']:
    if a['ligne']==73:
        a['etat']='réécrite'; a['S']=['S131']; a['disparait']=''
    if a['ligne']==80:
        a['etat']='réécrite'; a['S']=['S182']; a['disparait']=''
    if a['ligne']==45:
        a['S']=['S119','S139']
for n in jf['nouvelles_sans_ancienne']:
    if n['nouvelle']=='abonnements-formules.md:29':
        n['S']=['S184','S095']
jf['nouvelles_sans_ancienne'].append({'nouvelle':f'abonnements-formules.md:{pos}','S':['S133']})
jf['nouvelles_sans_ancienne'].sort(key=lambda n:int(n['nouvelle'].rsplit(':',1)[1]))
json.dump(ja,open(JA,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
json.dump(jf,open(JF,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('ok')
