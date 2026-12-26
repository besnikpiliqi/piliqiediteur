import sys
def apply(path, reps):
    t=open(path,encoding='utf-8').read()
    for a,b in reps:
        n=t.count(a)
        assert n==1,(path,n,a[:90])
        t=t.replace(a,b)
    open(path,'w',encoding='utf-8').write(t)
    print('ok',path,len(t))
d=sys.argv[1]
apply(d+'/critique-traitee.md',[
("« Stock et fidélité » n'apparaît plus nulle part (textes, écrans, tests).",
 "« Stock et fidélité » n'apparaît plus que pour dire que « Stockage » la remplace, et dans les textes d'avant que la proposition cite pour les changer (cabinets.md l. 102 de W28)."),
("n'achète sa première tranche que la 4e année",
 "n'achète sa première tranche que la 5e année (20 Go tout juste sont atteints à la fin de la 4e)"),
("- `tarifs_abonnement` a une ligne datée par type de société. Celle du cabinet est à 0 €, avec 3 comptes, 1 établissement, 20 factures, 20 Go et sa tranche. Ses contraintes sont nommées par type.",
 "- `tarifs_abonnement` a une ligne datée par offre : la carte et l'Offre cabinet. Celle du cabinet est à 0 €, avec 3 comptes, 1 établissement, 20 factures, 20 Go et sa tranche. Ses contraintes sont nommées par offre. Un cabinet lit la ligne de l'Offre cabinet pendant une période de son offre, sinon celle de la carte pour ses prix ; il lit toujours celle de l'Offre cabinet pour sa place et ses fonctions refusées. Ainsi le cabinet hors offre (QCAB4) se facture au prix de la carte, ce qu'une clé par type de société ne permettait pas."),
("sur la page « Cabinet comptable » du client (fonction « Votre comptable », écrans 30 et 37). Le test en navigateur est ajouté.",
 "sur la page « Mon cabinet » du client (fonction « Votre comptable », nom de isolation-cabinets.md l. 50 ; écrans 30 et 37). La règle est écrite (`proposition-regles-tables-tests.md`, règle 33) et le test en navigateur est ajouté."),
("Sans vérification au 60e jour, et après une radiation à partir de la fin du mois suivant, l'espace du cabinet se lit et s'exporte seulement, sans production ni nouveau dossier.\n- La société garde son établissement et ses factures d'honoraires au prix du forfait de 13 € et de ses options.",
 "Sans vérification au 60e jour, ou dès le jour où une radiation est constatée, l'espace du cabinet se lit et s'exporte seulement, sans production ni nouveau dossier.\n- Hors de l'offre (au 60e jour, ou à la fin du mois qui suit la radiation), la société paie comme une entreprise, au prix de la carte : forfait de 13 € avec 1 compte compris, autres comptes à 5 €, fonctions reprises ; sa place reste de 20 Go et de ses tranches, sans rien effacer. Exemple : avec 3 membres et 15 Go, 23 € HT par mois."),
("Les deux trous sont fermés : l'espace de production n'est pas compris dans les 13 €, et un cabinet radié ne garde que la lecture et l'export. Les règles changées sont cabinets.md l. 30, 31 et 34.",
 "Les deux trous sont fermés : l'espace de production n'est pas compris dans les 13 €, et un cabinet radié ne garde que la lecture et l'export, dès le jour où la radiation est constatée ; seul son prix change à la fin du mois suivant. Les règles changées sont abonnements-formules.md l. 27 et cabinets.md l. 30, 31 et 34."),
("est « Mis à jour le 13 juin 2024 »","est « Mise à jour le 13 juin 2024 »"),
("Les « départs » ont été vérifiés sur la liste des lignes que la carte réécrit (`carte/propositions-regles.md`).",
 "Les « départs » ont été vérifiés, pour tous les fichiers touchés, sur la liste des lignes que la carte réécrit (`carte/propositions-regles.md`) et sur celle de W28 (`W28/propositions-regles.md`) ; les règles 7, 9, 18, 19, 25, 27, 48 et 50 partent du texte de la carte, et la règle 7 cite son texte nouveau."),
])
