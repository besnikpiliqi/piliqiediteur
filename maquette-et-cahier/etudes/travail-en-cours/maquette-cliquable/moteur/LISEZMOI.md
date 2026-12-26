# Moteur de maquette cliquable

Il transforme une partie de la maquette (`images-module-NN`) en pages où chaque bouton est un lien, un geste grisé ou un écran à dessiner. L'agent qui l'utilise ne réécrit aucune page : il remplit seulement `decisions.json` pour les gestes que le moteur ne sait pas trancher.

Rien n'est écrit hors de ce dossier ; la maquette n'est jamais modifiée ; aucun réseau. Toujours `python3 -I`.

## En quatre commandes

```
python3 -I index_global.py          # une fois (35 s) : index de toute la maquette -> parties/_global.json
python3 -I inventaire.py 24         # parties/24/inventaire.json + a-decider.md
# … l'agent remplit parties/24/decisions.json (voir plus bas) …
python3 -I construire.py 24         # parties/24/sortie/ + liens-entre-parties.json + ecrans-a-dessiner.json
python3 -I verifier.py 24           # doit finir par « RÉSULTAT : OK »
```

`construire.py` peut tourner à tout moment : un élément encore « à décider » reste sans effet et est cerclé de rouge en pointillés (`--strict` refuse de construire). Seul `verifier.py` exige zéro « à décider ».

## Ce que fait `inventaire.py NN`

1. **Pages courantes** (règle 1) : les `section.ecran` de la galerie `images-module-NN/index.html` (aussi `article.ecran`), dans l'ordre. Le fichier lu est `images-module-1d/images-module-NN-<page>.html` s'il existe, sinon l'original. Les pages à part de `images-module-1d` qui n'ont pas d'originale dans le dossier de la partie (préfixe exact `images-module-NN-`, `09-exemples` avant `09`) entrent aussi dans la partie, étiquette « Page à part », juste après la page du même écran dont le nom a le plus long début commun, dans son groupe (commun.py, `ajouter_pages_a_part`, 20/12/2026). Les pages du dossier que la galerie ne liste plus sont **retirées** : écartées, aucun lien n'y mène (un `href` vers elles devient « à dessiner », règle 1). Les groupes (écrans) viennent des `h3#sec-…` de la galerie (ou des `h2` des anciennes galeries).
2. **Éléments cliquables** de chaque page, dans l'ordre du document : `a`, `button`, `summary`, `role=tab|menuitem|switch|button|link`, `div[data-a]`, `input submit`, `onclick`. Identifiant d'un élément : `(page, index)`. Zones : `menu` (nav.side), `entete` (header.top), `fenetre` (dans un `role=dialog`), `contenu`, `note` (bande « Annotation de maquette », ignorée).
3. **Règles posées mécaniquement** (chaque décision porte son numéro de règle et son motif) :

| Règle | Cas mécanique |
|---|---|
| 6 | élément `disabled` / `aria-disabled` : sans effet, sans exception |
| 2 | `href` existant vers une page de la partie ; onglet / filtre / segment non courant dont une page de la partie montre l'état courant (même compte) ; `data-r` (route d'écran) qui est la route active d'une seule page de la partie |
| 3 | `href` vers une page d'une autre partie : grisé, page visée enregistrée ; route, entrée de menu, onglet ou geste d'en-tête dessiné dans une autre partie (index global) : grisé, candidats enregistrés ; route de menu qu'aucune page ne montre : « à dessiner » |
| 4 | « Fermer » / « Annuler » / « × » d'une fenêtre dont la page sans fenêtre existe **à l'identique** (même texte hors fenêtre) : lien vers elle |
| 5 | hamburger, `summary`, interrupteur, `data-a` d'affichage (`dbfilt`, `bulle`, `lxt`, `lxcols`, `lxtri`, `lxpage`, `grdesc`, `grmonte`, `grretire`, `nav`, `navclose`, `mclose-bg`), libellé d'affichage sans `data-a` (« Copier le lien », « Afficher », tri, pagination…), onglet courant, entrée de menu active, onglet dont aucune page ne montre l'état |
| 7 | entrée de menu : la seule page de la partie, **du même compte et sans fenêtre ouverte**, dont l'entrée active est celle-ci (par route `data-r`, sinon par libellé) ; en-tête (recherche, cloche, menu du compte) : page de la partie qui le montre |

