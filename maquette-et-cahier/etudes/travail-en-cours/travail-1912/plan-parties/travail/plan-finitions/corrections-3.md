# Corrections 3 des finitions : défauts de la vérification 3

Ce compte rendu reprend chaque point de `travail/plan-finitions/verification-3.md`. La vérification ne relève aucun
défaut bloquant, mais trois remarques non bloquantes. Chaque remarque est faite ou écartée, avec sa preuve.
`C3/` désigne `travail/plan-finitions/corrections-3/`, qui contient toutes les preuves.

Règles lues au commit 84734c3d. Maquette et cahier lus au commit 9e5a6807, par `git show` : rien n'y a été écrit.

## Bilan

| Point de la vérification 3 | Sort | Preuve principale |
|---|---|---|
| Remarque 3 : C11 donne la ligne sans l'en-tête (`:101` pour la ligne 109) | Fait (point 1) : cause corrigée dans `outils/assembler.py`, et règle écrite dans `CONSIGNES.md:220`. En relisant les repères recopiés, un repère imprécis a aussi été corrigé à `a-realigner.md:181` | Le cas de la vérification passe de `:101` à `:109`. Sur 7 fautes posées, les 7 lieux sont égaux à `grep -n`. Parties d'essai : 168 lieux justes sur 168 (ancien outil : 28 faux) |
| Remarque 1 : N17.10 a changé de partie | Écartée (point 2) : rien ne change dans le plan. Le menu « TVA » allumé, erreur de dessin, est à reporter au prochain lot de dessin | `C3/n17-10-menus.txt`, lu à 9e5a6807 |
| Remarque 2 : `.pyc` dans `historique/` | Écartée (point 3) : la cause est corrigée depuis la correction 2, et l'effacement attend l'accord de l'éditeur | Heure inchangée, 06:33:24 (`C3/pyc-avant.txt`, `C3/pyc-apres.txt`). Rien n'a été écrit dans `historique/` |
| Notes de méthode du vérificateur | Sans objet | Ce sont des notes sur sa propre méthode, pas des défauts |

## Méthode

- **Instantanés.** Pris à 07:53:57 UTC (`C3/instantane-heure.txt`) :
  - le plan hors `C3/`, 12 918 fichiers (`C3/instantane-avant.md5`) ;
  - `retires/plan-finitions/`, 237 fichiers (`C3/instantane-retires-avant.md5`) ;
  - le contenu de `/dev/shm` (`C3/devshm-avant.txt`) et le cache d'`historique/` (`C3/pyc-avant.txt`).
