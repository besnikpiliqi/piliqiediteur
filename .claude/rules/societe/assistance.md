---
paths:
  - "app/Domain/Editeur/**/DemandeDAssistance*"
  - "app/Domain/Editeur/**/FermetureOuverture*"
  - "app/Filament/Societe/**/AssistanceDePiliqi*"
  - "tests/**/AssistanceDePiliqi*"
---

# Assistance de PILIQI

Ouvertures de l'espace par l'éditeur vues par la société (assistance demandée, incident, réquisition), leurs pages lues et leur fermeture par le propriétaire ; les règles des ouvertures sont dans commun/ouvertures-de-l-editeur et leurs tables à editeur/ouvertures.

## Boutons qui l’ouvrent

- « Assistance de PILIQI » (entrée de menu) : Propriétaire seul (refusé à un administrateur)
- « Assistance de PILIQI (menu de l’espace du cabinet) » (entrée de menu) : Propriétaire du cabinet

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Annuler la demande | N25.19 | Annule la demande d’assistance que l’éditeur n’a pas encore prise. | `ouvertures_editeur` | ADM41 |
| Fermer l’accès | N25.19, N25.2 | Le propriétaire ferme l’ouverture en cours : l’éditeur ne lit plus rien. | `ouvertures_editeur` | ADM44 |
| Ouvrir l’accès | N25.19 | Avec la double authentification, demande l’assistance, qu’un opérateur prend dans les sept jours. | `ouvertures_editeur` | ADM41 |

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| N25.19 | `images-module-1d/images-module-25-N25.19-assistance-administrateur`, `images-module-25/N25.19-assistance-aucune`, `images-module-25/N25.19-assistance-demandee`, `images-module-25/N25.19-assistance-echue`, `images-module-25/N25.19-assistance-en-cours`, `images-module-25/N25.19-assistance-fermee`, `images-module-25/N25.19-assistance-incident`, `images-module-25/N25.19-assistance-pages-lues`, `images-module-25/N25.19-assistance-requisition-revelee`, `images-module-1c/images-module-25-N25.19-assistance-administrateur` | Assistance de PILIQI ; Permettre à l’éditeur de consulter votre société ; Accès de l’éditeur ; Accès demandé ; Accès expiré ; Accès en cours ; Accès fermé ; Pages lues par l’éditeur |
| N25.2 | `images-module-25/N25.2-assistance-piliqi-cabinet-acces-ferme-vu-proprie`, `images-module-25/N25.2-assistance-piliqi-cabinet-vue-proprietaire-cabin` | Assistance de PILIQI ; Accès fermé ; Accès en cours |

## Boutons qui ouvrent

- « Ouvrir l’accès » (N25.19) : N25.19 · Assistance de PILIQI : demandée
- « Pages lues » (N25.19) : N25.19 · Assistance de PILIQI : pages lues

## Tables

- Aucune à elle.

## Lot

- L84

## Fichiers communs

- `commun/isolation`, `commun/isolation-espace-de-la-societe`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/vitesse-et-tables-de-totaux`, `commun/outillage`, `commun/demandes-repetees`, `commun/ouvertures-de-l-editeur`, `commun/organisation`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

Cette partie n’a aucune règle à elle seule : elle suit celles de ses fichiers communs et celles que citent ses boutons.
