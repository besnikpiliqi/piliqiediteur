# Partie 7 · Achats et stock

Un achat garde les montants qu'écrit la facture du fournisseur (S149). Une facture d'achat a trois sources : la saisie, l'API et le livre de police (S85). Le grand livre du stock est en ajout seul ; chaque mouvement désigne le document de son établissement qui le justifie. Aucun compte d'un cabinet ni de l'expert-comptable déclaré n'y écrit : la société saisit ses factures d'achat, le cabinet les lit (RG-M18-07).

| Table | Niveau | État | Rôle |
| --- | --- | --- | --- |
| [`factures_achat`](factures_achat.md) | Établissement | à changer | totaux en centimes, escompte en centièmes de point ; la facture du livre naît validée, sans fournisseur, avec son rachat (S48, S85) ; nouvelle garde d'auteur |
| [`lignes_achat`](lignes_achat.md) | Établissement | à changer | montants en centimes, taux et remise en centièmes de point ; une ligne est un produit, un lot d'occasion ou un objet du livre (cahier, partie 4 du 6 décembre 2026) |
| [`avoirs_fournisseur`](avoirs_fournisseur.md) | Établissement | à changer | totaux en centimes ; nouvelle garde d'auteur |
| [`lignes_avoir_fournisseur`](lignes_avoir_fournisseur.md) | Établissement | à changer | montants en centimes, taux et remise en centièmes de point |
| [`taux_factures_achat`](taux_factures_achat.md) | Établissement | à changer | montants en centimes, taux en centièmes de point |
| [`taux_avoirs_fournisseur`](taux_avoirs_fournisseur.md) | Établissement | à changer | montants en centimes, taux en centièmes de point |
| [`pieces_fournisseur`](pieces_fournisseur.md) | Établissement | à changer | nouvelle garde d'auteur |
| [`inventaires_ouverture`](inventaires_ouverture.md) | Établissement | à changer | valeur en centimes ; nouvelle garde d'auteur |
| [`lignes_inventaire_ouverture`](lignes_inventaire_ouverture.md) | Établissement | à changer | coût en dix-millièmes d'euro, valeur en centimes ; une ligne peut être un objet d'occasion au régime de la marge (S50) |
| [`mouvements_stock`](mouvements_stock.md) | Établissement | à changer | coût en dix-millièmes d'euro ; une seule entrée par objet du livre (RG-OCC-01) ; nouvelle garde d'auteur |
