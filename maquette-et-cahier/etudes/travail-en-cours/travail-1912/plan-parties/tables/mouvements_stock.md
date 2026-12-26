### mouvements_stock

- Niveau : Établissement
- Partie : etablissement/produits
- Reprend : `database/migrations/2026_10_02_200004_create_mouvements_stock_table.php`
- Rôle : grand livre du stock : chaque entrée, sortie ou correction de coût d'un produit, le document qui la justifie, et la quantité, la valeur et le coût moyen du produit après elle.
- Règles : ACS50,54-65,76,78,82-88,92,100,101, ADM99, LDP72,73,83-87, ISC26, VIT30,53,56
- Droits : ajout seul
- Formulaire : aucune
- Conservation : dix ans, sans effacement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| produit_id | → produits | non | — | produit suivi en stock |
| produit_nom | texte(1,200) | non | — | son nom ce jour-là, pour l'état du stock à une date |
| sorte | liste(vente, retour_client, achat, correction_achat, retour_fournisseur, inventaire_ouverture, rachat, correction_rachat, depot, restitution, comptage, casse, cession, annulation_cession) | non | — | ce que fait le mouvement ; une correction ne change que le coût |
| survenu_le | instant | non | — | instant du mouvement, pris sous le verrou du produit ; pour un retour au fournisseur daté d'un jour passé, la fin de ce jour, jamais avant le mouvement précédent du produit |
| quantite | entier | non | — | unités entrées, ou sorties en négatif ; 0 pour une correction de coût |
| cout_unitaire_ht | grand(0,99999999999999) | non | — | coût d'une unité en dix-millièmes d'euro : coût d'entrée, coût moyen d'une sortie, ou coût de la ligne d'achat retournée |
| valeur_ht | centimes(-99999999999999,99999999999999) | non | — | valeur entrée, sortie en négatif, ou corrigée |
| quantite_apres | entier | non | — | stock du produit après le mouvement |
| valeur_apres_ht | centimes(0,99999999999999) | non | — | valeur de ce stock, jamais sous 0 € |
| cout_moyen_apres_ht | grand(0,99999999999999) | non | — | coût moyen pondéré après le mouvement, en dix-millièmes d'euro |
| tva_deduite_apres | grand(0,99999999999999) | non | 0 | TVA déduite moyenne d'une unité après le mouvement, en dix-millièmes d'euro, tenue comme le coût moyen |
| facture_id | → factures | oui | — | ticket ou facture d'une vente |
| avoir_id | → avoirs | oui | — | avoir d'un retour du client |
| facture_achat_id | → factures_achat | oui | — | facture d'achat qui entre le stock ; pour une correction de coût, l'achat dont la facture ou la déclaration en douane arrive, ou la facture de frais qui lui est rattachée, ou l'achat dont un avoir sans retour baisse le coût de ce qui reste en stock |
| avoir_fournisseur_id | → avoirs_fournisseur | oui | — | avoir d'un retour au fournisseur |
| inventaire_ouverture_id | → inventaires_ouverture | oui | — | inventaire d'ouverture validé |
| objet_rachete_id | → objets_rachetes | oui | — | objet inscrit au livre de police |
| mention_rachat_id | → mentions_rachat | oui | — | mention qui corrige le coût d'un rachat, ou qui note la restitution d'un invendu |
| contrat_depot_id | → contrats_depot | oui | — | contrat de dépôt de l'objet reçu |
| fiche_stock_id | → fiches_stock | oui | — | fiche de comptage ou de casse validée |
| periode_activite_id | → periodes_activite | oui | — | période de l'établissement close par sa cession, pour la sortie du stock ou son retour |
| auteur_id | → users | non | — | compte qui a fait le document |

