---
paths:
  - "app/Domain/Achats/**/*{Achat,Fournisseur,Piece,Ecart,FicheDeSaisie,FraisDApproche,FichierEnControle}*"
  - "app/Domain/Stock/**/*{Achat,Fournisseur,Piece,Ecart,FicheDeSaisie,FraisDApproche,FichierEnControle}*"
  - "app/Filament/App/**/*{Achat,Fournisseur,Piece,Ecart,FicheDeSaisie,FraisDApproche,FichierEnControle}*"
  - "app/Policies/*{Achat,Fournisseur,Piece,Ecart,FicheDeSaisie,FraisDApproche,FichierEnControle}*"
  - "tests/**/*{Achat,Fournisseur,Piece,Ecart,FicheDeSaisie,FraisDApproche,FichierEnControle}*"
  - "database/migrations/*_create_factures_achat_table.php"
  - "database/migrations/*_create_fichiers_en_controle_table.php"
  - "database/migrations/*_create_lignes_achat_table.php"
  - "database/migrations/*_create_pieces_fournisseur_table.php"
  - "database/migrations/*_create_taux_factures_achat_table.php"
  - "database/migrations/*_create_totaux_a_payer_table.php"
  - "database/migrations/*_create_totaux_achats_jour_table.php"
  - "database/migrations/*_create_totaux_pieces_jour_table.php"
---

# Factures d’achat

Factures d’achat de l’établissement (route `factures-achat`), avec ses sous-onglets (dont « Reçues ») : saisie, validation qui crée les produits suivis en stock, lot d’occasion, frais d’approche, pièces et contrôle de leurs fichiers.

## Boutons qui l’ouvrent

