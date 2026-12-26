---
paths:
  - "app/**"
  - "config/database.php"
  - "database/**"
  - "tests/**"
---

# Tables de la base · commun

Règles au commit : `84734c3d`.

Conventions de la base. Annexes : `tables-de-la-base.donnees.md` (forme), `tables-de-la-base.donnees-2.md` (fonctions, essais), `tables-de-la-base.donnees-3.md` (contrôles).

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

Par les fonctions communes seules (annexe 2).

#### Tables écrites

Aucune.

### Noms partagés

- `piliqi_migrations` · rôle · fourni
- `piliqi_app` · rôle · fourni
- `piliqi_controle` · rôle · fourni
- `ReglesDIsolation` · registre · fourni
- `poser_le_contexte` · fonction de la base · fourni
- `retirer_le_contexte` · fonction de la base · fourni
- `ContexteDeLaBase::dansLaTransaction` · action · fourni
- `sans_casse_ni_accents` · fonction de la base · fourni
- `forme_compacte` · fonction de la base · fourni
- `garde_ajout_seul` · fonction de la base · fourni
- `garde_colonnes_figees` · fonction de la base · fourni
- `fuseau_du_territoire` · fonction de la base · fourni
- `jour_de_l_etablissement` · fonction de la base · fourni
- `garde_auteur_de_l_etablissement` · fonction de la base · fourni
- `verrouiller_proprietaire_de_la_societe` · fonction de la base · fourni
- `EnregistrerJeton` · action · pris à commun/demandes-repetees
- `InscrireAuJournal` · action · pris à commun/emails-audit-et-fichiers
- `verrouiller_lien_du_cabinet` · fonction de la base · pris à societe/cabinet-comptable

### Champs des écrans

Aucun.

## 5. Droits

Aucun geste : commun sans bouton.

## 6. Code repris

Dans l'annexe 2.

## 7. Tests

Dans les annexes 2 et 3.

## 8. Lot

Lot de la partie : aucun. Lot de socle : L03 (L04 pour ce qui lit `users`).

### Noms pris et leur lot

- `EnregistrerJeton` · L08 · une seule table.
- `InscrireAuJournal` · L05 · tête verrouillée.
- `verrouiller_lien_du_cabinet` · L48 · L49 et L50 la complètent.

## 9. Points ouverts

1. Question : les règles seules dépassent la cible (C04 ; tables-de-la-base.md:123). Recommandation : partager ce commun en deux (plan à index ; sécurité à modèles). Option (a), appliquée en attendant : un fichier.
2. Question : outillage.md:44 réserve le fuseau à Calendrier ; tables-de-la-base.md:90 confie au déclencheur ce qui en dépend. Recommandation : garder `jour_de_l_etablissement`, comparée à Calendrier pour chaque territoire ; `now()` ne suit pas l'heure figée de PHP (faketime, L89). Option (a), appliquée en attendant : ainsi.
3. Question : sous une politique qui lit le contexte, `LIKE` ne prend jamais l'index par trigrammes (tables-de-la-base.md:106) ; la fonction de recherche a donc `USING (true)`, contre tables-de-la-base.md:141. Recommandation : l'admettre sous le seul nom `<table>_fn_recherche_lecture`. Option (a), appliquée en attendant : ainsi.
