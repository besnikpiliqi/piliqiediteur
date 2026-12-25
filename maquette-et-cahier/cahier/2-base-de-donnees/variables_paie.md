# variables_paie

- Niveau : Lien
- Partie : cabinet/echanges
- Reprend : nouvelle
- Rôle : une variable de paie du mois d'un salarié, envoyée au comptable par un échange « Paie ».
- Règles : missions-du-cabinet.md:18,23, echanges-cabinet-client.md:21-23, comptes-et-equipe.md:71, isolation-cabinets.md:28,29,54,79, isolation-et-lectures.md:35, donnees-personnelles.md:28,30, tables-de-la-base.md:48-55, demandes-repetees.md:27
- Lecture : liens précédents
- Droits : ajouter, modifier (retiree_le)
- Formulaire : etablissement_id, mois, salarie_nom, nature, absence_nature, du, au, montant, minutes
- Conservation : dix ans, comme les pièces de paie, puis effacée par la fonction unique des effacements
- Auteurs : saisie_par

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| etablissement_id | → etablissements | non | — | établissement employeur |
| mois | jour | non | — | premier jour du mois de paie |
| demande_id | → demandes_documents | oui | — | demande « Paie » à laquelle elle répond |
| salarie_nom | texte(1,255) | non | — | nom et prénoms du salarié |
| salarie_cle | clé(salarie_nom) | non | — | ce nom, sans casse ni accents |
| nature | liste(prime, heures_supplementaires, absence, entree, sortie) | non | — | nature de la variable |
| absence_nature | liste(conges_payes, maladie, accident_travail, autre) | oui | — | nature d'une absence, jamais son motif médical |
| du | jour | oui | — | début d'une absence, ou jour d'une entrée ou d'une sortie |
| au | jour | oui | — | fin d'une absence |
| montant | centimes(1,99999999999) | oui | — | montant brut d'une prime |
| minutes | entier(1,44640) | oui | — | durée des heures supplémentaires |
| saisie_par_nom | texte(1,500) | non | — | nom de l'auteur à cet instant, suivi de son cabinet, ou de « expert-comptable déclaré par la société » |
| retiree_le | instant | oui | — | variable retirée ; une correction en ajoute une autre |

- Clé : (societe_id, lien_id, demande_id) → demandes_documents (societe_id, lien_id, id)
- Contrôle : `variables_paie_salarie_ecrit` : `salarie_nom ~ '\S'` — jamais des espaces seuls
- Contrôle : `variables_paie_premier_du_mois` : `extract(day from mois) = 1`
- Contrôle : `variables_paie_de_sa_nature` : `(nature = 'prime') = (montant IS NOT NULL) AND (nature = 'heures_supplementaires') = (minutes IS NOT NULL) AND (nature = 'absence') = (absence_nature IS NOT NULL) AND (nature = 'absence') = (au IS NOT NULL) AND (nature IN ('absence', 'entree', 'sortie')) = (du IS NOT NULL)` — chaque nature porte ses seules valeurs
- Contrôle : `variables_paie_dates_dans_l_ordre` : `au IS NULL OR au >= du`
- Contrôle : `variables_paie_cabinet_de_l_auteur` : `(cabinet_id IS NOT NULL) = (saisie_par_cabinet_id IS NOT NULL)` — le cabinet n'est nommé que pour une ligne d'un de ses comptes
- Index : (societe_id, etablissement_id, mois, salarie_cle, id) — variables d'un mois et d'un établissement
- Index : (societe_id, salarie_cle, mois) — recherche d'une personne
- Figé : toujours : lien_id, cabinet_id, etablissement_id, mois, demande_id, salarie_nom, nature, absence_nature, du, au, montant, minutes, saisie_par_id, saisie_par_cabinet_id, saisie_par_nom — une variable envoyée ne change plus
- Figé : quand `retiree_le IS NOT NULL` : retiree_le — un retrait ne se reprend pas
- Déclencheur : `variables_paie_20_auteur_permis` : refuse un auteur de la société autre que le propriétaire et l'expert-comptable déclaré, et toute variable hors d'un lien actif ou d'une déclaration en cours, relu sous verrou, qui a le partage « paie » et ouvre l'établissement
- Déclencheur : `variables_paie_20_demande_de_paie` : refuse de répondre à une demande qui n'est pas marquée « Paie »
