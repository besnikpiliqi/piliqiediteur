---
paths:
  - "app/Domain/Comptabilite/**/LivreDesRecettes*"
  - "app/Domain/Comptabilite/**/RegistreDesAchats*"
  - "app/Domain/Comptabilite/**/RegimeMicro*"
  - "app/Filament/Societe/**/LivreDesRecettes*"
  - "app/Filament/Societe/**/RegistreDesAchats*"
  - "tests/**/LivreDesRecettes*"
  - "tests/**/RegistreDesAchats*"
  - "tests/**/RegimeMicro*"
---

# Livres du micro-entrepreneur

Régime micro d'une entreprise individuelle : livre des recettes et registre des achats édités depuis les documents, cumuls et plafonds, alertes, passage au régime réel et retour au micro. Les deux boutons lisent les mêmes règles et les mêmes tables de cumuls : une seule partie.

## Boutons qui l’ouvrent

- « Livre des recettes » (entrée de menu) : Propriétaire d’une entreprise individuelle au régime micro
- « Registre des achats » (entrée de menu) : Propriétaire d’une entreprise individuelle au régime micro (micro-BIC de vente)

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |

### Sans effet

- Télécharger (PDF)
- Télécharger (tableur)

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| C11.6 | `images-module-11/C11.6-micro-entrepreneur-livres-seulement` | Livre des recettes ; Période ; Ce que la loi ne demande pas au régime micro |
| N11.13 | `images-module-11/N11.13-apercu-pdf-livre-recettes-micro-entrepreneur`, `images-module-11/N11.13-apercu-pdf-registre-achats-micro-entrepreneur`, `images-module-11/N11.13-livre-des-recettes`, `images-module-11/N11.13-livre-sans-recette`, `images-module-11/N11.13-registre-des-achats`, `images-module-11/N11.13-registre-non-demande` | Livre des recettes ; Période ; Registre des achats ; Récapitulatif par année |
| N11.15 | `images-module-1d/images-module-11-N11.15-fenetre-rester-au-regime-micro` | ATELIER LEMOINE ; Bonjour R. Lemoine ; À faire |

## Boutons qui ouvrent

- « i » (N11.13)
- « Rester au régime micro » (N11.15)

## Mène à

- `acces/connexion` : « Déconnexion »
- `societe/parametres-fiscaux` : « Voir les réglages fiscaux »
- `societe/tableau-de-bord` : « Annuler », « Fermer », « Rester au régime micro »

## Tables

- Aucune à elle.

## Lot

- L105

## Fichiers communs

- `commun/isolation`, `commun/isolation-espace-de-la-societe`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/vitesse-et-tables-de-totaux`, `commun/outillage`, `commun/versions-des-regles-fiscales`, `commun/organisation`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

<!-- RÈGLES -->
regime-micro-et-reel.md:12
regime-micro-et-reel.md:13
regime-micro-et-reel.md:14
regime-micro-et-reel.md:15
regime-micro-et-reel.md:16
regime-micro-et-reel.md:17
regime-micro-et-reel.md:18
regime-micro-et-reel.md:19
regime-micro-et-reel.md:20
regime-micro-et-reel.md:21
regime-micro-et-reel.md:22
regime-micro-et-reel.md:23
regime-micro-et-reel.md:24
regime-micro-et-reel.md:25
regime-micro-et-reel.md:26
regime-micro-et-reel.md:27
regime-micro-et-reel.md:28
regime-micro-et-reel.md:29
regime-micro-et-reel.md:30
regime-micro-et-reel.md:32
regime-micro-et-reel.md:33
regime-micro-et-reel.md:34
regime-micro-et-reel.md:35
