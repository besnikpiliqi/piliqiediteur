---
paths:
  - "app/Domain/Facturation/**/*{Clotur,TicketZ,JourneesDeCaisse}*"
  - "app/Domain/CaisseSecurisee/**/*{Clotur,TicketZ,JourneesDeCaisse}*"
  - "app/Filament/App/**/*{Clotur,TicketZ,JourneesDeCaisse}*"
  - "app/Policies/*{Clotur,TicketZ,JourneesDeCaisse}*"
  - "tests/**/*{Clotur,TicketZ,JourneesDeCaisse}*"
  - "app/Console/Commands/*Caisse*"
  - "app/Console/Commands/*Cloture*"
  - "resources/views/clotures/**"
  - "database/migrations/*_create_clotures_caisse_table.php"
  - "database/migrations/*_create_clotures_periodes_table.php"
  - "database/migrations/*_create_lignes_cloture_table.php"
---

# Clôtures de caisse

Clôtures du jour (ticket Z), du mois et de l’exercice (route `clotures`) : « Clôturer la journée », clôture automatique, fiche d’une clôture, grands totaux perpétuels, PDF du ticket Z et des clôtures CLM et CLE, fin d’exercice, clôtures finales à la fermeture. La journée de caisse et la clôture du jour sont dans `commun/journee-de-caisse` ; la date de fin d’exercice se lit dans la table de `societe/parametres-fiscaux`.

## Boutons qui l’ouvrent

- « Clôtures de caisse » (entrée de menu) : Menus de la maquette : propriétaire, administrateur, responsable, observateur, propriétaire d’un cabinet (établissement du cabinet). Accès : selon les autorisations d’établissement cochées (`comptes-et-equipe.md`) ; « Clôturer la journée » selon les autorisations (`caisse-et-clotures.md`, « Clôture du jour »).

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Clôturer la journée | E26.5, E6.7, E8.9, F6.1, F6.12, F6.15, N26.20, N6.10 | Confirmé, produit le ticket Z, ferme les caisses restées ouvertes, abandonne les paniers et les tables en attente et refuse toute vente jusqu’à minuit. | `clotures_caisse`, `lignes_cloture`, `sequences_documents`, `clotures_caisse_personnelles`, `paniers_caisse`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer`, `totaux_pieces_jour`, `factures`, `avoirs`, `paiements` | caisse-et-clotures.md:27, caisse-et-clotures.md:34, caisse-et-clotures.md:38, caisse-et-clotures.md:45, caisse-et-clotures.md:87, comptabilite.md:26 |
| Vérifier la signature | N6.5 | Recalcule l’empreinte et la signature de la clôture et n’écrit que l’alerte d’une rupture. | `alertes_editeur` | caisse-et-clotures.md:64 |

### Sans effet

- Télécharger le PDF

## Tâches

- `clotures_periodes` : clôture d’un mois ou d’un exercice, produite au lendemain de sa dernière clôture du jour (`caisse-et-clotures.md:64`).

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| E26.5 | `images-module-1d/images-module-26-E26.5-liste-clotures-telephone` | Clôtures de caisse |
| E6.7 | `images-module-1d/images-module-06-E6.7-clotures-onglets-et-archives`, `images-module-1d/images-module-06-E6.7-fiche-cloture-contenu`, `images-module-1d/images-module-06-E6.7-fiche-cloture-dimanche-a-zero`, `images-module-1d/images-module-06-E6.7-fiche-cloture-documents-et-ereporting` | Clôtures de caisse ; Clôture Z-MTR-2027-000258 ; Clôture ; Ventes et avoirs ; Encaissements ; Grands totaux ; Clôture Z-MTR-2027-000254 |
| E8.9 | `images-module-1d/images-module-08-E8.9-clotures-hebergement`, `images-module-1d/images-module-08-E8.9-clotures-location`, `images-module-1d/images-module-08-E8.9-clotures-restauration` | Clôtures de caisse |
| E9.4 | `images-module-1d/images-module-09-E9.4-fiche-d-une-cloture` | Clôture Z-MTR-2027-000258 ; Clôture ; Ventes et avoirs ; Encaissements ; Ventes aux particuliers, par catégorie ; Encaissements des prestations de services, par taux ; Grands totaux |
| F23.1 | `images-module-23/F23.1-cloture-du-jour-paiement-en-ligne` | Clôture Z-MTR-2027-000258 ; Clôture ; Ventes et avoirs ; Encaissements ; Paiements en ligne de la journée ; Grands totaux |
| F6.1 | `images-module-06/F6.1-clotures-chaque-jour`, `images-module-06/F6.1-clotures-liste-vide` | Clôtures de caisse |
| F6.12 | `images-module-06/F6.12-clotures-sans-encadre-propose` | Clôtures de caisse |
| F6.15 | `images-module-06/F6.15-cloturer-la-journee-confirmation` | Clôtures de caisse |
| F6.16 | `images-module-06/F6.16-fiche-cloture-numero-sur-six-chiffres` | Clôture Z-MTR-2027-000258 ; Clôture ; Ventes et avoirs ; Encaissements ; Grands totaux |
| F6.9 | `images-module-06/F6.9-fiche-cloture-pour-information` | Clôture Z-MTR-2027-000258 ; Clôture ; Ventes et avoirs ; Encaissements ; Grands totaux |
| N26.20 | `images-module-26/N26.20-clotures-caisse-panneau-etablissement-vue-fontai`, `images-module-26/N26.20-clotures-caisse-panneau-etablissement-vue-s-hadd` | Clôtures de caisse |
| N6.10 | `images-module-06/N6.10-clotures-caisse-etablissement-montreuil-vu-s-had` | Clôtures de caisse |
| N6.5 | `images-module-06/N6.5-clotures-de-l-exercice`, `images-module-06/N6.5-clotures-du-mois`, `images-module-06/N6.5-fiche-d-un-exercice`, `images-module-06/N6.5-fiche-d-un-mois`, `images-module-06/N6.5-fiche-d-un-mois-rupture-trouvee`, `images-module-06/N6.5-fiche-d-un-mois-signature-intacte`, `images-module-06/N6.5-fin-anticipee`, `images-module-06/N6.5-mois-en-cours`, `images-module-06/N6.5-pdf-cloture-mois-ou-exercice-clm-cle` | Clôtures de caisse ; CLE-MTR-2027-000001 ; Clôture ; Totaux de la période ; Grands totaux à la fin de la période ; 10 clôtures du mois comptées ; Empreinte et signature ; CLM-MTR-2027-000009 |
| N6.7 | `images-module-06/N6.7-pdf-ticket-z-journee` | Clôture Z-MTR-2027-000258 ; Clôture ; Ventes et avoirs ; Encaissements ; Grands totaux |

## Boutons qui ouvrent

- « Clôtures 6 Dernière : 02/12/2027 » (E26.5)
- « Ce mois-ci 5 635,63 € 2 journées clôturées » (E26.5)
- « Clôtures automatiques 3 Faites à minuit, sans personne » (E26.5)
- « Colonnes » (E26.5)
- « Numéro ↕ » (E26.5)
- « Journée ↓ » (E26.5)
- « Ventes ↕ » (E26.5)
- « Avoirs ↕ » (E26.5)
- « Total TTC ↕ » (E26.5)
- « Encaissé ↕ » (E26.5)
- « Clôturée par ↕ » (E26.5)
- « Voir Z-MTR-2027-000258 » (E26.5) : E6.7 · Clôture
- « 1 » (E26.5)
- « Clôtures de caisse » (E6.7) : E6.7 · Clôtures de caisse
- « Afficher les 17 autres » (E6.7)
- « Voir Z-VGO-2027-000258 » (E8.9) : E6.7 · Clôture
- « Voir Z-LOR-2027-000258 » (E8.9) : E6.7 · Clôture
- « Voir Z-LYP-2027-000258 » (E8.9) : E6.7 · Clôture
- « Archives » (N26.20) : E6.7 · Clôtures de caisse
- « Clôtures 54 Dernière : 02/12/2027 » (N26.20)
- « Clôtures automatiques 11 Faites à minuit, sans personne » (N26.20)
- « Voir Z-MTR-2027-0258 » (N26.20)
- « Suivant » (N26.20)
- « CLM-MTR-2027-000009 » (N6.5) : N6.5 · Clôture du mois
- « Afficher les 5 autres » (N6.5)

## Mène à

- `etablissement/caisse-securisee` : « Archives »
- `etablissement/e-reporting` : « ER-MTR-2027-0051 »
- `etablissement/factures` : « Télécharger le PDF »

## Tables

- `clotures_caisse` : la clôture d'une journée, le ticket Z, avec ses totaux calculés une seule fois ; leur détail par rubrique, par taux et par mode est dans `lignes_cloture`.
- `clotures_periodes` : la clôture d'un mois ou d'un exercice de l'établissement, somme de ses clôtures du jour ; son détail par rubrique, par taux et par mode est dans `lignes_cloture`.
- `lignes_cloture` : un montant d'une clôture du jour, du mois ou de l'exercice, par rubrique et par taux ou par mode, avec son grand total perpétuel.

## Lot

- L21, L26, L02, L31, L33, L82

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/outillage`, `commun/organisation`, `commun/demandes-repetees`, `commun/documents-de-vente`, `commun/journee-de-caisse`, `commun/ventes-hors-de-france`, `commun/tva-sur-la-marge`, `commun/lien-de-paiement`, `commun/calcul-des-ventes`, `commun/lecture-seule-et-fermeture`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

