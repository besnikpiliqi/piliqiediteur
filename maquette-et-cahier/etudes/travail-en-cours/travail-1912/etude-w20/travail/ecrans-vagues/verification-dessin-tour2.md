# Vérification du dessin de la vague A, tour 2

Vérification indépendante, avant le commit de la maquette, de la vague A (W29a à W29j et la partie de W27i qui va à la vague A), après le tour 1 des corrections. Rien n'est commité, poussé ni publié.

Abréviations : EC = `maquette/maquette-et-cahier/en-cours/`, W = `etude-w20/`, V = `W/travail/ecrans-vagues/`, P29 = `W/travail/W29-proprietaire-vend/`, tour2 = `verif-vague-a/tour2/` (dossier de cette vérification, dans le dossier de travail de la session). Les scripts sont dans `tour2/scripts/`, leurs sorties dans `tour2/o-*.txt` et `tour2/resultats-images/`.

État lu : maquette à 9e5a6807 (branche `claude/sauvegarde-maquette-cahier`), règles à 84734c3d, dépôt du logiciel propre.

## Verdict

Aucun point bloquant. Le commit de la vague A peut se faire avec les listes de P29 telles qu'elles sont, à condition de recompter juste avant le commit les copies de `etudes/travail-en-cours/` (point non bloquant 8).

## 1. Porte

- `W/verif/porte-lot-w29.py` : sha256 c23c0350937422b58684922bd0a58df319045ab1f926815cd12f69b42c44e840, le même avant et après mon passage.
- Lancée sous son verrou avec `--sortie tour2/o-porte-lot-w29.txt` :
  - A 0, B 0, C 0, D 0, E 0 ;
  - reste à dessiner 0, F 0 ;
  - G 93 liens à relier dans la maquette cliquable ;
  - total 93, code de sortie 1, dû à G seul.
- La porte réécrit `V/empreintes-w29-avant-dessin.json` à chaque passage. Le fichier a gardé les mêmes octets (sha256 6cd38549… avant et après) ; seule sa date a changé.

## 2. Balayage de toute la maquette (mes scripts, sans la porte)

Le balayage a lu 4 789 pages HTML hors `depart-*`, plus les 1 194 `depart-*` pour comparaison (`balayage.py`, `o-balayage.txt`). Il range chaque page selon `recouvrements.tsv` (vague A, B, C), les variantes figées et les copies `depart-*`.

- **« moi-même ici »** (« Je vends » et « Je facture ») : 0 page de la vague A.
  - Il en reste dans 25 variantes figées, 11 copies `depart-*`, 37 pages de la vague B et 8 pages de la vague C, toutes de W29.
  - Restent aussi les 3 pages PR6 du cabinet hors vague, que W28 retire (vague C) :
    - `images-module-1d/images-module-2c-PR6-postes-reconnus-etablissement-cabinet.html` ;
    - sa copie `images-remises-p1-p2` en 1d ;
    - `images-module-2c/PR6-…`.