- **Copies d'avant.** `outils/assembler.py`, `CONSIGNES.md` et `travail/plan-socle/a-realigner.md` avaient déjà leur
  copie dans `retires/plan-finitions/` (04:28, 04:36 et 04:41, état d'avant les finitions) : aucune nouvelle copie n'y a
  été faite pour eux. Leur état d'avant cette correction est aussi gardé dans `C3/avant/`.
- **Essais.** Ils tournent sur deux racines copiées, avec les mêmes `donnees/`, `decoupage/`, `sortie/` et `parties/` :
  - `C3/racines/avant/`, avec l'ancien `assembler.py` ;
  - `C3/racines/nouveau/`, avec le nouveau.

  La porte réelle n'a tourné que sur les deux communs, une fois la correction prouvée.
- **État des racines d'essai.** T1, T2 et T4 ont tourné avant T3. Depuis T3, les deux racines portent dans leur
  `sortie/commun/` les 7 fautes de `fautes-posees.tsv`, et leur porte des communs y rend donc le code 1.
  - Pour refaire T1, T2 ou T4, il faut d'abord recopier `sortie/` depuis le plan.
  - Pour refaire T3, il faut repartir de racines neuves, car l'outil de mutation refuse une faute déjà posée.
- **Python.** Toujours `python3 -I -B`. Aucun essai SQL : rien de SQL n'a changé, et aucune grappe n'a été créée.
- **Deux incidents, tous deux réparés.**
  - **Cache recompilé.** Un contrôle de syntaxe par `python3 -I -B -m py_compile` a réécrit
    `outils/__pycache__/assembler.cpython-313.pyc` à 07:54:18 : `py_compile` écrit son cache même avec `-B`.
    - La copie d'avant manquait dans `retires/`. J'en ai retrouvé les octets d'origine (empreinte e6e2dc7e…, celle de
      `C3/instantane-avant.md5`) dans `travail/plan-finitions/copie-n3/outils/__pycache__/`.
    - Je les ai copiés, heure d'origine gardée (02:33:38), dans
      `retires/plan-finitions/outils/__pycache__/assembler.cpython-313.pyc`, puis remis en place.
    - Le fichier recompilé est gardé dans `C3/pyc-compile/`. Le fichier du plan est identique à l'instantané. Seule
      l'heure du dossier `outils/__pycache__/` a bougé.
    - Ensuite, aucun contrôle ne s'est fait par `py_compile`.
  - **Fichier effacé puis refait.** Un fichier de travail que j'avais écrit moi-même quelques secondes plus tôt,
    `C3/soeur-derniere-lue.html`, a été effacé par erreur. Il n'existait pas avant cette correction. Je l'ai refait à
    l'identique : c'est la sortie de
    `git show 9e5a6807:…/N17.10-noter-un-depot-fenetre-proprietaire.html`, qui donne toujours les mêmes octets.

## Point 1 : C11 donnait la ligne sans l'en-tête (remarque 3) — fait

### Cause

`assembler()` contrôle le texte de chaque fichier de `sortie/` après `sans_entete`, qui ôte l'en-tête YAML et les
lignes vides qui le suivent.

- `citations()` numérote les lignes de ce texte. C11 et C12 (`controler_citations`) et C22 (`controler_termes`,
  `assembler.py:937`) donnaient ce numéro, mais sous le nom du fichier de `sortie/`.
- Le repère était donc trop petit du nombre de lignes ôtées : 8 pour `tables-de-la-base.md`, 5 pour ses annexes,
  10 pour `tableau-de-bord.md` et 29 pour `charges.md`.
- Le défaut touchait aussi C12 et C22, pas seulement C11.

### Correction

Elle est faite dans `outils/assembler.py`, qui passe de 1 359 à 1 368 lignes.

- **Nouvelle fonction `lignes_otees(brut)`** (`assembler.py:1132`). Elle rend autant de fins de ligne que
  `sans_entete` en ôte : `brut[:len(brut) - len(sans_entete(brut))].count('\n')`.
- **`assembler()` garde le texte brut de chaque annexe** (`bruts_annexes`, `:1154-1155`). `annexes_sortie` reste le
  même texte sans en-tête qu'avant.
- **La liste `textes` des contrôles** (`:1222-1223`) donne à chaque texte, en tête, ses lignes d'en-tête sous forme de
  lignes vides. Les lieux de C11, C12 et C22 deviennent donc ceux du fichier de `sortie/`, en-tête compris.
- **Ce qui ne change pas.**
  - `principal` et `annexes_sortie` servent à l'assemblage et aux autres contrôles, et restent tels quels.
  - `citations()` aussi : `reecrire_citations` se sert de `c['ligne']` comme index dans le texte sans en-tête.
  - `controler_contrats` lit seulement des comptes et des présences, que des lignes vides en tête ne changent pas.
- **Lignes citées par les comptes rendus.** Rien n'est ajouté avant la ligne 1132 : `assembler.py:18`, `:37` et
  `:468`, cités par `corrections-2.md`, ne bougent pas.
- **`CONSIGNES.md:220`** (ligne de `assembler.py`, dans « Outils et porte ») se termine maintenant par : « Un lieu
  `<fichier>.md:N` que donne la porte (C11, C12, C22) est la ligne N du fichier de `sortie/`, en-tête compris. »
  Le fichier garde ses 276 lignes, et aucune autre ligne ne change.
