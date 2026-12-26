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
HORS=("Hors de l'offre, sa société paie comme une entreprise, au prix de la carte : le forfait de 13 € HT par mois avec 1 compte compris, ses autres comptes à 5 € HT, ses autres établissements, ses factures en plus et ses fonctions reprises ; ses fonctions restent lisibles ; sa place reste de 20 Go et de ses tranches, sans rien effacer. Exemple : avec 3 membres et 15 Go, 13 € + 2 × 5 € = 23 € HT par mois.")
# questions.md
apply(d+'/questions.md',[
("- a) L'offre vaut dès la validation. Sans vérification au 60e jour (délai fixe ; vous traitez une demande complète en 10 jours ouvrés au plus, délai proposé, à décider par l'éditeur), l'espace du cabinet se lit et s'exporte seulement, sans production ni nouveau dossier, jusqu'à la vérification ; après une radiation constatée, de même dès la fin du mois suivant. Dans les deux cas, sa société garde son établissement et ses factures d'honoraires au prix du forfait de la carte (13 € HT par mois) et de ses options, ses fonctions restant lisibles. **(recommandée)**",
 "- a) L'offre vaut dès la validation. Sans vérification au 60e jour (délai fixe ; vous traitez une demande complète en 10 jours ouvrés au plus, délai proposé, à décider par l'éditeur), ou dès le jour où une radiation est constatée, l'espace du cabinet se lit et s'exporte seulement, sans production ni nouveau dossier. Sa société paie alors comme une entreprise (après une radiation, dès la fin du mois suivant) : forfait de 13 € HT avec 1 compte compris, autres comptes à 5 € HT, fonctions reprises au prix de la carte, sa place restant de 20 Go et de ses tranches, sans rien effacer (exemple : avec 3 membres et 15 Go, 23 € HT par mois). **(recommandée)**"),
])
# proposition.md (partie éditeur, avant le § 4)
apply(d+'/proposition.md',[
("- **Avant la vérification et après une radiation** (QCAB4) : l'offre vaut dès la validation. Sans vérification au 60e jour (délai fixe ; vous vous engagez à traiter une demande complète en 10 jours ouvrés au plus, délai proposé, à décider par l'éditeur), l'espace du cabinet se lit et s'exporte seulement, sans production ni nouveau dossier, jusqu'à la vérification ; après une radiation constatée, de même dès la fin du mois suivant. Dans les deux cas, sa société garde son établissement et ses factures d'honoraires au prix du forfait de la carte (13 € HT par mois) et de ses options, ses fonctions restant lisibles comme après un retrait ; il peut les reprendre au prix de la carte. La vérification rend l'offre le jour même.",
 "- **Avant la vérification et après une radiation** (QCAB4) : l'offre vaut dès la validation. Sans vérification au 60e jour (délai fixe ; vous vous engagez à traiter une demande complète en 10 jours ouvrés au plus, délai proposé, à décider par l'éditeur), ou dès le jour où une radiation est constatée, l'espace du cabinet se lit et s'exporte seulement, sans production ni nouveau dossier, jusqu'à la vérification. L'offre finit au 60e jour, ou à la fin du mois qui suit la radiation. "+HORS+" Sa société garde son établissement et y facture ses honoraires. La vérification rend l'offre le jour même."),
("| Radiation de l'Ordre | Tous les liens finissent déjà (cabinets.md l. 34) ; l'espace se lit et s'exporte seulement dès la fin du mois suivant ; la société paie ensuite le forfait et ses options, ou résilie sans frais |",
 "| Radiation de l'Ordre | Tous les liens finissent déjà (cabinets.md l. 34) ; l'espace se lit et s'exporte seulement dès le jour où la radiation est constatée ; l'offre finit à la fin du mois suivant, puis la société paie comme une entreprise, ou résilie sans frais |"),
("(article « Mis à jour le 13 juin 2024 »","(article « Mise à jour le 13 juin 2024 »"),
("  - dans sa page « Mon cabinet » (fonction « Votre comptable ») : la même phrase","  - dans sa page « Mon cabinet » (fonction « Votre comptable ») : la phrase"),
])
