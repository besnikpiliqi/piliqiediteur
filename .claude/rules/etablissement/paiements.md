---
paths:
  - "app/Domain/Facturation/**/*{Paiement,ContrePass,Recu,PartDeReglement,EncaisserEnPlusieursModes}*"
  - "app/Filament/App/**/*{Paiement,ContrePass,Recu,PartDeReglement,EncaisserEnPlusieursModes}*"
  - "app/Policies/*{Paiement,ContrePass,Recu,PartDeReglement,EncaisserEnPlusieursModes}*"
  - "tests/**/*{Paiement,ContrePass,Recu,PartDeReglement,EncaisserEnPlusieursModes}*"
  - "database/migrations/*_create_lignes_recu_paiement_table.php"
  - "database/migrations/*_create_paiement_allocations_table.php"
  - "database/migrations/*_create_paiements_table.php"
  - "database/migrations/*_create_recus_paiement_table.php"
  - "database/migrations/*_create_totaux_a_encaisser_table.php"
  - "database/migrations/*_create_totaux_encaissements_jour_table.php"
---

# Paiements

Paiements de l’établissement (route `paiements`) : liste et fiche d’un paiement, « Nouveau paiement » (mode « Paiement en ligne » compris), reçus, contre-passations, paiements notés hors de la caisse. Les modes de règlement, les plafonds des espèces, l’acompte et le crédit d’avoir sont dans `commun/encaissements`.

## Boutons qui l’ouvrent

- « Paiements » (entrée de menu) : Menus de la maquette : propriétaire, administrateur, responsable, vendeur, observateur, propriétaire d’un cabinet (établissement du cabinet). Accès : selon les autorisations d’établissement cochées (« Comptes et équipe ») ; encaisser : un compte autorisé à vendre (« Paiements et avoirs, demandes répétées », « Qui encaisse »).

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Envoyer | E6.11 | Envoie au client le lien de paiement de la facture. | `envois_documents`, `liens_paiement` | `PAI16`, `IPL34` |
| Créer | E6.11, F6.6, N6.8 | Enregistre le paiement et son imputation sur les factures du client, avec son reçu. | `paiements`, `paiement_allocations`, `recus_paiement`, `lignes_recu_paiement`, `sequences_documents`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `totaux_encaissements_jour`, `totaux_a_encaisser`, `repartitions_encaissements`, `totaux_micro_jour`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `liens_paiement`, `totaux_pieces_jour`, `clotures_caisse_personnelles_paiements`, `factures`, `totaux_ventes_taux_jour`, `chantiers` | `PAI19`, `PAI21` |
| Contre-passer | E6.3, E6.5, N6.5 | Enregistre le paiement opposé, avec son motif, et remet dû ce qu’il réglait. | `paiements`, `paiement_allocations`, `recus_paiement`, `lignes_recu_paiement`, `sequences_documents`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `totaux_encaissements_jour`, `totaux_a_encaisser`, `repartitions_encaissements`, `totaux_micro_jour`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `liens_paiement`, `totaux_avoirs_ouverts`, `totaux_pieces_jour`, `clotures_caisse_personnelles_paiements`, `factures`, `totaux_ventes_taux_jour`, `chantiers`, `avoirs` | `PAI53`, `PAI54`, `PAI55` |
| Encaisser l’acompte | N6.8 | Enregistre l’acompte du devis, avec sa facture d’acompte pour un professionnel ou son reçu d’acompte pour un particulier. | `paiements`, `paiement_allocations`, `recus_paiement`, `lignes_recu_paiement`, `sequences_documents`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `totaux_encaissements_jour`, `totaux_a_encaisser`, `repartitions_encaissements`, `totaux_micro_jour`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `liens_paiement`, `factures`, `lignes_facture`, `totaux_pieces_jour`, `clotures_caisse_personnelles_paiements`, `totaux_ventes_taux_jour`, `transmissions_pdp` | `DOC110`, `PAI48` |

