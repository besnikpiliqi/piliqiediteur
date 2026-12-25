---
paths:
  - "resources/views/site-public/abonnements*"
  - "app/Http/Controllers/SitePublic/Abonnements*"
  - "tests/Feature/SitePublic/Abonnements*"
  - "tests/Browser/SitePublic/Abonnements*"
  - "**/*{FormuleAbonnement,FormulesPubliques}*"
  - "**/*{FormuleAbonnement,FormulesPubliques}*/**"
---

# Abonnements

Page SP8 (en-cours/site-public/SP8-abonnements.html, absente du relevé des écrans) : la carte publique, forfait et huit fonctions, prix en vigueur et à venir lus dans tarifs_abonnement (editeur/abonnements), jamais un forfait propre à une société (ABO95), avec le calculateur, d’affichage seul ; un cabinet est renvoyé à sa page dédiée, sans prix.

## Boutons qui l’ouvrent

- « Abonnements » (page publique) : visiteur

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| SP8 | `site-public/SP8-abonnements` | 13 € par mois, et vous ajoutez ce qui vous sert ; Le forfait ; Les fonctions que vous ajoutez ; En plus, hors du plafond ; Vous payez ; Votre abonnement ; Ce que comprend déjà le forfait ; Vendre |

## Tables

- Aucune à elle.

## Lot

- L110, L83

## Fichiers communs

- `commun/site-public`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/outillage`, `commun/organisation`, `commun/vitesse-et-tables-de-totaux`, `commun/commission-du-paiement-en-ligne`

## Règles

### Abonnements · Lectures permises hors portée

- [ABO95] La page publique des abonnements ne lit que les prix publics du forfait, des fonctions, du plafond, des options et de la commission de chaque paiement en ligne, en vigueur et à venir, jamais un forfait propre à une société ni aucune donnée d'une société (décision de Claude, option recommandée).
