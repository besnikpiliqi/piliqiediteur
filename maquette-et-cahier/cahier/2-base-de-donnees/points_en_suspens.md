# points_en_suspens

- Niveau : Cabinet
- Partie : cabinet/controles
- Reprend : nouvelle
- Rôle : une question du dossier posée au client depuis une ligne d'une feuille maîtresse ; la ligne est « Point en suspens » tant que cette question est ouverte, ce qui se lit sur elle.
- Règles : methodes-du-cabinet.md:42,44,46,49,55, isolation-et-lectures.md:44,46,49, tables-de-la-base.md:47,53, tables-de-la-base-suite.md:16, echanges-cabinet-client.md:17,27, equipe-du-cabinet.md:72,74, demandes-repetees.md:27
- Droits : ajout seul
- Formulaire : aucune — la question se saisit dans `questions_dossier`
- Conservation : dix ans, sans purge, même après la fin du lien

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| dossier_id | → dossiers_cabinet | non | — | dossier |
| revision_cycle_id | → revisions_cycle | non | — | feuille maîtresse |
| compte | texte(1,12) | non | — | numéro du compte de la ligne |
| lien_id | → liens_cabinet | non | — | lien par lequel la question se lit |
| client_societe_id | → societes | non | — | société cliente de ce lien |
| question_uuid | uuid | non | — | question du dossier, ligne de la société cliente |

- Unique : (societe_id, lien_id, question_uuid)
- Clé : (societe_id, dossier_id, revision_cycle_id) → revisions_cycle (societe_id, dossier_id, id)
- Clé : (societe_id, lien_id, client_societe_id) → liens_cabinet (cabinet_id, id, societe_id)
- Déclencheur : `points_en_suspens_20_feuille_ouverte` : refuse un point sur une feuille visée, après la signature de l'attestation de l'exercice, ou d'un autre que le collaborateur comptable, le chef de mission ou le signataire du dossier
- Déclencheur : `points_en_suspens_20_question_du_client` : refuse un lien qui n'est pas le lien actif du dossier, et une question qui n'est pas de ce lien