### Sans effet

- Encaisser un acompte
- Copier le lien
- Envoyer par e-mail
- Télécharger le reçu (PDF)
- Créer le devis

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| E26.5 | `images-module-1d/images-module-26-E26.5-liste-paiements-telephone` | Paiements |
| E6.11 | `images-module-1d/images-module-06-E6.11-paiement-aucun-document-du`, `images-module-1d/images-module-06-E6.11-paiement-en-ligne-choisi`, `images-module-1d/images-module-06-E6.11-paiement-en-ligne-envoyer-par-e-mail`, `images-module-1d/images-module-06-E6.11-paiement-en-ligne-lien-et-qr-code`, `images-module-1d/images-module-06-E6.11-paiement-en-ligne-paye`, `images-module-1d/images-module-06-E6.11-paiement-en-ligne-sans-compte-stripe`, `images-module-1d/images-module-06-E6.11-paiement-lecture-seule`, `images-module-1d/images-module-06-E6.11-paiement-refus-especes`, `images-module-1d/images-module-06-E6.11-paiement-titres-restaurant-et-bulle` | Nouveau paiement ; Paiement ; Imputation ; Facture à payer en ligne |
| E6.3 | `images-module-1d/images-module-06-E6.3-contre-passer-motif` | Paiement du 03/12/2027 ; Paiement ; Documents réglés |
| E6.5 | `images-module-1d/images-module-06-E6.5-fiche-paiement-recu`, `images-module-1d/images-module-06-E6.5-paiements-encaisser-un-acompte`, `images-module-1d/images-module-06-E6.5-paiements-modes-et-cloture`, `images-module-1d/images-module-06-E6.5-paiements-motif-de-la-contre-passation` | Paiement du 27/11/2027 ; Paiement ; Documents réglés ; Paiements |
| F23.1 | `images-module-23/F23.1-paiements-liste-filtre-paiement-en-ligne` | Paiements |
| F6.12 | `images-module-06/F6.12-paiements-sans-encadre-propose` | Paiements |
| F6.6 | `images-module-06/F6.6-paiement-tous-les-clients` | Nouveau paiement ; Paiement ; Imputation |
| N26.20 | `images-module-26/N26.20-paiements-panneau-etablissement-vue-fontaine-adm`, `images-module-26/N26.20-paiements-panneau-etablissement-vue-s-haddad-pro` | Paiements |
| N6.10 | `images-module-06/N6.10-paiements-etablissement-montreuil-vu-s-haddad-pr` | Paiements |
| N6.5 | `images-module-06/N6.5-pdf-recu-paiement-serie-rp` | Paiement du 27/11/2027 ; Paiement ; Documents réglés |
| N6.8 | `images-module-06/N6.8-acompte-depasse-le-devis`, `images-module-06/N6.8-acompte-devis-expire`, `images-module-06/N6.8-acompte-particulier`, `images-module-06/N6.8-acompte-professionnel`, `images-module-06/N6.8-acompte-refus-especes`, `images-module-06/N6.8-acompte-sans-devis` | Nouveau paiement ; Paiement ; Imputation |

## Boutons qui ouvrent

- « Nouveau paiement N » (E26.5) : E6.11 · Nouveau paiement
- « Paiements 864 98 737,09 € reçus » (E26.5)
- « Aujourd’hui 59,70 € 2 paiements » (E26.5)
- « Espèces 27 691,78 € 225 paiements » (E26.5)
- « Contre-passations 0 Aucune correction » (E26.5)
- « Colonnes » (E26.5)
- « Reçu le ↓ » (E26.5)
- « Client ↕ » (E26.5)
- « Mode ↕ » (E26.5)
- « Montant ↕ » (E26.5)
- « Référence ↕ » (E26.5)
- « Enregistré par ↕ » (E26.5)
- « Voir le paiement du 03/12/2027 » (E26.5) : E6.5 · Paiement
- « 1 » (E26.5)
- « Suivant » (E26.5)
- « Paiements » (E6.11) : E6.5 · Paiements
- « Montrer le lien et le QR code » (E6.11) : E6.11 · Nouveau paiement · lien de paiement et son QR code
- « Paiements 6 392,40 € reçus » (E6.5)
- « Espèces 0,00 € Aucun paiement » (E6.5)
- « Clôture ↕ » (E6.5)
- « Paiements 8 392,40 € reçus » (F23.1)
- « Aujourd’hui − 117,36 € 3 paiements » (F23.1)
- « Contre-passations 1 1 correction » (F23.1)
- « Paiements 8 432,20 € reçus » (F6.12)

