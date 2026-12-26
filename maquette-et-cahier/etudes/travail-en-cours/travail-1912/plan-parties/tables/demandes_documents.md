### demandes_documents

- Niveau : Lien
- Partie : cabinet/echanges
- Reprend : nouvelle
- Rôle : un document que le comptable demande à la société, pour une pièce, une opération de banque ou une période ; les fichiers reçus sont dans `pieces_deposees`.
- Règles : ECH17-27,29, TBS27, TAB48-55, ISO46, ISC28,31,57,58,67,78, VIT43,44,48, EAF33, DRE25, MIS23
- Lecture : liens terminés
- Droits : ajouter, modifier (paie, statut, relancee_le, reponse, motif_sans_document, motif_redemande, repondue_le, repondue_par_id, repondue_par_nom, fermee_le)
- Formulaire : objet, texte, paie, suivi_piece_id, operation_bancaire_id, periode_du, periode_au, echeance, reponse, motif_sans_document, motif_redemande
- Conservation : dix ans depuis son écriture, puis effacée par la fonction unique des effacements
- Auteurs : demandee_par

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| objet | texte(1,200) | non | — | document demandé |
| objet_cle | clé(objet) | non | — | objet sans casse ni accents |
| texte | texte(1,5000) | non | — | texte de la demande |
| paie | booléen | non | false | marque « Paie », qui ne s'enlève jamais |
| suivi_piece_id | → suivis_pieces_cabinet | oui | — | pièce d'un établissement, visée par son suivi |
| operation_bancaire_id | → operations_bancaires | oui | — | opération de banque |
| periode_du | jour | oui | — | premier jour de la période |
| periode_au | jour | oui | — | dernier jour de la période |
| statut | liste(demandee, recue, sans_document, traitee, annulee, close_lien_termine) | non | demandee | « Reçue » quand un texte ou un dépôt y répond ; « Sans document » : « Je n'ai pas ce document » |
| echeance | jour | non | — | date attendue, au calendrier du territoire du siège de la société |
| relancee_le | instant | oui | — | dernière relance, une par jour au plus |
| reponse | texte(1,10000) | oui | — | texte de la dernière réponse de la société, datée par `repondue_le` ; vide quand elle répond par des fichiers seuls |
| motif_sans_document | texte(1,1000) | oui | — | mot de « Je n'ai pas ce document » |
| motif_redemande | texte(1,1000) | oui | — | mot du dernier « Redemander » |
| repondue_le | instant | oui | — | dernière réponse de la société |
| repondue_par_id | → users | oui | — | propriétaire qui a répondu |
| repondue_par_nom | texte(1,255) | oui | — | son nom à cet instant |
| demandee_par_nom | texte(1,500) | non | — | nom de l'auteur à cet instant, suivi de son cabinet, ou de « expert-comptable déclaré par la société » |
| fermee_le | instant | oui | — | traitée, annulée, ou close à la fin du lien |

- Unique : (societe_id, lien_id, id)
- Contrôle : `demandes_documents_objet_ecrit` : `objet ~ '\S' AND texte ~ '\S' AND (reponse IS NULL OR reponse ~ '\S')` — jamais des espaces seuls
- Contrôle : `demandes_documents_une_cible` : `num_nonnulls(suivi_piece_id, operation_bancaire_id, periode_du) = 1 AND (periode_du IS NULL) = (periode_au IS NULL) AND (periode_du IS NULL OR periode_du <= periode_au)` — une pièce, une opération ou une période
- Contrôle : `demandes_documents_cabinet_de_l_auteur` : `(cabinet_id IS NOT NULL) = (demandee_par_cabinet_id IS NOT NULL)` — le cabinet n'est nommé que pour une demande d'un de ses comptes
- Contrôle : `demandes_documents_reponse_entiere` : `num_nonnulls(repondue_le, repondue_par_id, repondue_par_nom) IN (0, 3) AND (reponse IS NULL OR repondue_le IS NOT NULL) AND (statut NOT IN ('recue', 'sans_document') OR repondue_le IS NOT NULL) AND (statut <> 'sans_document' OR motif_sans_document IS NOT NULL)` — une réponse a son auteur et sa date, une absence de document son mot
- Contrôle : `demandes_documents_fermeture_datee` : `(statut IN ('traitee', 'annulee', 'close_lien_termine')) = (fermee_le IS NOT NULL)`
- Index : (societe_id, statut, echeance, id) où `fermee_le IS NULL` — demandes ouvertes, réponses reçues et retards, « À faire » de la société et accueil du comptable
- Index : (societe_id, created_at DESC, id DESC) — « Échanges », toutes les demandes
- Index : (societe_id, lien_id, created_at DESC, id DESC) — demandes d'un lien, terminé compris
- Index : (societe_id, objet_cle) trigrammes — recherche dans les objets
- Figé : toujours : lien_id, cabinet_id, objet, texte, suivi_piece_id, operation_bancaire_id, periode_du, periode_au, echeance, demandee_par_id, demandee_par_cabinet_id, demandee_par_nom — une demande envoyée ne change plus
- Figé : quand `paie` : paie — la marque « Paie » ne s'enlève jamais
- Figé : quand `fermee_le IS NOT NULL` : statut, relancee_le, reponse, motif_sans_document, motif_redemande, repondue_le, repondue_par_id, repondue_par_nom, fermee_le — une demande fermée ne se rouvre pas
- Déclencheur : `demandes_documents_20_etats_dans_l_ordre` : refuse « Reçue » sans texte de réponse ni dépôt gardé qui y réponde, « Redemander » sans un mot nouveau ou hors d'une demande reçue ou sans document, et une relance le même jour qu'une autre
- Déclencheur : `demandes_documents_20_auteur_permis` : refuse un auteur de la société autre que l'expert-comptable déclaré, une réponse d'un autre que le propriétaire, tout geste d'un compte hors d'un lien actif ou d'une déclaration en cours, relu sous verrou, et tout geste du comptable sur une demande « Paie » sans le partage « paie » ; PILIQI seul écrit « Close, lien terminé », dans la transaction de la fin du lien
