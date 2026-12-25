# fils_messages

- Niveau : Lien
- Partie : cabinet/echanges
- Reprend : nouvelle
- Rôle : un fil de messages entre la société et son comptable, cabinet lié ou expert-comptable déclaré, un par sujet.
- Règles : echanges-cabinet-client.md:16,17,19,21-24,27,29, tables-de-la-base-suite.md:27, tables-de-la-base.md:48-55, isolation-cabinets.md:31,56-58,67,76,78, cabinets.md:67, vitesse-et-tables-de-totaux.md:43,47,48, demandes-repetees.md:25
- Lecture : liens terminés
- Droits : ajouter, modifier (paie, cabinet_id, dernier_message_le, clos_le, clos_motif, clos_par_id, clos_par_cabinet_id, clos_par_nom)
- Formulaire : sujet, paie
- Conservation : dix ans depuis son dernier message, puis effacé par la fonction unique des effacements
- Auteurs : ouvert_par facultatif
- Auteurs : clos_par facultatif

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| sujet | texte(1,200) | non | — | sujet du fil |
| sujet_cle | clé(sujet) | non | — | sujet sans casse ni accents |
| paie | booléen | non | false | marque « Paie », qui ne s'enlève jamais |
| origine | liste(compte, piliqi) | non | compte | ouvert par un compte, ou par PILIQI pour signaler un réglage fiscal |
| ouvert_par_nom | texte(1,500) | oui | — | nom de l'auteur à cet instant, suivi de son cabinet, ou de « expert-comptable déclaré par la société » ; vide pour PILIQI |
| dernier_message_le | instant | non | — | instant du dernier message |
| clos_le | instant | oui | — | clôture du fil |
| clos_motif | liste(par_le_comptable, lien_termine) | oui | — | clos par le comptable, ou « Close, lien terminé » |
| clos_par_nom | texte(1,500) | oui | — | nom de qui l'a clos, comme pour l'auteur |

- Unique : (societe_id, id, lien_id)
- Contrôle : `fils_messages_sujet_ecrit` : `sujet ~ '\S'` — jamais des espaces seuls
- Contrôle : `fils_messages_auteur_de_l_origine` : `(origine = 'compte') = (num_nonnulls(ouvert_par_id, ouvert_par_cabinet_id) = 1) AND (origine = 'compte') = (ouvert_par_nom IS NOT NULL)` — un fil de PILIQI n'a pas d'auteur
- Contrôle : `fils_messages_cabinet_d_un_auteur` : `(cabinet_id IS NOT NULL) = (num_nonnulls(ouvert_par_cabinet_id, clos_par_cabinet_id) > 0)` — le cabinet n'est nommé que pour un geste d'un de ses comptes
- Contrôle : `fils_messages_cloture_entiere` : `(clos_le IS NULL) = (clos_motif IS NULL) AND (clos_motif IS NOT DISTINCT FROM 'par_le_comptable') = (num_nonnulls(clos_par_id, clos_par_cabinet_id) = 1) AND (clos_motif IS NOT DISTINCT FROM 'par_le_comptable') = (clos_par_nom IS NOT NULL)` — une clôture a sa date, son motif et son auteur ; celle de la fin du lien n'en a pas
- Index : (societe_id, dernier_message_le DESC, id DESC) où `clos_le IS NULL` — fils ouverts, et fils non lus comparés à `lectures_fils`
- Index : (societe_id, lien_id, dernier_message_le DESC, id DESC) — « Échanges » de la société et du dossier, fils d'un lien terminé
- Index : (societe_id, dernier_message_le DESC, id DESC) — « Échanges », tous les fils
- Index : (societe_id, sujet_cle) trigrammes — recherche dans les sujets
- Figé : toujours : lien_id, sujet, origine, ouvert_par_id, ouvert_par_cabinet_id, ouvert_par_nom — un fil garde son sujet et son auteur
- Figé : quand `paie` : paie — la marque « Paie » ne s'enlève jamais
- Figé : quand `clos_le IS NOT NULL` : dernier_message_le, clos_le, clos_motif, clos_par_id, clos_par_cabinet_id, clos_par_nom — un fil clos ne se rouvre pas ; un nouveau fil reprend le sujet
- Déclencheur : `fils_messages_20_lien_en_cours` : refuse d'ouvrir un fil ou de le clore par un compte hors d'un lien actif ou d'une déclaration en cours, relu sous verrou
- Déclencheur : `fils_messages_20_auteur_permis` : refuse un auteur de la société autre que son propriétaire et l'expert-comptable déclaré, une clôture par la société, et tout geste du comptable sur un fil « Paie » sans le partage « paie »