## Mène à

- `commun/aide-du-logiciel` : « En savoir plus » (la date d’un paiement reçu, nouvel onglet)
- `etablissement/devis` : « Créer le devis »
- `etablissement/factures` : « FAC-MTR-2027-000394 », « TK-MTR-2027-008192 », « Voir la facture »

## Tables

- `lignes_recu_paiement` : ligne imprimée d'un reçu : une facture réglée, avec ce qui en restait dû ce jour-là, ou, sur un reçu d'acompte, une part par nature, taux et régime avec sa TVA.
- `paiement_allocations` : part d'un paiement ou d'un crédit d'avoir imputée sur une facture ou un ticket ; ce qui s'annule s'écrit par une ligne opposée.
- `paiements` : chaque somme reçue ou rendue par l'établissement, signée et chaînée : encaissement, remboursement noté, remboursement d'une détaxe, dépôt de garantie reçu, rendu ou gardé en indemnité, paiement d'un rachat, règlement d'un déposant ; une erreur se corrige par une contre-passation, ligne opposée liée à la première.
- `recus_paiement` : reçu numéroté remis au client pour un paiement, une contre-passation, un remboursement, un acompte ou une indemnité gardée sur un dépôt ; un reçu d'acompte suit aussi ce qui reste à imputer sur la facture finale, et ce qui y redevient dû après un impayé.
- `totaux_a_encaisser` : total des factures, et des acomptes redevenus dus sur leur reçu, à encaisser d'un établissement, par vendeur, jour d'échéance et nature, tenu dans la transaction de chaque émission, paiement, contre-passation et imputation, et recompté chaque nuit ; le retard se calcule à la lecture.
- `totaux_encaissements_jour` : encaissements d'un établissement par jour, vendeur et mode, chaque sorte à part, tenus dans la transaction de chaque paiement, contre-passation, imputation d'un crédit, remboursement noté et geste d'un dépôt, et recomptés chaque nuit.

## Lot

