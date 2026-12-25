# lectures_ouverture

- Niveau : Société
- Partie : editeur/ouvertures
- Reprend : nouvelle
- Rôle : une page lue par l'éditeur pendant une ouverture ; la société où écrire étant vide pendant l'ouverture, seule la fonction de la base faite pour elle l'écrit, avant de montrer la page.
- Règles : administration-de-l-editeur.md:38,42-44,72, tables-de-la-base.md:125,174, vitesse-et-tables-de-totaux.md:96, conservation-et-effacements.md:51
- Lecture : société où `EXISTS (SELECT 1 FROM ouvertures_editeur o WHERE o.societe_id = lectures_ouverture.societe_id AND o.id = lectures_ouverture.ouverture_id)` — la société ne lit que les pages d'une ouverture qu'elle peut lire, par la même fonction de la base, pour le propriétaire seul
- Droits : lecture seule
- Formulaire : aucune
- Conservation : trois ans après la lecture, puis supprimée par la fonction des effacements
- Sans uuid

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| ouverture_id | → ouvertures_editeur | non | — | ouverture pendant laquelle la page est lue |
| page | texte(1,255) | non | — | page lue, par son nom à l'écran, sans aucune donnée lue |
| objet_uuid | uuid | oui | — | uuid de l'objet que la page montre ; vide pour une liste |

- Index : (societe_id, ouverture_id, created_at, id) — pages lues d'une ouverture, leur nombre au journal d'audit, et alerte au-delà de cinquante en une heure
- Index : (created_at) — fonction des effacements, trois ans après la lecture
- Figé : toujours : ouverture_id, page, objet_uuid — une lecture inscrite ne change pas
- Déclencheur : `lectures_ouverture_20_pendant_l_ouverture` : refuse une lecture hors d'une ouverture ouverte, après sa fin annoncée, ou par un autre opérateur que celui qui l'a prise
