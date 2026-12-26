---
paths:
  - "app/Domain/Catalogue/**/*{PrixDeVente,Arrondi,Bareme}*"
  - "app/Filament/App/**/*{PrixDeVente,Arrondi,Bareme}*"
  - "app/Policies/*{PrixDeVente,Arrondi,Bareme}*"
  - "tests/**/*{PrixDeVente,Arrondi,Bareme}*"
---

# Réglages · Prix de vente

Réglage des prix de vente de l’établissement (route `reglages/prix-de-vente`) : formules d’arrondi et essai, appliqués aux produits suivis en stock, seuil et pourcentage de la remise de fidélité (`commun/calcul-des-ventes`).

## Boutons qui l’ouvrent

- « Prix de vente » (entrée de menu) : Menus de la maquette : propriétaire, administrateur, responsable, observateur. Accès : selon les autorisations d’établissement cochées (`comptes-et-equipe.md`).

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Enregistrer | E5.9, F5.6, N6.10 | Enregistre le barème, ses paliers avec leurs mots-clés, l’arrondi et la remise de fidélité, à compter de leur date. | `reglages_dates` | `prix-et-tva.md:24`, `prix-et-tva.md:38`, `catalogue.md:83` |

### Sans effet

- Ajouter une ligne
- Retirer la ligne
- Retirer le mot-clé

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| E5.9 | `images-module-1d/images-module-05-E5.9-essai-arrondi-au-dessus`, `images-module-1d/images-module-05-E5.9-prix-de-vente`, `images-module-1d/images-module-05-E5.9-prix-de-vente-lecture-seule` | Prix de vente ; Calculer automatiquement le prix de vente ; Bénéfice selon le prix d’achat ; Arrondir le prix de vente ; Formule d’arrondi ; Essayer le barème ; Remise de fidélité |
| F5.6 | `images-module-05/F5.6-formules-d-arrondi` | Prix de vente ; Calculer automatiquement le prix de vente ; Bénéfice selon le prix d’achat ; Arrondir le prix de vente ; Formule d’arrondi ; Essayer le barème |
| N6.10 | `images-module-06/N6.10-prix-vente-etablissement-montreuil-vu-s-haddad-p` | Prix de vente ; Calculer automatiquement le prix de vente ; Bénéfice selon le prix d’achat ; Arrondir le prix de vente ; Formule d’arrondi ; Essayer le barème |

## Boutons qui ouvrent

- « Essayer le barème » (E5.9)

## Mène à


## Tables

- Aucune à elle.

## Lot

- L19

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/outillage`, `commun/organisation`, `commun/calcul-des-ventes`, `commun/lecture-seule-et-fermeture`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

<!-- RÈGLES -->
lois-a-relire.md:58
lois-a-relire.md:60
prix-et-tva.md:24
prix-et-tva.md:25
prix-et-tva.md:26
prix-et-tva.md:27
prix-et-tva.md:28
prix-et-tva.md:29
prix-et-tva.md:30
prix-et-tva.md:31
prix-et-tva.md:32
prix-et-tva.md:33
prix-et-tva.md:34
prix-et-tva.md:35
prix-et-tva.md:36
prix-et-tva.md:37
prix-et-tva.md:38
