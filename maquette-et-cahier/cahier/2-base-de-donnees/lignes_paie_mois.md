# lignes_paie_mois

- Niveau : Société et établissement
- Partie : societe/remunerations
- Reprend : nouvelle
- Rôle : les montants d'un salarié dans un dépôt de paie, repris du journal de paie.
- Règles : missions-du-cabinet.md:20,24-26, vitesse-et-tables-de-totaux.md:75, donnees-personnelles.md:44, conservation-et-effacements.md:19
- Lecture : hors établissement
- Droits : ajout seul
- Formulaire : salarie_nom, poste, brut, cotisations_salariales, prelevement_source, net
- Conservation : dix ans, sans effacement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| depot_id | → totaux_paie_mois | non | — | dépôt |
| mois | jour | non | — | mois du dépôt |
| salarie_nom | texte(1,255) | non | — | nom et prénoms du salarié |
| poste | texte(1,150) | oui | — | poste |
| brut | centimes(0,99999999999999) | non | — | brut |
| cotisations_salariales | centimes(0,99999999999999) | non | — | cotisations salariales |
| prelevement_source | centimes(0,99999999999999) | non | — | prélèvement à la source |
| net | centimes(0,99999999999999) | non | — | net versé |

- Clé : (societe_id, etablissement_id, mois, depot_id) → totaux_paie_mois (societe_id, etablissement_id, mois, id)
- Contrôle : `lignes_paie_mois_d_un_employeur` : `etablissement_id IS NOT NULL`
- Contrôle : `lignes_paie_mois_salarie_nomme` : `salarie_nom ~ '\S'`
- Index : (societe_id, etablissement_id, mois, depot_id, id) — « Rémunérations », tableau par salarié du mois
- Déclencheur : `lignes_paie_mois_20_avec_son_depot` : refuse une ligne ajoutée après la transaction où son dépôt est né