<!-- RÈGLES -->
caisse-et-clotures.md:49
caisse-et-clotures.md:50
caisse-et-clotures.md:51
caisse-et-clotures.md:52
caisse-et-clotures.md:53
caisse-et-clotures.md:54
caisse-et-clotures.md:55
caisse-et-clotures.md:56
caisse-et-clotures.md:57
caisse-et-clotures.md:58
caisse-et-clotures.md:59
caisse-et-clotures.md:60
caisse-et-clotures.md:61
caisse-et-clotures.md:62
caisse-et-clotures.md:63
caisse-et-clotures.md:64
caisse-et-clotures.md:65
caisse-et-clotures.md:66
caisse-et-clotures.md:67
caisse-et-clotures.md:68
caisse-et-clotures.md:69
caisse-et-clotures.md:70
caisse-et-clotures.md:71
caisse-et-clotures.md:72
caisse-et-clotures.md:73
caisse-et-clotures.md:74
caisse-et-clotures.md:75
caisse-et-clotures.md:76
caisse-et-clotures.md:77
caisse-et-clotures.md:78
caisse-et-clotures.md:79
caisse-et-clotures.md:80
caisse-et-clotures.md:81
caisse-et-clotures.md:82
caisse-et-clotures.md:90
caisse-et-clotures.md:91
caisse-et-clotures.md:92
caisse-et-clotures.md:93
caisse-et-clotures.md:94
caisse-et-clotures.md:95
caisse-et-clotures.md:96
caisse-et-clotures.md:107
caisse-et-clotures.md:108
caisse-et-clotures.md:109
caisse-et-clotures.md:110
