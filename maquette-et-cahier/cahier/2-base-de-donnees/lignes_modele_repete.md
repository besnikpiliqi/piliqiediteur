# lignes_modele_repete

- Niveau : Établissement
- Partie : etablissement/factures
- Reprend : nouvelle
- Rôle : ligne d'un modèle répété, au prix de la fiche ou au prix fixé.
- Règles : documents-de-vente.md:117-118, documents-de-vente.md:121
- Droits : ajouter, modifier, supprimer
- Formulaire : produit_id, service_id, quantite, prix_unitaire_ttc, remise_pourcentage, remise_montant
- Conservation : dix ans, sans effacement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| modele_repete_id | → modeles_repetes | non | — | modèle de la ligne |
| ordre | petit(1,9999) | non | — | place de la ligne |
| produit_id | → produits | oui | — | produit ou article fabriqué à facturer |
| service_id | → services | oui | — | service à facturer |
| quantite | entier(1,999999) | non | 1 | quantité de chaque facture |
| prix_unitaire_ttc | centimes(0,99999999999) | oui | — | PU TTC fixé ; vide : le prix de la fiche le jour du brouillon |
| remise_pourcentage | taux(1,10000) | oui | — | remise fixée en pourcentage |
| remise_montant | centimes(1,99999999999) | oui | — | remise fixée en euros |
| prix_fixe_par_id | → users | oui | — | compte autorisé qui a fixé le prix ou la remise |
| prix_fixe_par_nom | texte(1,255) | oui | — | son nom à cet instant |

- Unique : (etablissement_id, modele_repete_id, ordre)
- Contrôle : `lignes_modele_repete_une_fiche` : `num_nonnulls(produit_id, service_id) = 1` — un produit ou un service
- Contrôle : `lignes_modele_repete_une_remise` : `num_nonnulls(remise_pourcentage, remise_montant) <= 1`
- Contrôle : `lignes_modele_repete_auteur_du_prix` : `(num_nonnulls(prix_unitaire_ttc, remise_pourcentage, remise_montant) > 0) = (prix_fixe_par_id IS NOT NULL) AND (prix_fixe_par_id IS NULL) = (prix_fixe_par_nom IS NULL)` — un prix ou une remise fixés gardent leur auteur
- Déclencheur : `lignes_modele_repete_20_modele_ouvert` : refuse d'ajouter, de changer ou de supprimer une ligne d'un modèle arrêté
