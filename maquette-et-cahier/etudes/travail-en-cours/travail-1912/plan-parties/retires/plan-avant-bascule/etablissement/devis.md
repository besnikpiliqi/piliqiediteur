---
paths:
  - "app/Domain/Facturation/**/*{Devis,Retractation,DepannageADomicile}*"
  - "app/Filament/App/**/*{Devis,Retractation,DepannageADomicile}*"
  - "app/Policies/*{Devis,Retractation,DepannageADomicile}*"
  - "tests/**/*{Devis,Retractation,DepannageADomicile}*"
  - "resources/views/**/*devis*"
  - "database/migrations/*_create_devis_table.php"
  - "database/migrations/*_create_lignes_devis_table.php"
---

# Devis

Devis de l’établissement (route `devis`) : création, états, envoi et lien, réponse notée par l’établissement, rétractation notée, devis de dépannage et signé hors de l’établissement, transformation en facture. La page publique du lien est la partie `etablissement/lien-du-devis` ; les règles du lien et de la réponse du client, que suivent aussi l’envoi, le PDF et la fiche du devis, sont dans `commun/lien-du-devis`.

## Boutons qui l’ouvrent

- « Devis » (entrée de menu) : Menus de la maquette : propriétaire, administrateur, responsable, vendeur, observateur, propriétaire d’un cabinet (établissement du cabinet). Accès : qui peut vendre dans l’établissement : responsable, vendeur, propriétaire d’office, dans chaque établissement de sa société, administrateur ou observateur seulement avec les autorisations de vente cochées (`comptes-et-equipe.md`, `tableau-de-bord…

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Nouvelle version | C10, E23.1, E7.2 | La confirmation fait un brouillon qui reprend les lignes du devis et s’inscrit au journal des événements. | `devis`, `lignes_devis`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements` | `devis.md:22`, `devis.md:30` |
| Noter l’acceptation | C10, E7.2, F7.4, N7.3 | Note l’accord du client, sa forme, sa date, son signataire et le document signé ; le lien de réponse ne vaut plus. | `devis`, `liens_des_devis`, `fichiers_en_controle` | `devis.md:53`, `devis.md:55` |
| Noter le refus | C10, E7.2, F7.4, N7.3 | Note le refus du client, sa date et son motif ; le lien de réponse ne vaut plus. | `devis`, `liens_des_devis` | `devis.md:55` |
| Retirer le lien de réponse | E23.1, E7.2, F7.4, N7.3 | La confirmation retire le lien de réponse, avec son motif, et s’inscrit au journal des événements. | `liens_des_devis`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements` | `devis.md:30` |
| Envoyer | E7.2 | Numérote le devis à son premier envoi, l’envoie au client avec un lien secret et retire le lien précédent. | `devis`, `sequences_documents`, `liens_des_devis`, `envois_documents` | `devis.md:27`, `devis.md:38` |
| Noter la rétractation | E7.2 | Note la rétractation reçue, sa date et sa pièce : le devis devient « Rétracté ». | `devis`, `liens_des_devis`, `fichiers_en_controle` | `devis.md:56` |
| Rappeler | E7.2 | Envoie au client le rappel du devis, avec le même lien. | `envois_documents` | `emails-audit-fichiers.md:28` |
| Dupliquer | E7.2 | Fait un brouillon qui reprend les lignes aux prix du jour, client à choisir. | `devis`, `lignes_devis` | `devis.md:25` |
| Créer | E7.3, E8.2, F7.1, F7.10, F7.3 | Enregistre le devis en brouillon, sans numéro. | `devis`, `lignes_devis` | `devis.md:20`, `devis.md:27` |
| Créer & Ajouter un autre | E7.3, E8.2, F7.1, F7.10, F7.3 | Enregistre le devis en brouillon et rouvre un formulaire vide. | `devis`, `lignes_devis` | `devis.md:20`, `devis.md:27` |
| Émettre | E7.2, E7.3 | Numérote et date le devis remis en main propre, imprimé ou envoyé hors de PILIQI. | `devis`, `sequences_documents` | `devis.md:27`, `devis.md:29` |
| Transformer en facture | E7.2 | Fait la facture du devis accepté, avec ses lignes et ses prix ; le devis devient transformé et figé. | `factures`, `lignes_facture`, `devis` | `devis.md:70` |

### Sans effet

- Modifier
- Télécharger le PDF
- Imprimer
- Renvoyer par e-mail
- Accepter
- Refuser
- Rappeler au client
- Créer le lien
- Envoyer par e-mail Le client reçoit un lien secret propre à cet envoi, pour lire le devis…
- Noter une rétractation
- Retirer le lien de réponse Le client ne pourra plus accepter ni refuser ce devis en ligne…
- Imprimer un bon de livraison
- Ajouter un produit
- Ajouter un service

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| C10 | `images-module-1d/images-module-24-C10-devis-sans-devis-en-ligne` | Devis DEV-ATL-2027-000012 ; Devis ; Réponse du client ; Lignes ; Totaux |
| E23.1 | `images-module-1d/images-module-23-E23.1-lien-de-paiement-refus-devis` | Devis DEV-MTR-2027-000074 ; Devis ; Réponse en ligne du client ; Envois ; Lignes ; Totaux |
| E26.5 | `images-module-1d/images-module-26-E26.5-liste-devis-telephone` | Devis |
| E7.1 | `images-module-1d/images-module-07-E7.1-devis-colonne-envoi`, `images-module-1d/images-module-07-E7.1-devis-etat-retracte`, `images-module-1d/images-module-07-E7.1-devis-filtres-retracte-et-hors-etablissement`, `images-module-1d/images-module-07-E7.1-devis-nouvelle-version-remplace` | Devis |
| E7.2 | `images-module-1d/images-module-07-E7.2-devis-envoyer-par-e-mail-apercu-et-copie`, `images-module-1d/images-module-07-E7.2-devis-envoyer-par-e-mail-message-trop-long`, `images-module-1d/images-module-07-E7.2-devis-modifier-confirmation`, `images-module-1d/images-module-07-E7.2-devis-noter-le-refus`, `images-module-1d/images-module-07-E7.2-devis-noter-une-retractation`, `images-module-1d/images-module-07-E7.2-devis-rappeler-au-client`, `images-module-1d/images-module-07-E7.2-devis-retirer-le-lien-confirmation`, `images-module-1d/images-module-07-E7.2-devis-retractation-en-ligne-recue`, `images-module-1d/images-module-07-E7.2-fiche-devis-accepte-envois`, `images-module-1d/images-module-07-E7.2-fiche-devis-accepte-retractation`, `images-module-1d/images-module-07-E7.2-fiche-devis-brouillon`, `images-module-1d/images-module-07-E7.2-fiche-devis-envoye-envois`, `images-module-1d/images-module-07-E7.2-fiche-devis-retracte` | Devis (brouillon) ; Devis ; Lignes ; Totaux ; Devis DEV-MTR-2027-000074 ; Réponse en ligne du client ; Devis DEV-MTR-2027-000079 ; Envois |
| E7.3 | `images-module-1d/images-module-07-E7.3-creer-devis-intervention-urgente`, `images-module-1d/images-module-07-E7.3-creer-devis-particulier-execution-et-validite`, `images-module-1d/images-module-07-E7.3-creer-devis-particulier-execution-manquante`, `images-module-1d/images-module-07-E7.3-creer-devis-pas-de-droit-de-retractation`, `images-module-1d/images-module-07-E7.3-creer-devis-professionnel-protege`, `images-module-1d/images-module-07-E7.3-creer-devis-signe-hors-de-l-etablissement`, `images-module-1d/images-module-07-E7.3-devis-mediateur-manquant` | Créer Devis ; Devis ; Lignes ; Devis (brouillon) ; Totaux et règlement |
| E8.2 | `images-module-1d/images-module-08-E8.2-devis-avenant`, `images-module-1d/images-module-08-E8.2-devis-chantier`, `images-module-1d/images-module-08-E8.2-devis-deux-taux`, `images-module-08/E8.2-devis-sans-attestation` | Créer Devis ; Devis ; Lignes |
| F7.1 | `images-module-07/F7.1-creer-devis-natures-et-mentions` | Créer Devis ; Devis ; Lignes |
| F7.10 | `images-module-07/F7.10-creer-devis-natures-par-territoire` | Créer Devis ; Devis ; Lignes |
| F7.3 | `images-module-07/F7.3-creer-devis-depannage-gratuit`, `images-module-07/F7.3-creer-devis-depannage-payant` | Créer Devis ; Devis ; Lignes |
| F7.4 | `images-module-07/F7.4-devis-noter-l-acceptation`, `images-module-07/F7.4-devis-noter-l-acceptation-hors-etablissement`, `images-module-07/F7.4-devis-noter-l-acceptation-plus-de-1500`, `images-module-07/F7.4-devis-noter-l-acceptation-validite-passee` | Devis DEV-MTR-2027-000074 ; Devis ; Réponse en ligne du client ; Lignes ; Totaux ; Devis DEV-MTR-2027-000077 ; Devis DEV-MTR-2027-000080 ; Devis DEV-MTR-2027-000071 |
| F7.5 | `images-module-1d/images-module-07-F7.5-fiche-devis-sans-autorisation` | Devis DEV-MTR-2027-000074 ; Devis ; Réponse en ligne du client ; Lignes ; Totaux |
| F7.8 | `images-module-07/F7.8-devis-tuile-a-relancer` | Devis |
| N26.20 | `images-module-26/N26.20-devis-panneau-etablissement-vue-fontaine-adminis`, `images-module-26/N26.20-devis-panneau-etablissement-vue-s-haddad-proprie` | Devis |
| N7.1 | `images-module-07/N7.1-fiche-devis-refuse`, `images-module-07/N7.1-fiche-devis-transforme-facture-dev-mtr-2027-0000` | Devis DEV-MTR-2027-000070 ; Devis ; Envois ; Lignes ; Totaux et règlement ; Devis DEV-MTR-2027-000069 |
| N7.3 | `images-module-07/N7.3-modele-envoi-d-un-devis`, `images-module-07/N7.3-modele-rappel-d-un-devis` | Devis DEV-MTR-2027-000074 ; Devis ; Réponse en ligne du client ; Lignes ; Totaux |

## Boutons qui ouvrent

- « Devis » (C10)
- « Nouveau devis N » (E26.5) : E7.3 · Créer Devis
- « Devis 7 2 devis attendent une réponse » (E26.5)
- « À envoyer 1 1 brouillon » (E26.5)
- « Expirent sous 7 jours 1 205,90 € à relancer » (E26.5)
- « À transformer en facture 1 59,80 € acceptés » (E26.5)
- « Colonnes » (E26.5)
- « Numéro ↕ » (E26.5)
- « Client ↕ » (E26.5)
- « Statut ↕ » (E26.5)
- « TTC ↕ » (E26.5)
- « Validité ↕ » (E26.5)
- « Voir DEV-MTR-2027-000082 » (E26.5) : E7.2 · Devis
- « Voir le brouillon » (E26.5) : E7.2 · Devis
- « Envoi ↕ » (E7.1)
- « Voir DEV-MTR-2027-000073 » (E7.1) : E7.2 · Devis
- « Voir DEV-MTR-2027-000070 » (E7.1) : N7.1 · Fiche d’un devis refusé · PILIQI
- « Voir le message envoyé » (E7.2) : N7.3 · Aperçu de l’e-mail
- « Camille Roux » (E7.3)
- « Chercher un client » (E7.3)
- « SAS Nettoyage Pro Est » (E7.3)
- « M. et Mme Le Bihan » (E8.2)
- « Hôtel du Lagon SAS » (F7.10)
- « Devis 6 2 devis attendent une réponse » (N26.20)
- « Voir DEV-MTR-2027-000078 » (N26.20) : E7.2 · Devis

## Mène à

- `etablissement/clients` : « Créer »
- `etablissement/clotures-de-caisse` : « Fermer »
- `etablissement/factures` : « Créer », « Créer & Ajouter un autre », « Fermer », « Télécharger le PDF », « Voir le message envoyé »
- `etablissement/lien-du-devis` : « Lire le devis et répondre »
- `etablissement/relances` : « Voir le message envoyé »

## Tables

- `devis` : devis de l'établissement, version par version, du brouillon à sa transformation, avec l'identité, les cases et les totaux que l'émission fige.
- `lignes_devis` : ligne d'un devis, calculée une seule fois comme une ligne de facture, sans débours, taxe de séjour ni acompte.

## Lot

- L25, L97, L90, L32, L27, L82

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/outillage`, `commun/organisation`, `commun/documents-de-vente`, `commun/calcul-des-ventes`, `commun/tva-sur-la-marge`, `commun/ventes-hors-de-france`, `commun/versions-des-regles-fiscales`, `commun/demandes-repetees`, `commun/lien-du-devis`, `commun/encaissements`, `commun/journee-de-caisse`, `commun/hebergement`, `commun/chantiers`, `commun/lien-de-paiement`, `commun/a-faire`, `commun/lecture-seule-et-fermeture`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

<!-- RÈGLES -->
devis.md:16
devis.md:17
devis.md:18
devis.md:19
devis.md:20
devis.md:21
devis.md:22
devis.md:23
devis.md:24
devis.md:25
devis.md:26
devis.md:27
devis.md:28
devis.md:29
devis.md:30
devis.md:31
devis.md:32
devis.md:33
devis.md:34
devis.md:35
devis.md:36
devis.md:52
devis.md:53
devis.md:54
devis.md:55
devis.md:56
devis.md:57
devis.md:58
devis.md:59
devis.md:60
devis.md:61
devis.md:62
devis.md:63
devis.md:64
devis.md:65
devis.md:66
devis.md:67
devis.md:68
devis.md:69
devis.md:70
devis.md:71
devis.md:72
devis.md:73
documents-de-vente.md:115
emails-audit-fichiers.md:28
lois-a-relire.md:82
lois-a-relire.md:84
lois-a-relire.md:85
