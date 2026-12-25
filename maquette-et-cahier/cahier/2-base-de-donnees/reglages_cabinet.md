# reglages_cabinet

- Niveau : Cabinet
- Partie : cabinet/methodes-du-cabinet
- Reprend : nouvelle
- Rôle : les réglages datés du cabinet, une ligne par changement, la dernière valant : pourcentage de la revue analytique, bases du seuil de signification, délais de la revue de vigilance, modèle de la plaquette et plan standard.
- Règles : methodes-du-cabinet.md:16-20,36, equipe-du-cabinet.md:51,52, production-comptable-du-cabinet.md:18,19,37, demandes-repetees.md:27, vitesse-et-tables-de-totaux.md:42
- Droits : ajout seul
- Formulaire : revue_analytique_pourcentage, seuil_chiffre_affaires, seuil_total_bilan, seuil_resultat, vigilance_faible_mois, vigilance_moyen_mois, vigilance_eleve_mois, plaquette_logo, plaquette_detail, plaquette_soldes, plaquette_commentaires, compte, intitule, compte_designe, actif
- Conservation : dix ans, sans purge

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| reglage | liste(revue_analytique, seuil_signification, revue_vigilance, plaquette, subdivision, compte_designe) | non | — | ce que règle la ligne ; les deux derniers font le plan standard |
| revue_analytique_pourcentage | petit(1,100) | oui | — | variation au-delà de laquelle un compte des classes 6 et 7 se justifie |
| seuil_chiffre_affaires | taux(10,10000) | oui | — | pourcentage du chiffre d'affaires net ; vide quand la base n'est pas cochée |
| seuil_total_bilan | taux(10,10000) | oui | — | pourcentage du total du bilan ; vide quand la base n'est pas cochée |
| seuil_resultat | taux(10,10000) | oui | — | pourcentage du résultat de l'exercice ; vide quand la base n'est pas cochée |
| vigilance_faible_mois | petit(1,1200) | oui | — | délai de la revue au niveau « Faible », en mois ; vide tant qu'il n'est pas réglé |
| vigilance_moyen_mois | petit(1,1200) | oui | — | délai au niveau « Moyen » |
| vigilance_eleve_mois | petit(1,1200) | oui | — | délai au niveau « Élevé », et en vigilance renforcée |
| plaquette_logo | booléen | oui | — | logo du cabinet sur la couverture, avec son nom |
| plaquette_detail | booléen | oui | — | détail du bilan et du compte de résultat coché d'office |
| plaquette_soldes | booléen | oui | — | soldes intermédiaires de gestion cochés d'office |
| plaquette_commentaires | booléen | oui | — | page de commentaires cochée d'office |
| compte | texte(1,12) | oui | — | numéro d'une subdivision du plan standard, ou compte de PILIQI dont une subdivision prend la place |
| intitule | texte(1,100) | oui | — | intitulé de la subdivision |
| compte_designe | texte(1,12) | oui | — | subdivision proposée à la place du compte de PILIQI, ou ce compte lui-même |
| actif | booléen | non | true | une subdivision désactivée ne se propose plus |
| regle_par_id | → users | non | — | propriétaire, ou responsable du dispositif pour la vigilance |
| regle_par_nom | texte(1,255) | non | — | son nom à cet instant |

- Contrôle : `reglages_cabinet_de_son_reglage` : `(reglage = 'revue_analytique') = (revue_analytique_pourcentage IS NOT NULL) AND (reglage = 'seuil_signification' OR num_nonnulls(seuil_chiffre_affaires, seuil_total_bilan, seuil_resultat) = 0) AND (reglage = 'revue_vigilance' OR num_nonnulls(vigilance_faible_mois, vigilance_moyen_mois, vigilance_eleve_mois) = 0) AND num_nonnulls(plaquette_logo, plaquette_detail, plaquette_soldes, plaquette_commentaires) = CASE WHEN reglage = 'plaquette' THEN 4 ELSE 0 END` — une ligne ne porte que son réglage
- Contrôle : `reglages_cabinet_plan_standard` : `(reglage IN ('subdivision', 'compte_designe')) = (compte IS NOT NULL) AND (reglage = 'subdivision') = (intitule IS NOT NULL) AND (reglage = 'compte_designe') = (compte_designe IS NOT NULL) AND (actif OR reglage = 'subdivision')`
- Contrôle : `reglages_cabinet_comptes_en_chiffres` : `(compte IS NULL OR compte ~ '^[0-9]+$') AND (compte_designe IS NULL OR compte_designe ~ '^[0-9]+$') AND (reglage <> 'subdivision' OR char_length(compte) > 3)`
- Contrôle : `reglages_cabinet_seuils_au_dixieme` : `COALESCE(seuil_chiffre_affaires, 0) % 10 = 0 AND COALESCE(seuil_total_bilan, 0) % 10 = 0 AND COALESCE(seuil_resultat, 0) % 10 = 0`
- Contrôle : `reglages_cabinet_delais_depuis_juillet_2027` : `created_at < TIMESTAMPTZ '2027-07-09 22:00:00+00' OR (COALESCE(vigilance_eleve_mois, 0) <= 12 AND COALESCE(vigilance_faible_mois, 0) <= 60 AND COALESCE(vigilance_moyen_mois, 0) <= 60)` — à partir du 10/07/2027, douze mois au plus pour « Élevé », soixante pour les deux autres
- Index : (societe_id, reglage, compte, id DESC) — réglage en vigueur, ses versions, et plan standard
- Déclencheur : `reglages_cabinet_20_auteur_permis` : refuse un auteur autre que le propriétaire du cabinet, ou, pour les délais de la vigilance, que le responsable du dispositif
- Déclencheur : `reglages_cabinet_20_du_plan` : refuse une subdivision dont le numéro est un compte de PILIQI ou n'en prolonge aucun d'au moins trois chiffres, et la désignation d'un compte qui n'est ni celui de PILIQI ni une de ses subdivisions actives
