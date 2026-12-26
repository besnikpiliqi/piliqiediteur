# Consignes de dessin des lots W19 (W19a à W19c)

Écrans du guichet unique OSS des ventes à distance dans l'Union, en français, d'après l'étude W19 (`/tmp/claude-0/s/776445562285/scratchpad/etude-w19/etude-oss.md`) et les règles proposées de `guichet-unique-oss.md`. Trois lots : W19a (inscription notée et ventes au taux du pays du client), W19b (déclarations du guichet), W19c (espace du cabinet). Ils se font dans cet ordre, l'un après l'autre : la galerie de la partie 7 (W19b) montre les pages de W19a. Deux lots n'ont aucune page ni aucune galerie en commun.

EC = `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/`. Tous les chemins de ces consignes partent de EC.

Interdits :
- aucun `git` qui écrit (ni add, ni commit, ni push, ni checkout, ni stash, ni restore) ; `git status`, `git diff`, `git log`, `git show` sont permis ;
- ne touche ni à `CLAUDE.md`, ni à `.claude/`, ni à rien sous `/home/user/piliqiediteur` (les règles s'y lisent seulement), ni à `donnees-fixes-des-images.md`, ni à `m01.js`, ni à une page hors de ton lot, ni à une page `depart-*` (tu n'en crées aucune) ; une page de départ se recopie, elle ne change jamais ;
- ne supprime aucun fichier ;
- les dossiers `etude-*`, `controles/` et `dessin-1d/` se lisent seulement, hors le script de captures nommé plus bas ;
- Python toujours avec `python3 -I` ; tu ne vas sur aucun site et tu n'envoies rien nulle part.

## État de départ

- La base des lots est le commit de la maquette `HEAD` au moment où tu commences : `e420adb9` (« Plan, L72 ») ou un commit après lui. Le dossier de travail est propre, hors des dossiers non suivis que tu ne touches pas (`maquette-et-cahier/en-cours/essai-factures-recues/`, `maquette-et-cahier/etudes/travail-en-cours/`, `maquette-et-cahier/maquette/outils/__pycache__/`).
- Avant le premier dessinateur, l'appelant a lancé une fois `python3 -I tout.py --date base-W19` dans `/tmp/claude-0/s/776445562285/scratchpad/controles/`, puis `python3 -I /tmp/claude-0/s/776445562285/scratchpad/etude-w19/verif/plan_depuis_consignes.py --base HEAD`, qui dit 0 problème et 0 texte non lu. La porte refuse un plan dont le hachage n'est plus celui des consignes.
- Une page nouvelle part de sa page de départ telle qu'elle est dans la base, lue par `git -C /tmp/claude-0/s/776445562285/scratchpad/maquette show HEAD:maquette-et-cahier/en-cours/<page>`, même quand une page de départ est aussi une page de ton lot (W19a-1 change N7.8-ventes-a-distance-seuil-depasse, dont partent W19a-2 à W19a-4).

## Ce qui guide le dessin (décisions de l'éditeur du 13/12/2026, du 19/12/2026 et du 20/12/2026)

- Le zéro erreur vaut pour le code, pas pour la maquette : le code prend des images l'aspect des écrans (disposition, éléments, gestes) et des règles tout le reste (nouveau-piliqi.md l. 36). Quand une image et une règle diffèrent, la règle l'emporte.
- Un écran venu de la maquette unique se garde tel quel ; ce qui lui manque se dessine sur une page à part de `images-module-1d/`, dans son aspect (ecrans.md l. 17). Une page de `images-module-1d/` déjà dessinée se corrige à sa place (part) ; une page dessinée par Claude aussi (claude), comme un écran de l'espace du cabinet (cabinet).
- Un élément qu'aucune règle ne demande ne se dessine pas et ne s'invente jamais. Les données d'exemple ne s'accordent pas d'une page à l'autre ; sur un même écran, elles restent justes entre elles.
- Les règles à lire, en lecture seule : `guichet-unique-oss.md`, dans `/home/user/piliqiediteur/.claude/rules/` une fois les règles proposées appliquées par l'appelant, sinon dans `/tmp/claude-0/s/776445562285/scratchpad/etude-w19/guichet-unique-oss.md`, aux mêmes numéros de ligne ; et, dans `/home/user/piliqiediteur/.claude/rules/` : `territoires-et-ventes-hors-de-france.md` l. 69 à l. 74 ; `activites-et-limites.md` l. 54 ; `ecrans.md` l. 17, l. 64 et l. 65 ; `connexion-et-securite.md` l. 45.

