# sessions_editeur

- Niveau : Technique
- Partie : editeur/connexion
- Reprend : nouvelle
- Rôle : les sessions ouvertes de l'espace de l'éditeur, à part de celles des sociétés.
- Règles : tables-de-la-base.md:32,44, administration-de-l-editeur.md:21,24,26,27, conservation-et-effacements.md:51
- Droits : ajouter, modifier, supprimer
- Formulaire : aucune
- Conservation : jusqu'à la déconnexion, à la fermeture ou à l'échéance de la session (15 minutes sans geste, 8 heures après la connexion), puis supprimée
- Clé primaire : id

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| id | texte(1,255) | non | — | secret : identifiant que porte le témoin de session ; il ne s'affiche ni ne s'écrit dans aucun journal |
| uuid | uuid | non | uuidv7() | désigne la session pour « Déconnecter », jamais son identifiant |
| operateur_id | grand(1,9223372036854775807) | oui | — | opérateur connecté, sans clé ; vide avant la connexion |
| connectee_le | instant | oui | — | instant de la connexion, d'où courent les 8 heures |
| appareil | texte(1,100) | oui | — | nom de l'appareil, tiré du navigateur et du système |
| ip_address | texte(1,45) | oui | — | adresse IP de la dernière demande |
| user_agent | texte(0,500) | oui | — | navigateur, tel qu'il se nomme |
| payload | texte(0,10000000) | non | — | secret : contenu de la session, chiffré |
| last_activity | grand(0,9223372036854775807) | non | — | dernière demande, en secondes depuis 1970, UTC |

- Unique : (uuid)
- Index : (operateur_id, last_activity DESC) où `operateur_id IS NOT NULL` — « Vos appareils et connexions » du profil, et fermeture des sessions d'un opérateur désactivé ou suspendu
- Index : (last_activity) — tâche qui supprime les sessions échues
