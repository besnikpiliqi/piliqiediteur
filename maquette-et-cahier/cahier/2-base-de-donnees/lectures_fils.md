# lectures_fils

- Niveau : Lien
- Partie : cabinet/echanges
- Reprend : nouvelle
- Rôle : jusqu'où un compte a lu un fil, une ligne par compte et par fil, écrite à l'ouverture du fil ; les fils non lus s'y comparent.
- Règles : vitesse-et-tables-de-totaux.md:47, echanges-cabinet-client.md:25,27, tables-de-la-base-suite.md:27, tables-de-la-base.md:48-55, isolation-cabinets.md:31, demandes-repetees.md:25
- Lecture : liens terminés
- Droits : ajouter, modifier (dernier_message_le, lu_le)
- Formulaire : aucune
- Conservation : dix ans avec son fil, puis effacée par la fonction unique des effacements
- Auteurs : lecteur
- Sans uuid

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| fil_id | → fils_messages | non | — | fil lu |
| dernier_message_le | instant | non | — | instant du dernier message lu |
| lu_le | instant | non | — | instant de la lecture |

- Unique : (societe_id, fil_id, lecteur_id)
- Unique : (societe_id, fil_id, lecteur_cabinet_id)
- Clé : (societe_id, fil_id, lien_id) → fils_messages (societe_id, id, lien_id)
- Contrôle : `lectures_fils_cabinet_du_lecteur` : `(cabinet_id IS NOT NULL) = (lecteur_cabinet_id IS NOT NULL)` — le cabinet n'est nommé que pour un de ses comptes
- Figé : toujours : fil_id, lien_id, cabinet_id, lecteur_id, lecteur_cabinet_id — une lecture reste celle de son compte
- Déclencheur : `lectures_fils_20_jamais_en_arriere` : refuse de reculer le dernier message lu, et une lecture d'un compte du cabinet hors de son lien actif