- `outils/fusionner_propositions.py` numérote déjà le texte brut, en-tête compris (`pc.numero_de_ligne`). Il n'a
  pas ce défaut et n'est pas touché.

### Preuves

Elles sont toutes faites sur les racines copiées.

**T1. Porte des communs, sans faute** (`C3/t1/`).

- Les deux outils rendent le code 0, avec 0 problème et 0 avis. Leurs sorties sont identiques, aux chemins près.
- Les fichiers assemblés de `parties/commun/` et les fichiers `donnees/porte-commun-*.txt` des deux racines sont
  identiques aux fichiers réels.

**T2. `--citations-en-blocs`** (`C3/t2/`, vers des dossiers à part).

- Les fichiers assemblés en blocs sont identiques entre l'ancien et le nouvel outil (`diff -r` vide), et les consoles
  aussi, aux chemins près.
- La réécriture en blocs n'est donc pas touchée.

**T3. Fautes posées** (`C3/outils/muter_communs.py`, `C3/t3/`). Sept fautes sont posées dans des lignes existantes,
sans ajouter ni retirer de ligne : C11 entre accents graves, C11 fichier inconnu, C12 et C22, dans
`tables-de-la-base.md` (en-tête de 8 lignes) et dans `tables-de-la-base.donnees-2.md` (en-tête de 5 lignes).

| Faute (ligne de `grep -n`) | Ancien outil | Nouvel outil |
|---|---|---|
| C11 accents, `tables-de-la-base.md:109` (le cas de la vérification) | `:101` | `:109` |
| C11 inconnu, `tables-de-la-base.md:79` | `:71` | `:79` |
| C12, `tables-de-la-base.md:71` | `:63` | `:71` |
| C22, `tables-de-la-base.md:75` | `:67` | `:75` |
| C11 accents, `tables-de-la-base.donnees-2.md:160` | `:155` | `:160` |
| C12, `tables-de-la-base.donnees-2.md:350` | `:345` | `:350` |
| C22, `tables-de-la-base.donnees-2.md:378` | `:373` | `:378` |

- **La preuve stricte** est l'égalité de chaque lieu du nouvel outil avec le `grep -n` de la faute posée (tableau
  ci-dessus).
- **Le contrôle du décalage** passe sur les 6 lignes : chaque ligne de l'ancienne sortie, décalée de l'en-tête de son
  fichier, est égale à la nouvelle. L'outil de vérification compte lui-même ce décalage, sans `sans_entete`.
