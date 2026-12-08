# `autorisations_cabinet`

- Partie : [3 · Cabinet, dossiers et lien avec le client](partie-03-cabinet-et-dossiers.md)
- Niveau : Lien (société cliente)
- Nom dans le code existant : `autorisations_cabinet`
- Migration existante : `database/migrations/2026_10_02_100024_create_autorisations_cabinet_table.php`
- État : à changer
- Ce qui change : la clé autorisation vise referentiel_autorisations_cabinet (huit clés) ; les gardes des paires et des autorisations permises disparaissent, la clé étrangère refuse toute autre valeur

## Description

- Ancien nom : `autorisations_cabinet`
- Niveau : Lien (société cliente) · portée `SOCIETE`
- Modèle et scope : aucun : lue par LienCabinet, société explicite
- État : à changer : la clé autorisation vise referentiel_autorisations_cabinet (huit clés) ; les gardes des paires et des autorisations permises disparaissent, la clé étrangère refuse toute autre valeur

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `societe_id` | bigint | non | — |  |
| `lien_id` | bigint | non | — |  |
| `autorisation` | varchar(60) | non | — |  |

- Unicités : 
  - clé primaire (lien_id, autorisation)
- Clés étrangères : 
  - societe_id → societes (id)
  - (societe_id, lien_id) → liens_cabinet (societe_id, id)
  - autorisation → referentiel_autorisations_cabinet (cle)
- Contraintes : aucune
- Déclencheurs : aucun
- Toutes cochées par défaut sauf le téléchargement par période (S70) ; le propriétaire seul les règle (S129).
