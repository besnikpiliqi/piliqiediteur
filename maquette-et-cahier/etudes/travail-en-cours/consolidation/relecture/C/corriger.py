import json
R='/tmp/claude-0/s/776445562285/scratchpad/consolidation/'
def rep(f, old, new):
    p=R+'nouveau/'+f
    t=open(p,encoding='utf-8').read()
    assert t.count(old)==1, (f, old[:60], t.count(old))
    open(p,'w',encoding='utf-8').write(t.replace(old,new))
# A. cabinets.md l. 35 (S205)
rep('cabinets.md',
 "    - Un lien est actif de son acceptation à sa fin ; un cabinet est actif quand il n'est ni suspendu, ni résilié, ni révoqué ; une lecture ou un geste du cabinet chez son client exige un lien actif et un cabinet actif, et un signataire valable pour ceux que les règles réservent au signataire (voir « Équipe et dossiers du cabinet », « Signataire ») ; d'un cabinet qui n'est pas actif ou pas vérifié, envers ses clients, son propriétaire ne fait plus que mettre fin à ses liens et retirer ses invitations et demandes de lien encore ouvertes (ci-dessus, « Un cabinet validé crée et travaille ») (décision de Claude, option recommandée, 19/12/2026, S205).",
 "    - Un lien est actif de sa naissance (acceptation d'une invitation ou d'une demande, rattachement d'une déclaration, prise de la Complète par une société dont l'invitation est « En attente ») à sa fin ; un cabinet est actif quand il n'est ni suspendu, ni résilié, ni révoqué ; une lecture ou un geste du cabinet chez son client exige un lien actif et un cabinet actif, et un signataire valable du dossier pour ceux que les règles en font dépendre (voir « Équipe et dossiers du cabinet », « Signataire » et « Sans signataire valable ») ; ce que fait encore le propriétaire d'un cabinet qui n'est pas actif ou pas vérifié : ci-dessus, « Un cabinet validé crée et travaille » (décision de Claude, option recommandée, 19/12/2026, S205).")
# B. cabinets.md l. 52 (S095) : À faire du propriétaire
rep('cabinets.md',
 "L'« À faire » de l'espace de la société dit « [Cabinet] attend votre lien",
 "L'« À faire » du propriétaire, dans l'espace de la société, dit « [Cabinet] attend votre lien")
# C. cabinets.md l. 54
rep('cabinets.md',
 "Une demande de rattachement reçue par une société hors de la Complète s'affiche aussi dans l'« À faire » de son espace ;",
 "Une demande de rattachement reçue par une société hors de la Complète s'affiche aussi dans l'« À faire » de son propriétaire, dans l'espace de la société ;")
# D. cabinets.md l. 55 (S211)
rep('cabinets.md',
 "le lien naît quand le propriétaire du cabinet accepte, dans les 7 jours ; hors de la Complète, la page dit « Le lien avec un cabinet est dans la Complète. », avec « Passer à la Complète » (décision de Claude, option recommandée, 19/12/2026, S184, S197).",
 "le lien naît quand le propriétaire du cabinet accepte, dans les 7 × 24 heures qui suivent la demande, comptées comme ci-dessus ; hors de la Complète, la page dit « Le lien avec un cabinet est dans la Complète. », avec « Passer à la Complète » (décision de Claude, option recommandée, 19/12/2026, S184, S197, S211).")
# E. equipe-du-cabinet.md l. 71
rep('equipe-du-cabinet.md',
 "le relit avant toute écriture, dans le cabinet actif, ou dans la société active pour une action du client sur son lien ou sur les comptes de son expert-comptable déclaré (voir « Écrans ») (décision de Claude du 13/12/2026).",
 "le relit avant toute écriture, dans le cabinet de la session, ou dans la société active pour une action du client sur son lien ou sur les comptes de son expert-comptable déclaré (voir « Écrans ») (décision de Claude du 13/12/2026) (décision de Claude, option recommandée, 19/12/2026, S205).")
# F. missions-du-cabinet.md l. 43 (S222)
rep('missions-du-cabinet.md',
 "sur le chiffre d'affaires de son groupe (Conseil d'État, 13/03/2025, n° 481538),",
 "sur le chiffre d'affaires de son groupe, fiscalement intégré ou non (Conseil d'État, 13/03/2025, n° 481538 ; impots.gouv.fr, actualité du 14/04/2026),")
# G. production-comptable-du-cabinet.md l. 34 (S218) : source
rep('production-comptable-du-cabinet.md',
 "(source relue le 19/12/2026 : impots.gouv.fr, « Résultat imposable (IR ou IS) », dates de dépôt des BIC, des BNC et de l'IS, relevé de solde 2572, page modifiée le 23/04/2025).",
 "(source relue le 19/12/2026 : impots.gouv.fr, « Résultat imposable (IR ou IS) », dates de dépôt des BIC, des BNC et de l'IS, relevé de solde 2572, page modifiée le 23/04/2025 ; le cas sans clôture dans l'année : CGI, art. 1668, non relu sur Légifrance).")
# journaux
p=R+'journal/cabinets.md.json'; j=json.load(open(p,encoding='utf-8'))
for e in j['anciennes']:
    if e['ligne']==51:
        assert e['nouvelle']=='cabinets.md:55'
        e['S']=['S184','S197','S211']
        e['disparait']="« dans les 7 jours » (devient 7 × 24 heures, comptées en instants UTC)"
json.dump(j,open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
p=R+'journal/equipe-du-cabinet.md.json'; j=json.load(open(p,encoding='utf-8'))
for e in j['anciennes']:
    if e['ligne']==65:
        assert e['nouvelle']=='equipe-du-cabinet.md:71' and e['etat']=='inchangée'
        e['etat']='réécrite'; e['S']=['S205']
        e['disparait']="« dans le cabinet actif » (devient « dans le cabinet de la session » : « cabinet actif » désigne désormais un état, cabinets.md, « Un lien est actif »)"
json.dump(j,open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('ok')