- **`C3/outils/verifier_lieux.py`** relit aussi chaque lieu dans le fichier de `sortie/` :
  - nouvel outil : 7 justes sur 7, code 0 ;
  - ancien outil : 6 faux sur 7.

  Ce test de contenu est large, et ne sert que d'appoint. Pour la forme « accents graves », il accepte toute ligne qui
  porte un accent grave et un `.md:N`, même séparés. Le seul « juste » de l'ancien outil, `tables-de-la-base.md:101`,
  passe pour cette raison : la ligne porte `` `journal_audit` `` et `cahier/2/journal_audit.md:30`, sans être une
  faute (la porte réelle n'y trouve aucun problème C11).

**T4. Les trois parties d'essai, en `--porte-seule`, sur les copies** (`C3/t4/`).

- Les deux outils rendent le code 1, avec les mêmes problèmes par contrôle pour chaque partie.
- Hors C11, C12 et C22, chaque ligne est identique.
- Les 19 lignes C11, C12 et C22 ne diffèrent que par leurs repères, décalés de l'en-tête de leur fichier :
  - +10 pour `tableau-de-bord.md` ;
  - +29 pour `charges.md` ;
  - 0 pour `factures.md` et pour toutes les annexes des essais, qui n'ont pas d'en-tête (`C3/t4/verif-decalage.txt`).
- **Relecture des lieux** (`C3/t4/verif-lieux-*.txt`), avec le même test large qu'en T3 :
  - nouvel outil : 168 justes sur 168 ;
  - ancien outil : 140 justes et 28 faux, tous dans `tableau-de-bord.md` (27) et `charges.md` (1).

  Ces 168 lieux sont ceux que la porte affiche, soit 12 au plus par message C11 et 15 par message C22. Ce ne sont pas
  toutes les citations refusées. La preuve stricte de T4 est le contrôle du décalage, qui porte sur chaque ligne.

**Repères déjà recopiés.** J'ai relu dans `sortie/`, par `sed -n`, chaque ligne des parties d'essai que cite
`travail/plan-socle/a-realigner.md`.

- **16 repères de forme `fichier.md:N`** :
  - `a-realigner.md:176` (deux), `:190`, `:197`, `:248`, `:275`, `:278`, `:288`, `:289`, `:306`, `:341`, `:368`,
    `:381`, `:383`, `:390` et `:391` ;
  - chacun tombe sur la ligne dont parle `a-realigner.md`. Par exemple, `factures.donnees.md:110` porte bien
    `etablissements.md:42`, et `tableau-de-bord.md:141` dit bien « N15.5 avec L52 ».
- **6 repères écrits « ligne N »** (`:135`, `:181`, `:182`, `:236`, `:237` et `:332`) : `charges.md` lignes 68 et
  119, `charges.donnees-3.md` « lignes 151 et suivantes », `factures.md` lignes 101 et 86, `tableau-de-bord.donnees.md`
  ligne 59.
  - Tous sont justes, sauf un : « Les points D1 et D3 de `charges.donnees-3.md` (lignes 151 et suivantes) »
    (`a-realigner.md:181`). Dans le fichier, D1 est à la ligne 149 et D3 à la ligne 151.
  - Ce n'est pas un effet de la porte, car l'annexe n'a pas d'en-tête. Le repère est seulement imprécis.
  - Je l'ai corrigé sur place en « (lignes 149 et 151) ». La copie d'avant est dans `retires/plan-finitions/`
    (04:41) et dans `C3/avant/`. Le fichier garde ses 415 lignes, et aucune autre ligne ne change.
- Une recherche des `:N` abrégés qui suivraient `charges.md` ou `tableau-de-bord.md` sur une même ligne ne trouve rien.
- **Les repères comptés depuis la porte.** Ceux de `tableau-de-bord.md` et de `charges.md` sont comptés sur le
  fichier, en-tête compris : ils ne viennent pas de l'ancienne porte. Les autres visent des fichiers sans en-tête, où
  l'ancien et le nouveau repère sont les mêmes :
  - `factures.md`, fichier principal sans en-tête ;
  - les annexes ;
  - `tableau-de-bord.corrections-3.md`, fichier de travail.
- Hors la ligne 181, rien n'est donc à corriger dans ce fichier.

**Sorties de porte des parties d'essai.** `donnees/porte-etablissement-tableau-de-bord.txt` et
`donnees/porte-societe-charges.txt` (04:35) gardent les anciens repères de leur fichier principal, trop petits de 10
et de 29 lignes.

- Elles ne sont pas réécrites, puisque les parties d'essai ne se touchent pas ici.
- Le réalignement relancera leur porte et les refera.
- `donnees/porte-etablissement-factures.txt` est juste, car `factures.md` n'a pas d'en-tête.

## Point 2 : N17.10 a changé de partie (remarque 1) — écartée

**Relu à 9e5a6807** (`C3/n17-10-menus.txt`, `C3/n17-10-lecture.txt`, page dans `C3/n17-10.html`).

- Pour les menus, seul `C3/n17-10-menus.txt` fait foi : il prend le texte entier de chaque élément `class="ni on"`.
- Les dernières lignes de `C3/n17-10-lecture.txt` viennent d'un premier essai par `grep`. Il tronquait l'élément, et
  il y donne un menu vide à `impots-et-taxes-expert-comptable-declare`, ce qui est faux.
- `C3/soeur-derniere-lue.html` est la page `noter-un-depot-fenetre-proprietaire`, lue par `git show`.

- **`N17.10-noter-un-depot-fenetre-expert-comptable-declare.html`.**
  - Titre « Noter un dépôt · expert-comptable déclaré », h1 « Impôts et taxes », h2 « Noter un dépôt ».
  - Natures proposées : « Liasse fiscale 2027 (2065 et annexes) », « Déclaration de résultats (2031 ou 2035) » et
    « Comptes déposés au greffe ». La page dit aussi « PILIQI ne transmet pas la liasse ».
  - Menu allumé (`class="ni on"`) : « TVA ».
- **Quatre pages sœurs N17.10**, rangées à societe/impots-et-taxes : `impots-et-taxes-depot-note`,
  `impots-et-taxes-expert-comptable-declare`, `noter-un-depot-fenetre-proprietaire` et
  `impots-et-taxes-depot-note-expert-comptable-declare`. Toutes ont le h1 « Impôts et taxes » et le menu allumé
  « Impôts et taxes ».

**Pourquoi l'écarter.**

- Le rangement à societe/impots-et-taxes est juste : le contenu de la page est un dépôt d'impôt.
- Le déplacement est voulu (point 5 de `corrections-1.md`) et déjà justifié (point 2 de `corrections-2.md`). C'est le
  seul déplacement.
- Revenir à societe/tva remettrait la page dans une partie fausse. Le découpage n'est donc pas touché.
- `pages-w26.md:326` dit déjà que la page est depuis dans societe/impots-et-taxes. Rien n'est à annoter.

**Ce qui reste, à reporter au prochain lot de dessin.** Le plan n'a aucune liste durable des défauts de dessin, et
`notes/` comme la maquette sont interdits d'écriture ici. Le défaut est donc dit ici et dans le compte rendu remis à
l'appelant :

- page `maquette-et-cahier/en-cours/images-module-17/N17.10-noter-un-depot-fenetre-expert-comptable-declare.html` ;
- le menu allumé est « TVA » ;
- il doit être « Impôts et taxes », comme les quatre pages sœurs ;
- la page de fond et le reste de la fenêtre sont justes.

## Point 3 : `.pyc` dans `historique/` (remarque 2) — écartée

- **Cause déjà corrigée** (point 3 de `corrections-2.md`) :
  - `CONSIGNES.md:32` demande `python3 -I -B` ;
  - `outils/boutons_hors_releve.py:40` fixe `sys.dont_write_bytecode` avant d'importer `base_ecrans` d'`historique/` ;
  - c'est le seul outil du plan qui importe un module hors du plan. Les autres (`donnees_ecrans.py`, `fiche_ecrans.py`,
    `appliquer_decoupage.py`) ne font que lire des fichiers d'`historique/`.
