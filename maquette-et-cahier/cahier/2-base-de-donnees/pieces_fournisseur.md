# pieces_fournisseur

- Niveau : Établissement
- Partie : etablissement/factures-d-achat
- Reprend : `database/migrations/2026_10_07_100009_create_pieces_fournisseur_table.php`
- Rôle : fichier de la pièce d'une facture d'achat ou d'un avoir fournisseur, ou document joint à côté d'elle.
- Règles : achats-et-stock.md:25,29-33, emails-audit-fichiers.md:90,93-99,102-104, place-des-documents.md:13-17, conservation-et-effacements.md:21,46, demandes-repetees.md:29, isolation-cabinets.md:24, vitesse-et-tables-de-totaux.md:66,67
- Droits : ajouter, modifier (retire_le, retire_par_id, remplace_par_id), supprimer
- Formulaire : role, libelle
- Conservation : dix ans, sans effacement, retirée ou remplacée comprise ; ceux d'un brouillon se suppriment avec lui

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| facture_achat_id | → factures_achat | oui | — | facture d'achat du fichier |
| avoir_fournisseur_id | → avoirs_fournisseur | oui | — | avoir fournisseur du fichier |
| role | liste(piece, document_joint) | non | piece | fichier de la pièce du fournisseur, ou document à côté d'elle, jamais à sa place |
| libelle | liste(bon_de_commande, bon_de_livraison, proces_verbal_reception, echange_fournisseur) | oui | — | ce qu'est un document joint |
| ordre | petit(1,1000) | non | — | rang dans la pièce ou parmi les documents joints |
| envoi | uuid | non | — | fichiers d'un même envoi, dix au plus |
| pdf_des_photos | booléen | non | false | PDF que PILIQI a fait des photos de l'envoi, gardé à côté d'elles ; il ne compte pas dans la place des documents |
| facture_papier | booléen | non | false | « C'est une facture papier », pour ce PDF |
| copie_lisible | booléen | non | false | page oubliée ou copie lisible, ajoutée après la validation |
| nom_fichier | texte(1,255) | non | — | nom du fichier reçu, réécrit avec l'extension de son type |
| format | liste(pdf, jpeg, png, heic) | non | — | type lu dans le contenu de l'original |
| taille | grand(1,99999999999) | non | — | taille de l'original en octets, comptée dans la place des documents |
| empreinte | texte(64) | non | — | empreinte SHA-256 de l'original |
| chemin | texte(1,255) | non | — | original gardé octet pour octet dans le stockage objet |
| chemin_affichage | texte(1,255) | oui | — | copie nettoyée d'une photo ; vide pour un PDF |
| recu_le | instant | non | — | instant de la réception |
| depose_par_id | → users | non | — | compte qui a joint le fichier |
| retire_le | instant | oui | — | retrait ou remplacement dans un brouillon ; le fichier reste gardé et marqué |
| retire_par_id | → users | oui | — | compte qui l'a retiré ou remplacé |
| remplace_par_id | → pieces_fournisseur | oui | — | fichier qui le remplace |

- Unique : `pieces_fournisseur_un_fichier_une_fois` : (etablissement_id, empreinte) où `retire_le IS NULL AND NOT pdf_des_photos`
- Contrôle : `pieces_fournisseur_un_document` : `num_nonnulls(facture_achat_id, avoir_fournisseur_id) = 1`
- Contrôle : `pieces_fournisseur_libelle_d_un_document_joint` : `(role = 'document_joint') = (libelle IS NOT NULL)`
- Contrôle : `pieces_fournisseur_empreinte_forme` : `empreinte ~ '^[0-9a-f]{64}$'`
- Contrôle : `pieces_fournisseur_copie_d_une_image` : `(format = 'pdf') = (chemin_affichage IS NULL)`
- Contrôle : `pieces_fournisseur_taille_recue` : `pdf_des_photos OR taille <= 10485760`
- Contrôle : `pieces_fournisseur_pdf_des_photos` : `(NOT pdf_des_photos OR format = 'pdf') AND (NOT facture_papier OR (pdf_des_photos AND role = 'piece'))`
- Contrôle : `pieces_fournisseur_retrait_signe` : `(retire_le IS NULL) = (retire_par_id IS NULL) AND (remplace_par_id IS NULL OR retire_le IS NOT NULL) AND (remplace_par_id IS NULL OR remplace_par_id <> id)`
- Index : (etablissement_id, facture_achat_id, role, ordre) où `facture_achat_id IS NOT NULL` — fichiers d'une facture d'achat, dans leur ordre
- Index : (etablissement_id, avoir_fournisseur_id, role, ordre) où `avoir_fournisseur_id IS NOT NULL` — fichiers d'un avoir fournisseur, dans leur ordre
- Index : (societe_id, taille) où `NOT pdf_des_photos` — contrôle de chaque nuit de la place des documents, retirés compris
- Figé : toujours : facture_achat_id, avoir_fournisseur_id, role, libelle, ordre, envoi, pdf_des_photos, facture_papier, copie_lisible, nom_fichier, format, taille, empreinte, chemin, chemin_affichage, recu_le, depose_par_id — un fichier reçu ne change jamais
- Déclencheur : `pieces_fournisseur_20_retrait_d_un_brouillon` : refuse de retirer ou de remplacer un fichier d'un document validé ou émis, et de changer un retrait déjà fait
- Déclencheur : `pieces_fournisseur_20_supprimee_avec_son_brouillon` : refuse de supprimer un fichier hors de la transaction qui supprime son brouillon
- Déclencheur : `pieces_fournisseur_20_dix_fichiers` : refuse un onzième fichier dans la pièce d'un document, hors une page oubliée ou une copie lisible ajoutée après la validation, et cette marque sur un brouillon
- Déclencheur : `pieces_fournisseur_20_document_permis` : refuse un fichier sur une facture du livre de police ou du dépôt-vente, dont la pièce est le bon ou le contrat signé, et sur l'avoir né du dépôt-vente
