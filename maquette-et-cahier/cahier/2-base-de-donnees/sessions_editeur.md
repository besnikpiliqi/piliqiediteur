# `sessions_editeur`

- Partie : [17 · Tables techniques](partie-17-tables-techniques.md)
- Niveau : Technique
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : étude de la partie 25 : les sessions des opérateurs de l'éditeur, à part de `sessions`, pour la garde `editeur`, son sous-domaine et son cookie (D1, D8, M25.41)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Technique · portée `TECHNIQUE`
- Modèle et scope : aucun : table du cadre Laravel, d'aucune société, lue par la garde `editeur`
- État : nouvelle

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | varchar(255) | non | — | clé primaire |
| `operateur_id` | bigint | oui | — | opérateur de la session |
| `ip_address` | varchar(45) | oui | — |  |
| `user_agent` | text | oui | — |  |
| `payload` | text | non | — |  |
| `last_activity` | integer | non | — |  |

- Unicités : 
  - clé primaire (id)
- Clés étrangères : aucune
- Contraintes : aucune
- Déclencheurs : aucun
- Une session se ferme après 15 minutes sans geste et 8 heures après la connexion ; une session d'un compte d'une société ne s'y écrit jamais, ni une session d'un opérateur dans `sessions`.