- **Rien n'a été réécrit.** Après tous mes passages, `historique/parties/outils/__pycache__/base_ecrans.cpython-313.pyc`
  garde son heure de 06:33:24 (`diff` vide entre `C3/pyc-avant.txt` et `C3/pyc-apres.txt`). `find historique -newer`
  ne trouve rien depuis le début de cette correction.
- **Effacement écarté.** Rien ne s'efface ici. Le fichier est sans effet sur le plan, et son retrait attend l'accord
  de l'éditeur.

## Contrôles de fin

- **Porte réelle des communs** (`python3 -I -B outils/assembler.py commun/tables-de-la-base
  commun/securite-de-la-base`, `C3/finale/porte-communs-reelle.txt`) :
  - code 0, 0 problème, 0 avis ;
  - tailles : tables-de-la-base 33 479, annexes 32 868, 31 390 et 33 859, securite-de-la-base 20 594 ;
  - les 12 fichiers de `parties/commun/` et `donnees/porte-*.txt` gardent leur empreinte (`C3/finale/md5-porte-avant.txt`,
    12 OK). Seule leur heure a changé.
- **Porte du découpage**, sur une copie (`C3/racine-decoupage/`) :
  - code 0 : 151 parties, 48 communs, 4 451 lignes de règles, 3 641 écrans, 0 problème ;
  - console identique à celle de la correction 2 ;
  - chaque fichier de `donnees/` et de `decoupage/` de la copie est identique au réel.
