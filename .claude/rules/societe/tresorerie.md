---
paths:
  - "app/Domain/Comptabilite/**/Tresorerie*"
  - "app/Domain/Comptabilite/**/SemainesAVenir*"
  - "app/Filament/Societe/**/Tresorerie*"
  - "tests/**/Tresorerie*"
---

# Trésorerie

Trésorerie de la société : solde de la banque tiré des relevés, espèces, onglet « Semaines à venir » avec la fonction « Trésorerie », échéance de la CA3 (CCB54) ; le bloc « Trésorerie, impôts et taxes » est dans commun/tresorerie-et-impots.

## Boutons qui l’ouvrent

- « Trésorerie » (entrée de menu) : Propriétaire et administrateur de tous les établissements

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |

### Sans effet

- Importer un relevé

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| C25 | `images-module-1d/images-module-24-C25-tresorerie-sans-tva` | Trésorerie ; À encaisser et à payer ; Les échéances que PILIQI connaît |
| E10.4 | `images-module-1d/images-module-10-E10.4-tresorerie`, `images-module-1d/images-module-10-E10.4-tresorerie-sans-releve` | Trésorerie ; À encaisser et à payer ; Les échéances que PILIQI connaît |
| F10.3 | `images-module-10/F10.3-tresorerie-estimation-unique` | Trésorerie ; À encaisser et à payer ; Les grosses sorties à venir |
| N10.7 | `images-module-10/N10.7-tresorerie-semaines-a-venir`, `images-module-10/N10.7-tresorerie-semaines-a-venir-refus-compte`, `images-module-10/N10.7-tresorerie-semaines-a-venir-sans-releve` | Trésorerie ; Semaine 1 ; Semaine 2 ; Semaine 3 ; Semaine 4 ; Semaine 5 ; Semaine 6 ; Semaine 7 |

## Boutons qui ouvrent

- « Aujourd’hui » (C25)
- « Semaines à venir » (C25) : N10.7 · Trésorerie, semaines à venir (avec relevé)

## Mène à

- `societe/banque` : « Importer un relevé »

## Tables

- Aucune à elle.

## Lot

- L36, L103

## Fichiers communs

- `commun/isolation`, `commun/isolation-espace-de-la-societe`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/vitesse-et-tables-de-totaux`, `commun/outillage`, `commun/demandes-repetees`, `commun/isolation-cabinets`, `commun/ecritures-comptables`, `commun/versions-des-regles-fiscales`, `commun/tresorerie-et-impots`, `commun/banque-et-rapprochement`, `commun/organisation`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

### Comptabilité de la société : clôture, banque et trésorerie

- [CCB54] Trésorerie et CA3 (décision de Claude, option recommandée) : avec « TVA en temps réel », l'échéance « TVA de [mois] (CA3) », ou « TVA du [n]e trimestre [année] (CA3) » au trimestriel, montre la ligne 32 de la CA3 que le comptable a préparée, dès qu'elle existe, ou la TVA nette due d'une CA3 notée, sinon l'estimation de `TvaDeLaPeriode` arrondie à l'euro ; la ligne « TVA de [mois] (estimation) » montre toujours l'estimation, en centimes, charges à valider comprises (décision de Claude, option recommandée).
