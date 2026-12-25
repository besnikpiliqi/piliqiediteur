# cache

- Niveau : Technique
- Partie : commun/outillage
- Reprend : `database/migrations/0001_01_01_000002_create_cache_table.php`
- Rôle : le cache de Laravel : une valeur gardée jusqu'à son échéance, limites de tentatives comprises.
- Règles : tables-de-la-base.md:32,44, developpement.md:43, conservation-et-effacements.md:51
- Droits : ajouter, modifier, supprimer
- Formulaire : aucune
- Conservation : jusqu'à l'échéance de la ligne, puis supprimée par une tâche planifiée
- Clé primaire : key

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| key | texte(1,255) | non | — | clé de la valeur ; celle d'une donnée d'une société ou d'un établissement porte sa société et son établissement |
| value | texte(0,10000000) | non | — | valeur que Laravel a mise en texte |
| expiration | grand(0,9223372036854775807) | non | — | échéance, en secondes depuis 1970, UTC |

- Index : (expiration) — tâche planifiée qui supprime les lignes échues