- **« Votre vente »** : dans les pages de la vague A, on ne le trouve que dans un commentaire CSS et dans les lignes « Retiré » des bandes. Rien à l'écran.
- **« ne vendez pas ici »** : seulement dans 4 variantes figées.
- **Menus du propriétaire d'une entreprise** :
  - 179 menus ont un groupe « Ventes » ; 41 n'ont pas « Caisse » en tête de ce groupe ;
  - ces 41 sont 36 pages de la vague B et 2 de la vague C (W29 dans leurs lots), 2 variantes figées et N22.2 (`images-module-22/N22.2-api-et-webhooks-etablissement-webhooks.html`, page de l'API à retirer, Q2) ;
  - vague A : 0 ;
  - entrée « Caisse » mal formée (data-r, voisin, icône comparée par son tracé à REF-8) : 0 ;
  - menu avec Catalogue ou Achats sans groupe « Ventes » : 0.
- **Pages retirées** :
  - aucun fichier ne lie l'une des 16 pages retirées, ni l'une de leurs 74 images (16 PNG et 6 tranches de SP3 comprises) ;
  - le nom n'apparaît que dans 5 comptes rendus passés (`LISEZMOI-ECH-C.md`, `-P.md`, `-U26.md`, `-W15a.md`, `-W29b.md`), entre accents graves, pour décrire ;
  - aucun des 90 fichiers retirés n'existe encore (`o-liens-retires.txt`).
- **E-reporting (W27i)** :
  - « à partir des Z de caisse » et « tickets Z de caisse » : 0 à l'écran des pages de la vague A ;
  - 13 bandes de la vague A les citent dans leur ligne « Changé » ;
  - restent à l'écran 10 pages C(W27i) de la vague C et 1 variante figée.

## 3. Pages corrigées

Toutes les entrées ont été vérifiées, pas seulement 30.

- **Copies « avant »** : les 224 copies sont identiques octet pour octet à 9e5a6807, et les 224 pages ont changé (`o-avant-egal-head.txt`).
- **Différences avec la copie « avant »**, pour les 224 entrées (`diff_tout.py`, `o-diff-tout.txt`). J'ai comparé :
  - le texte visible hors bande et hors menu, les montants, les dates et les numéros (multiensembles) ;
  - les attributs, le menu principal, la bande et le style.
- **Résultats** :
  - aucun montant, aucune date ni aucun numéro ne change ;
  - sur 134 entrées, le seul changement du menu est « Caisse » ajoutée en tête de « Ventes » ; sur l'entrée W29i-C2, le menu devient celui du vendeur, comme le veut la consigne ;
  - hors du menu, chaque changement de texte, de bande, de marque ou de fenêtre suit les consignes, sauf les 17 entrées qui suivent.
- **Les 17 entrées qui ont un reste de texte** sont toutes expliquées (`o-residu.txt`) :
  - W29b-C7, C8, C9, C13 : « Brasserie du Quai » part avec le bloc « Votre vente » ;
  - index W29b-C10, W29d-C15, W29d-C18 : compteurs et fiches, selon les consignes ;
  - W29g-C16 à C19 : point non bloquant 1 ;
  - W29h-C2, C3 : encadré « Proposé » ;
  - W29h-C22, C23 : « (X9.7) » ;
  - W29i-C2 : vue du vendeur ;
  - W29j-C1 : bloc « Retiré » du menu du compte, exception consignée.
- **Marques de travail** : 83 entrées perdent leurs cadres « Ajout » (classe `ajout`, `data-etiquette`, `ajout-ligne`). C'est la décision consignée dans `preparation-dessin.md` l. 141 et `consignes-w20.md` l. 47 ; la porte refuse ces marques.
- **Liens** (`o-liens-diff.txt`) :
  - seuls W29b-C10, W29d-C15 et W29d-C18 changent de liens, comme le disent leurs consignes et `LISEZMOI-ECH-W29b.md` / `-W29d.md` ;
  - aucune cible manquante.
- **Style** : il change sur 78 entrées, et chaque changement a sa raison :
  - frises (`repeat(5)`, `3fr 2fr`, `repeat(3)`) ;
  - bandes créées ;
  - décalage des fenêtres de W29e-C5, C7, C9 sous une bande plus haute ;
  - `.nsep` de W29i-C2 ;
  - `lx-t` de W29j-C2 et C8 (coordination l. 43) ;
  - W27i-C1 (coordination l. 47) ;
  - tous les autres lèvent une alerte qui existait déjà.
- **Bandes** (`bandes.py`, `o-bandes.txt`) :
  - les 234 lignes proposées sont là ;
  - les 79 lignes à effacer sont effacées ;
  - les 5 lignes à ajouter sont là ;
  - les 45 entrées qui ont des lignes de plus y nomment un changement de plus, ou remplacent une citation morte comme le prévoit la préparation.
- **Rendu avant et après**, pour les 219 pages hors index, chacune en 4 variantes (`mesure.js`, mêmes réglages que la capture du dessin ; `o-alertes-avant-apres.txt`).
  - Aucune alerte nouvelle, et aucune alerte que la porte compte ne reste.
  - Alertes levées : 40 de contraste, 2 de défilement de côté, 6 de page trop haute, 24 d'élément hors de l'écran, 26 de cadre intérieur.
  - Les cadres intérieurs qui défilent de côté à 1 280 px passent de 34 à 8. Les 8 qui restent sont identiques à 9e5a6807 : point non bloquant 2.
- **Images** :
  - j'ai rendu moi-même les 876 images (219 pages × clair et sombre × 1 280 et 390 px), dans `tour2/tmp-png/`, sans lancer `cap-lot.sh` ;
  - je les ai comparées pixel à pixel aux WebP de la maquette : 876 identiques, 0 écart, chaque WebP plus récente que sa page (`tour2/resultats-images/`) ;
  - les PNG ont été effacés après chaque lot ;
  - disque : 4,37 à 4,40 Go libres pendant les séries.
- **Images regardées à l'œil.** Toutes les variantes de toutes les pages ont été comparées pixel à pixel (ci-dessus). À l'œil, j'ai regardé les variantes suivantes, réduites dans `tour2/apercus/` ; les aperçus de plus de 1 800 ou 2 000 px de haut sont coupés en bas.
  - W29a-C1 clair-390 ; W29b-C7 sombre-1280 ; W29c-C10 clair-1280 et sombre-390 ; W29d-C4 clair-1280 ; W29e-C9 sombre-1280, et sa copie « avant » rendue dans les mêmes conditions ; W29f-C2 sombre-1280 ; W29g-C18 clair-1280 ; W29h-C2 clair-1280 ; W29i-C2 clair-1280 ; W29j-C2 sombre-390 ; W27i-C1 sombre-1280.
  - Zones autour du bas de la bande et des fenêtres : W29c-C20 clair-1280, W29e-C1 clair-1280, W29d-C20 clair-1280, W29e-C6 sombre-390, W29g-C16 clair-390, W29g-C18 sombre-390, W27i-C18 clair-390, W29c-C8 sombre-390.
  - Chacune montre sa page, avec sa bande, son menu, « Caisse » en tête de « Ventes » et sa frise.
  - Aucun « magasin » ; aucune citation hors de la bande ; aucune page qui défile de côté à 1 280 px. Les cadres intérieurs qui défilent dans les tableaux sont le point non bloquant 2.
- **Fenêtres et bulles sous la bande** (`fenetres.js`, `o-fenetres.txt`). J'ai mesuré dans Chromium les 219 pages hors index, en 4 variantes, sur la page actuelle et sur sa copie « avant », soit 876 mesures de chaque côté. Pour chaque mesure : le bas de la bande, et le cadre de chaque fenêtre ou bulle visible (`[role=dialog]`, `[role=alertdialog]`, `.fenetre`, `.mod`, `.pop`, `.bulle-i[open]`, `.pile-m__voile`), avec l'ancre de chaque bulle. J'ai aussi relevé tout élément positionné qui passe sur la bande.
  - **Fenêtres** : 208 fenêtres ou bulles mesurées des deux côtés, aucune ne monte sur la bande.
    - Là où la bande existait, chaque fenêtre garde son écart au bas de la bande, au pixel près.
    - Seules W29e-C5, C7 et C9 à 390 px passent de 16 à 36 px sous la bande : leur décalage écrit en dur a été relevé, la fenêtre s'éloigne et ne chevauche rien.
    - Là où la bande est créée, la fenêtre descend sous elle : W29d-C20, C23 et W29e-C6, C8, C10. Le voile de la fenêtre (`div.ov`) part du haut de la page, comme il le faisait déjà sur W29e-C9 à 9e5a6807. La bande reste au-dessus (`z-index` 80) et se lit, vu sur W29d-C20 à 1 280 px et W29e-C6 à 390 px.
  - **Bulles** : chacune reste à 28 px sous son bouton, avant comme après. C'est le cas de A-creation-bulle (W29c-C8) et de PR1-postes-reconnus-bulle dans `images-module-2c` (W29e-C15).
    - Les deux autres pages PR1 « bulle » (W29e-C1 et C2) montrent l'état où la bulle ne revient pas : elles n'ont pas de bulle ouverte.
    - La bulle fixe `.pop` de W29c-C20 (`images-module-1d/images-remises-p1-p2-A-creation-bulle.html`) est à la même place avant et après, et la bande garde sa hauteur à 1 280 px. À 390 px, elle est hors de l'écran (gauche 721 px), avant comme après : point non bloquant 9.
  - Aucune fenêtre ne passe sur la bande, et aucune bulle ne s'est décalée par la vague.

## 4. Variantes figées, exclus, copies `depart-*` et fichiers gelés

- 335 fichiers gelés comparés aux octets de HEAD : les 30 variantes figées, les 67 exclus (dont 37 `depart-*`) et toutes leurs images. Aucun n'est différent (`listes_figees.py`, `o-listes-figees.txt`).
- Les empreintes des 30 variantes figées sont celles de `V/empreintes-w29-avant-dessin.json`.
- Aucun de ces fichiers n'est dans `git status`, ni dans `a-commiter-vague-a.txt`.
- Rien dans `git status` pour `maquette/`, `cahier/`, `m01.js` ou `piliqi-demo.html`, ni pour une copie `depart-*` de EC. Les `depart-*` de `etudes/travail-en-cours/` appartiennent à la copie de sauvegarde des études (point 5).

## 5. Listes du commit

J'ai pris un seul relevé de `git status --porcelain -uall -z` (`o-git-status.txt`) : 70 308 chemins, dont 1 041 « M », 90 « D » et 69 177 « ?? ».

- **Les trois listes** :
  - `a-commiter-vague-a.txt` : 1 122 lignes ;
  - `a-retirer-vague-a.txt` : 90 lignes ;
  - `hors-commit-vague-a.txt` : 69 096 lignes, hors en-têtes ;
  - aucun doublon, deux à deux disjointes, leur réunion est exactement `git status` (0 chemin de trop de chaque côté).
- **`a-commiter-vague-a.txt`** :
  - 1 041 « M » et 81 « ?? », chaque fichier présent ;
  - les 81 nouveaux sont :
    - les 11 comptes rendus `LISEZMOI-ECH-W29a.md` à `W29j.md` et `LISEZMOI-ECH-W27i.md` ;
    - 16 WebP de 4 pages corrigées de `images-module-1`, B-autorisations-observateur, B-autorisations-vendeur, B-autorisations-vendeur-occasion et B-equipe, qui remplacent leurs 16 PNG retirés ;
    - 52 WebP de 13 pages corrigées de `images-module-1d` qui n'avaient pas d'image à HEAD (E11.1, E12.1 et sa variante estimation, B-autorisations-observateur, B-autorisations-vendeur, B-equipe, PR1 bulle et vide, PR4 retirer, ce navigateur et déjà retiré, PR5 cédé et suspendu) ;
    - les 2 WebP de 390 px de SP3, qui remplacent ses 6 tranches retirées.
- **`a-retirer-vague-a.txt`** : les 90 fichiers sont en « D ». Chacun a sa copie dans `retires/vague-a/`, au même chemin, aux octets de HEAD.
- **`hors-commit-vague-a.txt`**, par bloc :
  - 21 fichiers du dossier d'essai `essai-factures-recues` ;
  - 3 fichiers de cache des contrôles ;
  - 69 072 copies de sauvegarde de `etudes/travail-en-cours/` : le dernier fichier date du 24/12/2026 à 07:46 UTC, et le compte tombe juste.
- **Fichiers texte à commiter** (246, `texte_commit.py`, `o-texte-commit.txt`) :
  - aucune adresse e-mail, aucun identifiant de modèle d'IA, aucun « magasin » ajouté par la vague ;
  - ce qu'on y trouve était déjà à HEAD : point non bloquant 7.

## 6. Documents

Les 47 documents vivants de EC ont été lus (`LISEZMOI.md`, `TEXTES.md`, `MODULE-*.md`, `*.json`, hors comptes rendus passés), dont 10 changés depuis 9e5a6807 (`documents.py`, `o-documents.txt`). J'ai ensuite élargi la recherche aux 50 documents vivants de EC, tous `.md`, `.json`, `.tsv` et `.txt` hors études et hors comptes rendus `LISEZMOI-*.md` (`o-documents-2.txt`). Motifs cherchés : « étape 4 », « étapes 3 et 4 », « étape 6 », « caisse personnelle », les noms des pages retirées, et les tournures de la case de vente du propriétaire. Aucune occurrence ne contredit une page de la vague A. Les « étape 6 » de `MODULE-1.md` sont les étapes du serveur (plan 1.9) ; les « caisse personnelle » sont celles des vendeurs ou de la transmission (T7).

**Documents changés.** 11 documents ont changé depuis 9e5a6807. J'ai relu le diff de chacun.
- Les 9 de l'outil des documents, dont les copies « avant » sont dans `retires/vague-a/documents-avant/` : `MODULE-1.md`, les LISEZMOI des modules 06, 1, 1b, 2, 22 et de `images-remises-p1-p2`, `images-module-2/TEXTES.md` et `remise.json`.
- `donnees-fixes-des-images.md` l. 43 (W29i-C2).
- `site-public/LISEZMOI.md` (W27i-C24) : l'idée 51 rejoint les phrases remplacées, avec son avant et son après, et la ligne des captures de SP3 dit désormais « une image par variante » à la place des tranches retirées. C'est juste : les 4 WebP de SP3 sont là, et à 390 px la page fait 8 149 px de haut.

**Compteurs, comparés aux fichiers** :
- `images-remises-p1-p2` : 40 écrans, 16 de la partie 1 et 24 de la partie 2, soit 40 pages HTML et 160 images ;
- `images-module-1b` : onze pages, et la liste en nomme onze ;
- module 1 : de 20 à 16 écrans et de 80 à 64 images. L'index perd 4 fiches et 16 images (de 30 à 26 fiches, de 120 à 104 images). Les 10 fiches N1 et leurs 40 images, ajoutées par W20 sans toucher l'en-tête, restent hors du compte, comme à 9e5a6807 ;
- module 2 : de 97 à 95 écrans et de 388 à 380 images. L'index perd 2 fiches et 8 images (de 113 à 111, de 452 à 444). L'écart de 16 fiches, déjà là à 9e5a6807, ne change pas ;
- module 22 : de 86 à 85 pages et de 344 à 340 images, pour une page retirée et ses 4 images.

**Index.** Les 35 index ont été balayés en entier (`o-index.txt`) :
- module 2 : étapes 1 à 5 ;
- module 1 : étapes 1 à 3 ;
- aucun index ne garde « Votre vente », « moi-même », « Je vends » ni « Je facture » ;
- les autres occurrences d'« étape » ou de « six étapes » parlent d'autre chose : import des clients (04), mise en place du dossier (09), clôture (11, 17), invitation du cabinet (13), récupération (25), codes de secours (2b).

- Tous les JSON se lisent.
- Ni « moi-même ici », ni « Votre vente », ni nom de page retirée, ni « Z de caisse » pour l'e-reporting, ni « quatre étapes » ou « sur 4 » pour la création.
- Les seuls « six étapes » ou « sur 6 » parlent d'autre chose et étaient déjà là : la clôture de l'exercice (modules 11 et 17), le circuit de la CA3 (modules 10 et 17), « 6 pages recapturées sur 6 » (module 09), « 1 sur 6 » de la mise en place du dossier (index du module 09).
- `donnees-fixes-des-images.md` l. 43 (R. Diallo, « Avoirs : créer » décochée le 01/11/2027) s'accorde avec W29i-C2. La l. 47 relève de la vague C : point non bloquant 4.

## 7. Parcours

Vérifié sur les frises, page à page (`parcours.py`, `o-parcours.txt`).

- **Inscription**, 29 pages de la vague A, toutes justes :
  - la frise a 5 étapes : Activité, Entreprise, Propriétaire, Établissements, Confirmation ;
  - les deux temps « Votre demande » et « Après votre e-mail » ;
  - les ronds des étapes faites sont vides, la suite est numérotée ;
  - l'étape en cours porte `aria-current="step"` et le bon numéro : A2 = 2, A3 = 3, L1 = 4, L3 = 5 ;
  - « Étape N sur 5 » et le nom de l'étape dans la barre courte ;
  - la barre courte a 5 traits, dont N faits.
- **Création d'un établissement**, 6 pages de la vague A, toutes justes :
  - 3 étapes : Répertoire Sirene, Activités, Récapitulatif ;
  - « Étape N sur 3 » ;
  - 3 traits, dont N faits ;
  - « Ensuite : Activités », « Ensuite : Récapitulatif », puis « Dernière étape ».
- **Index** :
  - module 2 : étapes 1 à 5, la confirmation à l'étape 5 ;
  - module 1 : étapes 1 à 3, le groupe « Temps 2 · création, étape 3, et territoires » ; les liens et images vont aux copies vivantes de 1d, jamais aux variantes figées de `images-module-1` (encore à 4 étapes) ;
  - module 1b : le lien vers A-creation-etape-3 est ôté ;
  - modules 09 et 06 : légendes conformes aux consignes.
- Les 6 pages d'inscription de la vague C restent à 6 étapes, et les 6 variantes figées de la création à 4 étapes : c'est attendu (Q19, figées).

## 8. W29g-C16 à C19 et les pages sœurs

- **La facture DM-2027-118452** n'a qu'une ligne : 12 smartphones Nova A15 à 20 %, 1 176,00 € HT, 1 411,20 € TTC. Je l'ai vu sur `images-module-09/N9.4-facture-recue-a-traiter.html`, sur sa copie 1d et sur les fenêtres « Refuser ».
- **L'exemple des fenêtres** s'accorde désormais avec cette facture : motif QTE_ERR, précision « 10 smartphones reçus, la facture en compte 12. ». Avant, il parlait de chargeurs à 10 %.
- **`N9.4-facture-recue-refusee.html`**, dans 09 et 1d, montre une autre facture, FLA-2027-77120, avec le motif « Taux de TVA erroné ». Elle ne contredit rien.
- **`images-module-09/LISEZMOI.md`** n'a pas changé depuis 9e5a6807. Sa l. 93 décrit la fenêtre comme elle est.
- **Sur C18 et C19**, « Aucun motif choisi : le refus est refusé en alerte claire » est enfin ce que l'écran montre.
- La vague n'a créé aucune contradiction.

## Points bloquants

Aucun.

## Points non bloquants

1. **W29g-C16 à C19**, fenêtre « Refuser » d'une facture reçue :
   - pages :
     - `images-module-09/N9.4-refuser-la-facture.html` ;
     - `images-module-09/N9.4-refuser-sans-motif.html` ;
     - leurs copies `images-module-1d/images-module-09-N9.4-refuser-la-facture.html` et `images-module-1d/images-module-09-N9.4-refuser-sans-motif.html` ;
   - changements en plus des consignes :
     - aide de la liste des motifs ;
     - exemple accordé à la facture ;
     - sur C18 et C19, l'erreur « Choisissez le motif du refus. » et le code qui n'est plus en erreur ;
   - ils sont gardés et nommés dans la bande (coordination l. 45), et sont à montrer à l'éditeur ;
   - écart qui existait déjà à 9e5a6807, avant comme après la vague : `images-module-09/LISEZMOI.md` l. 94 dit que « Refuser la facture » reste grisé, alors que la bande de la page dit « reste sans effet » et que le bouton n'a pas d'attribut `disabled`.
2. **Cadres intérieurs qui défilent de côté à 1 280 px**, déjà là et identiques à 9e5a6807, hors des consignes :
   - W29h-C2 `images-module-1d/images-module-09-exemples-X9.0-factures-recues-exemples.html` et W29h-C3 `images-module-09-exemples/X9.0-factures-recues-exemples.html` (`cx-tw` 923 > 920) ;
   - W29i-C5 `images-module-06/N6.10-caisses-etablissement-montreuil-vu-s-haddad-prop.html` (`tw` 930 > 924) ;
   - W29j-C4 `images-module-26/N26.20-caisse-securisee-panneau-etablissement-vue-s-had.html` (`tw` 944 > 924) ;
   - huit variantes en tout, en clair et en sombre ;
   - la porte ne voit pas ces défilements ; ils sont à corriger dans un lot à venir.
3. **Marques de travail ôtées sur 83 entrées.** Quand le modificateur `ajout--sans-marge` garde sa marge en ligne, l'espace de l'ancien cadre reste. Exemple : la fenêtre « Retirer » de W29e-C9 (`images-module-1d/images-remises-p1-p2-PR4-retirer.html`) a un espace plus large entre ses deux paragraphes. La mise en page est celle d'avant, sans le cadre. Rien n'est faux.
4. **Restes des vagues B et C, hors de la vague A** :
   - `donnees-fixes-des-images.md` l. 47 (Claire D., Cabinet Exemple, « Je vends moi-même ici ») : W28a, vague C, Q27 ;
   - les 3 pages PR6 du cabinet : W28, vague C ;
   - les 6 pages d'inscription de la vague C à 6 étapes (Q19) ;
   - les 38 menus de propriétaire des vagues B et C sans « Caisse » en tête ;
   - N22.2, page de l'API à retirer (Q2) ;
   - les « moi-même ici » des pages B(W29) et C(W29).
5. **Citation morte déjà là** à 9e5a6807 : « developpement.md l. 35 » dans la bande des 13 pages du site public, dont SP3 (W27i-C24) ; point 9 du tour 1.
6. **G = 93 liens** à relier dans la maquette cliquable après le commit (coordinateur).
7. **Fichiers texte à commiter**, rien d'ajouté par la vague, tout déjà à HEAD :
   - adresses fictives en `.example` et `exemple.fr` ;
   - « magasin » dans 6 documents : `images-module-06/LISEZMOI.md`, `images-module-1/LISEZMOI.md`, `images-module-2/LISEZMOI.md`, `images-module-2/TEXTES.md`, `images-module-22/LISEZMOI.md`, `images-remises-p1-p2/remise.json` ;
     - presque toujours pour dire que le mot n'apparaît pas, ou qu'il a été remplacé par « établissement » ;
     - `images-module-2/LISEZMOI.md` l. 259 cite en plus un ancien message du PILIQI existant qui contient « magasins », comme texte périmé à remplacer (question 10) ;
   - un chemin du dossier de travail de la session dans `site-public/LISEZMOI.md` l. 171 (ce n'est pas un identifiant de modèle).
8. **Copie de sauvegarde des études** (`etudes/travail-en-cours/`, 69 072 fichiers hors commit) : elle se refait à chaque sauvegarde. Il faut la recompter juste avant le commit et mettre à jour son bloc de `hors-commit-vague-a.txt` si elle a bougé. Aujourd'hui, le compte tombe juste.
9. **Bulle fixe hors de l'écran à 390 px**, déjà là et identique à 9e5a6807 : sur W29c-C20 (`images-module-1d/images-remises-p1-p2-A-creation-bulle.html`), la bulle `.pop` du territoire est placée en dur (haut 624 px, gauche 721 px). À 390 px, elle est donc hors de l'écran ; à 1 280 px, elle est à la même place qu'avant.
10. **REF-1** (W29f-C2, `images-module-1d/REF-1-menu-proprietaire-espace-de-la-societe.html`) : le texte « À quoi sert cette page » dit encore « aux entrées de « Avec votre cabinet » », alors que le menu dit « Mon cabinet ». C'était déjà le cas à 9e5a6807, et l'entrée ne demandait que la citation de la bande.
11. **Bande de W27i-C1** : elle garde la ligne « seuls les blocs encadrés en pointillés s'y ajoutent », suivie de la ligne « Changé · le cadre en pointillés qui marquait l'ajout est ôté ». Ce n'est pas faux, mais c'est à alléger.
    - Aucune autre bande des 83 entrées dont les marques ont été ôtées ne parle encore d'un cadre.
    - W27i-C13 et C14 disent seulement que leurs cadres sont ôtés.

## Écarts de ma part

- Une commande lancée en arrière-plan était mal composée. Une de ses deux parties a tourné dans le dossier du logiciel et y a écrit un journal à moi, `o-mesure-avant.log`. Je l'ai effacé aussitôt (c'était mon propre fichier) et j'ai relancé avec des chemins absolus. Le dépôt du logiciel est propre (`git status` vide, HEAD 84734c3d).
- La porte, lancée comme demandé, a réécrit `V/empreintes-w29-avant-dessin.json` avec les mêmes octets. Aucun autre fichier n'a été écrit hors de `tour2/`, à part ce compte rendu.
- `cap-lot.sh` n'a pas été lancé, ni aucune chaîne de la maquette cliquable.
