> Ce fichier précède les corrections faites à la main après la vérification : les chiffres et les décisions à jour sont dans tri-detail.md.

# Tri des tables du groupe A (établissement)

Détail ligne par ligne : `tri-A.tsv` (table, sort, cible, raison, règles, effet).

## Le compte

- Avant : **92 tables** au groupe A (sur les 291 du plan, avant W31).
- Après le tri : **80 tables** gardées. 12 partent : 10 sont fondues dans une autre table et 2 deviennent une colonne. Aucune n'est retirée.
- En plus : **14 tables** que les règles demandent déjà, mais que le plan n'a jamais comptées (ni dans les 291, ni dans les 280 de W31). Avec elles, le groupe A compte **94 tables**.
- Six autres besoins des règles n'avaient pas de table non plus. Ils se rangent dans des tables gardées, sans en ajouter (voir plus bas).

Le tri retire 12 tables. Le compte final monte pourtant, parce que le plan avait oublié des tables : hébergement, taxe de séjour, chantiers, location, dépôt-vente, commandes, historique des prix, réglages datés.

Ces 14 ajouts viennent des tables proposées du plan (`tables-proposees.tsv`) et des règles relues ici. Ce n'est pas un relevé complet de toutes les règles.

## Tables qui partent (12)

Chaque fusion respecte quatre conditions : même niveau, même verrou (l'ajout seul ne se mêle qu'à l'ajout seul), même durée de conservation, même sorte de ligne. On n'utilise jamais un couple (type, id) : chaque table visée a sa clé composée.

### Détaxe et preuves d'export (5)

- `annulations_bordereau_detaxe` → `visas_detaxe` : c'est la même note datée, une seule par bordereau. Une colonne « sorte » sépare le visa de l'annulation.
- `regularisations_detaxe` → colonne de `visas_detaxe` : la régularisation s'écrit une seule fois, au visa. Deux montants sur la ligne du visa suffisent.
- `annulations_preuve_operation` → `preuves_operation` : l'annulation est une ligne de plus, qui vise la preuve annulée, comme une contre-passation.
- `pieces_preuve_operation` → `pieces_fiche_stock`, renommée `pieces_etablissement` : c'est un fichier reçu de l'établissement, gardé dix ans.
- `pieces_bordereau_detaxe` → `pieces_etablissement` : même raison.

### Caisse (2)

- `clotures_caisse_personnelles_factures` → `clotures_caisse_personnelles_paiements`, renommée `clotures_caisse_personnelles_pieces` : c'est une pièce comptée dans une fermeture de caisse, et une seule table suffit.
- `clotures_caisse_personnelles_rachats` → même table : même raison. La ligne du rachat ne change pas.

### Paiements et achats (3)

- `avoir_allocations` → `paiement_allocations`, renommée `imputations` : c'est une somme imputée sur une facture, qu'elle vienne d'un paiement ou d'un avoir. Les deux tables sont en ajout seul. L'usage d'un crédit s'écrit sur une seule ligne, pour ne jamais compter deux fois.
- `taux_avoirs_fournisseur` → `taux_factures_achat`, renommée `taux_achats` : les colonnes sont les mêmes.
- `frais_approche_achat` → `factures_achat` : la facture du transporteur est un achat (achats-et-stock.md:100). Elle vise l'achat des marchandises.

### Équipe (2)

- `autorisations_affectations` → colonne `autorisations` de `affectations` : elle ne tient que la liste des cases cochées.
- `referentiel_autorisations_etablissement` → `referentiel_autorisations_societe` (niveau Site, groupe B) : c'est la même liste, séparée par une colonne « portée ».

Clés des tables fondues :

- `pieces_etablissement`, `clotures_caisse_personnelles_pieces` et `taux_achats` ont une clé composée par table visée, `CHECK num_nonnulls(...) = 1` et des unicités partielles.
- `imputations` exige au moins un paiement ou un avoir (`>= 1`).
- `visas_detaxe`, `preuves_operation` et `factures_achat` ont une colonne « sorte » ou une clé vers elles-mêmes, avec un `CHECK` par sorte.

## Tables à ajouter (14), toutes de l'établissement

| Table | Règle |
|---|---|
| `hebergements` | hebergement-chantiers-location.md:38 |
| `sejours` | hebergement-chantiers-location.md:54 |
| `lignes_sejour` | hebergement-chantiers-location.md:55 |
| `tarifs_taxe_sejour` | hebergement-chantiers-location.md:25-27 |
| `periodes_taxe_sejour` (avec le reversement) | hebergement-chantiers-location.md:44-47 |
| `chantiers` (avec la réception et l'opposition) | hebergement-chantiers-location.md:66, 97-99 |
| `contrats_location` | hebergement-chantiers-location.md:113 |
| `attestations_assurance_etablissements` | hebergement-chantiers-location.md:92 |
| `contrats_depot` | livre-de-police-et-occasion.md:82-87 |
| `commandes_fournisseur` | achats-et-stock.md:113 |
| `lignes_commande` | achats-et-stock.md:113 |
| `prix_de_vente` (historique) | catalogue.md:54 |
| `reglages_dates` (fond de caisse, remise de fidélité) | caisse-et-clotures.md:26 ; catalogue.md:83 |
| `engagements_clients` (TGCA, attestation d'opérateur) | catalogue.md:30 ; hebergement-chantiers-location.md:90 |

## Besoins des règles rangés sans nouvelle table (6)

- Remboursement noté d'un avoir (paiements-et-avoirs.md:61-64) : une sorte de `paiements`.
- Remboursement de la détaxe (`remboursements_detaxe` proposée, paiements-et-avoirs.md:66) : une sorte de `paiements`.
- Dépôts de garantie (`depots_garantie` proposée, hebergement-chantiers-location.md:102-107) : des sortes de `paiements`. Le montant encore détenu se lit sur `contrats_location`.
- Règlement du déposant (livre-de-police-et-occasion.md:86) : une sorte de `paiements`. Les autres gestes du dépôt (prolonger, rendre) vont en mentions dans `mentions_rachat`.
- Opposition sur la retenue (`oppositions_retenue` proposée) et réception : des colonnes de `chantiers`.
- Reversement de la taxe de séjour (`reversements_taxe_sejour` proposée) : des colonnes de `periodes_taxe_sejour`.

Le journal des consultations du livre de police (livre-de-police-et-occasion.md:21) s'ajoute aussi sans table : `presentations_livre` s'élargit et devient `consultations_livre`. Chaque ligne s'efface un an après (conservation-et-effacements.md:49).

## Gardées, pour des raisons qui peuvent sembler faibles

- `clotures_periodes` : le ticket Z a une procédure de l'éditeur qui lui est propre (caisse-et-clotures.md:78). Une fusion reste possible : voir les propositions de règle.
- `etats_preuve_facture` : la règle veut l'état dans une ligne à part, jamais sur la facture (territoires:97). La facture émise ne change jamais.
- `traces_evenements` : l'adresse IP s'efface, alors que le registre fiscal ne change jamais.
- `fichiers_en_controle`, `pieces_rachat` : chacune a son propre effacement.
- `reponses_des_devis`, `visas_detaxe` : la règle les veut en ajout seul. Voir les propositions de règle.
- `paiements_en_ligne_a_verser`, `remboursements_signales` : la règle de vitesse les nomme.
- Toutes les tables `totaux_*` et `reprises_totaux*` : la règle de vitesse les demande.

## Propositions de règle (l'éditeur décide)

1. `paiements_en_ligne_a_verser` (vitesse-et-tables-de-totaux.md:85) : lire la somme sur un index partiel des paiements en ligne reçus et pas encore versés. Gain : 1 table, ses deux écritures par paiement et son contrôle de chaque nuit.
2. `reponses_des_devis` (devis.md:55) : la réponse s'écrit une seule fois sur la ligne du lien, et la base refuse ensuite de la changer. Gain : 1 table.
3. `visas_detaxe` (territoires-et-ventes-hors-de-france.md:101, 109, 111) : le visa, l'annulation et la régularisation sont notés une seule fois sur la ligne du bordereau. Gain : 1 table.
4. `clotures_periodes` (caisse-et-clotures.md:78) : la fondre dans `clotures_caisse` avec une nature (jour, mois, exercice), l'exception de l'éditeur étant limitée aux tickets Z par un déclencheur. Gain : 1 table.
