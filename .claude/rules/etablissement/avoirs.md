---
paths:
  - "app/Domain/Facturation/**/*{Avoir,BonDAvoir,ImputationDuCredit,LignesRetirees}*"
  - "app/Filament/App/**/*{Avoir,BonDAvoir,ImputationDuCredit,LignesRetirees}*"
  - "app/Policies/*{Avoir,BonDAvoir,ImputationDuCredit,LignesRetirees}*"
  - "tests/**/*{Avoir,BonDAvoir,ImputationDuCredit,LignesRetirees}*"
  - "database/migrations/*_create_avoirs_table.php"
  - "database/migrations/*_create_lignes_avoir_table.php"
  - "database/migrations/*_create_totaux_avoirs_ouverts_table.php"
---

# Avoirs

Avoirs de l’établissement (route `avoirs`) : retours, avoir d’annulation, crédit d’avoir et bons d’avoir, remboursement noté.

## Boutons qui l’ouvrent

- « Avoirs » (entrée de menu) : Menus de la maquette : propriétaire, administrateur, responsable, vendeur, observateur, propriétaire d’un cabinet (établissement du cabinet). Accès : qui peut vendre dans l’établissement : responsable, vendeur, propriétaire d’office, dans chaque établissement de sa société, administrateur ou observateur seulement avec les autorisations de vente cochées (« Comptes et équipe », `tableau-de-bord…

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Noter le remboursement | E23.8, N6.9 | Note le remboursement du crédit de l’avoir, ou d’un trop-perçu, lié alors au paiement qui l’a fait (IPL43), dans le mode choisi, avec son reçu quand il est noté après l’avoir. | `paiements`, `recus_paiement`, `lignes_recu_paiement`, `sequences_documents`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `totaux_avoirs_ouverts`, `totaux_encaissements_jour`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `totaux_pieces_jour`, `clotures_caisse_personnelles_paiements`, `avoirs`, `totaux_ventes_taux_jour`, `repartitions_encaissements`, `totaux_micro_jour` | `PAI61`, `PAI62`, `PAI63` |
| Émettre l’avoir | E6.10 | Émet l’avoir, impute son crédit sur ce qui reste dû, remet en stock ce qui revient et note le remboursement quand il est choisi. | `avoirs`, `lignes_avoir`, `sequences_documents`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `totaux_avoirs_ouverts`, `paiement_allocations`, `totaux_ventes_jour`, `totaux_ventes_taux_jour`, `totaux_clients_jour`, `totaux_produits_jour`, `totaux_a_encaisser`, `totaux_micro_jour`, `totaux_ventes_union_mois`, `repartitions_encaissements`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `transmissions_pdp`, `mouvements_stock`, `produits`, `totaux_stock_jour`, `paiements`, `totaux_pieces_jour`, `totaux_depots_jour`, `clotures_caisse_personnelles_paiements`, `factures`, `totaux_encaissements_jour`, `liens_paiement`, `periodes_taxe_sejour`, `avoirs_fournisseur`, `lignes_avoir_fournisseur`, `taux_factures_achat`, `contrats_depot`, `totaux_achats_jour` | `PAI59`, `PAI60`, `PAI61` |
| Envoyer par e-mail | E7.7, F7.6 | Envoie l’avoir au client. | `envois_documents` | `EAF25`, `EAF26` |

### Sans effet

- Envoyer
- Télécharger le PDF
- Rembourser

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| C9.1 | `images-module-09/C9.1-avoir-interne-non-transmis` | Avoir AV-MTR-2027-000040 ; Avoir ; Lignes ; Totaux ; Crédit appliqué |
| E23.8 | `images-module-1d/images-module-23-E23.8-rembourser-paiement-en-ligne`, `images-module-1d/images-module-23-E23.8-rembourser-prerempli-depuis-la-facture` | Avoir AV-MTR-2027-000033 ; Avoir ; Lignes ; Totaux ; Crédit appliqué ; Avoir AV-MTR-2027-000041 |
| E26.5 | `images-module-1d/images-module-26-E26.5-liste-avoirs-telephone` | Avoirs |
| E6.10 | `images-module-1d/images-module-06-E6.10-avoir-apercu-de-l-imputation`, `images-module-1d/images-module-06-E6.10-avoir-d-acompte`, `images-module-1d/images-module-06-E6.10-avoir-detaxe`, `images-module-1d/images-module-06-E6.10-avoir-motif-en-liste`, `images-module-1d/images-module-06-E6.10-avoir-refus-deja-credite`, `images-module-1d/images-module-06-E6.10-avoir-refus-ticket-transforme` | Nouvel avoir ; Documents à créditer ; Lignes à créditer |
| E6.4 | `images-module-1d/images-module-06-E6.4-avoirs-colonne-rembourse`, `images-module-1d/images-module-06-E6.4-avoirs-nature`, `images-module-1d/images-module-06-E6.4-fiche-avoir-d-annulation`, `images-module-1d/images-module-06-E6.4-fiche-avoir-rembourser` | Avoirs ; Avoir AV-MTR-2027-000033 ; Avoir ; Lignes ; Totaux ; Crédit appliqué |
| E7.7 | `images-module-1d/images-module-07-E7.7-avoir-envoyer-par-e-mail`, `images-module-1d/images-module-07-E7.7-avoir-prefere-le-papier`, `images-module-1d/images-module-07-E7.7-fiche-avoir-envois`, `images-module-1d/images-module-07-E7.7-fiche-avoir-retractation` | Avoir AV-MTR-2027-000039 ; Avoir ; Lignes ; Totaux ; Crédit appliqué ; Envois |
| E8.4 | `images-module-08/E8.4-fiche-avoir-situation` | Avoir AV-RRN-2027-000007 ; Avoir ; Lignes ; Totaux ; Crédit appliqué |
| F6.12 | `images-module-06/F6.12-avoirs-sans-encadre-propose` | Avoirs |
| F7.6 | `images-module-07/F7.6-fiche-avoir-envoyer-par-e-mail` | Avoir AV-MTR-2027-000039 ; Avoir ; Lignes ; Totaux ; Crédit appliqué |
| N26.20 | `images-module-26/N26.20-avoirs-panneau-etablissement-vue-fontaine-admini`, `images-module-26/N26.20-avoirs-panneau-etablissement-vue-s-haddad-propri` | Avoirs |
| N6.10 | `images-module-06/N6.10-avoirs-etablissement-montreuil-vu-s-haddad-propr` | Avoirs |
| N6.9 | `images-module-06/N6.9-rembourser`, `images-module-06/N6.9-rembourser-especes`, `images-module-06/N6.9-rembourser-refus-montant` | Avoir AV-MTR-2027-000033 ; Avoir ; Lignes ; Totaux ; Crédit appliqué |
| N7.5 | `images-module-07/N7.5-avoirs-vu-observateur-etablissement-c-morel-lect` | Avoirs |

## Boutons qui ouvrent

- « Avoirs » (C9.1) : E6.10 · Nouvel avoir
- « i » (E23.8)
- « Nouvel avoir N » (E26.5) : E6.10 · Nouvel avoir
- « Avoirs 3 410,90 € crédités » (E26.5)
- « Crédit restant 410,90 € 3 avoirs pas encore utilisés » (E26.5)
- « Ce mois-ci 0 0,00 € crédités » (E26.5)
- « Colonnes » (E26.5)
- « Numéro ↕ » (E26.5)
- « Client ↕ » (E26.5)
- « TTC ↕ » (E26.5)
- « Reste à utiliser ↕ » (E26.5)
- « Motif ↕ » (E26.5)
- « Émis par ↕ » (E26.5)
- « Voir AV-MTR-2027-000035 » (E26.5) : E6.4 · Avoir
- « Chercher » (E6.10)
- « Remboursé ↕ » (E6.4)
- « Voir AV-MTR-2027-000033 » (E6.4) : E6.4 · Avoir
- « Voir AV-MTR-2027-000034 » (N26.20) : E6.4 · Avoir

## Mène à

- `etablissement/factures` : « Annuler », « FAC-MTR-2027-000394 », « Fermer », « TK-MTR-2027-007556 », « Télécharger le PDF »
- `etablissement/relances` : « Aperçu », « Voir le message envoyé »

## Tables

- `avoirs` : avoir émis, qui corrige des lignes de factures ou de tickets et donne un crédit au client ; celui du client comptoir est un bon d'avoir.
- `lignes_avoir` : ligne d'un avoir : ce qu'il rend d'une ligne de facture ou de ticket, ou d'un reçu d'acompte.
- `totaux_avoirs_ouverts` : crédit d'avoir qui reste à utiliser, par bon d'avoir et par client, écrit dans la transaction de chaque avoir, utilisation et remboursement.

## Lot

- L23, L39, L97, L24

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/outillage`, `commun/organisation`, `commun/documents-de-vente`, `commun/calcul-des-ventes`, `commun/tva-sur-la-marge`, `commun/ventes-hors-de-france`, `commun/versions-des-regles-fiscales`, `commun/demandes-repetees`, `commun/encaissements`, `commun/journee-de-caisse`, `commun/hebergement`, `commun/chantiers`, `commun/stock`, `commun/lien-de-paiement`, `commun/lecture-seule-et-fermeture`, `commun/facture-electronique`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

### Paiements et avoirs, demandes répétées

- Paiements et avoirs (PAI14) :
  - [PAI58] Retours et remboursements :
    - [PAI59] Un retour donne un avoir, dont le crédit s'impute automatiquement d'abord sur ce qui reste dû des factures qu'il corrige (pour le client comptoir, des tickets qu'il corrige) ; pour le reste, le vendeur coche comment il rend la somme au client : « Avoir » ou « Remboursement », avec son mode.
    - [PAI60] « Avoir » : le crédit s'impute sur les autres factures impayées du client, de la plus ancienne à la plus récente, puis lui reste ; au client comptoir, il devient un bon d'avoir (voir « Crédit d'avoir » et « Bon d'avoir »).
    - [PAI61] « Remboursement » : le vendeur choisit le mode (espèces, carte bancaire, chèque, virement, paiement en ligne) ; PILIQI ne fait aucune opération de banque et ne rembourse rien lui-même : la société rend l'argent à son client hors de PILIQI, PILIQI note le remboursement avec son mode, sa date, son montant et sa référence (numéro du virement, du chèque ou de l'opération), et le comptable le rapproche de la banque.
    - [PAI62] Le remboursement se note dans le geste de l'avoir ou plus tard, depuis le crédit qui reste au client ou un bon d'avoir (« Rembourser »), par un compte autorisé à créer un avoir et à encaisser dans l'établissement ; jamais plus que le crédit qui reste ; sa date, celle où l'argent est rendu, n'est ni avant l'avoir ni après le jour de la saisie (décision de Claude).
    - [PAI63] C'est une opération de la caisse sécurisée, signée et chaînée, liée à son avoir (pour un trop-perçu, au paiement qui l'a fait : décision de Claude, option recommandée), avec son jeton, inscrite au journal d'audit et comptée dans la clôture du jour par mode, à part des encaissements (voir « Caisse et clôtures ») ; en espèces, elle sort de la caisse ouverte de qui la note, dont le relevé la compte à part, et elle est refusée au-delà de 1 000,00 € (code monétaire et financier, L. 112-6, plafond des espèces ci-dessus) (décision de Claude).
    - [PAI64] Un remboursement noté par erreur se corrige par une contre-passation liée, avec son motif, qui rend le crédit au client (décision de Claude).
    - [PAI65] Rétractation d'un particulier (code de la consommation, L. 221-24) et résolution d'une vente pour défaut de conformité (L. 217-16 et L. 217-17) : l'avoir propose « Remboursement » par le mode du paiement d'origine ; « Avoir » ou un autre mode demande la case « Accord exprès du client pour un autre moyen » ; l'« À faire » dit « Remboursez [client] avant le JJ/MM (code de la consommation, L. 221-24). », quatorze jours après la rétractation reçue ou, pour une résolution, après le bien rendu (décision de Claude).
    - [PAI66] Le remboursement de la TVA au voyageur après le visa d'un bordereau de détaxe n'est pas un retour : c'est une opération de caisse à part, signée et chaînée, liée au ticket et au bordereau, comptée à part dans la clôture du jour (étape 3) ; elle porte son jeton de demande répétée et s'inscrit au journal d'audit, comme le visa (voir « Territoires et ventes hors de France », « Détaxe »).
    - [PAI67] Exceptions à cet ordre d'imputation : le crédit d'un avoir de régularisation (procédure exceptionnelle de l'éditeur) s'impute d'abord sur la facture qu'il régularise, puis sur sa facture rectificative, et cette imputation n'est jamais déclarée comme un encaissement ; le crédit de l'avoir d'annulation d'un ticket transformé en facture s'impute en entier sur cette facture, quel que soit son client (voir « Documents de vente »).
    - [PAI91] « Motif », obligatoire : « Retour d'articles », « Erreur de prix », « Geste commercial », « Annulation », « Rétractation », « Défaut de conformité » ou « Autre », qui demande de le préciser ; « Rétractation » et « Défaut de conformité » suivent PAI65 (décision de Claude, option recommandée).
  - [PAI68] Bon d'avoir :
    - [PAI69] Un avoir fait au client comptoir sert de bon d'avoir : son numéro et son code de contrôle (ci-dessous) permettent d'imputer son crédit sur une prochaine vente à la caisse, quel qu'en soit le client, ou sur un ticket du client comptoir resté dû, avec au moins une part payée, qui signe l'imputation et dont la contre-passation la rend au bon (les bons n'y règlent donc jamais seuls tout ce qui reste dû) (décision de Claude, option recommandée).
    - [PAI70] Son crédit ne s'impute jamais sur une autre facture ; plusieurs bons peuvent régler une même vente.
    - [PAI71] L'avoir d'annulation d'un ticket transformé en facture n'est pas un bon d'avoir : son crédit ne s'impute que sur la facture née de la transformation, et le client comptoir n'en garde jamais de solde (décision de Claude).
    - [PAI72] Un bon d'avoir imprime, sous son numéro, un code de contrôle de huit caractères tirés au hasard, et un code-barres qui porte les deux ; son crédit ne s'impute qu'avec le numéro et ce code, ou par la lecture du code-barres ; cinq codes faux de suite sur un même bon le bloquent jusqu'au lendemain, au calendrier de l'établissement, et s'inscrivent au journal des événements ; chaque imputation d'un bon s'inscrit au journal d'audit, avec le compte qui l'a faite (décision de Claude, option recommandée).
