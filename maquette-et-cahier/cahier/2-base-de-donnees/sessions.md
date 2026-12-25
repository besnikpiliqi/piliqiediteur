# sessions

- Niveau : Technique
- Partie : acces/connexion
- Reprend : `database/migrations/0001_01_01_000001_create_users_table.php`
- Rôle : les sessions ouvertes : le compte, son appareil, le poste reconnu d'où il s'est connecté.
- Règles : tables-de-la-base.md:32,44,65, connexion-et-securite.md:30,31,58,77,82, securite-du-code.md:37,38, conservation-et-effacements.md:51
- Droits : ajouter, modifier, supprimer
- Formulaire : aucune
- Conservation : jusqu'à la déconnexion, à la fermeture ou à l'échéance de la session, puis supprimée
- Clé primaire : id

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| id | texte(1,255) | non | — | secret : identifiant que porte le témoin de session ; il ne s'affiche ni ne s'écrit dans aucun journal |
| uuid | uuid | non | uuidv7() | désigne la session pour « Déconnecter », jamais son identifiant |
| user_id | grand(1,9223372036854775807) | oui | — | compte connecté, sans clé ; vide avant la connexion |
| numero_des_sessions | entier(0,2147483647) | oui | — | `users.numero_des_sessions` au moment de la connexion ; un autre numéro que celui du compte ferme la session |
| connectee_le | instant | oui | — | instant de la connexion, d'où court la durée la plus longue de la session |
| appareil | texte(1,100) | oui | — | nom de l'appareil, tiré du navigateur et du système |
| poste_reconnu_uuid | uuid | oui | — | poste reconnu par lequel la session s'est ouverte, d'un établissement de la portée du compte ; jamais son jeton |
| ip_address | texte(1,45) | oui | — | adresse IP de la dernière demande |
| user_agent | texte(0,500) | oui | — | navigateur, tel qu'il se nomme |
| payload | texte(0,10000000) | non | — | secret : contenu de la session, chiffré |
| last_activity | grand(0,9223372036854775807) | non | — | dernière demande, en secondes depuis 1970, UTC |

- Unique : (uuid)
- Index : (user_id, last_activity DESC) où `user_id IS NOT NULL` — « Vos appareils et connexions », « Déconnecter tous les autres appareils », et fermeture des sessions d'un compte
- Index : (poste_reconnu_uuid) où `poste_reconnu_uuid IS NOT NULL` — fermeture des sessions ouvertes depuis un poste retiré
- Index : (last_activity) — tâche qui supprime les sessions échues
