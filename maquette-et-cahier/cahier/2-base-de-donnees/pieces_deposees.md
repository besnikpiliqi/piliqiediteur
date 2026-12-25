# pieces_deposees

- Niveau : Lien
- Partie : cabinet/echanges
- Reprend : nouvelle
- Rôle : un fichier d'un échange entre la société et son comptable : joint à un message, à une réponse ou à une question, ou déposé hors d'une demande.
- Règles : echanges-cabinet-client.md:17,20-29, place-des-documents.md:13-18, emails-audit-fichiers.md:83,95,99-103, tables-de-la-base-suite.md:27, tables-de-la-base.md:48-55, isolation-et-lectures.md:46,48, isolation-cabinets.md:28,31,57,58,83, cabinets.md:63, vitesse-et-tables-de-totaux.md:46, demandes-repetees.md:25, conservation-et-effacements.md:44
- Lecture : liens terminés où `num_nonnulls(message_id, demande_id, question_id, question_piece_id) = 1` — après la fin de son lien, un cabinet ne relit que les fichiers d'un échange
- Droits : ajouter, modifier (utilisee_le, motif_classement, retiree_le, retiree_par_id, retiree_par_nom)
- Formulaire : motif_classement
- Conservation : dix ans depuis son dépôt, retiré compris, puis effacé par la fonction unique des effacements
- Auteurs : depose_par

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| message_id | → messages | oui | — | message auquel il se joint |
| demande_id | → demandes_documents | oui | — | demande de documents à laquelle il répond |
| question_id | → questions_dossier | oui | — | question du dossier à laquelle il se joint ou répond |
| question_piece_id | → questions_pieces | oui | — | question sur une pièce à laquelle il répond |
| etablissement_id | → etablissements | oui | — | établissement que vise le justificatif, ou celui de la pièce pour une réponse à sa question ; vide pour toute la société |
| sorte | liste(recu, pdf_des_photos) | non | recu | fichier reçu, ou PDF que PILIQI fait des photos d'un envoi « Une seule pièce » |
| facture_papier | booléen | non | false | « C'est une facture papier », pour le PDF des photos |
| compte_dans_la_place | booléen | non | — | compte dans la place des documents de la société, fixé à la réception |
| envoi | uuid | non | — | fichiers d'un même envoi, dix au plus |
| ordre | petit(0,10) | non | — | rang dans l'envoi ; 0 pour le PDF des photos |
| nom_fichier | texte(1,255) | non | — | nom du fichier reçu, réécrit avec l'extension de son type |
| format | liste(pdf, jpeg, png, heic) | non | — | type lu dans le contenu de l'original |
| taille | grand(1,99999999999) | non | — | taille de l'original, en octets |
| empreinte | texte(64) | non | — | empreinte SHA-256 de l'original |
| chemin | texte(1,255) | non | — | original gardé octet pour octet dans le stockage objet |
| chemin_affichage | texte(1,255) | oui | — | copie nettoyée d'une photo, en JPEG pour un HEIC ; vide pour un PDF |
| depose_par_nom | texte(1,500) | non | — | nom de l'auteur à cet instant, suivi de son cabinet, ou de « expert-comptable déclaré par la société » |
| utilisee_le | instant | oui | — | première suite que le comptable lui donne, écrite dans la transaction de la charge, de la pièce interne, du rapprochement ou de l'écriture qui l'utilise, ou de « Classer sans écriture » |
| motif_classement | texte(1,1000) | oui | — | motif écrit de « Classer sans écriture » |
| retiree_le | instant | oui | — | « Retirer », tant que le comptable n'en a rien fait |
| retiree_par_id | → users | oui | — | propriétaire qui l'a retiré |
| retiree_par_nom | texte(1,255) | oui | — | son nom à cet instant |

