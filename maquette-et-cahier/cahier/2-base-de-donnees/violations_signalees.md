# violations_signalees

- Niveau : Société
- Partie : societe/donnees-personnelles
- Reprend : nouvelle
- Rôle : une étape de l'avis d'une violation de données donné à la société, écrite par la fonction de la base des procédures de l'éditeur.
- Règles : donnees-personnelles.md:41,42,62, vitesse-et-tables-de-totaux.md:81, tableau-de-bord.md:56, demandes-repetees.md:30
- Lecture : hors établissement
- Droits : modifier (lu_le, lu_par_id, lu_par_nom)
- Formulaire : aucune
- Conservation : jusqu'au départ de la société, sans effacement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| violation_editeur_id | → violations_editeur | non | — | violation du registre de l'éditeur qui touche la société, jamais montrée à elle |
| rang | petit(1,999) | non | — | rang de l'étape ; le premier avis est la première |
| connue_le | instant | non | — | instant où l'éditeur a connu la violation |
| signalee_le | instant | non | — | instant de l'étape |
| nature_violation | texte(1,2000) | non | — | nature de la violation |
| personnes_touchees | texte(1,2000) | oui | — | catégories et nombre approximatif de personnes de la société, quand ils sont connus |
| donnees_touchees | texte(1,2000) | oui | — | catégories et nombre approximatif d'enregistrements, de même |
| consequences | texte(1,2000) | oui | — | conséquences probables, de même |
| mesures | texte(1,2000) | oui | — | mesures prises ou proposées, de même |
| contact | texte(1,500) | non | — | point de contact |
| lu_le | instant | oui | — | instant où l'étape a été marquée lue |
| lu_par_id | → users | oui | — | propriétaire qui l'a marquée |
| lu_par_nom | texte(1,255) | oui | — | son nom à cet instant |

- Unique : (societe_id, violation_editeur_id, rang)
- Contrôle : `violations_signalees_apres_connaissance` : `signalee_le >= connue_le`
- Contrôle : `violations_signalees_lecture_entiere` : `num_nonnulls(lu_le, lu_par_id, lu_par_nom) IN (0, 3)`
- Index : (societe_id, signalee_le DESC, id DESC) — « Violations signalées » de « Données personnelles »
- Index : (societe_id) où `lu_le IS NULL` — « À faire » du propriétaire, avis non lus
- Figé : toujours : violation_editeur_id, rang, connue_le, signalee_le, nature_violation, personnes_touchees, donnees_touchees, consequences, mesures, contact — ce qui s'apprend ensuite est une autre étape
- Figé : quand `lu_le IS NOT NULL` : lu_le, lu_par_id, lu_par_nom
- Déclencheur : `violations_signalees_20_etapes_suivies` : refuse une étape dont le rang ou la date ne suit pas la précédente, une lecture marquée par un autre compte que le propriétaire, et toute suppression
