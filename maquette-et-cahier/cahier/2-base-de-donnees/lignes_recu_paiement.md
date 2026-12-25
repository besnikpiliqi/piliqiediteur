# lignes_recu_paiement

- Niveau : Établissement
- Partie : etablissement/paiements
- Reprend : `database/migrations/2026_10_04_100003_create_lignes_recu_paiement_table.php`
- Rôle : ligne imprimée d'un reçu : une facture réglée, avec ce qui en restait dû ce jour-là, ou, sur un reçu d'acompte, une part par nature, taux et régime avec sa TVA.
- Règles : documents-de-vente.md:106,110,114, prix-et-tva.md:113-117, paiements-et-avoirs.md:42-46,54, hebergement-chantiers-location.md:109, tva-exigible-et-regimes.md:45, caisse-et-clotures.md:54
- Droits : ajout seul
- Formulaire : aucune
- Conservation : dix ans, sans effacement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| recu_paiement_id | → recus_paiement | non | — | reçu |
| rang | petit(1,32767) | non | — | place de la ligne sur le reçu |
| facture_id | → factures | oui | — | facture ou ticket réglé |
| montant | centimes(-99999999999,99999999999) | non | — | part du paiement imputée sur la facture, ou montant TTC de la part de l'acompte, qui peut valoir − 0,01 € |
| credit | centimes(-99999999999,99999999999) | oui | — | crédit d'avoir imputé sur la facture dans le même geste |
| reste_du | centimes(0,99999999999) | oui | — | restant dû de la facture après ce geste |
| nature | liste(bien, service) | oui | — | nature de la part de l'acompte |
| taux_tva | taux(0,2700) | oui | — | taux de la part de l'acompte ; 0 pour une vente sans TVA |
| regime_tva | liste(normal, marge, marge_globale) | oui | — | régime de la part de l'acompte |
| tva | centimes(0,99999999999) | oui | — | TVA comprise dans la part de l'acompte, calculée une fois ; pour une part sur la marge, sa part de la TVA de la marge, que le reçu ne montre pas |

- Unique : (etablissement_id, recu_paiement_id, rang)
- Unique : (etablissement_id, recu_paiement_id, facture_id)
- Unique : `lignes_recu_paiement_une_part_par_taux` : (etablissement_id, recu_paiement_id, nature, taux_tva, regime_tva) où `facture_id IS NULL`
- Contrôle : `lignes_recu_paiement_facture_ou_taux` : `(facture_id IS NOT NULL AND num_nonnulls(credit, reste_du) = 2 AND num_nonnulls(nature, taux_tva, regime_tva, tva) = 0) OR (facture_id IS NULL AND num_nonnulls(credit, reste_du) = 0 AND num_nonnulls(nature, taux_tva, regime_tva, tva) = 4 AND montant >= -1 AND tva <= montant + 2 AND (regime_tva = 'normal' OR nature = 'bien') AND (regime_tva <> 'marge_globale' OR tva = 0))`
- Déclencheur : `lignes_recu_paiement_20_selon_la_nature` : refuse une ligne de facture sur un reçu d'acompte, une ligne de taux sur un autre reçu, toute ligne sur un reçu d'indemnité, et une ligne ajoutée après la transaction où son reçu est né