- « Factures d’achat » (entrée de menu) : Menus de la maquette : propriétaire, administrateur, responsable, observateur, propriétaire d’un cabinet (établissement du cabinet). Accès : selon les autorisations d’établissement cochées (`comptes-et-equipe.md`).

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Créer | E12.6, E20.1, E4.11, E5.5, F5.17, F5.7, N19.13, N20.1, N20b.2, N5.5 | Enregistre la facture d’achat saisie en brouillon ; rien n’entre en stock. | `factures_achat`, `lignes_achat`, `taux_factures_achat`, `pieces_fournisseur`, `fichiers_en_controle`, `place_documents` | achats-et-stock.md:22, achats-et-stock.md:43, achats-et-stock.md:106, prix-et-tva-des-achats.md:15, prix-et-tva-des-achats.md:16, emails-audit-fichiers.md:102, place-des-documents.md:16 |
| Retirer (fichier d’un brouillon) | E20.1, E5.5, E5.6, F5.17, F5.7, N20.1, N20b.2, N5.5 | Retire du brouillon un fichier de la pièce ou un document joint, gardé et marqué. | `pieces_fournisseur` | achats-et-stock.md:30 |
| Remplacer | E20.1, N20.1 | Met un autre fichier à la place d’un fichier du brouillon, l’ancien gardé et marqué. | `fichiers_en_controle`, `pieces_fournisseur`, `place_documents` | achats-et-stock.md:30 |
| Importer en brouillon d’achat | E20.8, N9.4 | Crée un brouillon de facture d’achat à partir de la facture reçue. | `factures_achat`, `lignes_achat`, `taux_factures_achat`, `transmissions_pdp` | facture-electronique.md:39, prix-et-tva-des-achats.md:17 |
| Noter le paiement | E5.6, N20.8, N5.10 | Confirmé avec la date et le mode, dit la facture payée, sans écriture. | `factures_achat`, `totaux_a_payer` | prix-et-tva-des-achats.md:22 |
| Joindre la facture | E5.6 | Sur un achat « Facture à recevoir », joint la facture, recopie son numéro, sa date et ses montants et corrige le coût. | `factures_achat`, `lignes_achat`, `taux_factures_achat`, `pieces_fournisseur`, `mouvements_stock`, `produits`, `totaux_stock_jour`, `totaux_achats_jour`, `totaux_a_payer`, `totaux_pieces_jour`, `place_documents`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `fichiers_en_controle` | achats-et-stock.md:28, comptabilite.md:26 |
| Envoyer la réponse | N15.5 | Enregistre la réponse à la question du comptable sur la pièce, avec ses fichiers. | `questions_pieces`, `pieces_deposees`, `fichiers_en_controle_societe`, `place_documents` | echanges-cabinet-client.md:26, place-des-documents.md:13 |
| Envoyer (fichiers joints) | N20.1 | Envoie les fichiers au contrôle, puis les joint à la pièce de l’achat ou de l’avoir, ou à ses documents joints. | `fichiers_en_controle`, `pieces_fournisseur`, `totaux_pieces_jour`, `place_documents` | achats-et-stock.md:30, achats-et-stock.md:31, emails-audit-fichiers.md:102 |
| Enregistrer la déclaration | N5.4 | Recopie la déclaration en douane d’une importation validée et corrige le coût du stock. | `factures_achat`, `lignes_achat`, `taux_factures_achat`, `fichiers_en_controle`, `pieces_fournisseur`, `mouvements_stock`, `produits`, `totaux_stock_jour`, `totaux_achats_jour`, `place_documents`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer` | achats-et-stock.md:99, comptabilite.md:26 |
| Rattacher | N5.5 | Enregistre la facture de frais saisie comme achat rattaché à celui-ci et répartit son HT dans le coût de ses lignes. | `factures_achat`, `lignes_achat`, `taux_factures_achat`, `pieces_fournisseur`, `mouvements_stock`, `produits`, `totaux_stock_jour`, `totaux_achats_jour`, `totaux_a_payer`, `totaux_pieces_jour`, `place_documents`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `fichiers_en_controle` | achats-et-stock.md:100, achats-et-stock.md:101, comptabilite.md:26 |
| Noter la régularisation | N5.6 | Note la régularisation de la TVA étrangère : facture rectificative, remboursement ou autre motif. | `factures_achat`, `pieces_fournisseur`, `fichiers_en_controle`, `place_documents` | prix-et-tva-des-achats.md:27, place-des-documents.md:16 |
| Contester la facture | N9.4 | Envoie au fournisseur le statut « En litige ». | `transmissions_pdp`, `evenements_transmission_pdp` | facture-electronique.md:34, facture-electronique.md:35 |
| Importer en charge | N9.4, X9.1, X9.10, X9.2, X9.3, X9.4, X9.5, X9.6, X9.7, X9.8, X9.9 | Confirmé avec son type, crée une charge « à valider » de l’établissement, la facture reçue pour pièce. | `charges`, `lignes_de_charge`, `pieces_de_charge`, `transmissions_pdp` | facture-electronique.md:45 |
| Refuser la facture | N9.4, X9.7 | Envoie le statut « Refusée » avec son motif ; la facture ne se valide plus. | `transmissions_pdp`, `evenements_transmission_pdp` | facture-electronique.md:35, facture-electronique.md:42 |
| Rattacher à une facture d’achat | X9.9 | Fait de la facture reçue du transporteur un achat de frais rattaché à la facture proposée et corrige son coût. | `factures_achat`, `lignes_achat`, `taux_factures_achat`, `transmissions_pdp`, `mouvements_stock`, `produits`, `totaux_stock_jour`, `totaux_achats_jour`, `totaux_a_payer`, `totaux_pieces_jour`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer` | achats-et-stock.md:101, comptabilite.md:26 |
| Ajouter une copie lisible | E20.2, E5.6, N20.2 | Ajoute une copie lisible à la pièce d’un achat validé, l’original gardé. | `fichiers_en_controle`, `pieces_fournisseur`, `place_documents` | achats-et-stock.md:30, achats-et-stock.md:31 |
| Émettre l’avoir | F5.8 | Émet l’avoir sur cet achat ; sans numéro de note, il attend la note du fournisseur. | `avoirs_fournisseur`, `lignes_avoir_fournisseur`, `taux_factures_achat`, `pieces_fournisseur`, `sequences_documents`, `mouvements_stock`, `produits`, `totaux_stock_jour`, `factures_achat`, `totaux_a_payer`, `totaux_achats_jour`, `totaux_pieces_jour`, `mentions_rachat`, `place_documents`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `fichiers_en_controle`, `livres_police` | achats-et-stock.md:48, achats-et-stock.md:49, achats-et-stock.md:51, achats-et-stock.md:53, achats-et-stock.md:60, prix-et-tva-des-achats.md:24, comptabilite.md:26 |
| Je n’ai pas ce document | N15.5 | Répond à la question du comptable que le document manque. | `questions_pieces` | echanges-cabinet-client.md:26 |
| Envoyer 3 fichiers | N20.1 | Envoie les fichiers au contrôle, puis les joint à la pièce. | `fichiers_en_controle`, `pieces_fournisseur`, `totaux_pieces_jour`, `place_documents` | achats-et-stock.md:30, achats-et-stock.md:31, emails-audit-fichiers.md:102 |
| Envoyer 1 fichier | N20.1 | Envoie le fichier au contrôle, puis le joint à la pièce. | `fichiers_en_controle`, `pieces_fournisseur`, `totaux_pieces_jour`, `place_documents` | achats-et-stock.md:30, achats-et-stock.md:31, emails-audit-fichiers.md:102 |
| Ajouter 1 fichier | N20.1 | Ajoute la page oubliée à la pièce validée. | `fichiers_en_controle`, `pieces_fournisseur`, `totaux_pieces_jour`, `place_documents` | achats-et-stock.md:30, achats-et-stock.md:31, emails-audit-fichiers.md:102 |
| Joindre 3 fichiers | N20.1 | Joint les documents, avec leur libellé, à côté de la pièce. | `fichiers_en_controle`, `pieces_fournisseur`, `totaux_pieces_jour`, `place_documents` | achats-et-stock.md:30, achats-et-stock.md:31, emails-audit-fichiers.md:102 |
| Valider | E5.6 | Valide l’achat : ses produits entrent en stock, sa TVA et son restant à payer se comptent, et il prend son numéro. | `factures_achat`, `lignes_achat`, `taux_factures_achat`, `pieces_fournisseur`, `mouvements_stock`, `produits`, `totaux_stock_jour`, `totaux_achats_jour`, `totaux_a_payer`, `totaux_pieces_jour`, `place_documents`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `fichiers_en_controle`, `sequences_documents` | achats-et-stock.md:22, achats-et-stock.md:30 |
| Enregistrer (achat validé) | E5.6 | Enregistre les changements permis sur un achat validé, le stock et les totaux suivant dans la même transaction. | `factures_achat`, `lignes_achat`, `taux_factures_achat`, `pieces_fournisseur`, `mouvements_stock`, `produits`, `totaux_stock_jour`, `totaux_achats_jour`, `totaux_a_payer`, `totaux_pieces_jour`, `place_documents`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `fichiers_en_controle` | achats-et-stock.md:22, prix-et-tva-des-achats.md:17 |
| Supprimer (brouillon) | E5.6 | Confirmé, supprime la facture d’achat encore en brouillon, ses lignes et ses fichiers. | `factures_achat`, `lignes_achat`, `taux_factures_achat`, `pieces_fournisseur`, `place_documents` | achats-et-stock.md:30, place-des-documents.md:13 |
| Retirer ce paiement | N20.8 | Confirmé, retire le paiement noté par erreur tant que la banque ne l’a pas rapproché : l’achat redevient à payer. | `factures_achat`, `totaux_a_payer` | prix-et-tva-des-achats.md:22 |