- Unique : (societe_id, envoi, ordre)
- Clé : (societe_id, lien_id, demande_id) → demandes_documents (societe_id, lien_id, id)
- Clé : (societe_id, etablissement_id, question_piece_id) → questions_pieces (societe_id, etablissement_id, id)
- Contrôle : `pieces_deposees_un_echange_au_plus` : `num_nonnulls(message_id, demande_id, question_id, question_piece_id) <= 1` — un seul échange, ou un dépôt hors d'une demande
- Contrôle : `pieces_deposees_etablissement_de_la_piece` : `question_piece_id IS NULL OR etablissement_id IS NOT NULL` — la réponse à la question d'une pièce se lit et s'écrit dans l'établissement de cette pièce
- Contrôle : `pieces_deposees_cabinet_de_l_auteur` : `(cabinet_id IS NOT NULL) = (depose_par_cabinet_id IS NOT NULL) AND (cabinet_id IS NULL OR num_nonnulls(message_id, question_id) = 1)` — un compte du cabinet ne joint qu'à un message ou à une question
- Contrôle : `pieces_deposees_faite_par_piliqi` : `(sorte = 'pdf_des_photos') = (ordre = 0) AND (sorte = 'recu' OR (format = 'pdf' AND NOT compte_dans_la_place)) AND (NOT facture_papier OR sorte = 'pdf_des_photos')` — ce que PILIQI fait ne compte jamais dans la place
- Contrôle : `pieces_deposees_taille_recue` : `sorte <> 'recu' OR taille <= 10485760` — 10 Mo au plus par fichier reçu
- Contrôle : `pieces_deposees_empreinte_forme` : `empreinte ~ '^[0-9a-f]{64}$'`
- Contrôle : `pieces_deposees_copie_d_une_image` : `(format = 'pdf') = (chemin_affichage IS NULL)` — une image a sa copie nettoyée
- Contrôle : `pieces_deposees_classement_motive` : `motif_classement IS NULL OR (utilisee_le IS NOT NULL AND motif_classement ~ '\S')`
- Contrôle : `pieces_deposees_retrait_avant_usage` : `num_nonnulls(retiree_le, retiree_par_id, retiree_par_nom) IN (0, 3) AND num_nonnulls(utilisee_le, retiree_le) <= 1` — un dépôt utilisé ne se retire plus
- Index : (societe_id, lien_id, created_at, id) où `utilisee_le IS NULL AND retiree_le IS NULL AND sorte = 'recu'` — dépôts nouveaux du comptable
- Index : (societe_id, created_at DESC, id DESC) — « Vos dépôts » de la société, et « Justificatifs » du dossier, par mois
- Index : (societe_id, empreinte) — même fichier déjà reçu
- Index : (societe_id, taille) où `compte_dans_la_place` — contrôle de chaque nuit de la place des documents, retirés compris
- Figé : toujours : lien_id, cabinet_id, message_id, demande_id, question_id, question_piece_id, etablissement_id, sorte, facture_papier, compte_dans_la_place, envoi, ordre, nom_fichier, format, taille, empreinte, chemin, chemin_affichage, depose_par_id, depose_par_cabinet_id, depose_par_nom — un fichier reçu ne change jamais
- Figé : quand `utilisee_le IS NOT NULL OR retiree_le IS NOT NULL` : utilisee_le, motif_classement, retiree_le, retiree_par_id, retiree_par_nom — ni l'usage ni le retrait ne se reprennent
- Déclencheur : `pieces_deposees_20_auteur_permis` : refuse un fichier joint à un message ou à une question du dossier par un autre que son auteur, le propriétaire de la société pouvant aussi en joindre à sa réponse à la question ; une réponse à une demande et un dépôt hors d'une demande d'un autre que ce propriétaire ; et une réponse à la question d'une pièce d'un compte de la société qui ne voit pas cette pièce
- Déclencheur : `pieces_deposees_20_echange_ouvert` : refuse un fichier hors d'un lien actif ou d'une déclaration en cours, relu sous verrou, ou joint à un échange clos, et tout geste du comptable sur un échange « Paie » sans le partage « paie »
- Déclencheur : `pieces_deposees_20_retrait_du_proprietaire` : refuse le retrait par un autre que le propriétaire de la société, et celui d'un fichier joint à un message ou à une question
