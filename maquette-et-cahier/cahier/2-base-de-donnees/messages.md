# messages

- Niveau : Lien
- Partie : cabinet/echanges
- Reprend : nouvelle
- Rôle : un message d'un fil, écrit par la société, par son comptable ou par PILIQI ; ses pièces jointes sont dans `pieces_deposees`.
- Règles : echanges-cabinet-client.md:16,18-24,27,29, tables-de-la-base-suite.md:27, tables-de-la-base.md:48-55, isolation-cabinets.md:31,57,58,67,76,78, cabinets.md:66,67, vitesse-et-tables-de-totaux.md:48, demandes-repetees.md:25
- Lecture : liens terminés
- Droits : ajout seul
- Formulaire : texte
- Conservation : dix ans depuis son écriture, puis effacé par la fonction unique des effacements
- Auteurs : auteur facultatif

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| fil_id | → fils_messages | non | — | fil du message |
| origine | liste(compte, piliqi) | non | compte | écrit par un compte, ou par PILIQI pour signaler un réglage fiscal |
| texte | texte(1,10000) | non | — | texte du message |
| auteur_nom | texte(1,500) | oui | — | nom de l'auteur à cet instant, suivi de son cabinet, ou de « expert-comptable déclaré par la société » ; vide pour PILIQI |

- Clé : (societe_id, fil_id, lien_id) → fils_messages (societe_id, id, lien_id)
- Contrôle : `messages_texte_ecrit` : `texte ~ '\S'` — jamais des espaces seuls
- Contrôle : `messages_auteur_de_l_origine` : `(origine = 'compte') = (num_nonnulls(auteur_id, auteur_cabinet_id) = 1) AND (origine = 'compte') = (auteur_nom IS NOT NULL)` — un message de PILIQI n'a pas d'auteur
- Contrôle : `messages_cabinet_de_l_auteur` : `(cabinet_id IS NOT NULL) = (auteur_cabinet_id IS NOT NULL)` — le cabinet n'est nommé que pour un message d'un de ses comptes
- Index : (societe_id, fil_id, created_at DESC, id DESC) — messages d'un fil, cinquante par page
- Déclencheur : `messages_20_fil_ouvert` : refuse un message dans un fil clos ou hors d'un lien actif ou d'une déclaration en cours, relus sous verrou
- Déclencheur : `messages_20_auteur_permis` : refuse un auteur de la société autre que son propriétaire et l'expert-comptable déclaré, et tout message du comptable dans un fil « Paie » sans le partage « paie »