4. **Tout le reste est « à décider »**, avec le motif, des `suggestions` (pages proches par le texte du fond ou par le titre), parfois une `proposition` (règle 4, fond à plus de 80 % et nettement le plus proche) et des `candidats_hors` (pages d'autres parties qui portent la même route).

Sorties : `parties/NN/inventaire.json` (tout) et `parties/NN/a-decider.md` (les éléments à décider **regroupés par geste**, du plus fréquent au plus rare : c'est le fichier de travail de l'agent).

La **clé** d'un geste est `zone|libellé sans chiffres|data-a` (ex. `contenu|télécharger le pdf|pdf`, `fenetre|fermer|`), et pour un menu `menu|<compte>|<libellé>`.

## `decisions.json`

```json
{
  "partie": "24",
  "commencer": "E24.1-verification-validee-abonnement-proprietaire",
  "regles": [
    {"cle": "contenu|télécharger le pdf|pdf", "decision": "hors",
     "cible_hors": "12:F12.9-facture-pdf", "raison": "aperçu du PDF d'une facture, dessiné en partie 12"},
    {"cle": "menu|*|abonnement", "decision": "page", "cible": "N24.1-abonnement-vue-de-l-administrateur",
     "raison": "page de la partie qui montre l'abonnement"},
    {"cle": "fenetre|fermer|", "decision": "proposition", "raison": "la page proche proposée par l'inventaire"}
  ],
  "elements": [
    {"page": "E24.4-menu-societe-abonnement", "index": 38, "libelle": "Corriger",
     "decision": "a_dessiner", "ecran": "Fiche d'une facture à corriger", "raison": "aucune page ne la montre"}
  ]
}
```

* `commencer` : page du bouton « Commencer » de l'index (défaut : la première de la galerie).
* `regles` : une entrée règle **tous** les éléments « à décider » de la clé (`cle` exacte, ou motif avec `*`, ex. `menu|*|abonnement` pour tous les comptes). Champ optionnel `pages` : un ou plusieurs motifs de nom de page (`"E24.*"`). Une règle ne touche jamais un élément déjà décidé mécaniquement, sauf `"remplace": true`.
* `elements` : un seul élément ; prime sur `regles` et sur le mécanique (ex. « Confirmer » désactivé mais gardé en lien : `{"page": …, "index": …, "libelle": "Confirmer", "decision": "page", "cible": …}`). `libelle` est obligatoire : c'est le contrôle que l'élément n'a pas changé (sinon erreur : relancer `inventaire.py`).
* `decision` :
  * `page` + `cible` (nom d'une page de la partie ; la page elle-même est permise) ; `au_plus_proche: true` pour le « Fermer » d'une fenêtre dont l'état fermé n'est pas dessiné (règle 4) ;
  * `proposition` : prend la `proposition` de l'inventaire pour cet élément (règle 4, « au plus proche ») ; erreur s'il n'y en a pas ;
  * `hors` (+ `cible_hors` : `"NN:page"` de l'écran d'une autre partie, ou `null` s'il est dessiné ailleurs sans que l'agent sache où) : grisé, `title="Hors de cette partie"` ;
  * `a_dessiner` + `ecran` (description courte de l'écran manquant ; les boutons de même description sont regroupés dans `ecrans-a-dessiner.json`) : contour orange en tirets, `title="Écran à dessiner"` ;
  * `affichage` : geste d'affichage, ni lien ni marque ;
  * `sans_effet` : bouton désactivé dans le dessin.
* `raison` : une phrase, obligatoire.

Les règles de décision pour l'agent : lire `a-decider.md` de haut en bas ; une clé qui se décide pareil partout → `regles` ; sinon `elements`. Pour « hors » ou « à dessiner », chercher dans `parties/_global.json` (titres de toutes les pages de toutes les parties) si un écran dessiné montre le résultat : oui → `hors` (avec `cible_hors`), non → `a_dessiner`.

## Politique des liens de contenu (20/12/2026)

Le but de la maquette cliquable est de suivre un parcours d'écran en écran. Un bouton de contenu (hors menu et en-tête) mène, dans cet ordre de préférence :

1. à la page qui montre le résultat **pour le même compte** (même société, même facture, même date) ;
2. sinon, si ce résultat est dessiné dans la partie pour **un autre compte d'exemple du même côté** (une autre société d'exemple, ou un autre compte de la même société : propriétaire, administrateur, responsable, vendeur), **à cette page** : c'est le même écran avec d'autres données d'exemple. Le moteur le reconnaît seul (comptes `.who` différents, même côté) et le marque « Autre exemple » (pointillés bleus, `data-essai="lien-exemple"`) ; l'agent écrit simplement `decision: page` avec cette cible et le dit dans `raison` ;
3. sinon « hors » (dessiné dans une autre partie, avec `cible_hors`) ou, en dernier, « à dessiner ».

Un bouton de contenu relié avec `au_plus_proche: true` (même compte, autres données : une autre facture, un autre client) est marqué de même « Autre exemple » ; « Fermer », « Annuler » et « Retour » « au plus proche » ne sont pas marqués. Un écran qui n'existe que pour une autre société d'exemple n'est donc **jamais** « à dessiner ». Seul le passage d'un compte de cabinet (« Propriétaire du cabinet », « Membre du cabinet », expert-comptable) à un compte de société, ou l'inverse, est refusé dans un lien de contenu (erreur de `decisions.py`) : on change d'espace par le menu du même compte. Les entrées de menu et d'en-tête restent au même compte (règle 7), hors les « Autre exemple » qu'elle permet (voir « Finitions W26 »). Deux libellés de la même personne avec le même rôle (« Administrateur de tous les établissements » et « Administrateur · SAS … ») sont le même compte.

« Fermer », « Annuler », « Retour » et le bouton qui refuse ou abandonne une fenêtre suivent la règle 4 : la page sous la fenêtre, sinon l'état dessiné le plus proche, avec `au_plus_proche: true` (permis aussi vers la page d'un autre compte d'exemple, marquée comme au point 2). Une page d'erreur (« page introuvable », « page non ouverte à votre compte ») n'est jamais la cible d'un « Fermer » ou d'un « Annuler » : prendre la page d'où l'on vient la plus proche.

## Ce que construit `construire.py NN`

* `parties/NN/sortie/<page>.html` : chaque page de la galerie, dans son apparence exacte. Un bouton devenu lien garde ses classes (`<a class="… essai-b" href="cible.html">`) ; les règles CSS qui visent `button` sont recopiées pour `a:where(.essai-b)` (le moteur de l'essai « haut »). La bande « Annotation de maquette » est repliée dans un `<details>` fermé « Notes du dessin », avec le lien « ← Index de la partie NN », en bas de page ; les `<form>` deviennent des `div` ; un seul petit script ouvre le menu à 390 px ; aucun réseau. `<title>` = titre de la galerie.
* `sortie/index.html` : chaque écran (code + titre) une fois, ses états en sous-liens, bouton « Commencer ».
* `liens-entre-parties.json` : un enregistrement par élément `hors` (page, index, libellé, `cible_hors`, `candidats_hors`, route, règle, source) pour la reliure de toute la maquette.
* `ecrans-a-dessiner.json` : les écrans manquants, avec leurs boutons ; plus la liste des « au plus proche » (règle 4).
* `sources.json` : page → fichier source (utilisé par le contrôle au pixel).

## Vérifications

* `verifier.py NN` : la politique des liens de contenu (lien vers un autre compte marqué « Autre exemple », jamais d'un cabinet vers une société ni l'inverse) ; `decisions.json` valide (pages, index, libellés, cibles) ; aucun « à décider » ; une page construite par page de la galerie et rien de plus ; chaque élément porte la marque de sa décision et, pour un lien, le bon `href` ; aucun `href` / `src` / `url()` cassé ni extérieur, aucun formulaire ni `on…` ni script réseau ; aucun lien vers une page retirée ; toute page atteignable depuis l'index (information : depuis « Commencer »). Règle 7 contrôlée : une entrée de menu ou d'en-tête ne mène jamais à la page d'un autre compte (erreur sinon).
* `liens-entre-parties.json` : les `cible_hors` sont des suggestions (environ une sur deux exacte), pas des décisions ; le fichier porte un `avertissement`. Une cible nulle = présumée dans une autre partie, non vérifiée.
* Entrée de menu qui change d'espace (« La société » depuis un établissement) : l'inventaire la met « à décider » avec les pages du même compte, d'un autre espace, qui portent son mot, au lieu de la poser « hors ».
* `node controle_pixels.js NN page1 page2 …` puis `python3 -I comparer_pixels.py NN` : captures de la page d'origine et de la page construite (390 et 1280 px, clair et sombre, facteur 1, bande de notes, pied et marques masqués) et nombre de pixels différents.
* Comparaison bouton par bouton avec un autre dossier de pages cliquables : `python3 -I ../comparaison/comparer.py <dossier A> <dossier B> <sortie.md>`.

## Limites connues

* Les règles 2, 4, 5 et 7 reposent sur le texte et les routes des pages : relire dans l'inventaire les décisions d'une règle qui surprend (`motif` de chaque décision).
* Une entrée de menu est reliée à la page de la partie **du même compte**, hors pages à fenêtre ; s'il y en a plusieurs (états du même écran), c'est « à décider ».
* « Hors » enregistre la page visée seulement si une route ou un titre l'indique ; sinon `cible_hors` reste `null` (à relier à la passe sur toute la maquette).
* Les galeries n'ayant pas de `data-r`/`data-a` (parties 13…) donnent plus de gestes à décider.
* `essai-23/` ne sert qu'à l'essai de la partie 23 : il lit les deux essais manuels et écrit `parties/23/decisions.json` (`python3 -I essai-23/amorcer.py`).

## Finitions W26 (22/12/2026)

* Entrée de dossier « NNNN Nom » du menu du cabinet : `relier.py` la mène à l'accueil du dossier (onglet « Synthèse ») du même compte, pris dans `ACCUEILS_DES_DOSSIERS` (compte, dossier, page) ; sans accueil pour ce compte, à celui d'un autre membre du cabinet pour le même dossier (même sorte de compte d'abord, puis même côté), marqué « Autre exemple » (`|x`). Un dossier sans aucun accueil dessiné garde la règle ordinaire.
* `APRES_UN_GESTE` (`relier.py`) : une page dont le nom dit un état d'après un geste (« -apres », « -depot-note- », « -notee- », « -validee », « -ajoutee », « -corrige », « -corrigee », « -supprimee ») compte comme un état particulier : une entrée de menu ne la prend qu'à défaut de la page de départ (« Impôts et taxes » → page de départ et non « dépôt noté »). Le nom et non le titre : un titre dit aussi l'état de départ d'un écran (« crédit de départ à vérifier », « validée par l'invitation d'un cabinet ») ; deux pages qui sont toutes deux des états d'après un geste gardent l'ordre d'avant. « TVA » de Jean P. mène ainsi à `14:E14.2-tva-credit-a-verifier` (page de départ, avec le geste « Noter une CA3 ») et non plus à `14:N14.2-tva-ca3-notee-vue-expert-comptable-declare` (après « Noter la CA3 »).
* Partie 13 : `parties/13/outils/contexte.txt` (texte du bloc de chaque élément, lu par `generer.py`) porte des index ; après un retrait de ligne dans une page de la partie, il se remet avec `etude-w20/travail/W26/finitions/reindexer_contexte.py --ecrire`, sinon chaque élément qui suit la ligne retirée prend la décision du suivant.
* En-tête « compte » d'un administrateur de société dont la liste mécanique des candidats ne porte aucune page d'un administrateur : le menu du compte d'un administrateur (`26:F26.20-menu-du-compte-panneau-administrateur`, « Autre exemple »), posé en décision fixe par `liens_finitions.py --explicites`.
* Un lien de contenu « au plus proche » relié vers une autre partie porte `|x` (« Autre exemple »), comme dans sa partie.
* `verifier.py`, règle 7 : une entrée « NNNN Nom » du menu d'un membre du cabinet menée par `relier.py` à l'accueil du même dossier d'un autre membre du cabinet (table `ACCUEILS_DES_DOSSIERS`), posée « au plus proche » (non mécanique) et marquée « Autre exemple », est permise (`accueil_d_un_autre_membre()`) ; rien d'autre ne change à la règle 7 : exception étroite (décision de Claude, option recommandée). Preuve, refaite sur l'état final : le vérificateur d'avant l'exception (`etude-w20/travail/W26/avant-finitions/moteur/verifier.py`) relancé sur les 36 parties ne trouve d'erreur que dans la partie 16, 185 erreurs, toutes de la règle 7 (`etude-w20/travail/W26/finitions/o-verifier-16.txt`) ; `etude-w20/travail/W26/finitions/essai_regle7.py` (`o-essai-regle7.txt`) : l'exception permet exactement ces 185 entrées ; chaque trait changé seul (autre dossier, lien non marqué, décision mécanique, cible hors de la table, zone d'en-tête, compte de l'autre côté) est refusé 185 fois sur 185 ; les 185 liens portent « Autre exemple » dans la page construite.
* `decisions.py` : une entrée de menu ou d'en-tête posée à la main « au plus proche » vers un autre compte du même côté est marquée « Autre exemple ».
* `relier.py`, `ENTREES_DU_MENU_FIXEES` (compte, libellé, page) : une entrée de menu « hors » de ce compte et de ce libellé mène à cette page, avant tout classement des candidats ; une seule ligne : « Échanges » de Jean P., expert-comptable déclaré, vers la liste de ses échanges `15:N15.1-echanges-expert-comptable` (sans elle, la « partie maison » de « Échanges » est la partie 18 et l'entrée menait au fil « Paie » `18:N18.4-expert-comptable-variables-du-mois`). Dans les parties 15 et 18, où l'entrée n'est pas « hors », `liens_finitions.py --explicites` pose la même cible en décision fixe ; seule la liste elle-même garde « affichage ».
* Porte du lot W26b, section E (`etude-w20/verif/porte-lot-w26b.py`) : quand une entrée « W26-finitions » couvre un bouton dont la décision W26b a été recalée, la porte exige que l'entrée soit appliquée, que le lien relié soit le sien et que `liens_finitions.defauts()` ne lui trouve aucun défaut ; sinon le contrôle d'avant reste : exception étroite (décision de Claude, option recommandée). Preuve sur l'état final (`etude-w20/travail/W26/finitions/essai_porte_e.py`, `o-essai-porte-e.txt`) : 15 boutons prennent cette branche ; la porte d'avant (`avant-finitions/outils/porte-lot-w26b.avant-E.py`, `etude-w20/verif/o-porte-lot-w26b-ancienne-E.txt`) en refuse 14 et aucun autre ; le quinzième, « Banque » de `16:F16.17-controles-ecart-du-rapprochement`, porte exactement la décision recalée (`F16.17-banque-etat-de-rapprochement`) ; un seul trait faussé est refusé à chaque fois (autre dossier 11/11, autre compte 8/8, état d'après 7/7, entrée non appliquée 15/15, lien relié différent 14/14 : les 14 entrées « hors », seules à avoir un lien relié).
* Onglets du dossier et entrées « Mes dossiers » : posés en décisions fixes (`w20.json`, `w20: W26-finitions`) par `etude-w20/travail/W26/finitions/liens_finitions.py`, vers une page du même compte, du même dossier et de l'onglet du libellé, sans fenêtre ni état d'après ; les cases de QW26a-2 sans page restent sans lien ; les autres liens sans page juste gardent leur cible et sont listés, avec ce qui reste à dessiner, dans `etude-w20/travail/W26/finitions/liens-restants.json`. Un onglet « Synthèse » sans page juste du même compte mène à l'accueil du même dossier dessiné pour un autre membre du cabinet (même table que les entrées « NNNN Nom »), marqué « Autre exemple » (129 liens) ; ce repli n'est jamais posé sur un bouton dont la décision W26b a été recalée (`replis-non-poses.json`, vide). L'expression des états d'après (`APRES`) de `liens_finitions.py` ne compte plus « etat- » : « état de rapprochement » est le nom d'une page de départ ; « Banque » de 0633 pour Inès B. (`16:F16.17-controles-ecart-du-rapprochement` et ses deux pages de la partie 18) mène ainsi à `16:F16.17-banque-etat-de-rapprochement`, en décision fixe. Sans « etat- », la falsification « état d'après » de la porte W26b reste refusée 7 fois sur 7, et les liens effectifs de toute la maquette ne changent que pour « Synthèse », « Échanges » de Jean P., ces trois « Banque » et le filtre « Pièce manquante » de F21.1-206 (`etude-w20/travail/W26/finitions-tour2/outils/liens_effectifs.py --comparer`).
* `assembler.py`, `gestes()` : un clic sur un lien posé dans une fenêtre dont le voile est marqué « affichage » suit la navigation de la maquette (adresse `#p-NN-i` de la page visée, ou la bulle « Cette page n’est pas dans la maquette »), au lieu de son `href` brut, qui sortait de `publie-tout` vers une page 404 (260 liens dans 66 pages) ; seul un clic sur le voile lui-même ferme la fenêtre sur place. La palette « Rechercher » n’était pas touchée : ses résultats sont des boutons d’affichage ; l’essai la garde comme cas témoin. Essai : `essai-liens-voile-liste.py` (liste des liens) puis `node essai-liens-voile.js <port> <essai.html|page.html> <liste> <sortie>` (chaque lien cliqué pour de vrai dans un contexte neuf, plus six résultats de la palette ouverte depuis l’en-tête des parties 04 et 11, en témoin), lancé par `etude-w20/travail/W26/finitions/essais-finitions.sh` (`essai-v21/liens-voile-*.txt`) ; sur l’assemblage d’avant, il trouve les 260 sorties vers une page 404 et les six résultats de la palette restent dans la maquette (`etude-w20/travail/W26/finitions-tour4/voile/essai-avant.txt`).
