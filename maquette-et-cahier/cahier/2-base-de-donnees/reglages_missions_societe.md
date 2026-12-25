# reglages_missions_societe

- Niveau : Société
- Partie : societe/associes-et-dividendes
- Reprend : nouvelle
- Rôle : les réglages de la paie ou les réglages juridiques de la société ; la dernière ligne d'un domaine vaut.
- Règles : missions-du-cabinet.md:27,32,33,49, demandes-repetees.md:27, tables-de-la-base.md:48-55
- Lecture : hors établissement
- Droits : ajout seul
- Auteurs : regle_par
- Formulaire : effectif_50_au_moins, paie_dans_le_mois, associe_unique, dirigeant_associe_unique, delai_approbation_mois, consultation_ecrite_prevue
- Conservation : dix ans, sans effacement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| domaine | liste(paie, juridique) | non | — | réglages de la paie ou réglages juridiques |
| effectif_50_au_moins | booléen | oui | — | paie : au moins cinquante salariés |
| paie_dans_le_mois | booléen | oui | — | paie : salaires versés dans le mois du travail |
| associe_unique | booléen | oui | — | juridique : un seul associé |
| dirigeant_associe_unique | booléen | oui | — | juridique : l'associé unique, personne physique, est le seul gérant ou le président |
| delai_approbation_mois | petit(1,24) | oui | — | juridique : délai d'approbation des statuts d'une autre société par actions simplifiée ; vide : « six mois, à vérifier dans vos statuts » |
| consultation_ecrite_prevue | booléen | oui | — | juridique : consultation écrite ou acte signé de tous prévus par les statuts |
| regle_par_nom | texte(1,255) | non | — | auteur, son nom à cet instant |
| regle_par_qualite | liste(proprietaire, expert_comptable, gestionnaire_paie, juriste, signataire) | non | — | sa qualité |

- Contrôle : `reglages_missions_societe_de_leur_domaine` : `CASE domaine WHEN 'paie' THEN num_nonnulls(effectif_50_au_moins, paie_dans_le_mois) = 2 AND num_nonnulls(associe_unique, dirigeant_associe_unique, delai_approbation_mois, consultation_ecrite_prevue) = 0 ELSE num_nonnulls(effectif_50_au_moins, paie_dans_le_mois) = 0 AND num_nonnulls(associe_unique, dirigeant_associe_unique, consultation_ecrite_prevue) = 3 END`
- Contrôle : `reglages_missions_societe_dirigeant_seul_associe` : `dirigeant_associe_unique IS NOT TRUE OR associe_unique`
- Contrôle : `reglages_missions_societe_qualite_de_l_auteur` : `(regle_par_cabinet_id IS NOT NULL) = (regle_par_qualite IN ('gestionnaire_paie', 'juriste', 'signataire'))` — le propriétaire et l'expert-comptable déclaré écrivent par un compte de la société, les autres par le lien
- Contrôle : `reglages_missions_societe_role_de_son_domaine` : `regle_par_qualite <> CASE domaine WHEN 'paie' THEN 'juriste' ELSE 'gestionnaire_paie' END`
- Index : (societe_id, domaine, id DESC) — réglages en vigueur, « Rémunérations » et « Associés et dividendes »
- Déclencheur : `reglages_missions_societe_20_auteur_permis` : refuse un réglage d'un comptable hors d'un lien actif ou d'une déclaration en cours qui a le partage du domaine
