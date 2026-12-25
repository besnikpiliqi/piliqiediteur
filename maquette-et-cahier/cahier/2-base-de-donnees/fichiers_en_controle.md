# fichiers_en_controle

- Niveau : Établissement
- Partie : etablissement/factures-d-achat
- Reprend : nouvelle
- Rôle : fichier envoyé dans un établissement, tenu hors de toute pièce, lisible par personne, jusqu'à la fin de ses contrôles, puis jusqu'à ce qu'il rejoigne sa pièce.
- Règles : emails-audit-fichiers.md:83,85,90,93,94,99-103, achats-et-stock.md:30,31, place-des-documents.md:13-17, conservation-et-effacements.md:41, demandes-repetees.md:29, vitesse-et-tables-de-totaux.md:67, achats-et-stock.md:75, conservation-et-effacements.md:46
- Droits : ajouter, modifier (nom_fichier, format, empreinte, chemin, etat, raison_refus, termine_le, facture_achat_id, avoir_fournisseur_id, fiche_stock_id), supprimer
- Formulaire : destination, libelle, nature_piece, objet_rachete_id, une_seule_piece, facture_papier
- Conservation : trente jours après la fin de ses contrôles, puis supprimée, avec le fichier accepté qui n'a rejoint aucune pièce

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| destination | liste(piece_achat, document_joint, piece_rachat, piece_livre, autre) | non | — | où il se range une fois accepté : pièce ou document joint d'un achat ou d'un avoir fournisseur, bon, contrat ou photo du livre de police, récépissé de ce livre, ou toute autre pièce reçue de l'établissement ; les deux premières seules comptent dans la place des documents |
| facture_achat_id | → factures_achat | oui | — | facture d'achat déjà enregistrée qui l'attend ; se vide quand ce brouillon se supprime |
| avoir_fournisseur_id | → avoirs_fournisseur | oui | — | avoir fournisseur déjà enregistré qui l'attend ; se vide de même |
| rachat_id | → rachats | oui | — | rachat ou dépôt déjà inscrit qui l'attend |
| nature_piece | liste(photo_objet, bon_signe, contrat_depot, restitution_signee) | oui | — | ce qu'est une pièce d'une ligne du livre de police |
| objet_rachete_id | → objets_rachetes | oui | — | objet d'une photo, sur un rachat déjà inscrit |
| mention_rachat_id | → mentions_rachat | oui | — | restitution que signe le fichier |
| fiche_stock_id | → fiches_stock | oui | — | fiche de stock déjà enregistrée qui l'attend ; se vide de même |
| libelle | liste(bon_de_commande, bon_de_livraison, proces_verbal_reception, echange_fournisseur) | oui | — | ce qu'est un document joint |
| envoi | uuid | non | — | fichiers d'un même envoi |
| ordre | petit(1,10) | non | — | rang dans l'envoi, dix fichiers au plus |
| une_seule_piece | booléen | non | false | « Une seule pièce » : les photos de l'envoi se rangent aussi dans un PDF |
| facture_papier | booléen | non | false | « C'est une facture papier » |
| nom_fichier | texte(1,255) | non | — | nom du fichier reçu, réécrit sans caractère invisible |
| taille | grand(1,10485760) | non | — | taille mesurée par le serveur, en octets |
| format | liste(pdf, jpeg, png, heic) | oui | — | type lu dans le contenu |
| empreinte | texte(64) | oui | — | empreinte SHA-256, calculée par le contrôle |
| chemin | texte(1,255) | oui | — | fichier dans le compartiment sans verrou ; vide une fois refusé, ou rangé dans sa pièce |
| etat | liste(en_controle, accepte, refuse) | non | en_controle | état |
| raison_refus | liste(type, taille, nombre, pdf_dangereux, antivirus, controle_indisponible, heic_non_converti, fichier_en_double) | oui | — | raison du refus |
| termine_le | instant | oui | — | instant de l'acceptation ou du refus |
| depose_par_id | → users | non | — | compte qui a envoyé le fichier, seul à suivre son envoi |

