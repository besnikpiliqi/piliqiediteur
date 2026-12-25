# totaux_paie_mois

- Niveau : Société et établissement
- Partie : societe/remunerations
- Reprend : nouvelle
- Rôle : un dépôt des pièces de paie d'un mois pour un établissement employeur, avec ses totaux établis au dépôt et jamais recalculés.
- Règles : missions-du-cabinet.md:18,20,21,24,25, vitesse-et-tables-de-totaux.md:74,75, comptes-et-equipe.md:65,70,71, conservation-et-effacements.md:19, demandes-repetees.md:27, tables-de-la-base.md:48-55
- Lecture : hors établissement
- Droits : ajouter, modifier (remplace_le)
- Auteurs : depose_par
- Formulaire : mois, cotisations_patronales
- Conservation : dix ans, sans effacement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| mois | jour | non | — | premier jour du mois de la paie |
| remplace_id | → totaux_paie_mois | oui | — | dépôt du même mois que celui-ci remplace |
| remplace_le | instant | oui | — | instant où un autre dépôt l'a remplacé ; vide tant qu'il vaut |
| effectif | entier(0,1000000) | non | — | salariés du dépôt |
| brut | centimes(0,99999999999999) | non | — | somme des bruts de ses lignes |
| cotisations_salariales | centimes(0,99999999999999) | non | — | somme de ses lignes |
| cotisations_patronales | centimes(0,99999999999999) | non | — | total du journal de paie |
| prelevement_source | centimes(0,99999999999999) | non | — | somme de ses lignes |
| net | centimes(0,99999999999999) | non | — | somme de ses lignes |
| depose_par_nom | texte(1,255) | non | — | auteur du dépôt, son nom à cet instant |
| depose_par_qualite | liste(proprietaire, expert_comptable, gestionnaire_paie, signataire) | non | — | sa qualité |

- Unique : (societe_id, remplace_id)
- Unique : `totaux_paie_mois_un_en_vigueur` : (societe_id, etablissement_id, mois) où `remplace_le IS NULL`
- Clé : (societe_id, etablissement_id, mois, remplace_id) → totaux_paie_mois (societe_id, etablissement_id, mois, id)
- Contrôle : `totaux_paie_mois_d_un_employeur` : `etablissement_id IS NOT NULL` — un dépôt est celui d'un établissement employeur
- Contrôle : `totaux_paie_mois_premier_du_mois` : `extract(day from mois) = 1`
- Contrôle : `totaux_paie_mois_qualite_de_l_auteur` : `(depose_par_cabinet_id IS NOT NULL) = (depose_par_qualite IN ('gestionnaire_paie', 'signataire'))` — le propriétaire et l'expert-comptable déclaré écrivent par un compte de la société, les autres par le lien
- Index : (societe_id, etablissement_id, mois DESC, id DESC) — « Rémunérations », tuiles du mois et historique
- Figé : toujours : mois, remplace_id, effectif, brut, cotisations_salariales, cotisations_patronales, prelevement_source, net, depose_par_id, depose_par_cabinet_id, lien_id, cabinet_id, depose_par_nom, depose_par_qualite
- Figé : quand `remplace_le IS NOT NULL` : remplace_le
- Déclencheur : `totaux_paie_mois_20_egaux_a_ses_lignes` : refuse, à la fin de la transaction, un dépôt dont l'effectif ou un total n'est pas celui de ses lignes, ou qui n'a pas son journal de paie
- Déclencheur : `totaux_paie_mois_20_remplacement` : refuse un dépôt marqué remplacé sans celui qui le remplace dans la même transaction, et toute suppression
- Déclencheur : `totaux_paie_mois_20_auteur_permis` : refuse un dépôt d'un comptable hors d'un lien actif ou d'une déclaration en cours qui a le partage « paie » et ouvre l'établissement