- L22, L82

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/outillage`, `commun/organisation`, `commun/demandes-repetees`, `commun/documents-de-vente`, `commun/versions-des-regles-fiscales`, `commun/encaissements`, `commun/journee-de-caisse`, `commun/lien-de-paiement`, `commun/calcul-des-ventes`, `commun/a-faire`, `commun/lecture-seule-et-fermeture`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

### Paiements et avoirs, demandes répétées

- Paiements et avoirs (PAI14) :
  - [PAI52] Correction d'un paiement :
    - [PAI53] Un paiement erroné se corrige par une contre-passation (paiement opposé, lié à l'original et signé), puis par le bon paiement. Sur un reçu d'acompte, elle retire d'abord ce qui n'est pas encore déduit d'une facture ; la part déjà déduite redevient due sur ce reçu : la facture ne change pas, la fiche du client et « À encaisser » montrent cette part, à échéance du jour de la contre-passation, et un nouveau paiement sur ce reçu, au plus de ce qui y reste dû, la règle (acompte de 300 € par chèque, déduit de la facture finale, puis chèque impayé : 300 € dus sur le reçu) ; aucun crédit d'avoir ne s'y impute et aucune relance n'en part d'office (part déjà déduite : décision de l'éditeur).
    - [PAI54] À la contre-passation, le crédit d'avoir disponible du client s'impute aussitôt sur ce qui reste dû, dans le même ordre qu'à l'émission d'un avoir, dans la même transaction signée.
    - [PAI55] Une contre-passation saisie par un compte porte un motif, choisi dans une liste : « Chèque impayé », « Paiement par carte contesté », « Virement rejeté », « Erreur de saisie » ou « Autre », qui exige un texte ; le motif fait partie de son contenu, s'imprime sur son reçu de paiement et s'inscrit au journal d'audit. Celle d'un paiement en ligne, faite par PILIQI, ou à la main pour un compte débranché chez Stripe, avec le seul motif « Paiement en ligne contesté », garde sa règle (voir « Paiement en ligne ») (décision de Claude, option recommandée).
    - [PAI56] Sa date est celle du rejet, ou, pour une erreur de saisie, celle du paiement corrigé : jamais avant la date de réception du paiement qu'elle corrige, ni après le jour de sa saisie ; elle fixe la déclaration où la TVA déjà comptée se corrige (BOI-TVA-BASE-20-20, § 40) (décision de Claude).
    - [PAI57] Les frais d'un rejet ne se retiennent sur aucun paiement : l'établissement qui veut les faire payer au client les facture par une vente ordinaire (décision de Claude).

### Lois à relire avant leur lot · [LOI72] L22 · Paiements et crédit

- [LOI74] **S023** (source non officielle) · Code monétaire et financier, L. 112-6 et D. 112-3 (Légifrance), et règlement (UE) 2024/1624, art. 80 (EUR-Lex) : plafonds de 1 000 € et de 10 000 € des espèces ; plafond de l'Union de 10 000 € au 10/07/2027, chaque État gardant un plafond plus bas ; identification dès 3 000 € par les négociants en métaux et pierres précieux, à confronter au livre de police, qui ne garde aucune copie de la pièce. Règles : « Paiements et avoirs, demandes répétées », « Une vente dont le TTC dépasse » ; « Livre de police et objets d'occasion », « Un achat de métaux, au poids ». Aussi L24 et L42.
- [LOI75] **S025** · Code de la consommation, L. 214-1 à L. 214-4 : le paiement d'un particulier reçu avant tout devis, sans accord écrit, est-il des arrhes, et son reçu peut-il dire « acomptes » ? Règles : « Paiements et avoirs, demandes répétées », « Paiement reçu avant tout document » ; « Documents de vente », « Tout versement d'avance d'un particulier ». Aussi L25.

### Caisse et clôtures

- [CAC119] Paiement noté hors de la caisse (décision de Claude, option recommandée) : un paiement de facture noté depuis sa fiche ou depuis un rapprochement bancaire, et non à la caisse (virement, chèque reçu par courrier, acompte reçu à distance), n'entre dans aucune caisse personnelle, comme un paiement en ligne : seulement dans la clôture du jour de sa saisie, ou dans la suivante s'il est saisi après la clôture de ce jour (voir « Contenu d'une clôture »), sous son mode ; la page des relevés le montre à part, « Hors des caisses », par journée, pour que les relevés et l'« Encaissé » de la clôture se recoupent. Un paiement en espèces, d'où qu'il se note (caisse, fiche d'un document, « Nouveau paiement »), entre dans le relevé de la caisse personnelle de qui le note dans cet établissement ; quand elle n'est pas ouverte, ce geste l'ouvre, comme une vente, un rachat, un remboursement ou un règlement de déposant en espèces et un dépôt de garantie ; seuls les autres modes notés depuis une fiche ou un rapprochement vont dans « Hors des caisses » (décision de Claude, option recommandée). Dans un établissement d'un cabinet d'expertise comptable, qui n'a pas de caisse, un paiement ou un remboursement en espèces se note depuis la fiche de son document, au nom de qui le note, sous ses plafonds, et va dans « Hors des caisses » de la clôture du jour (voir « Cabinets d'expertise comptable », « Ce que voit un cabinet ») (décision de Claude, option recommandée).
