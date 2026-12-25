# clotures_caisse_personnelles_paiements

- Niveau : Établissement
- Sans uuid
- Partie : etablissement/les-caisses
- Reprend : `database/migrations/2026_10_09_100001_create_clotures_caisse_personnelles_table.php`
- Rôle : pièce d'une caisse personnelle, écrite dans la transaction de cette pièce : une vente ou un paiement de toute sorte ; chaque pièce n'est que dans une caisse.
- Règles : caisse-et-clotures.md:28,40-44,119, paiements-et-avoirs.md:24,63,83, tableau-de-bord.md:15
- Droits : ajout seul
- Formulaire : aucune
- Conservation : dix ans, sans effacement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| cloture_caisse_personnelle_id | → clotures_caisse_personnelles | non | — | caisse |
| facture_id | → factures | oui | — | ticket ou facture vendu |
| paiement_id | → paiements | oui | — | encaissement, contre-passation, remboursement, dépôt, indemnité, paiement d'un rachat ou règlement d'un déposant |

- Unique : (etablissement_id, facture_id)
- Unique : (etablissement_id, paiement_id)
- Contrôle : `clotures_caisse_personnelles_paiements_une_piece` : `num_nonnulls(facture_id, paiement_id) = 1`
- Déclencheur : `clotures_caisse_personnelles_paiements_20_caisse_ouverte` : la caisse verrouillée en partage, refuse une pièce dans une caisse fermée, d'un autre compte que celui de la caisse, ou un paiement noté hors des caisses ou sans vendeur