- **Fusion à blanc** (`C3/finale/fusion-a-blanc.txt`) :
  - code 1, 5 parties, 37 actions, 0 défaut de forme, 35 avis et 3 conflits, « rien écrit » ;
  - identique à celle de la correction 2 ;
  - `donnees/` et `decoupage/` sont inchangés (`C3/finale/md5-avant-fusion.txt`) ;
  - ces 3 conflits sont ceux qu'on connaît, réglés par le réalignement de factures. Les « 32 conflits » de la consigne
    viennent d'une fusion à blanc plus ancienne, faite avant les corrections du socle (`finitions-socle.md:225-228`) ;
  - le registre réel n'est pas fusionné.
- **Parties d'essai** : `md5sum -c travail/plan-finitions/md5-essais-debut.txt` donne 45 OK sur 45.
- **Changements dans le plan.** Entre `C3/instantane-avant.md5` et l'état final (`C3/instantane-apres.md5`,
  `C3/changes.txt`), trois fichiers seulement changent de contenu, et aucun n'est retiré :
  - `outils/assembler.py` ;
  - `CONSIGNES.md`, à sa ligne 220 ;
  - `travail/plan-socle/a-realigner.md`, à sa ligne 181.

  `corrections-3.md` et `C3/` sont nouveaux. Le `.pyc` de `outils/__pycache__/` est revenu identique à l'instantané
  (voir « Incidents »).
- **`retires/plan-finitions/`** reçoit un seul fichier, `outils/__pycache__/assembler.cpython-313.pyc`. C'est la copie
  d'avant de l'incident.
- **Rien d'écrit ailleurs.**
  - `/home/user/piliqiediteur` est propre, à 84734c3d.
  - Rien n'est écrit dans la maquette ni dans `notes/`.
  - `/dev/shm` est inchangé.
- **Adresses e-mail et identifiants de modèle d'IA.** La recherche ne respecte pas la casse (`grep -noiIE`, touches
  dans `C3/scrutation.txt`).
  - **Motifs cherchés :** une adresse e-mail, et le préfixe ou le nom de famille des modèles d'IA connus. Les noms ne
    sont pas recopiés ici, pour qu'aucun fichier ne les porte.
  - **Fichiers lus : 54** (`C3/fichiers-a-scruter.txt`) :
    - `outils/assembler.py`, `CONSIGNES.md`, `travail/plan-socle/a-realigner.md` et ce compte rendu ;
    - chaque fichier de `C3/` hors des copies de racine (`racines/`, `racine-decoupage/`), qui reprennent le plan tel
      quel ;
    - y compris `n17-10.html`, `soeur-derniere-lue.html` et les instantanés.

    Seul le `.pyc` gardé dans `C3/pyc-compile/`, fichier binaire, est sauté par `-I`.
  - **Résultat :** toutes les touches sont le chemin `/tmp/claude-0/…` (déjà dans `CONSIGNES.md:12` à `:16` et dans
    les sorties d'outils), qui n'est pas un identifiant de modèle. Il n'y a aucune adresse e-mail, même fictive, dans
    les deux pages copiées de la maquette.

## Observation hors de la vérification 3

`--citations-en-blocs` sur `commun/tables-de-la-base` donne C04 (`C3/t2/porte-blocs-*.txt`).

- La réécriture en « partie, bloc » allonge l'annexe `tables-de-la-base.donnees.md` à 34 558 caractères, pour une
  cible de 34 500.
- L'ancien outil le donne à l'identique : ce n'est pas un effet de cette correction.
- Ce mode ne sert que pour le jour où le plan remplacera les fichiers de thème, et la porte normale reste à 0. Je le
  signale sans rien changer.
