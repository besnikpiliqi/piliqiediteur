import sys
R='/home/user/piliqiediteur/.claude/rules/'
def edit(f, old, new):
    p=R+f; t=open(p,encoding='utf-8').read()
    assert t.count(old)==1, (f, old[:60], t.count(old))
    open(p,'w',encoding='utf-8').write(t.replace(old,new))
# 1 missions-du-cabinet l.42
edit('missions-du-cabinet.md',
"  - L'écriture d'affectation et de distribution se saisit dans la comptabilité, la décision pour pièce ; PILIQI la propose, jamais seule.\n",
"  - L'écriture d'affectation et de distribution se saisit dans la comptabilité, la décision pour pièce ; PILIQI la propose, jamais seule. Ses comptes, au journal `OD`, à la date de la décision, l'associé nommé au libellé de sa ligne : `120` au débit du bénéfice affecté ; au crédit les réserves (`1061`, `1063`, `1068`), `110`, `1209` « Acomptes sur dividendes » des acomptes versés sur cet exercice, qu'il solde, et `457` « Associés – Dividendes à payer » de ce qui reste dû à chaque associé, sa part moins l'acompte reçu ; une distribution prélevée sur les réserves ou le report à nouveau débite `106…` ou `110` (PCG, art. 1211-12 et 1214-45). L'acompte sur dividende, décidé par le gérant, le conseil d'administration ou le directoire (code de commerce, R. 232-17), se note avec son bilan certifié et l'exercice dont il anticipe le dividende, pour au plus le bénéfice de ce bilan (L. 232-12) ; son écriture : `1209` au débit, `4579` « Associés – Acomptes sur dividendes à payer » au crédit ; `1209` garde son solde à part, dans les à-nouveaux et au bilan, où il se présente distinctement sous « Résultat de l'exercice », jusqu'à l'affectation (PCG, art. 1211-12, 821-1 et 822-1). Le paiement d'un associé débite `457` ou `4579` du brut et crédite la banque du net, ou `4551` quand il est porté en compte courant, et `4423` « Retenues et prélèvements sur les distributions » du prélèvement et des prélèvements sociaux retenus, saisis avec le paiement noté, jamais calculés ; le paiement de la 2777 débite `4423` contre la banque (PCG, art. 1214-44). Quand les acomptes versés dépassent le dividende voté, PILIQI ne propose l'écriture qu'une fois notée la façon dont la décision couvre l'excédent, et dit : « Les acomptes versés ([montant]) dépassent le dividende voté ([montant]) : notez comment la décision couvre l'excédent. L'associé ne le rend que si l'acompte était irrégulier et qu'il le savait ou ne pouvait l'ignorer (code de commerce, L. 232-17). » (décision de Claude, option recommandée, 20/12/2026, S308).\n")
# 2 equipe-du-cabinet l.30
edit('equipe-du-cabinet.md',
"accepter ou garder la mission demande en plus l'accord du responsable du dispositif ou du propriétaire, inscrit au journal du dossier.\n",
"accepter ou garder la mission demande en plus l'accord du responsable du dispositif ou du propriétaire, inscrit au journal du dossier. Le niveau de risque se choisit, sans valeur précochée, parmi « Faible », « Moyen » et « Élevé » ; PILIQI montre à côté, sans choix, la vigilance qui en suit : « Vigilance standard » pour « Faible » et « Moyen », « Vigilance renforcée » pour « Élevé » et, quel que soit le niveau, pour une personne politiquement exposée ou un pays listé ; un niveau changé à une revue demande un motif, gardé avec elle ; PILIQI n'a ni vigilance simplifiée, ni grille de critères, ni score : le signataire choisit le niveau et consigne ses diligences dans la vigilance du dossier (NPLAB, § 21, 22, 35, 36 et 41, A20 et A22 ; code monétaire et financier, L. 561-10 et L. 561-10-1) (décision de Claude, option recommandée, 20/12/2026, S309).\n")
# 3 equipe-du-cabinet l.51
edit('equipe-du-cabinet.md',
"PILIQI ne propose aucun délai par défaut (décision de Claude, option recommandée, 19/12/2026, S214).\n",
"PILIQI ne propose aucun délai par défaut (décision de Claude, option recommandée, 19/12/2026, S214). Un dossier en « Vigilance renforcée » prend le délai de « Élevé ». À partir du 10/07/2027, un délai se refuse au-delà de 12 mois pour « Élevé » et de 60 mois pour « Faible » et « Moyen », un délai plus long déjà réglé ne valant plus que ces durées pour les revues datées depuis (règlement (UE) 2024/1624, art. 3, 3), a), 26, § 2, et 90) (décision de Claude, option recommandée, 20/12/2026, S309).\n")
# 4 comptabilite Tiers
p=R+'comptabilite.md'; t=open(p,encoding='utf-8').read()
i=t.index("  - Tiers : `4216` notes de frais"); j=t.index("\n",i)
line=t[i:j]
assert line.endswith('.') or line.endswith(';') or True
print('TIERS END:', line[-160:])
