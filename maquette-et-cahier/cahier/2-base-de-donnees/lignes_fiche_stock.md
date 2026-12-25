# lignes_fiche_stock

- Niveau : Établissement
- Partie : etablissement/produits
- Reprend : nouvelle
- Rôle : produit compté ou sorti par une fiche de stock, avec sa quantité, puis l'écart, le coût et la TVA que fige la validation.
- Règles : achats-et-stock.md:74-81, livre-de-police-et-occasion.md:77, vitesse-et-tables-de-totaux.md:56,57, conservation-et-effacements.md:20
- Droits : ajouter, modifier (quantite_comptee, quantite_sortie, choix_non_compte, compte_le, compte_par_id, note, quantite_au_livre, ecart, cout_unitaire_ht, tva_deduite_unitaire, valeur_ht, tva_a_reverser), supprimer
- Formulaire : produit_id, quantite_comptee, quantite_sortie, choix_non_compte, note
- Conservation : dix ans, sans effacement ; celles d'un brouillon se suppriment

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| fiche_stock_id | → fiches_stock | non | — | fiche de la ligne |
| produit_id | → produits | non | — | produit suivi en stock |
| quantite_comptee | entier(0,999999999) | oui | — | comptage : somme des ajouts de tous ceux qui comptent |
| quantite_sortie | entier(1,999999999) | oui | — | casse : unités sorties |
| choix_non_compte | liste(compter_a_zero, garder_livre) | oui | — | produit non compté d'un inventaire complet : « Compter à 0 » ou « Garder la quantité du livre » |
| compte_le | instant | oui | — | dernière saisie de la quantité comptée : la quantité du livre se lit à cet instant |
| compte_par_id | → users | oui | — | compte de cette saisie |
| note | texte(1,500) | oui | — | explication de l'écart |
| quantite_au_livre | entier | oui | — | stock du grand livre à l'instant de la ligne, figé à la validation |
| ecart | entier | oui | — | unités entrées, ou sorties en négatif, figé à la validation |
| cout_unitaire_ht | grand(0,99999999999999) | oui | — | coût moyen du produit en dix-millièmes d'euro, figé à la validation ; 0 sans coût moyen |
| tva_deduite_unitaire | grand(0,99999999999999) | oui | — | TVA déduite moyenne de l'unité en dix-millièmes d'euro, figée à la validation |
| valeur_ht | centimes(-99999999999999,99999999999999) | oui | — | écart × coût moyen, arrondi au centime une fois, à la validation |
| tva_a_reverser | centimes(0,99999999999999) | oui | — | unités sorties × TVA déduite moyenne, arrondi une fois, à la validation ; 0 quand la fiche n'a rien à reverser |

- Unique : (etablissement_id, fiche_stock_id, produit_id)
- Contrôle : `lignes_fiche_stock_une_quantite` : `CASE WHEN choix_non_compte IS NOT DISTINCT FROM 'garder_livre' THEN num_nonnulls(quantite_comptee, quantite_sortie) = 0 ELSE num_nonnulls(quantite_comptee, quantite_sortie) = 1 END`
- Contrôle : `lignes_fiche_stock_compte_a_zero` : `choix_non_compte IS DISTINCT FROM 'compter_a_zero' OR (quantite_comptee IS NOT NULL AND quantite_comptee = 0)`
- Contrôle : `lignes_fiche_stock_saisie_signee` : `num_nonnulls(compte_le, compte_par_id) = CASE WHEN quantite_comptee IS NOT NULL THEN 2 ELSE 0 END`
- Contrôle : `lignes_fiche_stock_figee_ensemble` : `num_nonnulls(quantite_au_livre, ecart, cout_unitaire_ht, tva_deduite_unitaire, valeur_ht, tva_a_reverser) IN (0, 6)`
- Contrôle : `lignes_fiche_stock_ecart_juste` : `ecart IS NULL OR ecart = coalesce(-quantite_sortie, quantite_comptee - quantite_au_livre, 0)`
- Contrôle : `lignes_fiche_stock_sortie_dans_le_stock` : `quantite_sortie IS NULL OR quantite_au_livre IS NULL OR quantite_sortie <= quantite_au_livre` — une casse ne sort jamais plus que le stock du livre
- Contrôle : `lignes_fiche_stock_grand_ecart_note` : `ecart IS NULL OR quantite_comptee IS NULL OR (note IS NOT NULL AND note ~ '\S') OR (abs(ecart::bigint) * 10 <= abs(quantite_au_livre::bigint) AND abs(valeur_ht) <= 5000)` — un écart de plus de 10 % ou de 50 € a sa note
- Contrôle : `lignes_fiche_stock_tva_d_une_sortie` : `ecart IS NULL OR ecart < 0 OR tva_a_reverser = 0`
- Figé : toujours : fiche_stock_id, produit_id — un autre produit est une autre ligne
- Figé : quand `ecart IS NOT NULL` : toute la ligne — une ligne validée ne change plus
- Déclencheur : `lignes_fiche_stock_20_de_son_brouillon` : la fiche verrouillée en partage, refuse d'ajouter, de changer ou de supprimer la ligne d'une fiche validée, une quantité comptée sur une casse, une quantité sortie sur un comptage, et un choix de produit non compté hors d'un inventaire complet
- Déclencheur : `lignes_fiche_stock_20_produit_suivi` : refuse un produit dont le stock n'est pas suivi, et un objet d'occasion dans un comptage
