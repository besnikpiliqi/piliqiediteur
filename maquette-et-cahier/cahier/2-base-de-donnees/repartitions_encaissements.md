# repartitions_encaissements

- Niveau : Établissement
- Partie : societe/tva
- Reprend : nouvelle
- Rôle : ce que chaque événement encaisse ou déplace d'une facture, d'un ticket ou d'un acompte, par part et par taux, calculé une fois et gardé.
- Règles : tva-exigible-et-regimes.md:36-51, regime-micro-et-reel.md:16, prorata-et-credit-de-tva.md:15, prix-et-tva.md:112-119, tva-sur-la-marge.md:21-24, territoires-et-ventes-hors-de-france.md:30-31, guichet-unique-oss.md:49, tables-de-la-base.md:50,54
- Droits : ajout seul
- Formulaire : aucune
- Conservation : dix ans, sans effacement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| facture_id | → factures | oui | — | facture ou ticket dont les parts bougent ; pour l'emploi d'un crédit, une ligne sur le document qu'il règle et une sur celui dont l'avoir est né, ou une seule, nette, quand c'est le même document |
| recu_paiement_id | → recus_paiement | oui | — | reçu d'un acompte, avant sa facture finale |
| paiement_allocation_id | → paiement_allocations | oui | — | événement : imputation d'un paiement, sa contre-passation, ou emploi d'un crédit d'avoir après son émission |
| avoir_id | → avoirs | oui | — | événement : émission d'un avoir, avec ce qu'elle impute aussitôt |
| facture_finale_id | → factures | oui | — | événement : émission de la facture finale, qui répartit de nouveau ses acomptes et les régularise |
| paiement_id | → paiements | oui | — | événement sans imputation : encaissement d'un acompte sur son reçu, sa contre-passation, ou remboursement noté d'un crédit |
| part | liste(service, marge, bien, service_sans_tva, bien_sans_tva, debours, taxe_sejour) | non | — | part du document, dans l'ordre de la répartition |
| sans_droit_a_deduction | booléen | non | false | service ou bien exonéré par un motif sans droit à déduction, ce que dit le motif ; il suit ceux qui ouvrent ce droit |
| territoire | liste(metropole, corse, guadeloupe, martinique, reunion, guyane, mayotte, saint_martin, saint_barthelemy, saint_pierre_et_miquelon) | non | — | territoire dont les taux s'appliquent à la part |
| taux_tva | taux(0,2700) | non | — | taux de TVA, de TGCA ou du pays du client ; pour la marge, taux du bien neuf |
| pays_oss | texte(2) | oui | — | pays du client d'une part du guichet unique |
| ttc | centimes(-99999999999,99999999999) | non | — | part encaissée cumulée après l'événement, moins celle gardée à l'événement précédent |
| tva | centimes(-99999999999,99999999999) | non | — | TVA cumulée après l'événement, moins celle gardée à l'événement précédent ; pour la marge, celle de la marge |
| base | calculé centimes : `ttc - tva` | oui | — | base hors taxe |
| jour | jour | non | — | jour de l'événement, au calendrier de l'établissement : réception du paiement, émission de l'avoir ou de la facture finale, emploi ou remboursement du crédit |
| exigible_le | jour | oui | — | jour où cette TVA devient exigible, ou se minore, celui de l'événement ; pour un service ou un bien sans TVA, jour où elle l'aurait été ; vide pour les débours et la taxe de séjour, et quand la TVA est due à la livraison ou à la facture |

- Unique : (etablissement_id, facture_id, recu_paiement_id, paiement_allocation_id, avoir_id, facture_finale_id, paiement_id, part, sans_droit_a_deduction, territoire, taux_tva, pays_oss) nuls égaux
- Contrôle : `repartitions_encaissements_un_document` : `num_nonnulls(facture_id, recu_paiement_id) = 1`
- Contrôle : `repartitions_encaissements_un_evenement` : `num_nonnulls(paiement_allocation_id, avoir_id, facture_finale_id, paiement_id) = 1`
- Contrôle : `repartitions_encaissements_facture_finale` : `facture_finale_id IS NULL OR (facture_id IS NOT NULL AND facture_id = facture_finale_id)` — la régularisation des acomptes est sur la facture finale
- Contrôle : `repartitions_encaissements_non_nulle` : `ttc <> 0 OR tva <> 0`
- Contrôle : `repartitions_encaissements_part_sans_tva` : `part NOT IN ('service_sans_tva', 'bien_sans_tva', 'debours', 'taxe_sejour') OR (tva = 0 AND taux_tva = 0 AND pays_oss IS NULL)` — ces parts n'ont pas de TVA
- Contrôle : `repartitions_encaissements_droit_a_deduction` : `NOT sans_droit_a_deduction OR part IN ('service_sans_tva', 'bien_sans_tva')` — seule une vente sans TVA peut ne pas ouvrir droit à déduction
- Contrôle : `repartitions_encaissements_exigible_ce_jour` : `exigible_le IS NULL OR (exigible_le = jour AND part NOT IN ('debours', 'taxe_sejour'))` — la TVA d'un encaissement devient exigible le jour de l'événement
- Contrôle : `repartitions_encaissements_pays_lisible` : `pays_oss IS NULL OR (pays_oss ~ '^[A-Z]{2}$' AND part IN ('service', 'bien'))`
- Index : (etablissement_id, exigible_le, id) où `exigible_le IS NOT NULL` — TVA exigible et TGCA d'une période, et contrôle de chaque nuit des totaux du jour
- Index : (etablissement_id, jour, id) — encaissements d'un jour pour l'e-reporting, et contrôle de chaque nuit des recettes de `totaux_micro_jour`
- Déclencheur : `repartitions_encaissements_20_dans_le_document` : refuse un cumul qui sort des montants du document pour sa part, une ligne d'un document pas émis, et une part de bien ou de marge, avec ou sans TVA, datée hors d'un acompte, de sa régularisation, de son avoir ou de Saint-Martin
