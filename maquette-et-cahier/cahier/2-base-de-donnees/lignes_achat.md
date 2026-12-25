# lignes_achat

- Niveau : Établissement
- Partie : etablissement/factures-d-achat
- Reprend : `database/migrations/2026_10_07_100002_create_lignes_achat_table.php`
- Rôle : ligne d'une facture d'achat : produit suivi en stock, connu ou à créer à la validation, objet d'occasion du livre de police, lot d'occasion d'un professionnel, ou frais d'approche.
- Règles : achats-et-stock.md:22,43-47,55,99-101,113, prix-et-tva-des-achats.md:15,16,18,20,21,23, livre-de-police-et-occasion.md:55-59,68, catalogue.md:49,52,81, tableau-de-bord.md:82
- Droits : ajouter, modifier (ordre, produit_id, ligne_commande_id, description, reference, nom, code_barres, taille, couleur, modele_id, categorie_id, unite_id, prix_vente_ttc, taux_tva_vente, denree_alimentaire, prix_impose, quantite, unite_nom, unite_code, prix_unitaire_ht, remise_pourcentage, taux_tva, montant_ht_monnaie, montant_ht, montant_tva, montant_ttc, part_escompte_ht, part_frais_ht, tva_non_recuperable, motif_sans_tva, mention_marge), supprimer
- Formulaire : type, produit_id, ligne_commande_id, description, reference, nom, code_barres, taille, couleur, modele_id, categorie_id, unite_id, prix_vente_ttc, taux_tva_vente, denree_alimentaire, prix_impose, quantite, prix_unitaire_ht, remise_pourcentage, taux_tva, montant_ht, montant_tva, montant_ttc, motif_sans_tva, mention_marge
- Conservation : dix ans, sans effacement ; celles d'un brouillon se suppriment avec lui

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| facture_achat_id | → factures_achat | non | — | facture d'achat |
| ordre | petit(1,32000) | non | — | rang dans la facture |
| type | liste(produit, objet_occasion, lot_occasion, frais) | non | produit | produit suivi en stock ; objet d'une facture du livre ou du dépôt-vente ; « Lot d'occasion » d'un professionnel, sans produit ni stock ; frais d'un transporteur ou d'un transitaire |
| produit_id | → produits | oui | — | produit acheté ; vide pour un produit à créer, jusqu'à la validation, et toujours pour un lot ou des frais |
| ligne_commande_id | → lignes_commande | oui | — | ligne de la commande au fournisseur que cet achat reçoit |
| description | texte(1,500) | non | — | désignation, telle que l'écrit la facture |
| reference | texte(1,60) | oui | — | référence du produit ; numéro de l'objet au livre |
| nom | texte(1,200) | oui | — | nom d'un produit à créer |
| code_barres | texte(1,50) | oui | — | code-barres d'un produit à créer |
| taille | texte(1,20) | oui | — | taille d'un produit à créer |
| couleur | texte(1,30) | oui | — | couleur d'un produit à créer |
| modele_id | → categories_produits | oui | — | modèle d'un produit à créer |
| categorie_id | → categories_produits | oui | — | catégorie d'un produit à créer |
| unite_id | → unites_produits | oui | — | unité d'un produit à créer |
| prix_vente_ttc | centimes(0,99999999999) | oui | — | prix de vente d'un produit à créer, saisi ou proposé par le barème |
| taux_tva_vente | taux(0,2000) | oui | — | taux de TVA de la vente d'un produit à créer |
| denree_alimentaire | booléen | non | false | « Denrée alimentaire ou aliment pour animaux de compagnie revendu en l'état au consommateur » |
| prix_impose | booléen | non | false | « Prix imposé (livre) » |
| quantite | entier(1,999999) | non | 1 | quantité, toujours entière |
| unite_nom | texte(1,50) | oui | — | nom de l'unité, copié du produit ; vide : « unité » |
| unite_code | liste(C62, H87, PR, SET, DZN, XBX, XPK, XBO, XRO, XSA) | non | C62 | code de l'unité, copié du produit |
| prix_unitaire_ht | grand(0,999999999990000) | oui | — | PU HT dans la monnaie de la facture, en millionièmes ; vide pour un lot, dont la facture n'écrit que les montants |
| remise_pourcentage | taux(0,10000) | non | 0 | remise de la ligne |
| taux_tva | taux(0,2700) | non | — | taux de TVA de l'achat |
| montant_ht_monnaie | centimes(0,99999999999) | oui | — | HT de la ligne dans la monnaie de la facture ; vide en euros |
| montant_ht | centimes(0,99999999999) | non | 0 | HT de la ligne en euros, remise déduite, tel que l'écrit la facture |
| montant_tva | centimes(0,99999999999) | non | 0 | part de la TVA facturée de son taux ; 0 pour une TVA autoliquidée |
| montant_ttc | centimes(0,99999999999) | non | 0 | TTC de la ligne ; pour un lot, prix que les rachats se partagent |
| part_escompte_ht | centimes(0,99999999999) | non | 0 | part de l'escompte déduit sur la facture |
| part_frais_ht | centimes(0,99999999999) | non | 0 | part des frais d'approche et des droits de douane |
| tva_non_recuperable | centimes(0,99999999999) | non | 0 | part de la TVA que la société ne récupère pas, comprise dans le coût |
| cout_entree_ht | calculé centimes : `montant_ht - part_escompte_ht + part_frais_ht + tva_non_recuperable` | non | — | coût d'entrée de la ligne |
| cout_unitaire_ht | calculé grand : `((montant_ht - part_escompte_ht + part_frais_ht + tva_non_recuperable) * 200 + quantite) / (2 * quantite::bigint)` | non | — | coût d'une unité en dix-millièmes d'euro, au plus proche, un demi au-dessus |
| motif_sans_tva | liste(marge_fournisseur, non_redevable) | oui | — | « Régime de la marge du fournisseur » ou « Fournisseur non redevable de la TVA », pour un lot sans TVA |
| mention_marge | booléen | non | false | « La facture porte la mention du régime de la marge » |

