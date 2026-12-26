---
paths:
  - "app/Filament/Cabinet/**/Dossier/Fiche*"
  - "app/Domain/Cabinets/**/FicheDuDossier*"
  - "app/Domain/Cabinets/**/MettreFinAuLien*"
  - "tests/Feature/Cabinets/FicheDuDossier*"
  - "tests/Browser/Cabinet/Fiche*"
---

# Fiche

Fiche du dossier : identité, fiscalité, équipe, lien avec le client, cases et partages, dossier permanent, établissement de facturation et fin du lien ; la page du dossier qui vient de naître, équipe proposée puis validée.

## Boutons qui l’ouvrent

- « Fiche » (onglet du dossier) : L'équipe du dossier (signataire, chef de mission, collaborateur comptable, assistant, consultation) et le propriétaire du cabinet, chacun selon ce que son rôle ouvre ; chez l’expert-comptable déclaré, en lecture seule
- « Fiche du dossier » (onglet du dossier) : Propriétaire du cabinet et équipe du dossier pendant sa mise en place
- « Mettre fin au lien » (page hors menu) : Propriétaire du cabinet seul

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Mettre fin au lien | E3.11, F26.2, F3.15, R13.3 | Met fin au lien, avec la double authentification : le dossier passe « au lien terminé ». | `liens_cabinet`, `dossiers_cabinet`, `relations_dossier`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements`, `exercices`, `demandes_documents`, `questions_dossier`, `questions_pieces`, `fils_messages`, `telechargements_documents`, `honoraires_a_facturer` | CAB68, CAB69, EQC72, CAC88, CPT17 |
| Valider cette équipe | N13.1, R13.3 | Donne les rôles de l’équipe proposée au dossier. | `equipes_dossier` | EQC62 |

### Sans effet

- Reprendre l’équipe de Atelier Morel
- Composer l’équipe
- Quitter ce client

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| E14.4 | `images-module-1d/images-module-14-E14.4-fenetre-quitter-ce-client` | SARL Troc Multimédia ; Fiche du dossier ; IdentitéiIdentité légale, type d’activité et réglages fiscaux communs de la société : ils se lisent dans la société, ave ; Fiscalité ; Déclaration |
| E3.11 | `images-module-03/E3.11-dossier-fiche-fiscalite-reglages-de-la-societe` | SAS Maison Ferrand ; Fiche du dossier ; Identité ; Fiscalité ; Mission et équipe ; Social ; Lien avec le client ; Dossier permanent |
| F26.2 | `images-module-26b/F14.11a-F26.2-fiche-chef-de-mission-atelier-morel`, `images-module-26/F26.2-dossier-fiche-echeance-maison-ferrand`, `images-module-26/F26.2-dossier-fiche-fiscalite-maison-ferrand`, `images-module-26/F26.2-fiche-chef-de-mission-atelier-morel`, `images-module-26b/F26.22-F26.2-fiche-collaboratrice-troc-multimedia` | SAS Atelier Morel ; Fiche du dossier ; IdentitéiIdentité légale et réglages fiscaux communs du client : ils se lisent dans la société par le lien, avec « lu le ; Fiscalité ; Mission et équipe ; Socia… |
| F3.15 | `images-module-03/F3.15-dossier-fiche-echeance-vers-le` | SAS Maison Ferrand ; Fiche du dossier ; Identité ; Fiscalité ; Mission et équipe ; Social ; Lien avec le client ; Dossier permanent |
| N13.1 | `images-module-13/N13.1-dossier-dr-k-apres-acceptation-sa-demande-lien` | EI A. K., professeur de musique ; Le dossier ; Équipe proposée |
| N13.3 | `images-module-13/N13.3-page-0702-maison-ferrand-vue-ib-ines-b`, `images-module-13/N13.3-page-0731-cafe-rivoli-vue-ib-ines-b` | SAS Maison Ferrand ; Le dossier ; Équipe du dossier ; SARL Café Rivoli |
| R13.3 | `images-module-1d/images-module-13-R13.3-dossier-equipe-proposee`, `images-module-1d/images-module-13-R13.3-dossier-equipe-validee`, `images-module-1d/images-module-13-R13.3-mettre-fin-au-lien` | EI A. K., professeur de musique ; Le dossier ; Équipe proposée ; Équipe du dossier ; SAS Lebrun Mobile |
| R16.2 | `images-module-18/F18.2-R16.2-fiche-collaboratrice`, `images-module-26b/F26.22-R16.2-fiche-chef-de-mission` | SARL Troc Multimédia ; Fiche du dossier ; IdentitéiIdentité légale et réglages fiscaux communs du client : ils se lisent dans la société par le lien, avec « lu le ; Fiscalité ; Mission et équipe ; So… |

## Boutons qui ouvrent

- « Mon dossier » (E14.4)
- « Synthèse » (E14.4)
- « Fiche » (E14.4)
- « Pièces » (E14.4)
- « Ventes et achats » (E14.4)
- « Charges » (E14.4)
- « Banque » (E14.4)
- « Écritures » (E14.4)
- « Comptes » (E14.4)
- « TVA » (E14.4)
- « Contrôles » (E14.4)
- « Paie et DSN » (E14.4)
- « Juridique » (E14.4)
- « Conseil et IS » (E14.4)
- « Échanges » (E14.4)
- « i » (E14.4)
- « 7 autorisations accordées à votre cabinet » (E3.11)
- « Mission » (F26.2)

## Mène à

- `cabinet/banque` : « Banque »
- `cabinet/comptes` : « Comptes »
- `cabinet/conseil-et-is` : « Conseil et IS »
- `cabinet/controles` : « Contrôles »
- `cabinet/declaration` : « Déclaration 2035 »
- `cabinet/dossiers` : « Annuler », « Dossiers », « Fermer »
- `cabinet/echanges` : « Échanges »
- `cabinet/ecritures` : « Écritures »
- `cabinet/juridique` : « Juridique »
- `cabinet/membres-et-equipes` : « Composer l’équipe », « Gérer l’équipe », « Reprendre l’équipe de Atelier Morel »
- `cabinet/mission` : « Mission »
- `cabinet/paie-et-dsn` : « Mettre fin au lien », « Paie et DSN »
- `cabinet/pieces` : « Pièces »
- `cabinet/recettes-et-depenses` : « Recettes et dépenses »
- `cabinet/synthese` : « Synthèse »
- `cabinet/ventes-et-achats` : « Ventes et achats »
- `societe/charges` : « Charges »
- `societe/identite` : « Annuler », « Fermer », « Quitter ce client »
- `societe/tva` : « TVA »

## Tables

- Aucune à elle.

## Lot

- L48, L49, L53, L70

## Fichiers communs

- `commun/cabinet-hors-des-etablissements`, `commun/cabinets-et-liens`, `commun/conservation`, `commun/demandes-repetees`, `commun/developpement-et-securite`, `commun/dossiers-du-cabinet`, `commun/ecrans-et-gestes`, `commun/emails-audit-et-fichiers`, `commun/equipe-du-cabinet`, `commun/isolation`, `commun/isolation-cabinets`, `commun/isolation-espace-de-la-societe`, `commun/organisation`, `commun/outillage`, `commun/lecture-seule-et-fermeture`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`

## Règles

Cette partie n’a aucune règle à elle seule : elle suit celles de ses fichiers communs et celles que citent ses boutons.
