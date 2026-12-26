### lignes_avoir_fournisseur

- Niveau : Établissement
- Partie : etablissement/avoirs-fournisseur
- Reprend : `database/migrations/2026_10_07_100004_create_lignes_avoir_fournisseur_table.php`
- Rôle : ce qu'un avoir fournisseur rend d'une ligne d'achat : une quantité, un montant HT sans retour, la part d'un lot pas encore inscrite au livre, ou un objet de ce lot ; la désignation, l'unité et le taux se lisent sur la ligne d'achat.
- Règles : ACS49-53,60,116, PTA24,25, LDP59
- Droits : ajouter, modifier (ordre, quantite, montant_ht, montant_tva, montant_ttc), supprimer
- Formulaire : ligne_achat_id, objet_rachete_id, quantite, montant_ht, montant_tva
- Conservation : dix ans, sans effacement ; celles d'un brouillon se suppriment avec lui

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| avoir_fournisseur_id | → avoirs_fournisseur | non | — | avoir fournisseur |
| ordre | petit(1,32000) | non | — | rang dans l'avoir |
| ligne_achat_id | → lignes_achat | non | — | ligne de la facture d'achat |
| objet_rachete_id | → objets_rachetes | oui | — | objet inscrit au livre que l'avoir rend, sur une ligne « Lot d'occasion » |
| quantite | entier(1,999999) | oui | — | quantité retournée ; vide pour la part d'un lot pas encore inscrite, pour des frais et sur un avoir sans retour |
| montant_ht | centimes(0,99999999999) | non | — | HT rendu |
| montant_tva | centimes(0,99999999999) | non | — | TVA rendue |
| montant_ttc | centimes(0,99999999999) | non | — | TTC rendu |

- Unique : `lignes_avoir_fournisseur_une_par_ligne` : (etablissement_id, avoir_fournisseur_id, ligne_achat_id, objet_rachete_id) nuls égaux
- Contrôle : `lignes_avoir_fournisseur_ttc` : `montant_ttc = montant_ht + montant_tva`
- Contrôle : `lignes_avoir_fournisseur_objet_unique` : `objet_rachete_id IS NULL OR quantite IS NOT DISTINCT FROM 1`
- Figé : toujours : avoir_fournisseur_id, ligne_achat_id, objet_rachete_id
- Déclencheur : `lignes_avoir_fournisseur_20_avoir_modifiable` : refuse d'ajouter ou de supprimer une ligne d'un avoir émis, et d'en changer une, hors les montants d'une note d'avoir à recevoir
- Déclencheur : `lignes_avoir_fournisseur_20_plafond_du_retour` : refuse une ligne d'un autre achat que celui de l'avoir, un retour au-delà de ce qui reste retournable et en stock, au-delà du reste à inscrire d'un lot, et un objet d'un autre lot, vendu ou déjà rendu, et, sur tout avoir, un montant HT au-delà du HT restant de la ligne d'achat, ses autres avoirs avec et sans retour déduits, sous le verrou de la ligne d'achat
- Déclencheur : `lignes_avoir_fournisseur_20_quantite_de_son_type` : refuse, sur un avoir avec retour, une ligne de produit ou d'objet sans quantité, et une quantité sur des frais ou sur la part d'un lot pas encore inscrite ; sur un avoir sans retour, une quantité, un objet désigné, une ligne « Lot d'occasion » et une ligne sans montant HT
- Déclencheur : `lignes_avoir_fournisseur_90_totaux_de_l_avoir` : différé à la fin de la transaction, refuse un avoir émis dont les totaux ne sont pas les sommes de ses lignes
