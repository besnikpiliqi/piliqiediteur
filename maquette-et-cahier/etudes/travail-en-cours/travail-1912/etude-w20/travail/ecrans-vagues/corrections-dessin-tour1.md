# Vague A : corrections du dessin, tour 1

Source : `travail/ecrans-vagues/verification-dessin-tour1.md` (verdict « Aucun défaut bloquant », 10 points non bloquants). Règles relues à 84734c3d. Maquette à 9e5a6807. Rien n'a été commité, poussé ni publié. La maquette cliquable n'a pas été touchée, pas plus que les copies « avant » de la porte (`P29/avant/<lot>/…`, `W/travail/W27/avant/W27i/…`).

Copies « avant » de chaque fichier existant que j'ai changé : `travail/ecrans-vagues/copies-avant/corrections-tour1/`, à plat, `/` remplacé par `__`. Il y en a 62 :
- les 10 pages et leurs 4 images ;
- `images-module-1/index.html` ;
- les 5 comptes rendus `LISEZMOI-ECH-W29b/c/d/g` et `-W27i` ;
- `coordination-dessin.md` ;
- les 3 `rapport-cumule.json` de `dessin-1d/ECH-W29b`, `W29c` et `W29g` ;
- `hors-commit-vague-a.txt` ;
- `o-porte-lot-w29.txt`.

Outils du tour, hors de la maquette, dans `scratchpad/corr-tour1/outils/` :
- `bandes.py` ajoute une ligne de bande et vérifie que la page privée de sa bande reste identique octet pour octet ;
- `lisezmoi.py` et `coordination.py` font des remplacements exacts, à un seul endroit chacun ;
- `vdiff.py` compare le texte visible et le HTML de deux pages ;
- `listes.py` compare `git status -z` aux trois listes.

## Bilan

Sur les 10 points :
- 4 sont faits (1, 3, 4 et 10, premier tiret) ;
- 1 est vrai en partie : le style de W27i-C1 du point 2 est gardé ; il est nécessaire et était déjà consigné, et j'ai complété la consigne ;
- 1 est vrai, mais sa correction est renvoyée à un lot suivant : le point 9, noté dans `coordination-dessin.md` ;
- 4 sont écartés : les points 5, 6, 7 et 8, ainsi que les tirets 2 et 3 du point 10.

Porte relancée : A, B, C, D, E et F à 0, « Reste à dessiner » à 0, G à 93 (les liens à relier après le dessin, attendus).

## Point par point

### 1. W29g-C16 à C19, fenêtre « Refuser » : fait

Vrai. J'ai comparé chaque page à sa copie `avant/W29g/` (`vdiff.py`). Le dessin a fait quatre changements :
- **Sur les 4 pages, l'aide de la liste des motifs.** « Liste de l'annexe 7 … restent à vérifier dans la norme XP Z12-012. » devient « Les motifs sont ceux de la liste officielle des motifs de refus. ».
- **Sur les 4 pages, la précision.** « Le taux de TVA des chargeurs est de 20 %, la ligne indique 10 %. » devient « 10 smartphones reçus, la facture en compte 12. ».
- **Sur C16 et C17, le motif choisi.** QTE_ERR remplace TX_TVA_ERR.
- **Sur C18 et C19, l'état de la fenêtre.**
  - Aucun motif n'est choisi, et l'erreur « Choisissez le motif du refus. » s'affiche sous la liste.
  - Le champ du code n'est plus en erreur.
  - L'aide du code devient « Confirmez avec le code à 6 chiffres. » (vu sur C19 comme sur C18).

Ces changements accordent l'écran à `facture-electronique.md` l. 35, à la facture DM-2027-118452 (une seule ligne de 12 smartphones à 20 %) et à la première ligne de la bande (« Aucun motif choisi : le refus est refusé en alerte claire »). Je les ai gardés (décision de Claude, option recommandée). Seul manquait leur nom dans la bande.

