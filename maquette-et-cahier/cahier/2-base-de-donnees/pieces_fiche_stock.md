# pieces_fiche_stock

- Niveau : Établissement
- Partie : etablissement/produits
- Reprend : nouvelle
- Rôle : fichier reçu d'un établissement hors des achats et du livre de police : pièce d'une fiche de stock, d'une preuve d'opération, d'un bordereau de détaxe, d'un chantier, d'un engagement d'un client ou d'une certification, et logo de l'établissement.
- Règles : emails-audit-fichiers.md:83-88,92,95-99, achats-et-stock.md:78,80, territoires-et-ventes-hors-de-france.md:96, hebergement-chantiers-location.md:80-90,97-100, documents-de-vente.md:63, demandes-repetees.md:28, conservation-et-effacements.md:20
- Droits : ajouter, modifier (retire_le, retire_par_id), supprimer
- Formulaire : nature
- Conservation : dix ans, sans effacement ; celle d'un brouillon de fiche de stock se supprime avec lui

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| nature | liste(constat, declaration_sinistre, photographie, recepisse_plainte, attestation_don, preuve, bordereau_detaxe, reception_chantier, opposition_chantier, attestation_operateur, certification, logo) | non | — | ce qu'est le fichier |
| fiche_stock_id | → fiches_stock | oui | — | fiche de stock d'un constat, d'une déclaration de sinistre, d'une photographie, d'un récépissé de plainte ou d'une attestation de don |
| preuve_operation_id | → preuves_operation | oui | — | preuve d'une exportation ou d'une livraison |
| bordereau_detaxe_id | → bordereaux_detaxe | oui | — | bordereau de détaxe |
| chantier_id | → chantiers | oui | — | chantier du procès-verbal de réception ou de la lettre d'opposition |
| engagement_client_id | → engagements_clients | oui | — | attestation annuelle d'opérateur d'un client |
| devis_id | → devis | oui | — | devis dont le client a signé la mention de certification sur papier |
| facture_id | → factures | oui | — | facture sans devis certifié dont le client a signé la mention |
| nom_fichier | texte(1,255) | non | — | nom du fichier reçu, réécrit avec l'extension de son type |
| format | liste(pdf, jpeg, png, heic) | non | — | type lu dans le contenu de l'original |
| taille | grand(1,10485760) | non | — | taille de l'original en octets ; elle ne compte pas dans la place des documents |
| empreinte | texte(64) | non | — | empreinte SHA-256 de l'original |
| chemin | texte(1,255) | non | — | original gardé octet pour octet dans le stockage objet |
| chemin_affichage | texte(1,255) | oui | — | copie nettoyée d'une photo ou du logo, seule affichée et imprimée ; vide pour un PDF |
| recu_le | instant | non | — | instant de la réception |
| depose_par_id | → users | non | — | compte qui a déposé le fichier |
| retire_le | instant | oui | — | retrait ou remplacement du logo, qui reste gardé |
| retire_par_id | → users | oui | — | compte qui l'a retiré |

- Unique : `pieces_fiche_stock_un_logo` : (etablissement_id) où `nature = 'logo' AND retire_le IS NULL`
- Unique : (etablissement_id, fiche_stock_id, empreinte)
- Unique : (etablissement_id, preuve_operation_id)
- Unique : (etablissement_id, bordereau_detaxe_id)
- Unique : (etablissement_id, engagement_client_id)
- Contrôle : `pieces_fiche_stock_un_document` : `num_nonnulls(fiche_stock_id, preuve_operation_id, bordereau_detaxe_id, chantier_id, engagement_client_id, devis_id, facture_id) = CASE WHEN nature = 'logo' THEN 0 ELSE 1 END`
- Contrôle : `pieces_fiche_stock_document_de_sa_nature` : `CASE WHEN nature = 'logo' THEN true WHEN nature = 'preuve' THEN preuve_operation_id IS NOT NULL WHEN nature = 'bordereau_detaxe' THEN bordereau_detaxe_id IS NOT NULL WHEN nature IN ('reception_chantier', 'opposition_chantier') THEN chantier_id IS NOT NULL WHEN nature = 'attestation_operateur' THEN engagement_client_id IS NOT NULL WHEN nature = 'certification' THEN num_nonnulls(devis_id, facture_id) = 1 ELSE fiche_stock_id IS NOT NULL END`
- Contrôle : `pieces_fiche_stock_empreinte_forme` : `empreinte ~ '^[0-9a-f]{64}$'`
- Contrôle : `pieces_fiche_stock_copie_d_une_image` : `(format = 'pdf') = (chemin_affichage IS NULL)`
- Contrôle : `pieces_fiche_stock_logo` : `nature <> 'logo' OR (format IN ('png', 'jpeg') AND taille <= 1048576)`
- Contrôle : `pieces_fiche_stock_retrait_d_un_logo` : `(retire_le IS NULL) = (retire_par_id IS NULL) AND (retire_le IS NULL OR nature = 'logo')`
- Figé : toujours : nature, fiche_stock_id, preuve_operation_id, bordereau_detaxe_id, chantier_id, engagement_client_id, devis_id, facture_id, nom_fichier, format, taille, empreinte, chemin, chemin_affichage, recu_le, depose_par_id — un fichier reçu ne change jamais
- Figé : quand `retire_le IS NOT NULL` : toute la ligne — un logo retiré reste gardé
- Déclencheur : `pieces_fiche_stock_20_supprimee_d_un_brouillon` : refuse de supprimer une pièce qui n'est pas celle d'une fiche de stock en brouillon
- Déclencheur : `pieces_fiche_stock_20_selon_le_motif` : refuse un récépissé de plainte hors d'un vol, une attestation de don hors d'un don, et sur une fiche validée toute pièce autre que l'attestation d'un don qui n'en a pas
