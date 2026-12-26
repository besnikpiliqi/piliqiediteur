# Empreintes « avant dessin » de W27 et de W28 face à W26

Script : `ecrans-vagues/outils/empreintes.py`. Chaque empreinte (sha256 du fichier brut) se compare au fichier de 5de4a098 (dernier commit avant W26, 21/12/2026 à 10:42) et de 9e5a6807 (commit de W26, 24/12/2026 à 01:52). La date du fichier seule ne prouve rien : seule la comparaison compte. Les fichiers d'empreintes ne sont pas réécrits. Détail : `empreintes.tsv`.

## W27 : 213 empreintes (fichier écrit le 22/12/2026 à 02:45 UTC)

- égale aux deux (page que W26 n'a pas changée) : 203
- égale à 5de4a098 seulement (page changée par W26 depuis) : 8
- égale à 9e5a6807 seulement (notée après le dessin de W26) : 1
- égale à aucun des deux (état intermédiaire de l'arbre de travail) : 1

Pages changées par W26 depuis l'empreinte (8) :

- `images-module-1/N1-reactiver-compte-suspendu-confirmation-apres.html`
- `images-module-1b/N1.3-equipe-etablissement-apres-redonner-acces-vidal.html`
- `images-module-17/N17.10-impots-et-taxes-expert-comptable-declare.html`
- `images-module-1d/images-module-17-N17.10-impots-et-taxes-expert-comptable-declare.html`
- `images-module-17/N17.10-noter-un-depot-fenetre-expert-comptable-declare.html`
- `images-module-1d/images-module-17-N17.10-noter-un-depot-fenetre-expert-comptable-declare.html`
- `images-module-18/F18.8-N17.10-impots-et-taxes-expert-comptable-declare.html`
- `images-module-1d/images-module-18-F18.8-N17.10-impots-et-taxes-expert-comptable-declare.html`

Empreintes d'un état intermédiaire (1) :

- `images-module-17/N17.10-impots-et-taxes-depot-note-expert-comptable-declare.html`

Empreintes égales au seul commit de W26 (1) :

- `images-module-17/R17.1-tva-trimestrielle-marge-et-ventes-dans-l-union.html`

## W28 : 46 empreintes (fichier écrit le 22/12/2026 à 02:45 UTC)

- égale aux deux (page que W26 n'a pas changée) : 45
- égale à 5de4a098 seulement (page changée par W26 depuis) : 1

Pages changées par W26 depuis l'empreinte (1) :

- `donnees-fixes-des-images.md`

Empreintes d'un état intermédiaire (0) :

Aucune.

Empreintes égales au seul commit de W26 (0) :

Aucune.

## Conclusion

Empreintes différentes du fichier du commit 9e5a6807 : 10 (W27 9, W28 1). Une telle empreinte date d'avant W26 ou d'un état intermédiaire de l'arbre de travail.

La porte du lot ne les rafraîchit pas : elle garde l'empreinte déjà notée (`fusion.setdefault`, porte-lot-w27.py l. 242-245 et porte-lot-w28.py l. 333-336). Elle ne compare à l'empreinte notée que les variantes figées (porte-lot-w27.py l. 206-209) et, pour W28, les variantes figées et les pages en attente (fonction `garde`, porte-lot-w28.py l. 262-268). Aucune de ces 10 empreintes n'est une variante figée ni une page en attente d'un lot actif : la porte ne lèvera aucune fausse alerte à cause d'elles ; elles sont seulement périmées dans le fichier.

- `images-module-1/N1-reactiver-compte-suspendu-confirmation-apres.html` (W27) : dans aucun lot (fichier de données, ou lot retiré sans la page)
- `images-module-1b/N1.3-equipe-etablissement-apres-redonner-acces-vidal.html` (W27) : dans aucun lot (fichier de données, ou lot retiré sans la page)
- `images-module-17/N17.10-impots-et-taxes-depot-note-expert-comptable-declare.html` (W27) : W27i, page à corriger
- `images-module-17/N17.10-impots-et-taxes-expert-comptable-declare.html` (W27) : W27i, page à corriger
- `images-module-1d/images-module-17-N17.10-impots-et-taxes-expert-comptable-declare.html` (W27) : W27i, page à corriger
- `images-module-17/N17.10-noter-un-depot-fenetre-expert-comptable-declare.html` (W27) : W27i, page à corriger
- `images-module-1d/images-module-17-N17.10-noter-un-depot-fenetre-expert-comptable-declare.html` (W27) : W27i, page à corriger
- `images-module-18/F18.8-N17.10-impots-et-taxes-expert-comptable-declare.html` (W27) : W27i, page à corriger
- `images-module-1d/images-module-18-F18.8-N17.10-impots-et-taxes-expert-comptable-declare.html` (W27) : W27i, page à corriger
- `donnees-fixes-des-images.md` (W28) : W28a, fichier à corriger

Aucune copie « avant » n'existe encore (`travail/W27/avant/` et `travail/W28/avant/` absents) : pour une page à corriger, la porte relit ses consignes (« doit disparaître », « doit apparaître ») sur la page de 9e5a6807, ce qui vérifie qu'elles valent encore après W26.

Les 10 empreintes se renotent sur 9e5a6807 par une étape à part avant que le lot se dessine (après avoir vérifié que la différence vient de W26), pour que le fichier dise l'état d'avant le dessin ; jamais à la main ici, et un passage de la porte ne le fait pas.