- Unique : (etablissement_id, facture_achat_id, produit_id)
- Contrôle : `lignes_achat_selon_le_type` : `CASE type WHEN 'produit' THEN prix_unitaire_ht IS NOT NULL AND (produit_id IS NOT NULL OR nom IS NOT NULL) WHEN 'objet_occasion' THEN produit_id IS NOT NULL AND quantite = 1 AND reference IS NOT NULL AND montant_tva = 0 ELSE produit_id IS NULL AND quantite = 1 AND num_nonnulls(reference, prix_unitaire_ht, ligne_commande_id) = 0 END`
- Contrôle : `lignes_achat_produit_a_creer` : `type = 'produit' OR (num_nonnulls(nom, code_barres, taille, couleur, modele_id, categorie_id, unite_id, prix_vente_ttc, taux_tva_vente) = 0 AND NOT denree_alimentaire AND NOT prix_impose)`
- Contrôle : `lignes_achat_commande_d_un_produit` : `ligne_commande_id IS NULL OR type = 'produit'`
- Contrôle : `lignes_achat_ttc` : `montant_ttc = montant_ht + montant_tva AND (taux_tva > 0 OR montant_tva = 0)`
- Contrôle : `lignes_achat_parts_du_cout` : `part_escompte_ht <= montant_ht AND tva_non_recuperable <= montant_tva AND (type = 'produit' OR part_frais_ht = 0)`
- Contrôle : `lignes_achat_motif_d_un_lot` : `(motif_sans_tva IS NULL OR (type = 'lot_occasion' AND montant_tva = 0)) AND (NOT mention_marge OR motif_sans_tva IS NOT DISTINCT FROM 'marge_fournisseur')`
- Contrôle : `lignes_achat_designation_ecrite` : `description ~ '\S'`
- Figé : toujours : facture_achat_id, type
- Déclencheur : `lignes_achat_20_achat_modifiable` : refuse d'ajouter, de changer ou de supprimer une ligne d'un achat validé, hors une correction permise à cet achat, son coût corrigé par des frais, une déclaration en douane ou la facture reçue
- Déclencheur : `lignes_achat_20_type_de_sa_facture` : refuse une ligne d'objet hors d'une facture du livre ou du dépôt-vente et toute autre ligne dans celle-ci, une ligne de frais hors d'une facture de frais d'approche, un lot hors d'un établissement « Objets d'occasion », et une commande d'un autre fournisseur
- Déclencheur : `lignes_achat_20_produit_achetable` : refuse un produit sans stock suivi, ou un produit d'occasion hors d'une facture du livre ou du dépôt-vente
- Déclencheur : `lignes_achat_90_complete_a_la_validation` : différé à la fin de la transaction, refuse un achat validé dont une ligne de produit n'a pas son produit, dont un lot sans TVA n'a pas son motif, ou n'a pas la mention du régime de la marge que ce motif exige, ou dont les totaux ne sont pas les sommes de ses lignes
