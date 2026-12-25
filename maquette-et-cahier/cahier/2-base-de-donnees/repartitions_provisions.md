# repartitions_provisions

- Niveau : Établissement
- Partie : cabinet/honoraires-a-facturer
- Reprend : nouvelle
- Rôle : la répartition d'une provision sur honoraires non imputée, notée une fois à la fin du lien entre ce que le cabinet rend et ce qu'il garde.
- Règles : tables-de-la-base-suite.md:15,18,23,24, cabinets-suite.md:23,49,50,61, equipe-du-cabinet.md:72, production-comptable-du-cabinet.md:29, demandes-repetees.md:25
- Droits : ajout seul
- Formulaire : part_rendue, part_gardee
- Conservation : dix ans, avec la facture ou le reçu d'acompte

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| facture_acompte_id | → factures | oui | — | facture d'acompte de la provision |
| recu_acompte_id | → recus_paiement | oui | — | reçu d'acompte de la provision |
| part_rendue | centimes(0,99999999999) | non | — | part à rendre au client, constatée ensuite par un avoir d'acompte |
| part_gardee | centimes(0,99999999999) | non | — | part que le cabinet garde, recopiée sur l'acompte ; elle ne s'impute jamais |
| notee_le | jour | non | — | date de la note, au calendrier de l'établissement, recopiée sur l'acompte |
| notee_par_id | → users | non | — | compte du cabinet qui l'a notée |
| notee_par_nom | texte(1,255) | non | — | son nom à cet instant |

- Unique : (etablissement_id, facture_acompte_id)
- Unique : (etablissement_id, recu_acompte_id)
- Contrôle : `repartitions_provisions_un_acompte` : `num_nonnulls(facture_acompte_id, recu_acompte_id) = 1` — une facture ou un reçu d'acompte
- Contrôle : `repartitions_provisions_parts_positives` : `part_rendue >= 0 AND part_gardee >= 0 AND part_rendue + part_gardee > 0` — chaque part positive ou nulle, sur un reste non imputé
- Déclencheur : `repartitions_provisions_20_lien_termine` : refuse la note quand le lien du dossier n'a pas pris fin, ou quand la société du cabinet ou l'établissement est en lecture seule, départ du cabinet ayant pris effet compris
- Déclencheur : `repartitions_provisions_20_reste_non_impute` : refuse un document qui n'est pas la provision d'une lettre de mission, un acompte qui a encore un reste dû, et deux parts dont la somme n'est pas le reste non imputé, relu sous verrou