Ce que j'ai fait :
- **Une ligne « Changé » de plus, à la fin de la bande de chaque page.** Sur C16 et C17 : « fenêtre « Refuser » : sous la liste des motifs, « Les motifs sont ceux de la liste officielle des motifs de refus. » remplace une note de travail ; l'exemple s'accorde avec la facture, une seule ligne de 12 smartphones à 20 % : motif « Quantité facturée incorrecte (QTE_ERR) » et précision « 10 smartphones reçus, la facture en compte 12. » (facture-electronique.md l. 35). » Sur C18 et C19, une ligne de même forme nomme en plus l'absence de motif, l'erreur affichée et le code qui n'est plus en erreur.
- **`LISEZMOI-ECH-W29g.md`.** Il dit que les quatre pages nomment ces changements dans leur bande.
- **`coordination-dessin.md`.** C16 à C19 sont à montrer à l'éditeur sur la page de revue, et le paragraphe d'erreur de C18 et C19 est à prendre en compte au reliage.

Preuves :
- La porte, section C, ne relève aucun problème : chaque page a une ligne « Changé » nouvelle qui cite une règle de sa raison, et aucune citation ne tombe au-delà de la fin d'un fichier. La ligne citée, `facture-electronique.md` l. 35 (« Refuser » demande un motif de la liste officielle des motifs de refus), est relue à la main à 84734c3d.
- `bandes.py` a vérifié que chaque page privée de sa bande est identique octet pour octet à sa copie. Les pages ont grandi de +414 octets pour C16 et C17, de +540 pour C18 et C19.
- J'ai regardé l'image `N9.4-refuser-sans-motif-clair-1280.webp` : la bande compte 8 lignes, et la fenêtre est la même.

### 2. CSS ajouté dans le style des pages : vrai en partie, rien à changer

Les pages W29d-C24 et C25, W29i-C7, W29j-C12, W27i-C24 et W29j-C2 suivent la décision de la préparation, déjà consignée. Le vérificateur ne demande rien pour elles, et je n'ai rien changé.

**W27i-C1 : deux affirmations du vérificateur sont fausses.**
- **« Le tableau tient à 1 280 px avec ou sans lui » est faux.** J'ai mesuré à 1 280 px, avec `travail/W27/mesure-c1.js` (Chromium), le cadre « tw compact deb-a » du tableau de TVA, qui défile de côté (`overflow-x:auto`) :

  | Page | Largeur du tableau | Largeur du cadre |
  |---|---|---|
  | Page à 9e5a6807 | 477 px | 420 px |
  | Page actuelle, sans le style ajouté | 477 px | 420 px |
  | Page actuelle | 420 px | 420 px |

  Sans ce style, le tableau défile de côté dans son cadre. Cela va contre la consigne « les tableaux tiennent à 1 280 px sans défilement de côté ». La porte ne le voit pas, parce qu'elle ne mesure que le défilement de la page entière.
- **« Consigné nulle part » est faux.** `LISEZMOI-ECH-W27i.md` disait déjà : « La page des déclarations de l'exercice resserre les cellules de son tableau de TVA, qui tient ainsi à 1280 px sans défilement de côté. »

Ce que j'ai fait :
- J'ai gardé le style.
- J'ai ajouté la mesure et « (décision de Claude, option recommandée) » à cette phrase du compte rendu.
- J'ai ajouté une ligne à `coordination-dessin.md`, dans « Points des lots acceptés ou inscrits ».
- La page et ses images ne changent pas.

### 3. « Votre vente » ôté du récapitulatif, sans ligne de bande : fait, sur 6 pages

Vrai, et plus large que les deux pages que le vérificateur cite (C8 et C13). J'ai comparé chaque page à sa copie. Le même bloc « Votre vente » du récapitulatif s'ôte avec son « Modifier » sur six pages :
- W29b-C7, C8, C9 et C13 ;
- W29c-C10 et C19 (la création d'un établissement, étape 3).

Aucune ligne de bande ne le nomme sur aucune de ces six pages.

J'ai relu toutes les autres entrées de W29a à W29d dont la consigne fait disparaître « vente ». Chacune nomme déjà ce qu'elle ôte :
- « la carte de la vente … s'ôte » ;
- « le bloc de la vente s'ôte » ;
- « l'étape de la vente s'ôte » ;
- « la carte du propriétaire … sans interrupteur ».

La cause se limite donc à ces six pages.

Ce que j'ai fait :
- **Une ligne « Retiré » de plus, à la fin de la bande de chaque page.**
  - W29b : « le bloc « Votre vente » du récapitulatif et son « Modifier » ; les autres blocs gardent le leur : le propriétaire vend d'office dans chaque établissement choisi, sans case ni geste (comptes-et-equipe.md l. 33). »
  - W29c : la même ligne, mais « les autres cartes » au lieu de « les autres blocs », et « dans chaque établissement de sa société » au lieu de « dans chaque établissement choisi ».
- **Les comptes rendus.** `LISEZMOI-ECH-W29b.md` et `-W29c.md` (texte et lignes du tableau) disent que la ligne de bande nomme le bloc ôté.
- **`coordination-dessin.md`.** Une ligne de plus.

Preuves :
- `bandes.py` a vérifié que chaque page est identique hors de sa bande. Les pages ont grandi de +244 octets (W29b) et de +256 octets (W29c).
- J'ai regardé l'image `L3-lien-confirmation-clair-1280.webp` : la bande a ses deux lignes, et le récapitulatif garde deux « Modifier » (Propriétaire et Établissements).
- La porte, section C, ne relève aucun problème : « doit disparaître » absent, lignes de bande présentes, aucune citation au-delà de la fin d'un fichier. La ligne citée, `comptes-et-equipe.md` l. 33 (vente d'office du propriétaire), est relue à la main à 84734c3d.

