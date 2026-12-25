# actions_traitees_editeur

- Niveau : Éditeur
- Partie : commun/demandes-repetees
- Reprend : nouvelle
- Rôle : le jeton de chaque geste d'un opérateur de l'éditeur déjà enregistré, pour rendre le même résultat quand il se répète.
- Règles : demandes-repetees.md:34-36, administration-de-l-editeur.md:31,35, conservation-et-effacements.md:25
- Droits : ajouter, supprimer
- Formulaire : aucune
- Conservation : trente jours, puis supprimé
- Sans uuid

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| operateur_id | → operateurs_editeur | non | — | opérateur de la session |
| jeton | uuid | non | — | jeton de la demande, tiré par l'écran qui l'envoie |
| action | texte(1,60) | non | — | geste demandé ; il dit la table du résultat |
| empreinte_demande | texte(64,64) | non | — | secret : empreinte SHA-256 du contenu de la demande ; le même jeton avec une autre empreinte ou un autre geste est refusé |
| resultat_uuid | uuid | oui | — | ce que le geste a enregistré ; vide quand il n'avait rien à enregistrer |

- Unique : (operateur_id, jeton)
- Index : (created_at) — tâche qui supprime les jetons de plus de trente jours
- Déclencheur : `actions_traitees_editeur_20_suppression_au_terme` : refuse la suppression d'un jeton de moins de trente jours