- Unique : (etablissement_id, facture_id, produit_id)
- Unique : (etablissement_id, avoir_id, produit_id)
- Unique : `mouvements_stock_une_entree_par_achat` : (etablissement_id, facture_achat_id, produit_id) où `sorte = 'achat'`
- Unique : (etablissement_id, avoir_fournisseur_id, produit_id)
- Unique : (etablissement_id, inventaire_ouverture_id, produit_id)
- Unique : (etablissement_id, objet_rachete_id)
- Unique : (etablissement_id, mention_rachat_id, produit_id)
- Unique : (etablissement_id, contrat_depot_id, produit_id)
- Unique : (etablissement_id, fiche_stock_id, produit_id)
- Unique : (etablissement_id, periode_activite_id, produit_id, sorte)
- Contrôle : `mouvements_stock_un_document` : `num_nonnulls(facture_id, avoir_id, facture_achat_id, avoir_fournisseur_id, inventaire_ouverture_id, objet_rachete_id, mention_rachat_id, contrat_depot_id, fiche_stock_id, periode_activite_id) = 1`
- Contrôle : `mouvements_stock_document_de_sa_sorte` : `CASE WHEN sorte = 'vente' THEN facture_id WHEN sorte = 'retour_client' THEN avoir_id WHEN sorte IN ('achat', 'correction_achat') THEN facture_achat_id WHEN sorte = 'retour_fournisseur' THEN avoir_fournisseur_id WHEN sorte = 'inventaire_ouverture' THEN inventaire_ouverture_id WHEN sorte = 'rachat' THEN objet_rachete_id WHEN sorte IN ('correction_rachat', 'restitution') THEN mention_rachat_id WHEN sorte = 'depot' THEN contrat_depot_id WHEN sorte IN ('comptage', 'casse') THEN fiche_stock_id ELSE periode_activite_id END IS NOT NULL`
- Contrôle : `mouvements_stock_sens` : `CASE WHEN sorte IN ('vente', 'retour_fournisseur', 'casse') THEN quantite < 0 WHEN sorte IN ('retour_client', 'achat', 'inventaire_ouverture') THEN quantite > 0 WHEN sorte IN ('rachat', 'depot') THEN quantite = 1 WHEN sorte = 'restitution' THEN quantite = -1 WHEN sorte IN ('correction_achat', 'correction_rachat') THEN quantite = 0 ELSE quantite <> 0 END`
- Contrôle : `mouvements_stock_valeur_du_sens` : `quantite = 0 OR valeur_ht = 0 OR (valeur_ht > 0) = (quantite > 0)`
- Contrôle : `mouvements_stock_valeur_d_un_stock_nul` : `quantite_apres > 0 OR valeur_apres_ht = 0` — un stock nul ou négatif ne vaut rien
- Contrôle : `mouvements_stock_cession_solde` : `sorte <> 'cession' OR quantite_apres = 0`
- Index : (etablissement_id, produit_id, survenu_le DESC, id DESC) — mouvements de la fiche du produit, quantité au livre à un instant, et état du stock à une date
- Index : (etablissement_id, produit_id, survenu_le DESC) où `sorte = 'vente'` — dernière vente de chaque produit dans l'état du stock à une date
- Déclencheur : `mouvements_stock_20_justifie` : refuse un mouvement dont le document n'est ni émis, ni validé, ni inscrit, qui dépasse les lignes de ce document pour ce produit ou n'est pas au nom de qui l'a fait, et tout mouvement de l'avoir d'annulation et de la facture d'un ticket transformé en facture
- Déclencheur : `mouvements_stock_20_retour_de_cession` : refuse un retour de cession qui n'est pas l'exact contraire, en quantité, en coût et en valeur, de la sortie du même produit par la même cession, et tout retour hors de la transaction qui annule la cession
- Déclencheur : `mouvements_stock_20_tient_le_stock` : refuse un mouvement d'un produit dont le stock n'est pas suivi, d'un instant antérieur au dernier mouvement du produit, ou dont le stock après lui n'est pas le précédent plus sa quantité ; il écrit le stock et le coût moyen de la fiche du produit, verrouillée