### Sans effet

- Ajouter le lot
- Ajouter un document
- Rattacher des frais
- Modifier
- Créer un avoir fournisseur
- Joindre la pièce
- Télécharger
- Ajouter une page
- Retourner ce produit
- Refuser
- Contester
- Créer un fournisseur
- Reprendre une commande
- Créer le produit
- Répondre
- Saisir en grille
- Ajouter à la facture
- Descendre
- Remonter
- Reprendre la commande
- Télécharger les fichiers
- Retirer (ligne)

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| E12.6 | `images-module-1d/images-module-12-E12.6-facture-achat-lot`, `images-module-1d/images-module-12-E12.6-facture-achat-lot-refus`, `images-module-20b/F20b.2-E12.6-facture-achat-lot-piece`, `images-module-20b/F20b.2-E12.6-facture-achat-lot-refus-piece` | Nouvelle facture d’achat ; Facture du fournisseur ; Produits reçus |
| E15.6 | `images-module-1d/images-module-15-E15.6-018-factures-d-achat-puce-du-comptable` | Factures d’achat |
| E20.1 | `images-module-1d/images-module-20-E20.1-073-nouvelle-facture-d-achat-fichiers-acceptes-et-documents-joints`, `images-module-1d/images-module-20-E20.1-073-nouvelle-facture-d-achat-fichiers-en-controle` | Nouvelle facture d’achat ; Facture du fournisseur ; Produits reçus ; TVA par taux |
| E20.2 | `images-module-1d/images-module-20-E20.2-fiche-achat-piece-et-documents-joints` | Facture d’achat ACH-MTR-2027-000088 ; Facture d’achat ; Pièce du fournisseur ; Documents joints ; Produits reçus ; TVA par taux ; Totaux |
| E20.8 | `images-module-1d/images-module-20-E20.8-facture-recue-compte-de-paiement` | Facture reçue · DM-2027-118452 ; Document ; Distrimobile France ; Données de la facture ; Lignes et totaux par taux ; Historique des statuts |
| E26.5 | `images-module-1d/images-module-26-E26.5-liste-achats-telephone` | Factures d’achat |
| E4.11 | `images-module-1d/images-module-04-E4.11-nouvelle-facture-d-achat-fournisseur`, `images-module-1d/images-module-04-E4.11-nouvelle-facture-d-achat-fournisseur-archive`, `images-module-20b/F20b.2-E4.11-nouvelle-facture-d-achat-fournisseur-archive-piece`, `images-module-20b/F20b.2-E4.11-nouvelle-facture-d-achat-fournisseur-piece` | Nouvelle facture d’achat ; Facture du fournisseur ; Produits reçus |
| E5.4 | `images-module-1d/images-module-05-E5.4-liste-achats`, `images-module-1d/images-module-05-E5.4-liste-achats-lecture-seule`, `images-module-1d/images-module-05-E5.4-liste-achats-vide` | Factures d’achat |
| E5.5 | `images-module-1d/images-module-05-E5.5-acquisition-ue`, `images-module-1d/images-module-05-E5.5-code-barres`, `images-module-1d/images-module-05-E5.5-creer-produit`, `images-module-1d/images-module-05-E5.5-creer-produit-prix-impose`, `images-module-1d/images-module-05-E5.5-doublon-averti`, `images-module-1d/images-module-05-E5.5-doublon-refuse`, `images-module-1d/images-module-05-E5.5-escompte-franchise`, `images-module-1d/images-module-05-E5.5-facture-a-recevoir`, `images-module-1d/images-module-05-E5.5-importation-usd`, `images-module-1d/images-module-05-E5.5-mentions-et-refus`, `images-module-1d/images-module-05-E5.5-totaux-par-taux`, `images-module-1d/images-module-05-E5.5-totaux-tva-a-verifier`, `images-module-1d/images-module-05-E5.5-tva-a-la-main`, `images-module-20b/F20b.2-E5.5-acquisition-ue-piece`, `images-module-20b/F20b.2-E5.5-code-barres-piece`, `images-module-20b/F20b.2-E5.5-creer-produit-piece`, `images-module-20b/F20b.2-E5.5-creer-produit-prix-impose-piece`, `images-module-20b/F20b.2-E5.5-doublon-averti-piece`, `images-module-20b/F20b.2-E5.5-doublon-refuse-piece`, `images-module-20b/F20b.2-E5.5-escompte-franchise-piece`, `images-module-20b/F20b.2-E5.5-facture-a-recevoir-piece`, `images-module-20b/F20b.2-E5.5-importation-usd-piece`, `images-module-20b/F20b.2-E5.5-mentions-et-refus-piece`, `images-module-20b/F20b.2-E5.5-totaux-tva-a-verifier-piece`, `images-module-20b/F20b.2-E5.5-tva-a-la-main-piece` | Nouvelle facture d’achat ; Facture du fournisseur ; Produits reçus ; TVA par taux ; TVA autoliquidée |
| E5.6 | `images-module-1d/images-module-05-E5.6-fiche-achat`, `images-module-1d/images-module-05-E5.6-fiche-achat-a-recevoir`, `images-module-1d/images-module-05-E5.6-fiche-achat-brouillon`, `images-module-1d/images-module-05-E5.6-fiche-achat-frais`, `images-module-1d/images-module-05-E5.6-joindre-la-facture`, `images-module-1d/images-module-05-E5.6-modifier-un-achat-valide`, `images-module-20/F20.8-E5.6-fiche-achat-bandeau-comptable`, `images-module-20/F20.8-E5.6-fiche-achat-bandeau-sans-comptable`, `images-module-20b/F20b.3-E5.6-fiche-achat-frais-piece-ouvrable` | Facture d’achat ACH-MTR-2027-000088 ; Facture d’achat ; Produits reçus ; TVA par taux ; Totaux ; Facture d’achat ACH-MTR-2027-000092 ; Facture d’achat (brouillon) ; Facture d’achat ACH-MTR-2027-000089 |
| E9.6 | `images-module-1d/images-module-09-E9.6-factures-d-achat-origine`, `images-module-22/F22.1-E9.6-factures-d-achat-recue-par-la-plateforme-agreee` | Factures d’achat |
| F22.1 | `images-module-22/F22.1-fiche-d-une-facture-d-achat-origine`, `images-module-22/F22.1-liste-d-achats-de-l-etablissement-origine` | Facture d’achat ACH-MTR-2027-000087 ; Facture d’achat ; Produits reçus ; TVA par taux ; Totaux ; Factures d’achat |
| F5.17 | `images-module-20b/F20b.2-F5.17-escompte-cout-d-entree-piece`, `images-module-05/F5.17-escompte-cout-d-entree` | Nouvelle facture d’achat ; Facture du fournisseur ; Produits reçus |
| F5.18 | `images-module-05/F5.18-brouillon-chez-un-grossiste` | Factures d’achat |
| F5.7 | `images-module-20b/F20b.2-F5.7-tva-par-taux-piece`, `images-module-05/F5.7-tva-par-taux` | Nouvelle facture d’achat ; Facture du fournisseur ; Produits reçus ; TVA par taux |
| F5.8 | `images-module-05/F5.8-avoir-numero-facultatif` | Facture d’achat ACH-MTR-2027-000088 ; Facture d’achat ; Produits reçus ; TVA par taux ; Totaux |
| N15.5 | `images-module-1d/images-module-15-N15.5-fiche-de-la-piece`, `images-module-1d/images-module-15-N15.5-fiche-lien-termine`, `images-module-1d/images-module-15-N15.5-fiche-repondue`, `images-module-1d/images-module-15-N15.5-repondre` | ACH-MTR-2027-000088 ; Facture d’achat ; Comptable |
| N19.13 | `images-module-19/N19.13-saisie-en-grille-achat`, `images-module-19/N19.13-saisie-en-grille-achat-refus-quantite`, `images-module-19/N19.13-saisie-en-grille-achat-vide` | Nouvelle facture d’achat ; Facture du fournisseur ; Produits reçus |
| N20.1 | `images-module-20/N20.1-joindre-des-fichiers-acceptes`, `images-module-20/N20.1-joindre-des-fichiers-connexion-perdue`, `images-module-20/N20.1-joindre-des-fichiers-dix-fichiers-atteints`, `images-module-20/N20.1-joindre-des-fichiers-en-controle`, `images-module-20/N20.1-joindre-des-fichiers-fichier-trop-lourd`, `images-module-20/N20.1-joindre-des-fichiers-meme-fichier-deja-depose`, `images-module-20/N20.1-joindre-des-fichiers-piece-validee-ajouter-une-page`, `images-module-20/N20.1-joindre-des-fichiers-refuses`, `images-module-20/N20.1-joindre-des-fichiers-vide`, `images-module-20/N20.1-joindre-un-document-libelle`, `images-module-20/N20.1-liste-fichiers-piece-brouillon-apres-retrait-fic` | Nouvelle facture d’achat ; Facture du fournisseur ; Produits reçus ; TVA par taux ; Facture d’achat ACH-MTR-2027-000088 ; Facture d’achat ; Totaux |
| N20.2 | `images-module-20/N20.2-fiche-achat-lecture-seule-societe-suspendue`, `images-module-20/N20.2-fiche-achat-piece-bloquee-et-question-du-comptable`, `images-module-20/N20.2-fiche-achat-piece-manquante-et-documents-joints`, `images-module-20/N20.2-piece-introuvable`, `images-module-26c/N20.2-piece-introuvable` | Facture d’achat ACH-MTR-2027-000088 ; Facture d’achat ; Pièce du fournisseur ; Documents joints ; Produits reçus ; TVA par taux ; Totaux ; Page introuvable. |
| N20.8 | `images-module-20/N20.8-fenetre-noter-paiement-facture-achat`, `images-module-20/N20.8-fenetre-noter-paiement-facture-achat-apres`, `images-module-1d/images-module-20-N20.8-retirer-ce-paiement` | Facture d’achat ACH-MTR-2027-000088 ; Facture d’achat ; Produits reçus ; TVA par taux ; Totaux |
| N20b.2 | `images-module-20b/N20b.2-fenetre-reprendre-commande-choix-commande-fourni`, `images-module-20b/N20b.2-fenetre-reprendre-commande-choix-commande-fourni-apres` | Nouvelle facture d’achat ; Facture du fournisseur ; Produits reçus |
| N26.20 | `images-module-26/N26.20-factures-achat-panneau-etablissement-vue-fontain` | Factures d’achat |
| N5.10 | `images-module-05/N5.10-noter-le-paiement`, `images-module-05/N5.10-noter-le-paiement-apres`, `images-module-05/N5.10-noter-le-paiement-refus-date`, `images-module-05/N5.10-noter-le-paiement-vide` | Facture d’achat ACH-MTR-2027-000088 ; Facture d’achat ; Produits reçus ; TVA par taux ; Totaux |
| N5.4 | `images-module-05/N5.4-douane`, `images-module-05/N5.4-douane-avoir-deja`, `images-module-05/N5.4-douane-lecture-seule` | Factures d’achat |
| N5.5 | `images-module-20b/F20b.3-N5.5-frais-deja-rattachee-piece-ouvrable`, `images-module-20b/F20b.3-N5.5-frais-piece-ouvrable`, `images-module-05/N5.5-frais`, `images-module-05/N5.5-frais-deja-rattachee`, `images-module-05/N5.5-reprise-commande-fournisseur-dans-saisie-facture`, `images-module-05/N5.5-reprise-commande-fournisseur-dans-saisie-facture-apres` | Facture d’achat ACH-MTR-2027-000089 ; Facture d’achat ; Produits reçus ; TVA par taux ; Totaux ; Nouvelle facture d’achat ; Facture du fournisseur |
| N5.6 | `images-module-05/N5.6-regulariser-autre-motif`, `images-module-05/N5.6-regulariser-choix` | Factures d’achat |
| N9.3 | `images-module-09/N9.3-factures-recues`, `images-module-09/N9.3-factures-recues-a-traiter`, `images-module-09/N9.3-factures-recues-non-connectee`, `images-module-09/N9.3-factures-recues-vide` | Factures d’achat ; Aucune facture reçue |
| N9.4 | `images-module-1d/images-module-20-F20.5-N9.4-facture-recue-a-traiter-document-lu`, `images-module-1d/images-module-09-N9.4-contester-la-facture`, `images-module-1d/images-module-09-N9.4-facture-recue-a-traiter`, `images-module-1d/images-module-09-N9.4-facture-recue-achat-valide`, `images-module-1d/images-module-09-N9.4-facture-recue-charge`, `images-module-1d/images-module-09-N9.4-facture-recue-en-litige`, `images-module-1d/images-module-09-N9.4-facture-recue-importee`, `images-module-1d/images-module-09-N9.4-facture-recue-refusee`, `images-module-09/N9.4-facture-recue-sans-autorisation`, `images-module-09/N9.4-importer-en-charge-type`, `images-module-1d/images-module-09-N9.4-refuser-la-facture`, `images-module-1d/images-module-09-N9.4-refuser-sans-motif` | Facture reçue · DM-2027-118452 ; Document ; Distrimobile France ; Données de la facture ; Lignes et totaux par taux ; Historique des statuts ; Facture reçue · DM-2027-117980 ; Ce qui en est né |
| X9.0 | `images-module-1d/images-module-09-exemples-X9.0-factures-recues-exemples` | Factures d’achat |
| X9.1 | `images-module-1d/images-module-09-exemples-X9.1-facture-recue-loyer` | Facture reçue · LOY-2027-12-0418 ; Document ; FACTURE ; Client ; Établissement destinataire et nature ; Données de la facture ; Lignes et totaux par taux ; Historique des statuts |
| X9.10 | `images-module-1d/images-module-09-exemples-X9.10-facture-recue-cadeaux` | Facture reçue · FC-2027-1342 ; Document ; FACTURE ; Client ; Établissement destinataire et nature ; Données de la facture ; Lignes et totaux par taux ; Historique des statuts |
| X9.2 | `images-module-1d/images-module-09-exemples-X9.2-facture-recue-electricite`, `images-module-1d/images-module-09-exemples-X9.2-facture-recue-electricite-en-litige` | Facture reçue · EL-2027-11-47112 ; Document ; FACTURE ; Client ; Établissement destinataire et nature ; Données de la facture ; Lignes et totaux par taux ; Historique des statuts |
| X9.3 | `images-module-1d/images-module-09-exemples-X9.3-facture-recue-telephone` | Facture reçue · TP-2027-11-308841 ; Document ; FACTURE ; Client ; Établissement destinataire et nature ; Données de la facture ; Lignes et totaux par taux ; Historique des statuts |
| X9.4 | `images-module-1d/images-module-09-exemples-X9.4-facture-recue-honoraires` | Facture reçue · FAC-CAB-2027-000294 ; Document ; FACTURE ; Client ; Établissement destinataire et nature ; Données de la facture ; Lignes et totaux par taux ; Historique des statuts |
| X9.5 | `images-module-1d/images-module-09-exemples-X9.5-facture-recue-gazole` | Facture reçue · SC-2027-0092417 ; Document ; FACTURE ; Client ; Établissement destinataire et nature ; Données de la facture ; Lignes et totaux par taux ; Historique des statuts |
| X9.6 | `images-module-1d/images-module-09-exemples-X9.6-facture-recue-hotel` | Facture reçue · HPE-2027-6218 ; Document ; FACTURE ; Client ; Établissement destinataire et nature ; Données de la facture ; Lignes et totaux par taux ; Historique des statuts |
| X9.7 | `images-module-1d/images-module-09-exemples-X9.7-facture-recue-fournitures`, `images-module-1d/images-module-09-exemples-X9.7-facture-recue-fournitures-doublon`, `images-module-1d/images-module-09-exemples-X9.7-refuser-doublon` | Facture reçue · IR-2027-04418 ; Document ; FACTURE ; Client ; Établissement destinataire et nature ; Données de la facture ; Lignes et totaux par taux ; Historique des statuts |
| X9.8 | `images-module-1d/images-module-09-exemples-X9.8-facture-recue-sous-traitance` | Facture reçue · MLG-2027-0233 ; Document ; FACTURE ; Client ; Établissement destinataire et nature ; Données de la facture ; Lignes et totaux par taux ; Historique des statuts |
| X9.9 | `images-module-1d/images-module-20b-F20b.3-X9.9-achat-rattache-transport-piece-ouvrable`, `images-module-1d/images-module-09-exemples-X9.9-achat-rattache-transport`, `images-module-1d/images-module-09-exemples-X9.9-facture-recue-transport` | Facture d’achat ACH-MTR-2027-000089 ; Facture d’achat ; Produits reçus ; Frais d’approche rattachés ; TVA par taux ; Totaux ; Facture reçue · TRV-2027-11-0771 ; Document |

