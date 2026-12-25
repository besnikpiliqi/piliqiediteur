# controles_revision

- Niveau : Cabinet
- Partie : cabinet/controles
- Reprend : nouvelle
- Rôle : le résultat de chaque contrôle de PILIQI sur la feuille maîtresse de son cycle, avec la date de son calcul et l'explication d'une anomalie.
- Règles : methodes-du-cabinet.md:35,46,49,51, isolation-et-lectures.md:49, tables-de-la-base.md:47,53, tables-de-la-base-suite.md:16, vitesse-et-tables-de-totaux.md:42, equipe-du-cabinet.md:72,74, demandes-repetees.md:27
- Droits : ajouter, modifier (resultat, detail, calcule_le, explication, expliquee_le, expliquee_par_id, expliquee_par_nom)
- Formulaire : explication
- Conservation : dix ans, sans purge, même après la fin du lien

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| dossier_id | → dossiers_cabinet | non | — | dossier |
| revision_cycle_id | → revisions_cycle | non | — | feuille maîtresse du cycle où se range le contrôle |
| code | texte(1,60) | non | — | contrôle, dans le référentiel de PILIQI |
| resultat | liste(ok, anomalie, sans_objet) | non | — | résultat du dernier calcul |
| detail | texte(1,2000) | oui | — | ce que le contrôle a trouvé |
| calcule_le | instant | non | — | instant du dernier calcul, sur les soldes de ce moment |
| explication | texte(1,2000) | oui | — | explication écrite de l'anomalie |
| expliquee_le | instant | oui | — | instant de l'explication |
| expliquee_par_id | → users | oui | — | son auteur |
| expliquee_par_nom | texte(1,255) | oui | — | son nom à cet instant |

- Unique : (societe_id, revision_cycle_id, code)
- Clé : (societe_id, dossier_id, revision_cycle_id) → revisions_cycle (societe_id, dossier_id, id)
- Contrôle : `controles_revision_anomalie_decrite` : `resultat <> 'anomalie' OR detail IS NOT NULL`
- Contrôle : `controles_revision_explication_signee` : `num_nonnulls(explication, expliquee_le, expliquee_par_id, expliquee_par_nom) IN (0, 4)`
- Index : (societe_id, dossier_id, revision_cycle_id) où `resultat = 'anomalie'` — nombre des anomalies de chaque feuille
- Figé : toujours : dossier_id, revision_cycle_id, code
- Déclencheur : `controles_revision_20_feuille_ouverte` : refuse une explication sur une feuille visée, après la signature de l'attestation de l'exercice, ou d'un autre que le collaborateur comptable, le chef de mission ou le signataire du dossier
- Déclencheur : `controles_revision_20_dossier_lie` : refuse toute écriture dans un dossier au lien terminé
