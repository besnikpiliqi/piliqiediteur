# cache_locks

- Niveau : Technique
- Partie : commun/outillage
- Reprend : `database/migrations/0001_01_01_000002_create_cache_table.php`
- Rôle : les verrous de Laravel : une tâche ou un geste qui ne court qu'une fois à la fois.
- Règles : tables-de-la-base.md:32,44, developpement.md:43, conservation-et-effacements.md:51
- Droits : ajouter, modifier, supprimer
- Formulaire : aucune
- Conservation : jusqu'à la fin du verrou, ou à son échéance, puis supprimée par une tâche planifiée
- Clé primaire : key

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| key | texte(1,255) | non | — | clé du verrou ; celle d'une société ou d'un établissement porte sa société et son établissement |
| owner | texte(1,255) | non | — | jeton de qui tient le verrou, seul à le rendre |
| expiration | grand(0,9223372036854775807) | non | — | échéance, en secondes depuis 1970, UTC |

- Index : (expiration) — tâche planifiée qui supprime les verrous échus
