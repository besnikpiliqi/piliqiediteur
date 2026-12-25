# controles_societe

- Niveau : Société
- Partie : societe/controles
- Reprend : nouvelle
- Rôle : le résultat de chaque contrôle de PILIQI sur la comptabilité d'un exercice de la société, avec la date de son calcul.
- Règles : comptabilite-cloture-banque-et-tresorerie.md:47, vitesse-et-tables-de-totaux.md:42, tables-de-la-base-suite.md:27
- Droits : ajouter, modifier (resultat, detail, soldes_au, calcule_le, calcule_par_nom, lien_id, cabinet_id, calcule_par_id, calcule_par_cabinet_id)
- Formulaire : aucune
- Conservation : dix ans depuis la clôture de l'exercice, sans effacement
- Lecture : comptable
- Auteurs : calcule_par facultatif

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| exercice_id | → exercices | non | — | exercice contrôlé |
| code | texte(1,60) | non | — | contrôle, dans le référentiel de PILIQI |
| resultat | liste(ok, anomalie, sans_objet) | non | — | résultat du dernier calcul |
| detail | texte(1,2000) | oui | — | ce que le contrôle a trouvé |
| soldes_au | jour | non | — | date des soldes lus |
| calcule_le | instant | non | — | instant du dernier calcul |
| calcule_par_nom | texte(1,500) | oui | — | qui l'a demandé, suivi de son cabinet, ou de « expert-comptable déclaré par la société » ; vide au figement d'un mois |

- Unique : (societe_id, exercice_id, code)
- Contrôle : `controles_societe_anomalie_decrite` : `resultat <> 'anomalie' OR detail IS NOT NULL`
- Figé : toujours : exercice_id, code
