# missions_dossier

- Niveau : Cabinet
- Partie : cabinet/mission
- Reprend : nouvelle
- Rôle : une mission d'une lettre de mission, une ligne par type, avec ses textes copiés du modèle.
- Règles : methodes-du-cabinet.md:57-61, equipe-du-cabinet.md:67,68,72,77, missions-du-cabinet.md:15,16, isolation-et-lectures.md:49, tables-de-la-base.md:47, tables-de-la-base-suite.md:16, demandes-repetees.md:27
- Droits : ajouter, modifier (contenu, pieces_et_delais, taches_cabinet, taches_client, presentation_objectif, presentation_responsabilites, presentation_deontologie, presentation_irregularites, presentation_limites, presentation_entite, presentation_referentiel, presentation_conclusion, clauses_rgpd), supprimer
- Formulaire : type, contenu, pieces_et_delais, taches_cabinet, taches_client, presentation_objectif, presentation_responsabilites, presentation_deontologie, presentation_irregularites, presentation_limites, presentation_entite, presentation_referentiel, presentation_conclusion, clauses_rgpd
- Conservation : avec sa lettre, dix ans, sans purge, même après la fin du lien ; « Effacer maintenant » d'un cabinet parti l'efface par la fonction des effacements

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| dossier_id | → dossiers_cabinet | non | — | dossier |
| lettre_mission_id | → lettres_mission | non | — | lettre qui la porte |
| type | liste(tenue, presentation_comptes, declarations_fiscales, paie_dsn, juridique, conseil) | non | — | type de la mission ; il réunit une même mission d'une version à l'autre dans la rentabilité |
| contenu | texte(1,20000) | oui | — | ce qu'elle comprend ; une rubrique vide de son type se signale et empêche la signature de la lettre |
| pieces_et_delais | texte(1,20000) | oui | — | pièces à fournir et leurs délais |
| taches_cabinet | texte(1,20000) | oui | — | tâches du cabinet, une par ligne |
| taches_client | texte(1,20000) | oui | — | tâches du client, une par ligne |
| presentation_objectif | texte(1,20000) | oui | — | présentation des comptes : nature et objectif, ni audit ni examen limité |
| presentation_responsabilites | texte(1,20000) | oui | — | responsabilités de chacun |
| presentation_deontologie | texte(1,20000) | oui | — | renvoi au code de déontologie et à la norme |
| presentation_irregularites | texte(1,20000) | oui | — | la mission ne vise pas à déceler les erreurs, actes illégaux ou autres irrégularités |
| presentation_limites | texte(1,20000) | oui | — | ce que ses diligences ne comprennent pas |
| presentation_entite | texte(1,20000) | oui | — | l'entité répond des informations fournies |
| presentation_referentiel | texte(1,20000) | oui | — | référentiel comptable |
| presentation_conclusion | texte(1,20000) | oui | — | conclusion par une attestation |
| clauses_rgpd | texte(1,20000) | oui | — | paie : clauses de l'article 28 du RGPD |

- Unique : (societe_id, lettre_mission_id, type)
- Clé : (societe_id, dossier_id, lettre_mission_id) → lettres_mission (societe_id, dossier_id, id)
- Contrôle : `missions_dossier_rubriques_de_son_type` : `(type = 'presentation_comptes' OR num_nonnulls(presentation_objectif, presentation_responsabilites, presentation_deontologie, presentation_irregularites, presentation_limites, presentation_entite, presentation_referentiel, presentation_conclusion) = 0) AND (type = 'paie_dsn' OR clauses_rgpd IS NULL)`
- Figé : toujours : dossier_id, lettre_mission_id, type
- Déclencheur : `missions_dossier_20_lettre_en_preparation` : refuse d'ajouter, de changer ou de supprimer une mission d'une lettre que le cabinet a signée, ou d'un dossier au lien terminé