- Unique : (etablissement_id, envoi, ordre)
- Clé : (etablissement_id, rachat_id, objet_rachete_id) → objets_rachetes (etablissement_id, rachat_id, id)
- Clé : (etablissement_id, rachat_id, mention_rachat_id) → mentions_rachat (etablissement_id, rachat_id, id)
- Contrôle : `fichiers_en_controle_document_de_sa_destination` : `num_nonnulls(facture_achat_id, avoir_fournisseur_id, rachat_id, fiche_stock_id) <= 1 AND CASE WHEN destination IN ('piece_achat', 'document_joint') THEN num_nonnulls(rachat_id, fiche_stock_id) = 0 WHEN destination = 'piece_rachat' THEN num_nonnulls(facture_achat_id, avoir_fournisseur_id, fiche_stock_id) = 0 WHEN destination = 'piece_livre' THEN num_nonnulls(facture_achat_id, avoir_fournisseur_id, rachat_id, fiche_stock_id) = 0 ELSE num_nonnulls(facture_achat_id, avoir_fournisseur_id, rachat_id) = 0 END`
- Contrôle : `fichiers_en_controle_piece_du_livre` : `(destination = 'piece_rachat') = (nature_piece IS NOT NULL) AND (objet_rachete_id IS NULL OR (rachat_id IS NOT NULL AND nature_piece IS NOT DISTINCT FROM 'photo_objet')) AND (mention_rachat_id IS NOT NULL) = (nature_piece IS NOT DISTINCT FROM 'restitution_signee') AND (mention_rachat_id IS NULL OR rachat_id IS NOT NULL)`
- Contrôle : `fichiers_en_controle_libelle_d_un_document_joint` : `(destination = 'document_joint') = (libelle IS NOT NULL)`
- Contrôle : `fichiers_en_controle_facture_papier` : `NOT facture_papier OR (une_seule_piece AND destination = 'piece_achat')`
- Contrôle : `fichiers_en_controle_empreinte_forme` : `empreinte IS NULL OR empreinte ~ '^[0-9a-f]{64}$'`
- Contrôle : `fichiers_en_controle_fin_des_controles` : `(etat = 'en_controle') = (termine_le IS NULL) AND (etat = 'refuse') = (raison_refus IS NOT NULL) AND CASE etat WHEN 'en_controle' THEN chemin IS NOT NULL WHEN 'refuse' THEN chemin IS NULL ELSE num_nonnulls(format, empreinte) = 2 END`
- Index : (created_at, id) où `etat = 'en_controle'` — tâche qui refuse un fichier sans réponse de l'antivirus au bout de deux minutes
- Index : (etablissement_id, termine_le) où `termine_le IS NOT NULL` — tâche qui supprime les envois terminés depuis trente jours
- Index : (societe_id, taille) où `chemin IS NOT NULL AND destination IN ('piece_achat', 'document_joint')` — contrôle de chaque nuit de la place des documents
- Figé : toujours : destination, rachat_id, nature_piece, objet_rachete_id, mention_rachat_id, libelle, envoi, ordre, une_seule_piece, facture_papier, taille, depose_par_id
- Déclencheur : `fichiers_en_controle_20_fini_une_seule_fois` : refuse de changer le nom, le type, l'empreinte, l'état, la raison ou l'instant de fin d'un contrôle fini
- Déclencheur : `fichiers_en_controle_20_document_ouvert` : refuse un fichier pour un document qui n'en reçoit plus
- Déclencheur : `fichiers_en_controle_20_se_vide_une_fois` : refuse de changer le chemin d'un fichier, ou la facture d'achat, l'avoir ou la fiche de stock qui l'attend, autrement qu'en les vidant
- Déclencheur : `fichiers_en_controle_20_suppression_au_terme` : refuse de supprimer un envoi en contrôle, ou terminé depuis moins de trente jours