## Boutons qui ouvrent

- « Factures d’achat » (E12.6) : E12.6 · L’occasion dans les autres écrans
- « En savoir plus : le lot d’occasion » (E12.6)
- « Nouvelle facture d’achat N » (E15.6) : E4.11 · Nouvelle facture d’achat
- « Factures d’achat 5 4 211,76 € validés » (E15.6)
- « À valider 1 276,91 € en brouillon » (E15.6)
- « Pièce manquante 1 La facture du fournisseur est à joindre » (E15.6)
- « Ce mois-ci 0,00 € 0 facture » (E15.6)
- « Colonnes » (E15.6)
- « Numéro ↕ » (E15.6)
- « Fournisseur ↕ » (E15.6)
- « N° fournisseur ↕ » (E15.6)
- « Statut ↕ » (E15.6)
- « TTC ↕ » (E15.6)
- « Date facture ↕ » (E15.6)
- « Voir le brouillon » (E15.6) : E4.11 · Nouvelle facture d’achat
- « Numériser vos factures papier » (E20.1)
- « Documents joints (2) » (E20.1)
- « Documents joints (0) bon de commande, bon de livraison, procès-verbal de réception » (E20.1)
- « Historique de la pièce » (E20.2)
- « Reçues » (E20.8) : X9.0 · Factures d’achat · Reçues
- « Voir ACH-MTR-2027-000089 » (E26.5) : E5.6 · Facture d’achat ACH-MTR-2027-000088
- « Reconditionneur Atlantique » (E4.11)
- « Chercher un fournisseur » (E4.11)
- « Factures d’achat 9 9 548,43 € validés » (E5.4)
- « Ce mois-ci 2 143,97 € 1 facture » (E5.4)
- « Dédouanement à compléter 1 Déclaration en douane à joindre » (E5.4)
- « TVA étrangère à régulariser 1 TVA d’un autre pays facturée » (E5.4)
- « TVA à vérifier 1 Écart au-delà des tolérances » (E5.4)
- « Facture à recevoir 1 Le bon de livraison est là, pas la facture » (E5.4)
- « Ce mois-ci 0 0 facture » (E5.4)
- « i » (E5.5)
- « En savoir plus : le restant à payer » (E5.6)
- « facture-754.pdf » (E5.6)
- « Factures d’achat 8 4 211,76 € validés » (E9.6)
- « À valider 2 936,91 € en brouillon » (E9.6)
- « Reçue par la plateforme agréée » (E9.6)
- « Voir la facture reçue » (E9.6) : N9.3 · Factures d’achat · onglet « Reçues »
- « Voir ACH-MTR-2027-000087 » (E9.6) : F22.1 · Fiche d’une facture d’achat : origine corrigée
- « Factures d’achat 6 » (N9.3)
- « Reçues 11 » (N9.3)
- « À traiter 11 à importer, refuser ou contester » (N9.3) : N9.3 · Factures d’achat · onglet « Reçues »
- « Importées 1 brouillon d’achat, charge ou frais d’approche » (N9.3)
- « Refusées ou en litige 2 le fournisseur doit répondre » (N9.3)
- « Ce qui en est né ↕ » (N9.3)
- « Net à payer ↕ » (N9.3)
- « Reçue le ↕ » (N9.3)
- « Voir APD-27-009731 » (N9.3) : N9.4 · Factures d’achat · onglet « Reçues »
- « À traiter 0 à importer, refuser ou contester » (N9.3) : N9.3 · Factures d’achat · onglet « Reçues »
- « Distrimobile France · ACH-MTR-2027-000094 » (N9.4) : E5.6 · Facture d’achat ACH-MTR-2027-000088
- « Factures d’achat 5 » (X9.0)
- « Reçues 8 » (X9.0)
- « À traiter 8 à importer, refuser ou contester » (X9.0)
- « Importées 1 en charge ou rattachées à un achat » (X9.0)
- « Voir FC-2027-1342 » (X9.0) : X9.10 · Facture reçue FC-2027-1342
- « Voir SC-2027-0092417 » (X9.0) : X9.5 · Facture reçue SC-2027-0092417
- « Voir EL-2027-11-47983 » (X9.0) : X9.2 · Facture reçue EL-2027-11-47983
- « Voir LOY-2027-12-0418 » (X9.0) : X9.1 · Facture reçue LOY-2027-12-0418
- « Voir TRV-2027-11-0771 » (X9.0) : X9.9 · Facture reçue TRV-2027-11-0771
- « Voir HPE-2027-6218 » (X9.0) : X9.6 · Facture reçue HPE-2027-6218
- « Voir IR-2027-04418 » (X9.0) : X9.7 · Facture reçue IR-2027-04418
- « Voir FAC-CAB-2027-000294 » (X9.0) : X9.4 · Facture reçue FAC-CAB-2027-000294
- « Voir TP-2027-11-308841 » (X9.0) : X9.3 · Facture reçue TP-2027-11-308841

