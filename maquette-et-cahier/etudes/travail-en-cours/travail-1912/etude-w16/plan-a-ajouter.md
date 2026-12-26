# Ajouts au plan de construction (étude W16)

Phrases à mettre, telles quelles, dans `cahier/5-plan-de-construction.md` (le plan du commit `72467841` de la maquette, celui de W15), par l'appelant, une fois les lots W16a à W16h dessinés et acceptés. L'étude ne touche pas au plan. Chaque ajout dit son lot (sa zone, du titre `#### Lnn ·` au titre suivant), sa puce et l'endroit exact : le texte « Remplacer » se trouve une seule fois dans la zone, et « par » le remplace.

W16 corrige surtout des écrans qui existent, sous leur nom : le plan les cite déjà et ne change pas pour eux. Il change pour les trois écrans nouveaux (W16h : SP16, N9.4-importer-en-charge-type, la page à part E24.7-importer-en-charge-facture-de-piliqi) et pour une phrase de L103 que W16e-1 rend fausse (la liste dessinée dit désormais 4684). Les écrans se citent par leur dossier et leur nom, avec « (étude W16 du 20/12/2026) ». `etude-w16/verif/appliquer-plan.py <plan> etude-w16/plan-a-ajouter.md` applique ces ajouts dans cet ordre, et refuse tout ancrage absent ou en double (essai : `etude-w16/verif/plan-base.md` → `etude-w16/verif/plan-essai.md`).

7 ajouts.

---

## 1. L40 · « Écrans »

Zone : `#### L40 ·`

Remplacer :

```
- **Écrans** : la liste « À attribuer » de la société ; les factures reçues de chaque établissement ; refuser ou contester.
```

par :

```
- **Écrans** : la liste « À attribuer » de la société ; les factures reçues de chaque établissement ; refuser ou contester ; la fenêtre « Importer en charge » qui demande le type de la charge, sur une facture reçue de frais (`images-module-09/` N9.4-importer-en-charge-type) et sur la facture de PILIQI depuis « À attribuer » (`images-module-1d/` images-module-24-E24.7-importer-en-charge-facture-de-piliqi) (étude W16 du 20/12/2026).
```

## 2. L40 · « Tests », puce « navigateur »

Zone : `#### L40 ·`

Remplacer :

```
  - navigateur : chaque geste de la liste et de la fiche.
```

par :

```
  - navigateur : chaque geste de la liste et de la fiche, et de la fenêtre « Importer en charge » (type proposé, autre type choisi, aucune charge sans type) de N9.4-importer-en-charge-type et de images-module-24-E24.7-importer-en-charge-facture-de-piliqi (étude W16 du 20/12/2026).
```

## 3. L103 · « Tests », compte des remboursements aux clients à rapprocher

Zone : `#### L103 ·`

Remplacer :

```
; la liste dessinée dit 4674 où `comptabilite.md` dit `4684` : le code suit la règle ;
```

par :

```
; la liste dessinée dit `4684`, comme `comptabilite.md` (étude W16 du 20/12/2026) ;
```

## 4. L108 · « Écrans »

Zone : `#### L108 ·`

Remplacer :

```
SP15 « Aide · Émettre les factures répétées » (`site-public/`)
```

par :

```
SP15 « Aide · Émettre les factures répétées », SP16 « Aide · Enregistrer un paiement reçu » (`site-public/` ; SP16 : étude W16 du 20/12/2026)
```

## 5. L108 · « Tests », navigateur

Zone : `#### L108 ·`

Remplacer :

```
navigateur : chaque geste de SP10, SP14, SP15 et du menu du compte.
```

par :

```
navigateur : chaque geste de SP10, SP14, SP15, SP16 et du menu du compte ; « En savoir plus » de la bulle de la date de réception d'un paiement ouvre SP16 dans un nouvel onglet (`images-module-1d/` images-module-06-E6.11-paiement-titres-restaurant-et-bulle) (étude W16 du 20/12/2026).
```

## 6. L108 · « Questions ouvertes (relevé des lots) », QW15-18

Zone : `#### L108 ·`

Remplacer :

```
option a (décision de Claude, option recommandée, 20/12/2026) : elle se dessine au lot de dessin suivant, dans l'aspect de SP15, et le lot la code d'après son image ;
```

par :

```
option a (décision de Claude, option recommandée, 20/12/2026) : elle se dessine au lot de dessin suivant, dans l'aspect de SP15, et le lot la code d'après son image (dessinée au lot W16h : `site-public/SP16-aide-enregistrer-un-paiement-recu.html`, étude W16 du 20/12/2026) ;
```

## 7. L104 · « Écrans »

Zone : `#### L104 ·`

Remplacer :

```
(`images-module-11/` N11.9-sans-objet-avec-motif, N11.9-valider-les-dotations) (étude W15 du 20/12/2026).
```

par :

```
(`images-module-11/` N11.9-sans-objet-avec-motif, N11.9-valider-les-dotations) (étude W15 du 20/12/2026) ; une charge constatée d'avance saisie à la main dans la fenêtre « Ajouter un travail », PILIQI n'en proposant aucune (`images-module-11/` N11.9-valider-une-charge-constatee-d-avance) (étude W16 du 20/12/2026).
```
