# actions_traitees

- Niveau : Établissement
- Partie : commun/demandes-repetees
- Reprend : `database/migrations/2026_10_14_100005_create_actions_traitees_table.php`
- Rôle : le jeton de chaque demande déjà enregistrée dans un établissement, pour rendre le même résultat quand elle se répète.
- Règles : demandes-repetees.md:14-33,35,36, tables-de-la-base.md:65, conservation-et-effacements.md:25
- Droits : ajouter, supprimer
- Auteurs : auteur facultatif
- Formulaire : aucune
- Conservation : trente jours, puis supprimé
- Sans uuid

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| jeton | uuid | non | — | jeton de la demande, tiré par l'écran qui l'envoie |
| action | texte(1,60) | non | — | geste demandé ; il dit la table du résultat |
| empreinte_demande | texte(64,64) | non | — | secret : empreinte SHA-256 du contenu de la demande ; le même jeton avec une autre empreinte, un autre geste ou un autre auteur est refusé |
| resultat_uuid | uuid | oui | — | ce que la demande a enregistré, relu dans la portée de son auteur avant d'être rendu ; vide quand elle n'avait rien à enregistrer |

- Unique : (etablissement_id, jeton)
- Index : (etablissement_id, created_at) — tâche qui supprime les jetons de plus de trente jours
- Déclencheur : `actions_traitees_20_suppression_au_terme` : refuse la suppression d'un jeton de moins de trente jours
