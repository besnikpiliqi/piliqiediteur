# paiement_allocations

- Niveau : Établissement
- Partie : etablissement/paiements
- Reprend : `database/migrations/2026_10_04_100002_create_paiement_allocations_table.php`
- Rôle : part d'un paiement ou d'un crédit d'avoir imputée sur une facture ou un ticket ; ce qui s'annule s'écrit par une ligne opposée.
- Règles : paiements-et-avoirs.md:19-20,42,50,53,54,59,69-72, integrations-et-paiement-en-ligne.md:43, comptabilite.md:43
- Droits : ajout seul
- Formulaire : facture_id, montant
- Conservation : dix ans, sans effacement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| paiement_id | → paiements | oui | — | paiement imputé, ou sa contre-passation ; avec un avoir, la part payée qui signe l'emploi d'un bon d'avoir, ou la contre-passation qui le rend au bon |
| avoir_id | → avoirs | oui | — | avoir dont le crédit s'impute ; vide pour un paiement |
| facture_id | → factures | non | — | facture ou ticket réglé |
| montant | centimes(-99999999999,99999999999) | non | — | part imputée ; négative quand elle s'annule |
| auteur_id | → users | oui | — | compte qui a fait le geste ; vide pour un paiement en ligne et ce qui suit de sa contre-passation |
| auteur_nom | texte(1,255) | oui | — | son nom à cet instant |

- Contrôle : `paiement_allocations_une_origine` : `num_nonnulls(paiement_id, avoir_id) >= 1`
- Contrôle : `paiement_allocations_non_nulle` : `montant <> 0`
- Contrôle : `paiement_allocations_auteur_nomme` : `(auteur_id IS NULL) = (auteur_nom IS NULL)`
- Index : (etablissement_id, created_at, id) où `avoir_id IS NOT NULL` — crédit d'avoir utilisé, clôture du jour et contrôle de chaque nuit des totaux du jour
- Déclencheur : `paiement_allocations_20_dans_les_limites` : refuse une imputation qui dépasse le restant dû de la facture, le montant du paiement ou le crédit qui reste à l'avoir, et une annulation qui dépasse ce qui était imputé
- Déclencheur : `paiement_allocations_20_meme_client` : refuse d'imputer le paiement ou le crédit d'un client sur la facture d'un autre, hors un bon d'avoir du client comptoir employé avec une part payée et l'avoir d'annulation d'un ticket transformé, réservé à la facture née de lui