### 4. Tranches de SP3 mal rangées : fait

Vrai. J'ai déplacé les 6 fichiers `SP3-facture-electronique-{clair,sombre}-390-{1,2,3}.webp` de `scratchpad/retires/vague-a/maquette-et-cahier/en-cours/site-public/` vers `scratchpad/retires/vague-a/site-public/`, comme les autres retraits (chemin relatif à `en-cours`).

Avant le déplacement, j'ai comparé l'empreinte sha256 de chaque fichier à celle de `git show HEAD:maquette-et-cahier/en-cours/site-public/<fichier>`. Les six sont égales, et je les ai relues après le déplacement. Exemples :
- `clair-390-1` : 046a7b13… ;
- `sombre-390-3` : f604e37d….

Rien n'est effacé. Les dossiers vides de l'ancien chemin restent. `coordination-dessin.md` l. 7 donne le nouveau chemin.

### 5. `donnees-fixes-des-images.md` l. 47 (Claire D., Cabinet Exemple) : écarté

Le point est vrai, mais le fichier relève du lot W28a, dans la vague C (Q27 de `questions.md`). J'ai noté le point dans « Reste » de `coordination-dessin.md`.

### 6. Six pages d'inscription de la vague C à 6 étapes : écarté

Q19 et `recouvrements.tsv` les placent dans la vague C. Le désaccord avec la vague A dure jusqu'à elle. Le point est noté dans « Reste ».

### 7. Pages hors de la vague A : écarté

Ce sont les pages des vagues B et C, et la page N22.2 de l'API, à retirer dans un lot de l'API (Q2). `recouvrements.tsv` les y range.

### 8. Section G, 93 liens à relier : écarté

Le reliage se fait après le dessin, dans la maquette cliquable, que ce tour ne touche pas. La porte en compte toujours 93.

### 9. « developpement.md l. 35 » dans les bandes du site public : vrai, renvoyé à un lot suivant