## Façons

- **claude** et **cabinet** : la page se corrige à sa place, comme le disent ses changements ; quatre images recapturées.
- **nouveau** : copie la page de départ sous le nom donné, dans le dossier donné. Vide la liste de la bande. Écris d'abord la ligne `<li><b class="marque marque--nouveau">Nouvel écran</b> · …</li>` donnée, puis les autres lignes, dans l'ordre donné. Change le `<title>` de la page pour le titre donné. La page de départ ne change pas. Quatre images.
- **ajout-a-part** : copie la page de départ sous le nom donné, dans `images-module-1d/`. Vide la liste de la bande. Écris d'abord la ligne `<li><b class="marque marque--ajout">Ajout</b> · …</li>` donnée, puis les autres lignes, dans l'ordre donné, la ligne « Repris » en dernier. Change le `<title>` de la page pour le titre donné. La page de départ ne change pas. Quatre images.
- **galerie** : l'`index.html` de la partie se change à sa place : chapeau, sommaire et cartes. Ni image, ni bande.

## Changements à l'écran

Chaque changement est une ligne de la liste « Écran ». La porte vérifie chacun, hors de `<aside class="annotation">` :
- `« a » → « b »` : le texte visible « a » part de l'écran, toutes ses occurrences, et « b » y est, tel quel (balises ôtées, espaces normalisés, apostrophe `’`).
- `Retiré : « a »` : le texte visible « a » part de l'écran (plusieurs textes se séparent par « ; »).
- `Ajout : « b »` : le texte visible « b » est à l'écran.
- ``HTML : `a` → `b` `` : le morceau de HTML `a` part de la page (hors bande) et `b` y est, octet pour octet.
- ``HTML ajout : `b` `` et ``HTML retiré : `a` `` : le morceau de HTML est dans la page, ou n'y est plus, octet pour octet.
- `Consigne : …` : ce que tu fais sans que la porte le vérifie ; regarde la capture.
- La porte lit le texte balises ôtées, chaque balise devenant une espace : un texte vérifié (`→`, `Retiré`, `Ajout`) s'écrit d'un seul tenant, sans aucune balise au milieu.

Chaque morceau `a` d'un changement HTML est une seule fois dans sa page de départ, hors bande. Fais les changements HTML dans l'ordre donné : chacun remplace son morceau `a` par son morceau `b`, recopié tel quel depuis ces consignes ; une fois tous faits, chaque texte vérifié de la section est juste. Aucun `sed` ni remplacement sur tout le fichier : chaque remplacement vise un seul endroit, hors de `<aside class="annotation">`. Les longs morceaux `b` (fenêtres, cartes, tableaux) se recopient d'un bloc, sans rien reformater ni couper : la porte les compare octet pour octet.

## Bande

- L'écran change, la bande d'avant jamais (claude, cabinet) : chaque `<li>` d'avant reste identique, octet pour octet, à sa place et dans son ordre. Les lignes nouvelles s'ajoutent à la fin, dans l'ordre donné, telles quelles.
- Une ligne de bande s'écrit `<li><b>Changé</b> · …</li>` (ou `<b>Retiré</b>`, `<b>Ajout</b>`, `<b>Données fixes</b>`, `<b>Repris</b>`), sauf la première ligne d'une page nouvelle, qui porte sa marque.
- **Marques** : si une page nouvelle n'a pas la règle `.marque{…}` ni la règle de sa marque, recopie-les, avant `</style>`, depuis `images-module-23/N23.3-page-publique-a-payer.html` :
  - `.marque{display:inline-block;padding:0 9px;border-radius:999px;box-shadow:inset 0 0 0 1.5px currentColor;white-space:nowrap}`
  - `.marque--nouveau{color:var(--m1-accent-texte)}`
  - `.marque--ajout{color:var(--m1-inf-texte)}`
