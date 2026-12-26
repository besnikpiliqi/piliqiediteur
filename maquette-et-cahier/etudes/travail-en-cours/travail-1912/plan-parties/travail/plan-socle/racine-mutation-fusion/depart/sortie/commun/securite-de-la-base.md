---
paths:
  - "app/**"
  - "config/database.php"
  - "database/**"
  - "tests/**"
---

# Sécurité de la base · commun

Règles au commit : `84734c3d`.

Sécurité de la base : sécurité au niveau des lignes, rôles et droits de la base, déclencheurs, création des tables, tests de chaque table, modèles, tables de l'abonnement. Le plan de chaque table, ses niveaux, ses clés, ses colonnes et ses index sont dans `commun/tables-de-la-base`. Les formes, les fonctions, les verrous, les essais et les requêtes de la vérification de chaque nuit sont dans les annexes de `commun/tables-de-la-base` (`tables-de-la-base.donnees.md`, `tables-de-la-base.donnees-2.md`, `tables-de-la-base.donnees-3.md`), que ce fichier suit sans les recopier ; ses noms et ses points ouverts y sont tenus aussi.

## 1. Boutons

Aucun.

## 2. Règles

<!-- RÈGLES -->

## 3. Écrans

Aucun.

## 4. Données

### Tables de la partie

Aucune.

### Tables d'autres parties

#### Tables lues

Par les fonctions communes seules (annexe 2 de `commun/tables-de-la-base`).

#### Tables écrites

Aucune.

### Noms partagés

Aucun : les noms de la base sont tenus par `commun/tables-de-la-base`.

### Champs des écrans

Aucun.

## 5. Droits

Aucun geste : commun sans bouton.

## 6. Code repris

Dans l'annexe 2 de `commun/tables-de-la-base`.

## 7. Tests

Dans les annexes 2 et 3 de `commun/tables-de-la-base`.

## 8. Lot

Lot de la partie : aucun. Lot de socle : celui de `commun/tables-de-la-base` (L03, L04 et L50).

## 9. Points ouverts

Aucun. Les points ouverts de la base, sécurité comprise, sont dans la section 9 de `commun/tables-de-la-base`.
