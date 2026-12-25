# prorata_deduction

- Niveau : Société
- Partie : societe/credit-de-tva-et-prorata
- Reprend : nouvelle
- Rôle : le prorata de déduction d'une société mixte pour une année civile, prévisionnel puis définitif.
- Règles : prorata-et-credit-de-tva.md:12-22, isolation-espace-de-la-societe.md:30, vitesse-et-tables-de-totaux.md:16,24, demandes-repetees.md:19, tables-de-la-base-suite.md:27
- Droits : ajouter, modifier (precedent_non_representatif, previsionnel_taxees, previsionnel_total, previsionnel_le, previsionnel_par_nom, definitif_taxees, definitif_total, prorata_corrige, motif_correction, confirme_le, confirme_par_nom, lien_id, cabinet_id, confirme_par_id, confirme_par_cabinet_id)
- Formulaire : annee, precedent_non_representatif, previsionnel_taxees, previsionnel_total, prorata_corrige, motif_correction
- Conservation : dix ans, sans effacement
- Lecture : comptable
- Auteurs : confirme_par facultatif

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| annee | petit(2026,2100) | non | — | année civile |
| precedent_non_representatif | booléen | non | false | qui valide les charges dit le prorata de l'année précédente non représentatif : le prévisionnel s'applique |
| previsionnel_taxees | centimes(0,999999999999) | oui | — | ventes prévues qui ouvrent droit à déduction, hors taxe |
| previsionnel_total | centimes(1,999999999999) | oui | — | toutes les ventes prévues, hors taxe |
| previsionnel | calculé petit : `ceil(100::numeric * previsionnel_taxees / NULLIF(previsionnel_total, 0))` | oui | — | prorata prévisionnel, en points entiers, arrondi par excès |
| previsionnel_le | instant | oui | — | saisie du prévisionnel |
| previsionnel_par_nom | texte(1,500) | oui | — | nom de qui l'a saisi, à cet instant, suivi de son cabinet, ou de « expert-comptable déclaré par la société » |
| definitif_taxees | centimes(0,999999999999) | oui | — | bases de l'année dont la TVA est devenue exigible, ou l'aurait été, et qui ouvrent droit à déduction, lues dans `totaux_ventes_taux_jour` |
| definitif_total | centimes(0,999999999999) | oui | — | toutes ces bases, avec ou sans droit à déduction ; zéro sans vente |
| definitif | calculé petit : `ceil(100::numeric * definitif_taxees / NULLIF(definitif_total, 0))` | oui | — | prorata définitif calculé, en points entiers, arrondi par excès ; vide pour une année sans vente, dont les lignes gardent le prorata qu'elles ont pris |
| prorata_corrige | petit(0,100) | oui | — | prorata définitif que retient qui le corrige |
| motif_correction | texte(1,500) | oui | — | motif de la correction |
| confirme_le | instant | oui | — | confirmation du prorata définitif, qui crée la régularisation de chaque ligne mixte, aucune pour une année sans vente |
| confirme_par_nom | texte(1,500) | oui | — | nom de qui l'a confirmé, écrit de même |

- Unique : (societe_id, annee)
- Contrôle : `prorata_deduction_previsionnel_entier` : `num_nonnulls(previsionnel_taxees, previsionnel_total, previsionnel_le, previsionnel_par_nom) IN (0, 4) AND (previsionnel_taxees IS NULL OR previsionnel_taxees <= previsionnel_total)`
- Contrôle : `prorata_deduction_definitif_entier` : `(definitif_taxees IS NULL) = (definitif_total IS NULL) AND (definitif_taxees IS NULL OR definitif_taxees <= definitif_total)`
- Contrôle : `prorata_deduction_correction_motivee` : `(prorata_corrige IS NULL) = (motif_correction IS NULL) AND (prorata_corrige IS NULL OR confirme_le IS NOT NULL)`
- Contrôle : `prorata_deduction_confirmation_entiere` : `(confirme_le IS NULL) = (confirme_par_nom IS NULL) AND (confirme_le IS NULL) = (num_nonnulls(confirme_par_id, confirme_par_cabinet_id) = 0) AND (confirme_le IS NULL) = (definitif_total IS NULL)` — les deux sommes se gardent à la confirmation
- Figé : toujours : annee
- Figé : quand `confirme_le IS NOT NULL` : toute la ligne — un prorata confirmé ne change plus
- Déclencheur : `prorata_deduction_20_societe_mixte` : refuse un prorata d'une société qui n'est ni au réel normal ni au régime simplifié agricole, ou qui n'a déclaré aucun motif d'exonération sans droit à déduction pour l'année
- Déclencheur : `prorata_deduction_20_confirmation_permise` : refuse la confirmation avant la fin de l'année, et tout geste d'un compte qui ne valide pas les charges ou ne voit pas la TVA de la société