- **Fenêtre recopiée** : les fenêtres données ont la forme de celle de `images-module-10/N10.1-noter-une-ca3-tva-due.html` ; toutes leurs règles CSS sont déjà dans les pages de départ, hors celles des lectures (`.lectures`, `.lecture`, `.lecture__libelle`, `.lecture__valeur`), que donne un changement HTML ; regarde la capture.

## Ordre de travail dans ton lot

1. Lis la section de ton lot en entier, puis chaque règle citée, en lecture seule.
2. Pages claude et cabinet : leurs changements à l'écran, puis leurs lignes de bande.
3. Pages nouvelles, dans l'ordre des sections, chacune depuis sa page de départ telle qu'elle est dans la base.
4. Galerie (W19b, W19c).
5. Captures de chaque page de ton lot ; corrige chaque alerte « contraste », puis recapture. Une galerie ne se capture pas.
6. LISEZMOI.
7. Porte, puis corrige jusqu'à 0 problème.

## Captures et LISEZMOI

Pour les détails (contraste, page trop haute, recapture), suis la section « Captures et LISEZMOI » de `/tmp/claude-0/s/776445562285/scratchpad/etude-w/consignes-dessin-w.md`, en lisant `W19a`, `W19b` ou `W19c` à la place de `W1`.

- Quatre images par page changée ou nouvelle (clair et sombre, 1 280 et 390 px), depuis EC, 12 noms au plus par appel, un appel par dossier :
  `cd /tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-<lot> <dossier> <noms sans .html…>`
- Le rapport `/tmp/claude-0/s/776445562285/scratchpad/dessin-1d/ECH-<lot>/rapport-cumule.json` ne doit garder aucune alerte « contraste » pour une page de ton lot.
- LISEZMOI : `images-module-1d/LISEZMOI-ECH-<lot>.md`, un court texte, puis un tableau dont l'en-tête est exactement `| Dossier | Page | Compte | Façon | Ce qui change | Règles |`, une ligne par page de ton lot, galerie comprise. « Dossier » est le dossier sous EC ; « Page » est le nom sans `.html`.

## Porte

Quand tout est fait, lance la porte, en une seule commande, avec ton lot (W19a, W19b ou W19c) à la place de `<lot>`. Le verrou fait attendre ton tour quand une autre porte tourne ; compte jusqu'à 30 minutes.

`flock /tmp/claude-0/s/776445562285/scratchpad/etude-v/verif/porte.lock python3 -I /tmp/claude-0/s/776445562285/scratchpad/etude-w19/verif/porte-lot-w19.py <lot>`

- Elle doit dire 0 problème. Chaque problème se corrige dans ton lot, puis tu relances la porte.
- Un problème que la porte dit « venu du texte même de la consigne » ne se corrige pas en changeant un texte donné : dis-le dans le compte rendu, l'appelant le tranche.
- Ces avertissements ne bloquent rien (décision du 19/12/2026) : un compte de contrôle plus haut qu'avant ; une erreur d'un contrôle qui ne vérifie que l'accord des données d'exemple d'une page à l'autre ; des fichiers changés d'un lot W19 d'avant le tien. Dis-les dans le compte rendu.
- La sortie est aussi écrite dans `etude-w19/verif/o-porte-<lot>.txt`.

## Ton compte rendu

Court, en français : le résultat de la porte (problèmes et avertissements) ; les pages de ton lot ; ce que tu n'as pas pu faire, et pourquoi.
