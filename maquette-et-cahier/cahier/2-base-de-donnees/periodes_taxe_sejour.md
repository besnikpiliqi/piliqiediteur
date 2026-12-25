# periodes_taxe_sejour

- Niveau : Établissement
- Partie : etablissement/taxe-de-sejour
- Reprend : nouvelle
- Rôle : période de perception de la taxe de séjour au profit d'une commune, avec ses totaux par taxe, son état et son reversement.
- Règles : hebergement-chantiers-location.md:34,44-49, territoires-et-ventes-hors-de-france.md:41, tableau-de-bord.md:38, demandes-repetees.md:17
- Droits : ajouter, modifier (reverser_avant, part_communale, departementale, idf_grands_projets, idf_mobilites, lignes_nouvelles, etabli_le, reverse_le, reverse_montant, reverse_reference, beneficiaire, interet_retard)
- Formulaire : reverse_le, reverse_montant, reverse_reference, beneficiaire, interet_retard
- Conservation : dix ans, sans effacement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| code_commune | texte(5) | non | — | commune des hébergements de la période |
| debut | jour | non | — | premier jour de la période, selon la délibération |
| fin | jour | non | — | dernier jour de la période |
| reverser_avant | jour | non | — | date de reversement que fixe la délibération |
| part_communale | centimes(-99999999999,99999999999) | non | 0 | part de la commune collectée, avoirs déduits, écrite dans la transaction de chaque document ; à Saint-Barthélemy et à Saint-Pierre-et-Miquelon, la taxe de 5 % |
| departementale | centimes(-99999999999,99999999999) | non | 0 | taxe du département ou de la métropole de Lyon collectée, avoirs déduits |
| idf_grands_projets | centimes(-99999999999,99999999999) | non | 0 | taxe d'Île-de-France de L. 2531-17 collectée, avoirs déduits |
| idf_mobilites | centimes(-99999999999,99999999999) | non | 0 | taxe d'Île-de-France de L. 2531-18 collectée, avoirs déduits |
| lignes_nouvelles | centimes(-99999999999,99999999999) | non | 0 | taxe de L. 4332-4, L. 4332-5 ou L. 4332-6 collectée, avoirs déduits |
| total | calculé centimes : `part_communale + departementale + idf_grands_projets + idf_mobilites + lignes_nouvelles` | non | — | taxe à reverser |
| etabli_le | instant | oui | — | établissement de l'état ; un document émis ensuite entre dans la période suivante |
| reverse_le | jour | oui | — | date du reversement |
| reverse_montant | centimes(0,99999999999) | oui | — | montant reversé |
| reverse_reference | texte(1,100) | oui | — | référence du reversement |
| beneficiaire | texte(1,150) | oui | — | commune ou intercommunalité qui le reçoit |
| interet_retard | centimes(1,99999999999) | oui | — | intérêt de retard, saisi à part |

- Unique : (etablissement_id, code_commune, debut)
- Contrôle : `periodes_taxe_sejour_code_commune_forme` : `code_commune ~ '^[0-9][0-9AB][0-9]{3}$'`
- Contrôle : `periodes_taxe_sejour_dates` : `fin >= debut AND reverser_avant >= debut`
- Contrôle : `periodes_taxe_sejour_reversement_complet` : `num_nonnulls(reverse_le, reverse_montant, reverse_reference, beneficiaire) IN (0, 4)`
- Contrôle : `periodes_taxe_sejour_reversement_apres_etat` : `reverse_le IS NULL OR etabli_le IS NOT NULL`
- Contrôle : `periodes_taxe_sejour_interet_apres_reversement` : `interet_retard IS NULL OR reverse_le IS NOT NULL`
- Index : (etablissement_id, debut DESC, id DESC) — onglet « États et reversements », et ses montants en tête
- Index : (etablissement_id, reverser_avant) où `reverse_le IS NULL AND (etabli_le IS NULL OR total > 0)` — « À faire », état à établir et reversement en retard
- Figé : toujours : code_commune, debut, fin
- Figé : quand `etabli_le IS NOT NULL` : reverser_avant, etabli_le, part_communale, departementale, idf_grands_projets, idf_mobilites, lignes_nouvelles — un état établi ne change plus
- Figé : quand `reverse_le IS NOT NULL` : reverse_le, reverse_montant, reverse_reference, beneficiaire — un reversement noté ne change plus
- Figé : quand `interet_retard IS NOT NULL` : interet_retard
