---
paths:
  - "app/Filament/Cabinet/Pages/Echeancier*"
  - "app/Domain/Production/**/Echeance*"
  - "tests/Feature/Production/Echeance*"
  - "tests/Browser/Cabinet/Echeancier*"
  - "database/migrations/*_create_transmissions_edi_table.php"
---

# Échéancier

Échéances fiscales et juridiques de chaque dossier, déclarations complémentaires détectées, leurs états (à faire, faite, sans objet) et leur passage dans l'« À faire » ; la société lit les siennes dans « Impôts et taxes ».

## Boutons qui l’ouvrent

- « Échéancier » (entrée de menu) : Tout compte du cabinet : le propriétaire et chaque membre, selon ses rôles ; chacun pour les dossiers où il a un rôle ; l’expert-comptable déclaré et ses membres, pour le seul dossier de leur société

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Enregistrer le dépôt | R17.5 | Note sur l’échéance le dépôt fait hors de PILIQI, avec son accusé : elle devient « faite ». | `echeances`, `fichiers_en_controle_societe` | CCB52, PRO39 |
| Noter l’échéance | R17.5 | Ajoute une échéance de la société que le comptable suit, avec son titre, sa date, son montant s’il est connu et sa pièce. | `echeances`, `fichiers_en_controle_societe` | CCB52 |

### Sans effet

- Donner mon accord
- Poser une question
- Indiquer mon crédit de TVA
- Noter une échéance
- Noter le dépôt

## Tâches

- `transmissions_edi` : écrite par la télétransmission de la CA3 (« Télétransmettre », onglet « TVA ») et par les retours du partenaire EDI.

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| E3.13 | `images-module-03/E3.13-echeancier-sans-jour-de-depot` | Échéancier ; Décembre 2027 ; Janvier 2028 ; Mai 2028 ; Juin 2028 |
| F3.15 | `images-module-03/F3.15-echeancier-vers-le` | Échéancier ; Décembre 2027 ; Janvier 2028 ; Mai 2028 ; Juin 2028 |
| R17.5 | `images-module-26b/F26.22-R17.5-echeancier-chef-de-mission`, `images-module-17/R17.5-echeancier-chef-de-mission`, `images-module-17/R17.5-echeancier-dates-2028-a-confirmer`, `images-module-17/R17.5-echeancier-etats-et-natures`, `images-module-17/R17.5-echeancier-gestionnaire-de-paie`, `images-module-17/R17.5-echeancier-juriste`, `images-module-1d/images-module-17-R17.5-echeancier-noter-un-depot`, `images-module-1d/images-module-17-R17.5-echeancier-noter-une-echeance` | Échéancier ; Mes échéances |

## Boutons qui ouvrent

- « Toutes 53 » (E3.13)
- « Social 6 » (E3.13)
- « Fiscal 37 » (E3.13)
- « Juridique 6 » (E3.13)
- « Local 1 » (E3.13)
- « Ventes 3 » (E3.13)
- « Toutes 52 » (F3.15)
- « Fiscal 36 » (F3.15)
- « Toutes 10 » (R17.5)
- « Fiscal 10 » (R17.5)
- « Vingt jours précédents » (R17.5) : R17.5 · Échéancier · chef de mission
- « Vingt jours suivants » (R17.5) : R17.5 · Échéancier · chef de mission
- « Social 8 » (R17.5)
- « Noter le dépôt », sur une échéance à faire (R17.5) : la fenêtre « Noter un dépôt »
- « Noter une échéance » (R17.5) : la fenêtre « Noter une échéance »
- « Juridique 3 » (R17.5)

## Mène à

- `cabinet/controles` : « Ouvrir le dossier »
- `cabinet/declaration` : « Ouvrir le dossier »
- `cabinet/echanges` : « Ouvrir le dossier »
- `cabinet/fiche` : « Ouvrir le dossier »
- `cabinet/juridique` : « Ouvrir le dossier »
- `cabinet/paie-et-dsn` : « Ouvrir le dossier »
- `cabinet/synthese` : « Ouvrir le dossier »
- `societe/tva` : « Ouvrir le dossier »

