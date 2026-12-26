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

- « Devis » (entrée de menu) : Menus de la maquette : propriétaire, administrateur, responsable, vendeur, observateur. Accès : qui peut vendre dans l’établissement : responsable, vendeur, propriétaire d’office, dans chaque établissement de sa société, administrateur ou observateur seulement avec les autorisations de vente cochées (« Comptes et équipe », `tableau-de-bord…

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Nouvelle version | C10, E23.1, E7.2 | La confirmation fait un brouillon qui reprend les lignes du devis et s’inscrit au journal des événements. | `devis`, `lignes_devis`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements` | `DVS22`, `DVS30` |
| Noter l’acceptation | C10, E7.2, F7.4, N7.3 | Note l’accord du client, sa forme, sa date, son signataire et le document signé ; le lien de réponse ne vaut plus. | `devis`, `liens_des_devis`, `fichiers_en_controle` | `DVS53`, `DVS55` |
| Noter le refus | C10, E7.2, F7.4, N7.3 | Note le refus du client, sa date et son motif ; le lien de réponse ne vaut plus. | `devis`, `liens_des_devis` | `DVS55` |
| Retirer le lien de réponse | E23.1, E7.2, F7.4, N7.3 | La confirmation retire le lien de réponse, avec son motif, et s’inscrit au journal des événements. | `liens_des_devis`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements` | `DVS30` |
| Envoyer | E7.2 | Numérote le devis à son premier envoi, l’envoie au client avec un lien secret et retire le lien précédent. | `devis`, `sequences_documents`, `liens_des_devis`, `envois_documents` | `DVS27`, `DVS38` |
| Noter la rétractation | E7.2 | Note la rétractation reçue, sa date et sa pièce : le devis devient « Rétracté ». | `devis`, `liens_des_devis`, `fichiers_en_controle` | `DVS56` |
| Rappeler | E7.2 | Envoie au client le rappel du devis, avec le même lien. | `envois_documents` | `EAF28` |
| Dupliquer | E7.2 | Fait un brouillon qui reprend les lignes aux prix du jour, client à choisir. | `devis`, `lignes_devis` | `DVS25` |
| Créer | E7.3, E8.2, F7.1, F7.10, F7.3 | Enregistre le devis en brouillon, sans numéro. | `devis`, `lignes_devis` | `DVS20`, `DVS27` |
| Créer & Ajouter un autre | E7.3, E8.2, F7.1, F7.10, F7.3 | Enregistre le devis en brouillon et rouvre un formulaire vide. | `devis`, `lignes_devis` | `DVS20`, `DVS27` |
| Émettre | E7.2, E7.3 | Numérote et date le devis remis en main propre, imprimé ou envoyé hors de PILIQI. | `devis`, `sequences_documents` | `DVS27`, `DVS29` |
| Transformer en facture | E7.2 | Fait le brouillon de la facture du devis accepté, avec ses lignes et ses prix ; le devis devient transformé et figé à son émission. | `factures`, `lignes_facture`, `devis` | `DVS70` |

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
- Envoyer par e-mail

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

### Devis

- [DVS16] Devis (partie de « Documents de vente ») :
  - [DVS17] Devis, états :
    - [DVS18] Seul un devis brouillon jamais numéroté se supprime.
    - [DVS19] Un devis brouillon dont la validité est déjà dépassée ne s'envoie pas.
    - [DVS20] Un devis n'accepte ni une date de validité ni une date prévue de la livraison ou de la prestation antérieure au jour de sa saisie, au calendrier de l'établissement, avec un message clair.
    - [DVS21] Un devis envoyé dont la validité est dépassée est traité comme expiré dès son échéance et expire automatiquement.
    - [DVS22] Un devis émis ne se modifie plus et son acceptation ne s'efface jamais : sur un devis envoyé ou accepté, « Nouvelle version » fait un brouillon qui prend à son émission un nouveau numéro de la série et imprime « Remplace le devis n° … du … » ; l'ancien, envoyé, devient « Remplacé » et son lien le dit ; l'ancien, accepté, reste accepté jusqu'à ce que le client accepte la nouvelle version, qui le fait passer à « Remplacé » ; chaque version garde son PDF, et seule la version acceptée en vigueur se transforme.
      - [DVS23] Un acompte garde toujours le devis qu'il a payé, imprimé sur sa facture ou son reçu ; la facture née de la version acceptée déduit aussi les acomptes des versions qu'elle remplace, par la chaîne `remplace_devis_id`.
    - [DVS24] Un devis refusé, expiré, converti ou remplacé reste figé.
    - [DVS25] « Dupliquer », sur tout devis, même refusé ou expiré, fait un nouveau brouillon qui reprend ses lignes et leurs quantités, au prix d'aujourd'hui de chaque fiche ; un prix changé à la main ne se reprend que pour qui peut fixer le prix d'un service ; le client se choisit de nouveau.
    - [DVS26] Un devis refusé ou expiré ne s'envoie plus.
    - [DVS27] Un devis prend son numéro « DEV » et sa date d'émission à sa première émission, dans la transaction qui l'émet : « Envoyer par e-mail », ou « Émettre » pour un devis remis en main propre, imprimé ou envoyé hors de PILIQI ; une nouvelle version prend un nouveau numéro ; le PDF d'un brouillon porte « Brouillon, sans valeur d'offre », sans numéro ni cadre « Bon pour accord » (code civil, 1113 et 1116) (décision de Claude).
    - [DVS28] Un devis émis sans être envoyé suit les règles d'un devis envoyé : il expire à la fin de sa validité et, refusé ou expiré, ne s'envoie plus ; il s'accepte ou se refuse par une réponse notée (voir « Réponse notée par l'établissement ») (décision de Claude).
    - [DVS29] « Émettre » et « Envoyer par e-mail » sont refusés, chacun avec le message de sa règle, avant la validation de la société, tant que son régime de TVA reste à choisir, à Saint-Martin sans le numéro d'identification TGCA de la société, dans une société en lecture seule, depuis un établissement fermé ou quand la validité est passée (décision de Claude).
    - [DVS30] « Retirer le lien » ou « Nouvelle version » sur un devis envoyé dont la validité court demandent une confirmation : « Le client avait jusqu'au JJ/MM pour accepter ce devis. Le retirer avant engage la responsabilité de l'établissement (code civil, art. 1116). », avec un motif facultatif, inscrite au journal des événements de l'établissement ; le client qui ouvre ensuite l'ancien lien lit « Ce devis a été retiré par l'établissement le JJ/MM. », « Ce devis a été remplacé par un envoi plus récent. » ou « Ce devis a été remplacé par une nouvelle version le JJ/MM. », jamais un refus sans cause (décision de Claude).
    - [DVS31] Un devis dont le client s'est rétracté devient « Rétracté », reste figé et ne se transforme plus (voir « Réponse notée par l'établissement ») (décision de Claude).
  - [DVS32] Devis à un particulier (décision de Claude) :
    - [DVS33] Il porte « Date prévue de la livraison ou de la prestation » ou « Délai après l'acceptation » (en jours), l'un des deux exigé, et imprime « Exécution prévue le … » ou « Exécution dans les … jours qui suivent votre acceptation » (code de la consommation, L. 111-1, 3° et L. 216-1) (décision de Claude).
    - [DVS34] Sa validité se propose d'après « Validité par défaut des devis » des paramètres « Factures et devis » de l'établissement, 30 jours d'office, que chaque devis change ; ses conditions de paiement, d'après « Conditions de paiement par défaut » (1 000 caractères au plus) des mêmes paramètres, que chaque devis change aussi (décision de Claude).
    - [DVS35] « Pas de droit de rétractation » se coche sur le devis, avec son motif dans une liste fermée : « Biens faits selon vos spécifications ou personnalisés », « Réparation urgente à votre domicile, demandée par vous », « Prestation à une date fixée : hébergement, transport de biens, location de voiture, restauration ou loisirs » ; le PDF, la page du lien et l'e-mail de confirmation disent « <motif> : pas de droit de rétractation (code de la consommation, L. 221-28) », sans formulaire ni demande de commencer ; « Intervention urgente demandée par le client » coche le motif de la réparation urgente.
    - [DVS36] Le médiateur de la consommation de la société (voir « Société et établissements », « Identité et réglages communs ») s'imprime à son pied ; sans médiateur, son émission avertit, sans refuser : « Indiquez le médiateur de la consommation de la société dans son identité : la loi impose de le donner au client (code de la consommation, L. 616-1). » (décision de Claude).
  - [DVS52] Réponse notée par l'établissement (décision de Claude) :
    - [DVS53] « Noter l'acceptation » s'offre sur tout devis émis, ni refusé, ni expiré, ni transformé, ni rétracté, à qui peut envoyer un devis : « Forme » (signé dans l'établissement, signé hors de l'établissement, reçu par courrier, reçu par e-mail, accord oral) ; « Date de l'acceptation », au plus tôt la date d'émission, au plus tard le jour de la saisie, et jamais après la fin de la validité, l'acceptation ne valant qu'une fois parvenue à l'établissement ; « Nom du signataire », celui du client, jamais celui du membre, obligatoire ; « Document signé », fichier facultatif contrôlé comme tout fichier reçu (code civil, 1117 et 1121) (décision de Claude).
    - [DVS54] Le geste est refusé pour une date d'acceptation après la fin de la validité, ou pour un devis expiré entre-temps : « La validité de ce devis est passée : l'offre est caduque. Émettez un nouveau devis. » ; pour un particulier, au-delà de 1 500,00 € TTC, un accord oral ou sans document avertit, sans refuser : « Au-delà de 1 500 €, un accord avec un particulier se prouve par écrit (code civil, art. 1359). Gardez le devis signé. » (décision de Claude).
    - [DVS55] La fiche montre « Accepté le … par [signataire] — noté par [membre] le … » ; la réponse notée s'écrit une seule fois, sur la ligne du lien du devis (`liens_des_devis`), que la base refuse ensuite de changer, sans table de plus, et rend caduc le lien du devis ; « Noter le refus » demande la date et un motif facultatif (décision de Claude).
    - [DVS56] La rétractation d'un particulier reçue par courrier ou par e-mail se note sur la fiche du devis accepté (« Noter une rétractation » : date de réception, pièce) : le devis devient « Rétracté », l'établissement en est prévenu et, si une facture est née du devis, l'« À faire » dit « Émettez l'avoir de la rétractation » (code de la consommation, L. 221-21) (décision de Claude), puis le remboursement à faire dans les quatorze jours (voir « Paiements et avoirs, demandes répétées », « Retours et remboursements ») (décision de Claude).
  - [DVS57] Devis de dépannage, réparation ou entretien à domicile (arrêté du 24 janvier 2017) :
    - [DVS58] Un établissement peut cocher dans ses paramètres (« Factures et devis ») le réglage « Dépannage, réparation ou entretien à domicile », décoché par défaut, avec le prix d'un devis payant, vide pour un devis gratuit.
    - [DVS59] Chaque devis à un particulier porte alors : le lieu de l'intervention, obligatoire et prérempli avec l'adresse du client (que celle d'un autre client choisi remplace tant que la personne n'a pas retapé le lieu) ; « Devis gratuit » ou « Devis payant : X € TTC » ; « Vous pouvez conserver les pièces remplacées. ». Les frais de déplacement vont sur une ligne à part.
    - [DVS60] Un devis marqué « signé chez le client » imprime aussi, sur une page à part, le droit de rétractation de quatorze jours et son formulaire, sauf un devis « Pas de droit de rétractation ».
    - [DVS61] Le lieu s'imprime une ligne par ligne saisie. La modification d'un brouillon enregistré avant que le réglage soit coché préremplit le lieu avec l'adresse du client.
    - [DVS62] Le réglage et le prix se figent à l'envoi du devis, qui efface le lieu et la case « signé chez le client » d'un devis que l'établissement envoie après avoir décoché le réglage (la fiche ne dit jamais ce que le PDF n'imprime pas).
    - [DVS63] Rien de tout cela ne vaut pour un professionnel, hors « Devis signé hors de l'établissement » pour le client qui a la case des cinq salariés.
  - [DVS64] Devis signé hors de l'établissement (décision de Claude) :
    - [DVS65] Tout devis à un particulier peut porter la case « Signé hors de l'établissement (chez le client) », pour un contrat signé, les deux parties présentes, ailleurs que là où l'établissement exerce ; sur un devis de dépannage, la case « signé chez le client » en tient lieu ; la date de la signature se note avec l'acceptation (voir « Réponse notée par l'établissement ») (code de la consommation, L. 221-1, 2°) (décision de Claude).
    - [DVS66] Avec un client professionnel dont la fiche a la case « Cinq salariés au plus, achat hors de son activité principale », un devis signé hors de l'établissement suit ces règles comme pour un particulier, jamais la page du lien (code de la consommation, L. 221-3).
    - [DVS67] Cochée, sauf sur un devis « Pas de droit de rétractation », le PDF imprime, sur une page à part, le droit de rétractation de quatorze jours, son formulaire type et la demande de commencer avant la fin du délai, avec un cadre pour la signature du client (L. 221-9 et L. 221-25) (décision de Claude).
    - [DVS68] Jusqu'à la fin du septième jour qui suit la signature, aucun paiement lié au devis ne se reçoit, et la facture née du devis s'émet sans paiement (voir « Paiements et avoirs, demandes répétées », « Acompte » ; L. 221-10) ; la case « Intervention urgente demandée par le client (pièces et travaux strictement nécessaires) » lève ce refus (L. 221-10, 4°), dont PILIQI n'offre pas les autres exceptions (décision de Claude).
  - [DVS69] Transformation d'un devis accepté :
    - [DVS70] Un devis accepté se transforme en facture, une seule fois, par un compte autorisé à vendre : PILIQI en fait un brouillon, et le devis reste accepté jusqu'à son émission. La facture reprend ses lignes et ses prix et porte « Établie d'après le devis n° … accepté le … » ; le devis reste, transformé et figé.
    - [DVS71] Le devis accepté d'un chantier se facture, lui, par situations (voir « Hébergement, chantiers et location », « Chantiers »).
    - [DVS72] Un devis ne réserve aucun stock : ses lignes et l'avis de son acceptation signalent un stock insuffisant, que l'émission de la facture contrôle.
- [DVS73] Sans « Devis en ligne », un devis s'émet par « Émettre » seulement (remis en main propre, imprimé ou envoyé hors de PILIQI) et l'établissement note l'accord ou le refus ; « Envoyer par e-mail », le lien du devis, la réponse du client en ligne et le contrat de location accepté par le même lien viennent avec « Devis en ligne » (voir « Abonnements, forfait et fonctions ») ; un devis déjà envoyé par son lien reste acceptable jusqu'à sa date quand la société retire la fonction (décision de l'éditeur, précisée par Claude, option recommandée).

### Lois à relire avant leur lot · [LOI82] L25 · Devis

- [LOI84] **S029** · Code de la consommation, L. 221-1, L. 221-3, L. 221-9, L. 221-10, dont l'exception de l'intervention urgente, L. 221-14, L. 221-18, L. 221-19, L. 221-21, L. 221-25, L. 221-28 et D. 221-5, et arrêté du 24/01/2017 : contrat hors établissement, rétractation et son formulaire, aucun paiement avant sept jours, devis de dépannage à domicile. Règles : « Devis », « Devis signé hors de l'établissement (décision » et « Devis de dépannage, réparation ou entretien » ; « Intégrations et paiement en ligne », « pas avant le huitième jour ».
- [LOI85] **S032** · Code civil, art. 1359, et décret n° 80-533 : preuve par écrit d'un accord de plus de 1 500 €. Règle : « Devis », « au-delà de 1 500,00 € TTC ».

### Documents de vente

- Documents de vente (DOC16) :
  - [DOC115] Devis : états, envoi, réponse du client, devis à un particulier, de dépannage, signé hors de l'établissement, et transformation d'un devis accepté : voir « Devis ».

### E-mails, journal d'audit, téléchargements, fichiers reçus

- E-mails (EAF14) :
  - [EAF28] « Rappeler au client », à la main, sur un devis envoyé sans réponse, à partir du troisième jour qui suit l'envoi et jusqu'à la fin de sa validité, une fois par jour au plus : même lien, qui reste valable ; message modifiable ; nature d'envoi `rappel_devis`, comptée dans les plafonds ; aucun rappel de devis ne part de lui-même.
