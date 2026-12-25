---
paths:
  - "app/Filament/Cabinet/**/Dossier/Comptes*"
  - "app/Domain/Production/**/Edition*"
  - "app/Domain/Production/**/BalanceAgee*"
  - "app/Domain/Production/**/Tiers*"
  - "tests/Feature/Production/Comptes*"
  - "tests/Browser/Cabinet/Comptes*"
---

# Comptes

Comptes du dossier, dans la comptabilité de la société : grand livre, balance, clients et fournisseurs, lettrage, balance âgée et éditions.

## Boutons qui l’ouvrent

- « Comptes » (onglet du dossier) : L'équipe du dossier (signataire, chef de mission, collaborateur comptable, assistant, consultation) et le propriétaire du cabinet, chacun selon ce que son rôle ouvre ; chez l’expert-comptable déclaré, le comptable et ses membres, chacun selon son rôle

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Lettrer | N16.3, R16.6 | Lettre les lignes cochées d’un même compte et d’un même auxiliaire. | `lettrages`, `lignes_lettrage`, `lignes_a_lettrer` | CCB43 |
| Envoyer la question à la société | N16.3 | Pose à la société la question du dossier, qui lui demande de relancer. | `questions_dossier` | ECH17, ECH19 |
| Délettrer | N16.3 | Annule le lettrage par une nouvelle ligne, l’historique restant entier. | `lettrages`, `lignes_a_lettrer` | CCB43 |

### Sans effet

- Demander à la société de relancer
- Proposer
- Télécharger le PDF

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| N13.4 | `images-module-13/N13.4-comptabilite-tenue-par-le-cabinet-comptes` | SAS Lebrun Mobile ; Comptes ; Balance générale au 03/12/2027 |
| N16.3 | `images-module-16/N16.3-balance-agee-et-relance`, `images-module-16/N16.3-lettrage-partiel`, `images-module-16/N16.3-lettrage-total` | SAS Atelier Morel ; Balance âgée du compte 411000 Clients au 03/12/2027 ; Compte de tiers ; Lignes non lettrées ; Propositions de PILIQI ; Lignes lettréesiPILIQI lettre de lui-même une facture et les… |
| N16.5 | `images-module-16/N16.5-edition-livre-journal`, `images-module-16/N16.5-editions-du-dossier`, `images-module-16/N16.5-fenetre-edition-balance-agee-meme-modele-que-cel`, `images-module-16/N16.5-fenetre-edition-balance-agee-meme-modele-que-cel-apres`, `images-module-16/N16.5-fenetre-edition-balance-meme-modele-que-celle-li`, `images-module-16/N16.5-fenetre-edition-balance-meme-modele-que-celle-li-apres`, `images-module-16/N16.5-fenetre-edition-centralisateur-mensuel-meme-mode`, `images-module-16/N16.5-fenetre-edition-centralisateur-mensuel-meme-mode-apres`, `images-module-16/N16.5-fenetre-edition-grand-livre-meme-modele-que-cell`, `images-module-16/N16.5-fenetre-edition-grand-livre-meme-modele-que-cell-apres`, `images-module-16/N16.5-fichier-pdf-livre-journal-novembre-telechargemen` | SAS Atelier Morel ; Éditions du dossier ; Dernières éditions |
| R16.6 | `images-module-16/R16.6-comptes-balance`, `images-module-16/R16.6-comptes-clients`, `images-module-16/R16.6-comptes-fournisseurs`, `images-module-16/R16.6-comptes-grand-livre`, `images-module-16/R16.6-comptes-grand-livre-sans-mouvement` | SAS Atelier Morel ; Balance générale du 01/01/2027 au 03/12/2027 ; Totaux de la balance (tous les comptes) ; Balance âgée des clients au 03/12/2027 ; Balance âgée des fournisseurs au 03/12/2027 ; Gra… |

## Boutons qui ouvrent

- « Synthèse » (N13.4)
- « Fiche » (N13.4)
- « Pièces » (N13.4)
- « Comptes » (N13.4)
- « Conseil et IS » (N13.4)
- « Mission » (N13.4)
- « Échanges » (N13.4)
- « Balance » (N13.4)
- « Grand livre » (N13.4)
- « Clients » (N13.4)
- « Fournisseurs » (N13.4)
- « 401000 » (N13.4)
- « Lettrage » (N16.3) : N16.3 · Lettrage · lettrage partiel
- « Éditions » (N16.3) : N16.5 · Éditions du dossier
- « i » (N16.3)
- « PDF » (N16.5) : N16.5 · Éditions · livre-journal de novembre
- « Tableur » (N16.5) : N16.5 · Éditions · livre-journal de novembre

## Mène à

- `cabinet/banque` : « Banque »
- `cabinet/conseil-et-is` : « Conseil et IS »
- `cabinet/controles` : « Contrôles »
- `cabinet/dossiers` : « Dossiers »
- `cabinet/echanges` : « Envoyer la question à la société », « Échanges »
- `cabinet/ecritures` : « Écritures »
- `cabinet/fiche` : « Fiche »
- `cabinet/mission` : « Mission »
- `cabinet/pieces` : « Pièces »
- `cabinet/synthese` : « Synthèse »
- `cabinet/ventes-et-achats` : « Ventes et achats »
- `societe/charges` : « Charges »
- `societe/tva` : « TVA »

## Tables

- Aucune à elle.

## Lot

- L54, L58, L59

## Fichiers communs

- `commun/banque-et-rapprochement`, `commun/cabinet-hors-des-etablissements`, `commun/cabinets-et-liens`, `commun/comptabilite-du-dossier`, `commun/conservation`, `commun/demandes-repetees`, `commun/developpement-et-securite`, `commun/dossiers-du-cabinet`, `commun/ecrans-et-gestes`, `commun/ecritures-comptables`, `commun/emails-audit-et-fichiers`, `commun/equipe-du-cabinet`, `commun/isolation`, `commun/isolation-cabinets`, `commun/organisation`, `commun/outillage`, `commun/plan-de-comptes-et-editions`, `commun/versions-des-regles-fiscales`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`

## Règles

### Lois à relire avant leur lot · [LOI148] L54 · Plan comptable, tiers et journaux (M02)

- [LOI150] **S082** · Règlement ANC n° 2014-03 (plan comptable général) à jour (anc.gouv.fr, Légifrance) : chaque article cité, dont 1011-2, 1011-5, 1021-1, 1021-2, 1031-1 à 1031-4, 1032-1, 1032-2, 1213, 1214-46, 1214-47, 1221-60, 1222-70, et 811-7, à la forme de l'ancienne numérotation. Règles : « Comptabilité de la société », « Chaque mois de l'exercice se fige » et « Pièce et validation d'une écriture saisie » ; « Production comptable du cabinet », « Ses mois sont ceux de la société ». Aussi le lot de la comptabilité de la société, pour chaque « PCG, art. » de « Comptabilité de la société » et de « Comptabilité de la société : clôture, banque et trésorerie ».