## Tables

- `transmissions_edi` : chaque télétransmission d'une déclaration de TVA d'un client par le partenaire EDI, au titre du mandat du signataire, et son compte rendu, accusé ou rejet ; la déclaration est une ligne de la société.

## Lot

- L60, L66, L69, L77

## Fichiers communs

- `commun/a-faire`, `commun/cabinet-hors-des-etablissements`, `commun/cabinets-et-liens`, `commun/conservation`, `commun/developpement-et-securite`, `commun/dossiers-du-cabinet`, `commun/ecrans-et-gestes`, `commun/emails-audit-et-fichiers`, `commun/equipe-du-cabinet`, `commun/isolation`, `commun/isolation-cabinets`, `commun/organisation`, `commun/outillage`, `commun/versions-des-regles-fiscales`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`

## Règles

### Production comptable du cabinet

- [PRO31] Échéances de la société (décision de Claude) : chaque société a ses échéances fiscales et juridiques, lignes de la société, nées à la création de chaque exercice d'après ses régimes, avec ou sans comptable, et datées par le calendrier fiscal, référentiel du site par millésime (voir « Outillage », « Référentiels du site »), jamais par une date écrite dans le code ; tant que le calendrier de l'année n'est pas publié, l'échéance dit « date légale : JJ/MM/AAAA, à confirmer au calendrier fiscal [année] » ; la CA3 garde sa règle (voir « Déclaration de TVA », « Échéance »). La déclaration du guichet unique (OSS) d'un client inscrit est une échéance de la société, au dernier jour du mois qui suit chaque trimestre, « faite » à son dépôt noté (voir « Guichet unique OSS ») (décision de Claude, option recommandée).
  - [PRO32] Chacune est « à faire », « faite » (liée à la déclaration acceptée ou notée, au dépôt noté ou, pour un impôt payé sans déclaration, au paiement noté de même, avec sa date et sa pièce) ou « sans objet », dite par la même fenêtre, avec un motif ; elle ne porte un montant que d'une déclaration préparée ou notée, d'une estimation enregistrée de l'impôt sur les sociétés (ses acomptes et son solde), ou saisi par qui l'ajoute : PILIQI n'estime pas la cotisation foncière des entreprises.
  - [PRO33] Passée sans dépôt, elle entre dans l'« À faire » du comptable (dans le cabinet lié, du chef de mission du dossier, et sans lui du signataire ; voir « Vendeurs et tableau de bord ») et, sans comptable, du propriétaire ; la société les lit toutes dans « Impôts et taxes », avec ou sans comptable (décision de Claude).
  - [PRO34] Règles légales : liasse et déclaration de résultat de l'impôt sur les sociétés dans les trois mois de la clôture, le deuxième jour ouvré qui suit le 1er mai pour une clôture au 31 décembre (CGI, art. 223) ; déclarations de résultats des bénéfices industriels et commerciaux et des bénéfices non commerciaux, le deuxième jour ouvré qui suit le 1er mai, la date retenue étant celle du calendrier publié (art. 175) ; acomptes de l'impôt sur les sociétés les 15 mars, 15 juin, 15 septembre et 15 décembre, relevé de solde le 15 du quatrième mois qui suit la clôture, le 15 mai pour une clôture au 31 décembre ou sans clôture dans l'année (art. 1668) ; approbation et dépôt des comptes (voir « Comptabilité de la société : clôture, banque et trésorerie », « Comptes annuels ») ; le délai de plus que l'administration accorde aux téléprocédures et le report d'une date qui tombe un samedi, un dimanche ou un jour férié se lisent au calendrier publié (mai 2027 : liasse au 04/05/2027, 19/05/2027 en téléprocédure ; relevé de solde au 18/05/2027) (source relue le 19/12/2026 : impots.gouv.fr, « Résultat imposable (IR ou IS) », dates de dépôt des BIC, des BNC et de l'IS, relevé de solde 2572, page modifiée le 23/04/2025 ; le cas sans clôture dans l'année : CGI, art. 1668, non relu sur Légifrance).