## Mène à

- `etablissement/avoirs-fournisseur` : « Créer un avoir fournisseur », « Retourner ce produit »
- `etablissement/commandes-aux-fournisseurs` : « Commandes », « Créer un avoir fournisseur »
- `etablissement/factures` : « Télécharger »
- `etablissement/produits` : « Annuler », « Fermer », « Retourner ce produit », « Saisir en grille »
- `etablissement/telecharger-les-documents` : « Télécharger les fichiers »
- `societe/charges` : « Charge à valider · Fournitures · Imprimerie Rapide · IR-2027-04418 », « Importer en charge »
- `societe/fournisseurs` : « Créer un fournisseur », « Reconditionneur Atlantique »

## Tables

- `factures_achat` : facture d'achat de marchandises de l'établissement, saisie, importée d'une facture reçue, ou née du livre de police ou d'un dépôt vendu ; sa validation entre le stock ; la facture d'un transporteur ou d'un transitaire s'y rattache à celle des marchandises.
- `fichiers_en_controle` : fichier envoyé dans un établissement, tenu hors de toute pièce, lisible par personne, jusqu'à la fin de ses contrôles, puis jusqu'à ce qu'il rejoigne sa pièce.
- `lignes_achat` : ligne d'une facture d'achat : produit suivi en stock, connu ou à créer à la validation, objet d'occasion du livre de police, lot d'occasion d'un professionnel, ou frais d'approche.
- `pieces_fournisseur` : fichier de la pièce d'une facture d'achat ou d'un avoir fournisseur, ou document joint à côté d'elle.
- `taux_factures_achat` : base et TVA de chaque taux d'une facture d'achat ou d'un avoir fournisseur, telles que les écrit la pièce.
- `totaux_a_payer` : total des achats à payer d'un établissement par jour d'échéance, tenu dans la transaction de chaque validation, avoir, affectation d'une opération de banque, paiement noté et son retrait, espèces ou reprise qui règlent le lot d'un professionnel et leur contre-passation, et recompté chaque nuit ; un achat payé n'y compte plus.
- `totaux_achats_jour` : achats validés et avoirs fournisseur émis d'un jour par fournisseur, leur TVA déductible par taux, et le prix d'achat des objets entrés sur la marge, ou retirés d'elle, par taux du bien neuf ; tenus dans la transaction qui les change et recomptés chaque nuit.
- `totaux_pieces_jour` : nombre de pièces comptables d'un jour par nature, et de celles sans leur fichier, pour l'indicateur « À vérifier » du comptable ; tenus dans la transaction qui fait la pièce ou joint son fichier, et recomptés chaque nuit.

