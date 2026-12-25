# notifications

- Niveau : Société et établissement
- Partie : commun/cloche
- Reprend : `database/migrations/2026_10_13_100001_create_notifications_table.php`
- Rôle : une notification d'un compte, montrée par sa cloche et en carte dans l'espace où elle se lit.
- Règles : tables-de-la-base.md:58, isolation-et-lectures.md:22,28, ecrans.md:48,49,52,53
- Droits : ajouter, modifier (read_at)
- Formulaire : aucune
- Conservation : sans effacement avant le départ de la société

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| type | texte(1,100) | non | — | sorte de notification, qui donne son icône, son titre, son texte et ses boutons |
| notifiable_type | liste(utilisateur) | non | utilisateur | sorte de destinataire, toujours un compte |
| notifiable_id | → users | non | — | compte destinataire, de la même société |
| data | json | non | — | clés permises : cible, compte et etablissement, chacune l'uuid d'une ligne, et valeurs, les nombres et les dates que le texte affiche ; un nom ne s'y écrit jamais, il se relit par l'uuid dans la portée du compte |
| read_at | instant | oui | — | lecture, par le bouton de sa carte ou en l'ouvrant dans la cloche |

- Contrôle : `notifications_data_connues` : `jsonb_typeof(data) = 'object' AND data - ARRAY['cible', 'compte', 'etablissement', 'valeurs'] = '{}'::jsonb` — aucune autre clé
- Index : (societe_id, notifiable_id, created_at DESC, id DESC) — cloche et cartes de l'espace de la société et du cabinet
- Index : (societe_id, notifiable_id, etablissement_id, created_at DESC, id DESC) — cloche et cartes du panneau d'un établissement
- Index : (societe_id, notifiable_id, etablissement_id) où `read_at IS NULL` — pastille de la cloche
- Figé : toujours : type, notifiable_type, notifiable_id, data — la cloche la garde telle quelle
- Déclencheur : `notifications_20_lisible_par_son_compte` : refuse une notification sans établissement à un compte qui n'ouvre que des panneaux
