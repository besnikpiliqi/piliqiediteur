# modeles_lettre_mission

- Niveau : Cabinet
- Partie : cabinet/methodes-du-cabinet
- Reprend : nouvelle
- Rôle : les modèles de lettres de mission du cabinet, une ligne par version ; « Préparer la lettre » en copie les textes dans la lettre, qui garde la version suivie.
- Règles : methodes-du-cabinet.md:16-20,57-61, equipe-du-cabinet.md:67, demandes-repetees.md:27, vitesse-et-tables-de-totaux.md:42
- Droits : ajout seul
- Formulaire : nom, droits_obligations, deontologie, mandat, duree, honoraires, conditions_generales, missions, actif
- Conservation : dix ans, sans purge ; chaque version se garde

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| methode | uuid | non | — | le modèle, le même d'une version à l'autre |
| version | entier(1,1000000) | non | — | rang de la version ; la plus haute est en vigueur |
| actif | booléen | non | true | un modèle désactivé ne se propose plus |
| nom | texte(1,100) | non | — | nom du modèle |
| droits_obligations | texte(1,20000) | oui | — | droits et obligations de chacun ; une rubrique vide se signale avant la signature |
| deontologie | texte(1,20000) | oui | — | renvoi au code de déontologie et aux normes de l'Ordre |
| mandat | texte(1,20000) | oui | — | étendue du mandat |
| duree | texte(1,20000) | oui | — | durée et renouvellement |
| honoraires | texte(1,20000) | oui | — | conditions des honoraires |
| conditions_generales | texte(1,20000) | oui | — | conditions générales |
| missions | json | non | — | pour chaque type de mission (tenue, présentation des comptes, déclarations fiscales, paie et DSN, juridique, conseil) : ce qu'elle comprend, les pièces à fournir et leurs délais, la répartition des tâches ligne par ligne, « Cabinet » ou « Client » ; pour la présentation des comptes, ses huit rubriques ; pour la paie, les clauses de l'article 28 du RGPD ; aucune ligne de la base n'y est citée |
| regle_par_id | → users | non | — | propriétaire du cabinet |
| regle_par_nom | texte(1,255) | non | — | son nom à cet instant |

- Unique : (societe_id, methode, version)
- Contrôle : `modeles_lettre_mission_missions_en_objet` : `jsonb_typeof(missions) = 'object'`
- Index : (societe_id, actif, methode, version DESC) — « Méthodes du cabinet » et « Préparer la lettre », dernière version de chacun
- Déclencheur : `modeles_lettre_mission_20_missions_connues` : refuse un type de mission ou une rubrique inconnus, et une tâche qui n'est ni au cabinet ni au client
- Déclencheur : `modeles_lettre_mission_20_version_et_auteur` : refuse une version qui ne suit pas la dernière, et un auteur autre que le propriétaire du cabinet
