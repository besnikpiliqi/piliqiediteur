# envois_documents

- Niveau : Établissement
- Partie : etablissement/relances
- Reprend : `database/migrations/2026_10_13_100002_create_envois_documents_table.php`
- Rôle : envoi par e-mail d'un document de l'établissement, d'une relance ou d'un rappel, avec son PDF joint et son état de remise.
- Règles : emails-audit-fichiers.md:14-29, devis.md:42, devis.md:47, achats-et-stock.md:113, hebergement-chantiers-location.md:114, documents-de-vente.md:22-24, integrations-et-paiement-en-ligne.md:34
- Droits : ajouter, modifier (pdf_chemin, pdf_empreinte, statut, cause, tentatives, prochaine_tentative_le, identifiant_fournisseur, envoye_le)
- Formulaire : destinataire, copie_cachee, objet, message
- Conservation : dix ans, sans effacement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| sorte | liste(document, lien_paiement, relance, rappel_devis, confirmation, accuse_retractation) | non | document | envoi d'un document, envoi du seul lien de paiement d'une facture, sans son PDF, relance d'une facture, rappel d'un devis, confirmation de l'acceptation d'un devis ou d'un contrat, accusé de réception d'une rétractation |
| facture_id | → factures | oui | — | ticket ou facture envoyé ou relancé |
| avoir_id | → avoirs | oui | — | avoir envoyé |
| devis_id | → devis | oui | — | devis envoyé, rappelé ou confirmé |
| contrat_location_id | → contrats_location | oui | — | contrat de location envoyé avec son lien |
| recu_paiement_id | → recus_paiement | oui | — | reçu envoyé |
| commande_fournisseur_id | → commandes_fournisseur | oui | — | commande envoyée au fournisseur |
| lien_paiement_id | → liens_paiement | oui | — | lien de paiement que porte l'e-mail de la facture ou de sa relance |
| niveau_relance | petit(1,5) | oui | — | rang de la relance d'une facture |
| jour | jour | non | — | jour de l'envoi au calendrier de l'établissement, qui borne les relances et les rappels |
| destinataire | texte(3,150) | non | — | adresse du destinataire, gardée avec l'envoi même pour un client comptoir |
| copie_cachee | texte(3,150) | oui | — | adresse en copie cachée |
| objet | texte(1,255) | non | — | objet de l'e-mail |
| message | texte(1,10000) | non | — | message envoyé |
| pdf_chemin | texte(1,255) | oui | — | PDF joint, tel qu'il est parti ; vide pour l'envoi d'un devis, dont le lien donne le PDF |
| pdf_empreinte | texte(64) | oui | — | empreinte SHA-256 de ce PDF |
| expediteur_id | → users | oui | — | membre qui envoie ; vide pour un envoi de l'établissement, fait par PILIQI |
| expediteur_nom | texte(1,255) | oui | — | son nom à cet instant |
| statut | liste(en_attente, envoye, remis, refuse, echec) | non | en_attente | en attente, « Envoyé », « Remis au serveur du destinataire », « Refusé : adresse inconnue » ou « En échec » |
| cause | texte(1,500) | oui | — | vraie cause d'un refus, d'un échec ou d'une nouvelle tentative, en clair |
| tentatives | petit(0,3) | non | 0 | tentatives faites, trois au plus |
| prochaine_tentative_le | instant | oui | — | instant de la prochaine tentative ; vide quand il n'en reste aucune à faire |
| identifiant_fournisseur | texte(1,255) | oui | — | identifiant du message chez le fournisseur d'e-mails |
| envoye_le | instant | oui | — | instant où le fournisseur d'e-mails l'a pris |

- Unique : `envois_documents_une_relance_par_jour` : (etablissement_id, facture_id, jour) où `sorte = 'relance' AND statut NOT IN ('refuse', 'echec')`
- Unique : `envois_documents_un_rappel_par_jour` : (etablissement_id, devis_id, jour) où `sorte = 'rappel_devis' AND statut NOT IN ('refuse', 'echec')`
- Contrôle : `envois_documents_un_document` : `num_nonnulls(facture_id, avoir_id, devis_id, contrat_location_id, recu_paiement_id, commande_fournisseur_id) = 1` — un envoi porte un seul document
- Contrôle : `envois_documents_document_de_la_sorte` : `CASE sorte WHEN 'document' THEN true WHEN 'lien_paiement' THEN lien_paiement_id IS NOT NULL AND pdf_chemin IS NULL WHEN 'relance' THEN facture_id IS NOT NULL WHEN 'confirmation' THEN num_nonnulls(devis_id, contrat_location_id) = 1 ELSE devis_id IS NOT NULL END AND (sorte = 'relance') = (niveau_relance IS NOT NULL)` — un lien seul n'a pas de PDF, une relance vise une facture, un rappel et un accusé un devis
- Contrôle : `envois_documents_lien_d_une_facture` : `lien_paiement_id IS NULL OR facture_id IS NOT NULL`
- Contrôle : `envois_documents_expediteur_nomme` : `(expediteur_id IS NULL) = (expediteur_nom IS NULL)`
- Contrôle : `envois_documents_suivi_coherent` : `(statut = 'en_attente') = (prochaine_tentative_le IS NOT NULL) AND (statut NOT IN ('envoye', 'remis') OR envoye_le IS NOT NULL) AND (statut NOT IN ('refuse', 'echec') OR cause IS NOT NULL)` — seul un envoi en attente a une prochaine tentative, et un échec dit sa cause
- Contrôle : `envois_documents_pdf_entier` : `(pdf_chemin IS NULL) = (pdf_empreinte IS NULL) AND (pdf_empreinte IS NULL OR pdf_empreinte ~ '^[0-9a-f]{64}$')` — un PDF archivé a son empreinte
- Index : (etablissement_id, expediteur_id, created_at) — plafond d'envois d'un compte en une heure
- Index : (etablissement_id, created_at) — plafond d'envois de l'établissement en une heure
- Index : (etablissement_id, prochaine_tentative_le) où `statut = 'en_attente'` — tâche qui envoie et réessaie
- Index : (identifiant_fournisseur) où `identifiant_fournisseur IS NOT NULL` — état de remise que renvoie le fournisseur d'e-mails
- Figé : toujours : sorte, facture_id, avoir_id, devis_id, contrat_location_id, recu_paiement_id, commande_fournisseur_id, lien_paiement_id, niveau_relance, jour, destinataire, copie_cachee, objet, message, expediteur_id, expediteur_nom — un envoi garde ce qui est parti et à qui
- Figé : quand `pdf_empreinte IS NOT NULL` : pdf_chemin, pdf_empreinte — le PDF joint ne se remplace pas
- Figé : quand `statut IN ('refuse', 'echec')` : statut, cause, tentatives — un envoi refusé ou en échec reste tel ; un autre envoi le suit
- Déclencheur : `envois_documents_20_document_emis` : refuse l'envoi d'un document qui n'est pas émis, et la relance d'une facture réglée ou d'une retenue de garantie pas encore échue
