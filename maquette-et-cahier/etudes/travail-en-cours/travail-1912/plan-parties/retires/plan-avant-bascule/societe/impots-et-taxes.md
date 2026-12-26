---
paths:
  - "app/Domain/Comptabilite/**/ImpotsEtTaxes*"
  - "app/Domain/Comptabilite/**/EcheanceFiscale*"
  - "app/Filament/Societe/**/ImpotsEtTaxes*"
  - "tests/**/ImpotsEtTaxes*"
  - "database/migrations/*_create_calendrier_fiscal_table.php"
  - "database/migrations/*_create_echeances_table.php"
  - "database/migrations/*_create_estimations_is_table.php"
---

# Impôts et taxes

Page « Impôts et taxes » : échéances notées par la société ou remises par le cabinet, dépôts notés, quatrième acompte, dernière estimation de l'impôt sur les sociétés remise ; le bloc « Trésorerie, impôts et taxes » est dans commun/tresorerie-et-impots.

## Boutons qui l’ouvrent

- « Impôts et taxes » (entrée de menu) : Propriétaire et administrateur de tous les établissements ; le comptable, cabinet lié ou expert-comptable déclaré, l’ouvre aussi

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Enregistrer le dépôt | N17.10 | Note sur l’échéance le dépôt fait hors de PILIQI, avec son accusé : elle devient « faite ». | `echeances`, `fichiers_en_controle_societe` | comptabilite-cloture-banque-et-tresorerie.md:23, production-comptable-du-cabinet.md:39 |
| Noter l’échéance | E10.5 | Ajoute, avec la double authentification, une échéance suivie par la société, avec son titre, sa date et sa pièce. | `echeances`, `fichiers_en_controle_societe` | comptabilite-cloture-banque-et-tresorerie.md:52 |

### Sans effet

- Noter une échéance
- Noter un dépôt

## Tâches

- `calendrier_fiscal` : les dates limites de chaque millésime, écrites par une migration ou par une commande de l’éditeur. (outillage.md:55, outillage.md:59)
- `estimations_is` : l’estimation que le comptable prépare et enregistre à « Conseil et IS » (cabinet/conseil-et-is). (missions-du-cabinet.md:43, missions-du-cabinet.md:45)

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| E10.5 | `images-module-1d/images-module-10-E10.5-impots-et-taxes`, `images-module-1d/images-module-10-E10.5-impots-et-taxes-cabinet`, `images-module-1d/images-module-10-E10.5-noter-une-echeance` | Impôts et taxes ; Échéances fiscales |
| F10.12 | `images-module-1d/images-module-10-F10.12-impots-et-taxes-quatrieme-acompte` | Impôts et taxes ; Impôt sur les sociétés 2027 ; Échéances fiscales |
| F17.20 | `images-module-1d/images-module-17-F17.20-083-impots-et-taxes-troc-multimedia`, `images-module-18/F18.8-F17.20-083-impots-et-taxes`, `images-module-1d/images-module-18-F18.8-F17.20-083-impots-et-taxes-troc-multimedia` | Impôts et taxes ; Impôt sur les sociétés 2027 ; Échéances fiscales |
| N17.10 | `images-module-1d/images-module-17-N17.10-impots-et-taxes-depot-note`, `images-module-1d/images-module-17-N17.10-impots-et-taxes-noter-un-depot-proprietaire`, `images-module-1d/images-module-17-N17.10-noter-un-depot-fenetre-proprietaire` | Impôts et taxes ; Impôt sur les sociétés 2027 ; Échéances fiscales |

## Boutons qui ouvrent


## Mène à


## Tables

- `calendrier_fiscal` : les dates limites de chaque déclaration, par millésime : la règle légale, la date publiée, sa source et sa date de lecture.
- `echeances` : les échéances fiscales et juridiques de la société, à faire, faites ou sans objet, avec le dépôt noté et son accusé.
- `estimations_is` : l'estimation de l'impôt sur les sociétés et de ses acomptes que le comptable de la société prépare et enregistre pour un exercice.

## Lot

- L77, L68

## Fichiers communs

- `commun/isolation`, `commun/isolation-espace-de-la-societe`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/vitesse-et-tables-de-totaux`, `commun/outillage`, `commun/demandes-repetees`, `commun/isolation-cabinets`, `commun/versions-des-regles-fiscales`, `commun/tresorerie-et-impots`, `commun/organisation`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

<!-- RÈGLES -->