Vrai : la l. 35 est vide (la l. 34 est « ## Vitesse », la l. 36 la ligne de la vitesse). Cette citation est dans la bande de 13 pages du site public, dont une seule est de la vague A (SP3, W27i-C24). Elle était là avant la vague, et elle sort des consignes des entrées :
- `consignes-w27.md` : « Les autres citations des bandes restent telles quelles » ;
- `consignes-w29.md` : seule une ligne au-delà de la fin d'un fichier est refusée.

Corriger SP3 seule laisserait 12 pages en désaccord avec elle. J'ai donc inscrit dans « Reste » de `coordination-dessin.md` la correction des 13 pages ensemble, par un lot suivant (la l. 36) (décision de Claude, option recommandée). Les pages ne changent pas.

### 10. Trois écarts d'avant la vague

#### En-tête de l'index du module 1 : fait

Vrai, et la vague en est la cause. L'historique de l'index le montre :
- à d6c1a60e, l'index avait exactement 20 fiches, et son en-tête disait « 20 écrans … (80 images) » ;
- W20 (8fbabcff) a ajouté 10 fiches N1 sans toucher l'en-tête ;
- la vague a ôté quatre de ces 20 écrans : A-creation-etape-3, B-cocher-je-vends, C1 et C2.

`documents_a_jour.py` a écrit dans `images-module-1/LISEZMOI.md` « Seize écrans » et « 64 images », mais l'en-tête de l'index disait encore « 20 écrans … (80 images) ». Les autres index comptent les écrans acceptés, pas leurs fiches :
- module 2 : 95 écrans pour 111 fiches, passé par la vague de 97 à 95 ;
- module 06 : 128 écrans pour 177 fiches ;
- module 09 : 95 écrans pour 128 fiches.

Ce que j'ai fait :
- **L'en-tête.** Il dit désormais « 16 écrans, chacun en mode clair et sombre, à 1280 px et à 390 px (64 images, au facteur 2). », comme le LISEZMOI. Les 10 fiches N1 n'y sont pas comptées, comme les fiches en plus de l'index du module 2 (décision de Claude, option recommandée). C'est la seule ligne changée, la l. 63 de `images-module-1/index.html`, par un remplacement exact trouvé une seule fois (`assert s.count(a) == 1`) ; `vdiff.py` ne montre que ce changement de texte visible.
- **`LISEZMOI-ECH-W29d.md`.** Il le dit, puisque W29d-C15 est l'entrée de cet index.
- **`coordination-dessin.md`, point 2 de « Ce qui a été fait ».** Il ne cite plus que les index 2 et 22 comme écarts.
- **Pas de capture.** Une page d'index n'a pas d'image.

#### Compteurs des LISEZMOI « de leur date » : écarté

Q27 : « Les comptes rendus de lots passés … restent tels quels ».

#### Commentaire CSS « Étape 2 sur 4 » : écarté

C'est un commentaire invisible de la feuille de style commune, copié dans une soixantaine de pages : avec ou sans frise, figées ou hors de la vague A. Il ne dit rien de la page. Le changer irait contre « rien d'autre ne change » et toucherait des variantes figées.

## Captures

J'ai lancé `cap-lot.sh` depuis `en-cours`, avec le lot de chaque page, un dossier par appel :

| Lot | Dossier | Pages |
|---|---|---|
| ECH-W29g | `images-module-09` | N9.4-refuser-la-facture, N9.4-refuser-sans-motif |
| ECH-W29g | `images-module-1d` | images-module-09-N9.4-refuser-la-facture, images-module-09-N9.4-refuser-sans-motif |
| ECH-W29b | `images-module-2` | L3-lien-case-non-cochee, L3-lien-confirmation, L3-lien-trop-de-courriers |
| ECH-W29b | `images-module-2b` | L3-lien-adresse-introuvable |
| ECH-W29c | `images-module-1d` | images-module-1-A-creation-etape-4, images-module-24-E24.5-creation-derniere-etape-avant-la-validation |

Résultats :
- **Les 10 pages sont « ok ».** Elles ont chacune leurs 4 images, plus récentes que la page.
- **Les alertes sont vides avant et après pour les 10 pages.** Aucune alerte « contraste », « trop haute », « défilement de côté » ni « hors de l'écran ». Les autres entrées des trois `rapport-cumule.json` sont inchangées (22, 12 et 23 entrées).
- **Aucune nouvelle tranche `-390-N.webp`.**
- **Aucun PNG ne reste.** Les dossiers `png/` ne contiennent que `rapport.json`.

**Disque : la consigne n'a pas été respectée pour la première série.** Avant la première série (ECH-W29g, `images-module-09`), `df -h /` montrait 1,6 Go libres, moins que les 2 Go demandés. J'avais lancé `df` et la capture dans la même commande, sans arrêt sur le seuil. La capture est passée : 2 pages, environ 2 Mo écrits, alertes vides.

Le manque de place ne venait pas de mon travail. Peu après, à 07:46:57 UTC, un autre programme a déplacé l'archive `arbre-9e5a6807` vers `/dev/shm`, avec la note `arbre-9e5a6807-DEPLACE.txt` (« disque plein »). Il restait ensuite 4,7 Go.

Les quatre séries suivantes se sont lancées derrière un garde qui arrête tout sous 2 048 Mo libres, avec 4 758 à 4 759 Mo libres à chaque fois.

## Listes (`travail/W29-proprietaire-vend/`)

`git status --porcelain -uall -z` de la maquette compte 70 308 entrées : 1 041 « M », 90 « D » et 69 177 « ?? ».

| Liste | Fichiers | Changement |
|---|---|---|
| `a-commiter-vague-a.txt` | 1 122 (1 041 « M » et 81 « ?? ») | aucun |
| `a-retirer-vague-a.txt` | 90 « D » | aucun |
| `hors-commit-vague-a.txt` | 69 096 | bloc de la copie de sauvegarde refait |

Les 56 fichiers de la maquette que j'ai changés sont tous dans `a-commiter-vague-a.txt` :
- les 10 pages ;
- leurs 40 images ;
- l'index du module 1 ;
- les 5 comptes rendus.

Dans `hors-commit-vague-a.txt`, j'ai refait le bloc de la copie de sauvegarde `etudes/travail-en-cours`. Il passe de 66 507 à 69 072 fichiers : `sauvegarder.sh` refait cette copie, et un autre programme l'a changée depuis la vérification. Il y avait 8 802 fichiers en plus, sous `travail-1912/plan-parties/travail` et `travail-1912/etude-w20/travail`. Il y avait aussi 6 237 fichiers en moins, ceux de l'archive `arbre-9e5a6807` déplacée. Le nouvel en-tête du bloc donne :
- le nombre de fichiers ;
- l'heure du dernier fichier écrit, le 24/12/2026 à 07:46 UTC ;
- la consigne de le recompter avant le commit.

Les blocs de 21 et de 3 fichiers sont inchangés. Chacun de leurs fichiers est toujours « ?? ».

Les trois listes sont sans doublon et disjointes. Leur union fait 70 308 fichiers, exactement le `git status` : aucun en plus, aucun absent.

## Documents mis à jour

- **`images-module-1d/LISEZMOI-ECH-W29b.md`** : un remplacement dans le texte et quatre lignes du tableau.
- **`LISEZMOI-ECH-W29c.md`** : un remplacement dans le texte et deux lignes du tableau.
- **`LISEZMOI-ECH-W29d.md`, `-W29g.md` et `-W27i.md`** : un remplacement chacun.
- **`travail/ecrans-vagues/coordination-dessin.md`** :
  - « Ce qui a été fait », l. 7 : le chemin de SP3 ;
  - point 2 : l'index du module 1 ;
  - les copies du tour ;
  - « Nombres et listes » : les nouveaux nombres ;
  - « Points des lots » : C16 à C19 à montrer à l'éditeur, le style de W27i-C1 et sa mesure, les lignes « Retiré » des six pages ;
  - « Reste » : la citation l. 35 des 13 pages du site public, et les points 5 et 6, renvoyés à la vague C.

## Porte

Commande : `flock verif/porte.lock python3 -I verif/porte-lot-w29.py`. Sortie complète : `travail/W29-proprietaire-vend/o-porte-lot-w29.txt` ; la sortie d'avant est dans les copies du tour.

```
== A. Montants : 0 problème(s)
== B. Consignes justes avant le dessin : 0 problème(s)
== C. Pages corrigées : 0 problème(s)
== D. Liens et documents : 0 problème(s)
== E. Écrans : 0 problème(s)
== Reste à dessiner : 0 page(s) (pas encore dessiné)
== F. Reste à retirer (coordinateur) : 0 page(s)
== G. Reste à relier (maquette cliquable, après le dessin) : 93 lien(s)
TOTAL : 93 (dont 0 à dessiner, 0 à retirer et 93 à relier)
```

Code de sortie 1, dû à la seule section G, comme avant le tour.

Empreintes sha256, inchangées avant et après le tour :
- `verif/porte-lot-w29.py` : c23c0350937422b58684922bd0a58df319045ab1f926815cd12f69b42c44e840 ;
- `travail/ecrans-vagues/empreintes-w29-avant-dessin.json` : 6cd38549e191798aa694fb37f85bc81e1432acb617c7560d032b9224cd7ffbc8.

## Ce qui n'a pas été touché

- `/home/user/piliqiediteur` ;
- `plan-parties/`, `notes/` et `historique/` ;
- `maquette-et-cahier/cahier/` et `maquette-et-cahier/maquette/` ;
- les fichiers `depart-*`, `m01.js` et `piliqi-demo.html` ;
- les variantes figées ;
- la maquette cliquable : je n'y ai rien écrit, et aucun de ses fichiers n'est plus récent que 06:05 UTC, avant le tour (`find -newer … -print -quit`, code 0, aucune sortie) ;
- les copies « avant » de la porte : la plus récente date de 06:18 UTC, avant le tour.

Les lignes ajoutées ne contiennent ni « magasin » ni « moi-même ici ».
