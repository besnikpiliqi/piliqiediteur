---
paths:
  - "app/Domain/Paie/**/PieceDePaie*"
  - "app/Domain/Paie/**/RemunerationsSociete*"
  - "app/Filament/Societe/**/Remunerations*"
  - "tests/**/Remunerations*"
  - "database/migrations/*_create_dsn_societe_table.php"
  - "database/migrations/*_create_lignes_paie_mois_table.php"
  - "database/migrations/*_create_pieces_paie_table.php"
  - "database/migrations/*_create_totaux_paie_mois_table.php"
---

# Rémunérations

Paie de la société : pièces de paie déposées, salariés, variables, sans jamais lire le numéro de sécurité sociale ; les règles partagées avec la paie du dossier sont dans commun/paie-du-dossier.

## Boutons qui l’ouvrent

- « Rémunérations » (entrée de menu) : Propriétaire et l’administrateur qui a l’autorisation de la paie, de tous les établissements ou d’une sélection, sur sa portée

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Préparer le ZIP | E21.3, N21.11 | Prépare en arrière-plan le ZIP des pièces de paie d’un salarié nommé. | `exports_personnes` | MIS26 |
| Déposer | N18.1 | Dépose les pièces de paie d’un mois et d’un établissement, avec les montants de chaque salarié et les totaux. | `totaux_paie_mois`, `pieces_paie`, `lignes_paie_mois`, `dsn_societe`, `fichiers_en_controle_societe` | MIS20, MIS21 |
| Noter le dépôt | N18.2 | Note la date du dépôt de la DSN du mois et son compte rendu. | `dsn_societe`, `pieces_paie`, `fichiers_en_controle_societe` | MIS27, MIS29 |
| Préparer de nouveau | N21.11 | Prépare un nouveau ZIP des pièces d’un salarié. | `exports_personnes` | MIS26 |

### Sans effet

- Noter le dépôt de la DSN
- Préparer les pièces d’un salarié
- Télécharger le ZIP
- Déposer les pièces de paie

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| E18.3 | `images-module-1d/images-module-18-E18.3-remunerations-atelier-morel`, `images-module-1d/images-module-26c-E18.3-remunerations-atelier-morel`, `images-module-1d/images-module-18-E18.3-remunerations-correction`, `images-module-1d/images-module-18-E18.3-remunerations-correction-acces`, `images-module-1d/images-module-26c-E18.3-remunerations-correction-acces`, `images-module-1d/images-module-18-E18.3-remunerations-pieces-et-dsn`, `images-module-1d/images-module-26c-E18.3-remunerations-pieces-et-dsn`, `images-module-21/F21.3-E18.3-remunerations-atelier-morel`, `images-module-1d/images-module-21-F21.3-E18.3-remunerations-correction-acces`, `images-module-1d/images-module-21-F21.3-E18.3-remunerations-pieces-et-dsn` | Rémunérations ; Novembre 2027 ; Ce que coûte la paie ; Déclarations sociales ; Pièces de paie de novembre ; DSN de novembre |
| E21.3 | `images-module-1d/images-module-21-E21.3-084-remunerations-administrateur-d-une-selection`, `images-module-1d/images-module-21-E21.3-084-remunerations-pieces-d-un-salarie`, `images-module-1d/images-module-21-E21.3-084-remunerations-pieces-d-un-salarie-fenetre`, `images-module-1c/images-module-21-E21.3-084-remunerations-administrateur-d-une-selection` | Rémunérations ; Vos établissements employeurs ; Pièces d’un salarié ; Ce que coûte la paie ; Déclarations sociales ; Pièces de paie de novembre ; DSN de novembre |
| F1.1 | `images-module-1b/F1.1-menu-espace-client-administrateur` | Rémunérations ; Vos établissements employeurs ; Pièces d’un salarié |
| N18.1 | `images-module-1d/images-module-18-N18.1-societe-deposer-les-pieces-de-paie` | Rémunérations ; Ce que coûte la paie ; Déclarations sociales |
| N18.2 | `images-module-1d/images-module-18-N18.2-societe-noter-le-depot-de-la-dsn` | Rémunérations ; Ce que coûte la paie ; Déclarations sociales |
| N18.4 | `images-module-1c/images-module-22-F21b.1-N18.4-societe-compte-paie-en-lecture-seule-bande` | Échanges ; Fil « Paie » |
| N21.11 | `images-module-1d/images-module-21-N21.11-pieces-d-un-salarie-expire-societe`, `images-module-1d/images-module-21-N21.11-pieces-d-un-salarie-inconnu-societe`, `images-module-1d/images-module-21-N21.11-pieces-d-un-salarie-preparation-societe`, `images-module-1d/images-module-21-N21.11-pieces-d-un-salarie-pret-societe` | Rémunérations ; Ce que coûte la paie ; Déclarations sociales ; Pièces de paie de novembre ; DSN de novembre ; Pièces d’un salarié |

## Boutons qui ouvrent

- « Fils » (N18.4)
- « Demandes » (N18.4)
- « Questions » (N18.4)
- « Vos dépôts » (N18.4)

## Mène à

- `cabinet/paie-et-dsn` : « Ouvrir la paie »

## Tables

- `dsn_societe` : la DSN d'un mois et d'un établissement employeur, son échéance et la note de son dépôt.
- `lignes_paie_mois` : les montants d'un salarié dans un dépôt de paie, repris du journal de paie.
- `pieces_paie` : un fichier de paie d'un mois et d'un établissement employeur : bulletin, journal de paie, fichier de la DSN ou son compte rendu.
- `totaux_paie_mois` : un dépôt des pièces de paie d'un mois pour un établissement employeur, avec ses totaux établis au dépôt et jamais recalculés.

## Lot

- L04, L71

## Fichiers communs

- `commun/isolation`, `commun/isolation-espace-de-la-societe`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/vitesse-et-tables-de-totaux`, `commun/outillage`, `commun/demandes-repetees`, `commun/isolation-cabinets`, `commun/paie-du-dossier`, `commun/organisation`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

### Comptes et équipe

- Comptes et équipe (CEQ16) :
  - [CEQ70] Paie : côté société, elle se lit par le propriétaire et par les comptes à qui il coche l'autorisation de société « Paie » ; côté cabinet, par les rôles du dossier que désigne « Cabinets d'expertise comptable ». Le foyer fiscal d'un dirigeant n'est jamais une donnée de la société et ne se lit jamais depuis une société (voir « Autres missions du cabinet ») (décision de l'éditeur).
    - [CEQ71] Chaque compte qui a l'autorisation « Paie » ne lit la paie (pièces, montants des salariés, totaux, DSN, variables, « À faire » compris) que des établissements employeurs de sa portée, jamais d'un autre établissement de la société (isolation des établissements) (décision de Claude).
