# Pages nouvelles du lot W26 : rangement dans les parties

Règles au commit 84734c3d ; maquette au commit 9e5a6807 (lot W26). Liste traitée :
`travail/pages-nouvelles-hors-releve.txt` (96 pages, chemins relatifs à `maquette-et-cahier/`). Les chemins ci-dessous
partent du dossier du plan (`/tmp/claude-0/s/776445562285/scratchpad/plan-parties/`). Chaque fichier modifié a sa
copie d'avant dans `/tmp/claude-0/s/776445562285/scratchpad/retires/plan-finitions/`, sous le même chemin relatif.
L'état d'avant de ce travail est aussi gardé dans `travail/plan-finitions/pages-w26/avant/`.

## 1. Bilan

- 96 pages : **61 rangées**, chacune dans une seule partie, et **35 hors** (les `index.html`), avec leur raison.
  **Aucune page ne reste sans partie** faute de pouvoir la ranger.
- Pages rangées par partie :

  | Partie | Pages |
  |---|---|
  | cabinet/paie-et-dsn | 22 |
  | cabinet/juridique | 23 |
  | cabinet/conseil-et-is | 11 |
  | cabinet/ventes-et-achats | 2 |
  | societe/impots-et-taxes | 1 |
  | societe/charges (partie d'essai) | 1 |
  | acces/inscription | 1 |

- Porte du découpage (`outils/appliquer_decoupage.py`, `donnees/porte-decoupage.txt`) : **0 problème**. Le nombre
  d'écrans passe de 3 580 à 3 641, et celui des pages hors du relevé de 17 à 78.
- Aucune page déjà rangée n'a changé de partie. `donnees/ecrans-par-partie.tsv` garde ses 3 580 lignes à
  l'identique : l'ancien fichier en est le début exact. Il reçoit 61 lignes, toutes à l'état « hors relevé ».

## 2. Où le rangement s'écrit

- **La clé lue par les outils.** Les outils lisent le relevé `historique/parties/ecrans-par-partie.tsv`, qui est hors du
  dossier où le plan écrit (CONSIGNES.md, « Interdits »). Pour les pages qui n'y sont pas, ils lisent la clé
  **« ecrans_hors_releve »** du découpage, que CONSIGNES.md (« Fichiers du découpage ») réserve à
  `decoupage/autres.json`.
- **Les entrées ajoutées.** Les 61 pages y sont ajoutées sous la forme `{"chemin", "partie"}`, comme les 17 pages du
  site public. Elles viennent après les entrées existantes, triées par chemin.
- **Ce qu'en fait la chaîne d'outils.** `outils/appliquer_decoupage.py` donne à chaque page :
  - le code tiré de son nom (R18.1, R14.1, N17.10, N17.12, X1) ;
  - le titre de sa balise `<title>` ;
  - l'état « hors relevé ».

  Dans `outils/fiche_ecrans.py`, chaque page rejoint l'écran de même code de sa partie.
- **La remarque.** Une remarque s'ajoute à la fin de `remarques` dans `decoupage/autres.json` : elle dit la règle du
  rangement et que les `index.html` restent hors.
- **Un changement limité.** `decoupage/autres.json` se relisait à l'identique : `json.dumps(..., ensure_ascii=False,
  indent=1)` suivi d'un saut de ligne. Le changement se limite donc aux 61 entrées, à la remarque et à la virgule de
  la remarque d'avant : 245 lignes ajoutées (244 pour les 61 entrées, 1 pour la remarque) et 1 ligne changée.
- **L'outil du rangement.** C'est `travail/plan-finitions/pages-w26/ranger.py` :
  - il range chaque page et contrôle son titre ;
  - hors des onglets R18.1, il vérifie qu'une page sœur de même code est déjà dans la partie ;
  - il se relance sans rien changer, en recontrôlant chaque page déjà écrite.

  Son résultat est `travail/plan-finitions/pages-w26/rangement.tsv`.

## 3. Pages rangées

### Règle suivie

- **Onglets du dossier (56 pages R18.1-onglets-\*).** Chaque page va dans la partie de l'onglet qu'elle montre,
  comme les pages R18.1-onglets-\* déjà rangées :
  - `lettre-de-mission-sans-*` et `partage-ferme-*` sont dans la partie de leur onglet ;
  - `lien-termine` et `dossier-sans-signataire` sont dans cabinet/juridique ;
  - `sans-role-page-introuvable` et `societe-suspendue` sont dans cabinet/conseil-et-is.

  Le titre de chaque page commence par le nom de l'onglet (« Paie et DSN », « Juridique » ou « Conseil et IS »). Les
  deux seules exceptions sont deux fenêtres d'aperçu de l'onglet « Juridique ».
- **Où vont les refus.** La règle missions-du-cabinet.md:15 (onglets présents pour chaque membre, refus sans le rôle)
  est rangée dans cabinet/mission. Les pages de refus restent pourtant chacune à son onglet, selon la consigne
  (« même onglet du dossier ») et les pages déjà rangées. Chaque partie d'onglet porte ainsi ses refus et leurs tests
  en navigateur.
- **Autres pages.** Elles suivent leur écran d'origine : même code et même dossier de la maquette que leurs pages
  sœurs.

@@TABLEAU@@
## 4. Pages hors (35)

- **Les pages.** Ce sont les 35 pages `en-cours/<dossier>/index.html`, une par dossier :

  @@HORS@@
- **Raison.** Une page `index.html` est la galerie d'images d'un dossier de la maquette (titres « Partie 18 ·
  images », « Module 3 · images », « Défauts de fond · six pages »…), pas un écran de PILIQI. Le plan suit sur ce point
  la convention existante :
  - le relevé des écrans les exclut : son pied, dans `historique/parties/ecrans-par-partie.tsv`, dit « pages lues
    (écrans et copies, sans depart-* ni index) » ;
  - aucune ligne de `donnees/ecrans-par-partie.tsv` n'est une page `index.html` ;
  - aucune entrée de « ecrans_hors_releve » n'en range une.
- **Lien avec W26.** 30 de ces pages n'ont pas changé dans le commit 9e5a6807 : elles sont dans la liste parce
  qu'elles sont hors du relevé. Les 5 autres (images-module-2, -14, -15, -17 et -18) ont été modifiées par W26, qui a
  mis leur galerie à jour.

## 5. Outils changés

Les copies d'avant sont dans `retires/plan-finitions/outils/`.

### `outils/donnees_ecrans.py`

- **Ce qui manquait.** L'outil ne lisait que le relevé : une page de « ecrans_hors_releve » n'avait aucune donnée,
  sans que rien le dise. Les 17 pages du site public étaient déjà dans ce cas : la fiche de leurs parties les
  comptait « sans relevé de données ».
- **Le changement.** L'outil lit maintenant aussi les pages de « ecrans_hors_releve » de `decoupage/*.json`, chacune
  une fois, avec le code et le titre que leur donne `appliquer_decoupage.py`.
  - Une page introuvable compte « illisible », et l'outil sort alors en erreur.
  - Chaque fiche de `donnees/donnees-par-ecran.jsonl` porte aussi `hors_releve` (sa partie).

### `outils/fiche_ecrans.py`

- **Le changement.** Des parties peuvent maintenant se donner en argument. Seules leurs fiches
  (`donnees/parties/<partie>.ecrans.json`) s'écrivent alors, et seules leurs lignes de `donnees/parties-taille.tsv` se
  refont. Une partie inconnue arrête l'outil sans rien écrire.
- **Essais**, dans `travail/plan-finitions/pages-w26/essai-fiche-filtre/` :
  - sans argument, l'outil donne des fiches et un `parties-taille.tsv` identiques octet pour octet à ceux de l'ancien
    outil ;
  - avec deux parties, seules leurs deux fiches et leurs deux lignes changent ;
  - une partie inconnue arrête l'outil (code 1).

## 6. Sorties des outils

### `ranger.py`

`travail/plan-finitions/pages-w26/ranger.sortie.txt`, après l'écriture :

```
@@RANGER@@
```

Le premier passage, avec `--ecrire`, a donné : « 96 pages lues ; 61 rangées, 35 hors ; 0 erreur(s) » puis
« 61 entrées ajoutées à « ecrans_hors_releve » (78 en tout) ».

### Porte qui contrôle les écrans

`outils/appliquer_decoupage.py` écrit `donnees/porte-decoupage.txt`, copié dans
`travail/plan-finitions/pages-w26/porte-decoupage.txt`. Le code de sortie est 0 :

```
@@PORTE@@
```

- **Témoin avant le changement**, dans `travail/plan-finitions/pages-w26/racine-temoin/` : sur une copie du découpage
  et des données, la porte disait aussi 0 problème. Ses sorties étaient identiques aux fichiers en place.
- **Ce qui change après.** Seuls les comptes d'écrans des 7 parties qui reçoivent des pages changent, ainsi que les
  totaux.
- **Ce qui ne change pas :**
  - `donnees/regles-par-partie.tsv` et `donnees/tables-par-partie.tsv` sont identiques ;
  - `donnees/parties.json` ne change que par les comptes `_ecrans` de ces 7 parties et par la remarque.

  Ni `assembler.py` ni la fusion ne lisent ces champs.

### `donnees_ecrans.py`

Le code de sortie est 0. Première ligne de `donnees/donnees-par-ecran-bilan.txt` :

```
@@BILAN@@
```

- **Pages ajoutées.** Elles sont 78 : les 61 pages W26 et les 17 du site public. Deux pages d'aide du site public,
  SP15 et SP16, n'ont ni tableau, ni champ, ni carte : ce sont des pages de texte.
- **Pages du relevé.** 15 pages déjà relevées ont des données changées, parce que W26 les a modifiées après le relevé
  du 22/12. Un essai à blanc, fait avant tout changement, donnait exactement les mêmes changements
  (`travail/plan-finitions/pages-w26/essai-a-blanc/pages-changees.txt`). Ces pages se répartissent ainsi :

  | Partie | Pages changées |
  |---|---|
  | societe/tva | 9 |
  | societe/declaration-ca3 | 3 |
  | cabinet/accueil | 2 |
  | societe/stock-et-occasions | 1 |

  Aucune n'est dans les trois parties d'essai.

### `fiche_ecrans.py`

Il a été lancé pour les 23 parties dont la fiche change (`travail/plan-finitions/pages-w26/parties-a-refaire.txt`) :

```
@@FICHE@@
```

- **Les 23 parties :**
  - les 6 parties qui reçoivent des pages, hors societe/charges ;
  - les 4 parties des 15 pages changées ;
  - les 13 parties du site public : leurs pages ont maintenant leurs données.
- **Comment la liste a été obtenue.** Un passage complet dans un dossier à part
  (`travail/plan-finitions/pages-w26/essai-fiches-apres/`) a été comparé aux fiches en place : exactement 24 fiches
  changeaient. La 24e, celle de societe/charges, n'a pas été refaite (section 8).
- **Fiches en place avant ce travail.** Elles étaient à jour : un passage de l'ancien outil sur les anciennes données
  les redonnait identiques (`travail/plan-finitions/pages-w26/essai-fiches-avant/`).

## 7. Vérifications

| Vérification | Résultat |
|---|---|
| Chacune des 96 pages de la liste | Rangée une seule fois dans `donnees/ecrans-par-partie.tsv`, dans la partie de `rangement.tsv`, ou absente (les 35 `index.html`). Aucun chemin n'y est en double. |
| `donnees/ecrans-par-partie.tsv`, avant et après | 61 lignes ajoutées, 0 retirée, 0 ligne changée : aucune page déjà rangée n'a changé de partie. |
| `donnees/donnees-par-ecran.jsonl` | Les 61 pages y sont, avec `hors_releve` égal à leur partie. Aucune page n'en est retirée. |
| Fiches des parties refaites | Chaque page rangée est dans la fiche de sa partie (hors societe/charges). Par exemple, l'écran X1 de acces/inscription a 3 pages et la fenêtre « Télécharger mes données », avec ses champs JSON, PDF et « Mot de passe actuel ». |
| Les 45 fichiers des trois parties d'essai (`travail/plan-finitions/md5-essais-debut.txt`) | Empreintes inchangées. |
| Fiches des trois parties d'essai (`donnees/parties/societe/charges.ecrans.json`, `etablissement/factures.ecrans.json`, `etablissement/tableau-de-bord.ecrans.json`) | Empreintes inchangées (`travail/plan-finitions/pages-w26/md5-fiches-essais-avant.txt`). |
| `decoupage/*.json` (`travail/plan-finitions/md5-decoupage-debut.txt`) | Seul `autres.json` a changé. |
| Règles citées dans ce fichier et dans `a-realigner.md` | Lignes lues au commit 84734c3d. |

## 8. Partie d'essai touchée

- **La page.** societe/charges reçoit `en-cours/images-module-17/N17.12-charge-validee-collaboratrice.html`. C'est la
  page « Charges » de l'onglet « Charges » du dossier, vue par la collaboratrice comptable après « Valider »
  (charges-et-tva.md:20 et charges-et-tva.md:46).
- **Ce qui n'a pas été fait.** Sa fiche `donnees/parties/societe/charges.ecrans.json` n'a pas été refaite, et aucun
  fichier de `sortie/societe/charges*` n'a été touché.
- **Ce qui est noté pour le réalignement.** Le point est écrit à la fin de `travail/plan-socle/a-realigner.md`, sous
  le titre « societe/charges : page ajoutée par le lot W26 ». Un renvoi y mène depuis la fin de la section
  « societe/charges », ajouté au bout de sa dernière ligne (ligne 207). Aucune ligne du fichier n'a donc changé de
  numéro, et les citations `a-realigner.md:N` de `finitions-socle.md` et de `verification-2.md` restent justes. Le point
  donne :
  - la commande à lancer : `python3 -I outils/fiche_ecrans.py societe/charges` ;
  - la page à porter dans la section 3 et ses tests en navigateur ;
  - les gestes de la page.
- **Les deux autres parties d'essai** (etablissement/factures et etablissement/tableau-de-bord) ne reçoivent aucune
  page.

## 9. Limites et remarques

- **Boutons des nouvelles pages.** `outils/fiche_ecrans.py` prend les boutons dans
  `historique/parties/boutons-par-ecran.tsv`, qui date d'avant W26. Aucune des 61 pages n'y est : leurs fiches n'ont
  aucun bouton propre. Cela ne veut pas dire « aucun bouton ».
  - La plupart des pages (refus, mission non prévue, lien terminé, lecture du propriétaire) n'ont que la barre
    d'onglets du dossier.
  - Les pages qui portent de vrais gestes sont relevées dans `travail/plan-finitions/pages-w26/gestes-des-pages.tsv`,
    en texte brut des boutons et des liens (compteurs collés, numéros de pièce compris) :
@@GESTES@@
- **Fenêtre « Noter un dépôt » de l'expert-comptable déclaré.** La page
  `images-module-17/N17.10-noter-un-depot-fenetre-expert-comptable-declare.html`, déjà rangée, est dans societe/tva.
  Pourtant son titre h1 est « Impôts et taxes » et ses pages sœurs N17.10 sont dans societe/impots-et-taxes. La
  nouvelle page N17.10, son « après », va dans societe/impots-et-taxes, où est l'écran « Impôts et taxes ». La page
  déjà rangée n'est pas déplacée, car la consigne interdit de changer une page de partie. Elle est à relire au
  découpage de societe/tva et de societe/impots-et-taxes.
- **Page X1.** La fenêtre de X1 est la même que celle du profil (P16, acces/profil ; connexion-et-securite.md:59) : le
  geste « Télécharger » appelle l'export de acces/profil. La page reste à l'écran « Inscription close » de
  acces/inscription (inscription-et-verification.md:50).
- **Lignes de `donnees/parties-taille.tsv` non refaites.** Les lignes des parties non refaites sont restées telles
  quelles. Trois d'entre elles avaient déjà, avant ce travail, une colonne `lignes_regles` en retard sur
  `donnees/regles-par-partie.tsv` :

  | Partie | Valeur dans le fichier | Valeur juste |
  |---|---|---|
  | cabinet/honoraires-a-facturer | 4 | 7 |
  | societe/abonnement | 74 | 75 |
  | societe/fonctions-et-options | 39 | 26 |

  Le prochain passage de `fiche_ecrans.py` sur ces parties les remettra à jour.

## 10. Fichiers

- **Modifiés** (copie d'avant dans `retires/plan-finitions/` sous le même chemin relatif) :
  - `decoupage/autres.json`
  - `outils/donnees_ecrans.py`
  - `outils/fiche_ecrans.py`
  - `travail/plan-socle/a-realigner.md` (copie d'avant déjà présente dans `retires/`, plus ancienne ; l'état d'avant
    ce travail est dans `travail/plan-finitions/pages-w26/avant/a-realigner.md`)
- **Récrits par les outils** :
  - `donnees/ecrans-par-partie.tsv`, `donnees/parties.json`, `donnees/porte-decoupage.txt` ;
  - `donnees/regles-par-partie.tsv` et `donnees/tables-par-partie.tsv`, réécrits identiques ;
  - `donnees/donnees-par-ecran.jsonl`, `donnees/donnees-par-ecran-bilan.txt` ;
  - `donnees/parties-taille.tsv` (23 lignes) ;
  - `donnees/parties/<partie>.ecrans.json` pour les 23 parties de `travail/plan-finitions/pages-w26/parties-a-refaire.txt`.
- **Travail**, dans `travail/plan-finitions/pages-w26/` :
  - outils : `ranger.py`, `tableau.py`, `gestes.py`, `examiner.py` ;
  - résultats : `rangement.tsv`, `examen.txt`, `gestes-des-pages.tsv`, `parties-a-refaire.txt` ;
  - sorties et essais : les sorties des outils, `avant/`, `racine-temoin/`, `essai-a-blanc/`, `essai-fiches-avant/`,
    `essai-fiches-apres/`, `essai-fiche-filtre/`.