## Lot

- L17, L40, L79

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/outillage`, `commun/organisation`, `commun/demandes-repetees`, `commun/versions-des-regles-fiscales`, `commun/stock`, `commun/tva-sur-la-marge`, `commun/calcul-des-ventes`, `commun/facture-electronique`, `commun/lecture-seule-et-fermeture`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

<!-- RÈGLES -->
achats-et-stock.md:23
achats-et-stock.md:24
achats-et-stock.md:25
achats-et-stock.md:26
achats-et-stock.md:27
achats-et-stock.md:28
achats-et-stock.md:29
achats-et-stock.md:30
achats-et-stock.md:31
achats-et-stock.md:32
achats-et-stock.md:33
achats-et-stock.md:34
achats-et-stock.md:35
achats-et-stock.md:36
achats-et-stock.md:43
achats-et-stock.md:44
achats-et-stock.md:45
achats-et-stock.md:46
achats-et-stock.md:47
achats-et-stock.md:96
achats-et-stock.md:97
achats-et-stock.md:98
achats-et-stock.md:99
achats-et-stock.md:100
achats-et-stock.md:101
achats-et-stock.md:102
achats-et-stock.md:103
achats-et-stock.md:104
achats-et-stock.md:105
achats-et-stock.md:106
achats-et-stock.md:107
achats-et-stock.md:108
achats-et-stock.md:109
achats-et-stock.md:110
achats-et-stock.md:111
achats-et-stock.md:112
lois-a-relire.md:52
lois-a-relire.md:54
lois-a-relire.md:55
lois-a-relire.md:56
prix-et-tva-des-achats.md:14
prix-et-tva-des-achats.md:15
prix-et-tva-des-achats.md:16
prix-et-tva-des-achats.md:17
prix-et-tva-des-achats.md:18
prix-et-tva-des-achats.md:19
prix-et-tva-des-achats.md:20
prix-et-tva-des-achats.md:21
prix-et-tva-des-achats.md:22
prix-et-tva-des-achats.md:23
prix-et-tva-des-achats.md:26
prix-et-tva-des-achats.md:27
