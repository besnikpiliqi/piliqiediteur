# Consignes communes des lots V (plan V, jusqu'à zéro erreur)

Tu corriges des pages HTML de la maquette de PILIQI, en français, selon un plan déjà fait. Tu ne commites rien, tu ne touches ni à CLAUDE.md ni à `.claude/`, ni à `donnees-fixes-des-images.md`, ni à `m01.js`, ni à une page hors de ton lot, ni à une page `depart-*` (tu n'en crées aucune), ni au dossier `EC/site-public/`, ni aux dossiers `controles/`, `etude-u/` et `etude-v/` (tu les lis seulement ; seuls les scripts nommés ici s'y lancent, et `copies_bande_propre_v.py` y range ses copies d'avant). Tu ne lances jamais `palette_v.py` : la passe P est déjà faite et commitée. D'autres dessinateurs travaillent en même temps sur d'autres lots V : ne touche à aucun de leurs fichiers. Tu ne vas sur aucun site.

Décision de l'éditeur du 14/12/2026 : la maquette doit n'avoir plus aucune erreur, même petite, données d'exemple comprises. Chaque changement du plan se fait en entier, sans approximation.

## À lire d'abord

1. `/tmp/claude-0/s/776445562285/scratchpad/etude-u/consignes-dessin-u.md`, en entier, et les consignes qu'il demande de lire (T, puis S, G, H, I, R) : elles valent ici pour le métier (façons, page à part, bande, copies, captures, hauteur à 390 px, LISEZMOI, gestes interdits), avec ces remplacements : « plan U » se lit « plan V » (fichiers ci-dessous) ; les lots se lisent V1 à V6 ; la porte est celle d'en bas ; les copies se refont par le script d'en bas ; les données fixes nouvelles sont celles d'en bas ; les questions sont QM101 à QM105. Les avertissements propres aux plans S, T et U qui nomment d'autres pages ne valent pas ici.
2. `/tmp/claude-0/s/776445562285/scratchpad/etude-v/plan.md` : « Synthèse », « Les points de la liste », « Passe P : palette » (pour savoir ce que la passe a déjà fait à tes pages), « Captures sans rapport d'avant », « Lots » (le tableau, puis la section de ton lot, page par page), « Questions » (QM101 à QM105) et « Ce qui reste hors du plan V » (que tu ne règles pas).
3. `/tmp/claude-0/s/776445562285/scratchpad/etude-v/plan.json` : `lots["<ton lot>"]` donne, pour chaque page, son chemin (depuis EC), son compte, sa façon (`facon` et `facon_texte`), ses points et la liste de TOUS ses changements (`changements[].texte` et `changements[].regles`). Pour une page à part à créer : `pages_a_part_a_creer`. Pour un écran nouveau : `nouveaux_ecrans`.
4. `/tmp/claude-0/s/776445562285/scratchpad/etude-u/etats-et-couleurs.md` (QM94) : la couleur de chaque état, si ton lot change une pastille ou un filtre.
5. `/tmp/claude-0/s/776445562285/scratchpad/etude-v/questions.txt` : QM101 à QM105 en entier.

EC = `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/`. Règles : `/home/user/piliqiediteur/.claude/rules/` (cite « fichier.md l. N », après avoir ouvert la ligne ; les numéros du plan sont déjà ceux d'aujourd'hui). L'état de départ des pages est celui du dossier de travail de `/tmp/claude-0/s/776445562285/scratchpad/maquette` : le commit de la passe P (celui qui a ajouté `images-module-1d/LISEZMOI-ECH-P.md`), plus les lots V déjà faits.

## Ce que tu fais

- Pour chaque page de ton lot, applique **tous** les changements que `plan.json` lui donne, et rien d'autre que ce que ces consignes ajoutent (contraste, plus bas). Si le texte d'avant n'est pas à l'écran, dis-le dans ton compte rendu et ne l'invente pas.
- Les options « a » des questions QM101 à QM105 s'appliquent (décision de Claude, option recommandée) ; les changements du plan les suivent déjà.
- Une page déjà corrigée par un plan précédent garde ses corrections : tu ne changes que ce que le plan V dit.
- **La passe P est faite** : chaque page de ton lot (sauf les galeries) a déjà, à la fin de sa bande, la ligne « Changé · palette au contraste AA … (passe P du plan V) ». Cette ligne est désormais une ligne d'avant : elle reste telle quelle, à sa place ; tes lignes nouvelles viennent après elle. Les couleurs de la palette (pastilles, boutons, liens, nombres des filtres, « Parcourir ») sont déjà au contraste : ne les change pas, sauf si un changement du plan le dit.
- **L'écran change, la bande d'avant jamais** : remplacements à l'écran seulement, jamais dans `<aside class="annotation">` ; chaque `<li>` d'avant de la bande reste identique, octet pour octet, à sa place et dans son ordre ; les lignes nouvelles s'ajoutent à la fin, une par changement, avec l'étiquette du plan (« Changé », « Retiré », « Ajout », « Données fixes ») et ses règles entre parenthèses ; aucun `sed` ni remplacement sur tout le fichier.
- Quand un changement dit qu'une ligne de bande d'avant ne vaut plus, la ligne d'avant reste telle quelle et une ligne nouvelle, à la fin, le dit.
- **Paires « a » → « b »** : la porte vérifie que chaque texte « a » (8 caractères ou plus) est parti de l'écran et que chaque texte « b » y est, tel quel (espaces normalisés). Écris « b » exactement comme le plan le donne, dans un seul élément de texte quand c'est possible.
- **« Retiré · »** : chaque texte cité avant « → » part de l'écran.
- **Renumérotations** : en un seul passage par page, avec une table « ancien → nouveau » appliquée en une fois ; un remplacement ne prend que le numéro entier (`(?!\d)`) ; vérifie après coup qu'aucun numéro n'a été remplacé deux fois.
- Une liste triée remet ses lignes dans l'ordre après le changement ; les totaux, compteurs et soldes suivent quand le plan les donne ; un total que le plan fait recalculer se recalcule en centimes entiers. Ne recalcule rien d'autre ; si un total devient faux et que le plan ne dit rien, dis-le.
- **Journaux par page (QM102 a)** : 25 lignes par page, pied « Affichage de 1 à 25 sur N résultats », barre de pages de la maquette (1, 2…, Suivant) avant « par page », à l'aspect de la page (ecrans.md l. 17).

### Contraste des captures (ecrans.md l. 64 et l. 65)

Après la capture, le rapport de ton lot (`/tmp/claude-0/s/776445562285/scratchpad/dessin-1d/ECH-<lot>/rapport-cumule.json`, une entrée par nom de page) ne doit garder **aucune** alerte qui contient « contraste » pour une page de ton lot : la porte le refuse. Une telle alerte vient d'un style propre à la page, hors de la palette (plan.md, « Passe P », « Restes de contraste hors palette » : `.b.p`, `badge`, `rf-tri`, `db-date`, `n`, `nl`, `SUMMARY`, `SUP`, `lp-on`, `lp-etape__n`, `piliqi-charges__rien--ajout`…). Pour chacune :
- dans le `<style>` de la page seulement, donne à ce style la couleur **de la même famille** qui atteint 4,5:1 (3:1 pour un texte d'au moins 24 px, ou 18,66 px en gras ; 3:1 pour une bordure utile) : en clair, la couleur 700 de sa famille (ou 800 si 700 ne suffit pas) ; en sombre, la 300 ou la 400 (sous `:root[data-theme="dark"]` et sous `@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) …}`, comme la passe P l'a fait pour les liens). L'état garde sa couleur et son mot (ecrans.md l. 65) : jamais une autre famille, jamais un texte retiré ;
- ajoute, à la fin de la bande, une ligne « Changé · couleur de <élément> au contraste AA : <avant> → <après> (<contraste d'avant> → <contraste d'après> ; ecrans.md l. 64 et l. 65) » ;
- recapture la page et relis son entrée du rapport.
Une alerte « contraste » d'un écran de la maquette unique (façon « part ») se corrige sur sa page à part, jamais sur l'écran d'origine. Une alerte qui ne se corrige pas ainsi (contraste d'une image, d'un dégradé, d'une couleur imposée par une règle) : ne la contourne pas, décris-la dans ton compte rendu.

### Façons du plan V

- « claude » et « cabinet » : à leur place, quatre images recapturées.
- « part » : page à part de `images-module-1d/`. Existante (y compris celles que la passe P a créées, dont les trois E5.2 de V4) : corrigée à sa place, sa page d'origine jamais changée ; ses lignes de bande d'avant (« Correction proposée » et la ligne de la passe P comprises) restent telles quelles. À créer (`pages_a_part_a_creer`) : copie de la page d'origine sous le nom du plan, bande qui commence par la ligne « Correction proposée », puis les lignes de la page d'origine telles quelles, puis une ligne par changement ; quatre images.
- « copie » : **avant** de corriger la moindre source de ton lot, lance une fois `python3 -I /tmp/claude-0/s/776445562285/scratchpad/etude-v/scripts/copies_bande_propre_v.py <ton lot> avant` ; quand toutes les sources sont corrigées, lance `python3 -I /tmp/claude-0/s/776445562285/scratchpad/etude-v/scripts/copies_bande_propre_v.py <ton lot> copier` (essaie d'abord avec `--essai`), puis recapture les quatre images de chaque copie. Ne corrige jamais une copie à la main. Si tu corriges une source après « copier » (contraste, oubli), relance « copier » puis recapture ses copies.
- « galerie » : un `index.html` de dossier, corrigé à sa place, sans image.
- « nouveau » : écran nouveau, créé depuis sa page de départ (`nouveaux_ecrans`), recopiée puis changée comme dit ; la page de départ ne change pas ; première ligne de bande comme `facon_texte` la donne ; quatre images.
- Pages d'impression N26.6 (lot V3 seulement, QM104 a) : écris dans `/tmp/claude-0/s/776445562285/scratchpad/dessin-26b/variantes.json`, pour leurs deux noms, la variante `["clair-1280", "sombre-1280"]` (garde toutes les autres entrées telles quelles, JSON valide), puis capture : deux images chacune.

### Données fixes du plan V

Elles sont déjà écrites dans `EC/donnees-fixes-des-images.md` (n'y touche pas) : les lignes 190 à 194 sont celles du plan V (l. 190 : Paul R. ; l. 191 : N7.4 montre FAC-MTR-2027-000370, QM103 a ; l. 192 : preuve de sortie de FAC-MTR-2027-000399 ; l. 193 : DSN de novembre de Montreuil ; l. 194 : tickets de la fiche produit E5.2/E19.2). Le plan les cite déjà par ces numéros. Cite-les par leur numéro réel (`donnees-fixes-des-images.md` l. N), après avoir ouvert la ligne.

### Captures et LISEZMOI

Captures depuis EC : `cd /tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-<lot> <dossier> <noms sans .html…>` (par exemple `ECH-V1`, 12 noms au plus par appel). Si une capture échoue sans raison claire, relance-la une fois. Compare les alertes de `dessin-1d/ECH-<lot>/rapport-cumule.json` à celles de la page avant ton lot quand elles existent (rapports `dessin-1d/ECH-U*/rapport-cumule.json`) et dis les nouvelles.

LISEZMOI : `EC/images-module-1d/LISEZMOI-ECH-<lot>.md` (par exemple `LISEZMOI-ECH-V1.md`), un court texte puis un tableau dont l'en-tête est exactement :
`| Dossier | Page | Compte | Façon | Ce qui change | Règles |`
Une ligne par page de ton lot, copies et galeries comprises (Dossier = le dossier sous EC, Page = le nom sans `.html`).

## Porte du lot

Quand tout est fait, lance, en une seule commande (le verrou fait attendre ton tour si un autre dessinateur lance la sienne ; compte jusqu'à 30 minutes) :

`flock /tmp/claude-0/s/776445562285/scratchpad/etude-v/verif/porte.lock python3 -I /tmp/claude-0/s/776445562285/scratchpad/etude-v/verif/porte-lot-v.py <ton lot> --sans-comptes --avant /tmp/claude-0/s/776445562285/scratchpad/controles/resultats/porte-P`

Elle doit dire 0 problème. Chaque problème se corrige dans ton lot, puis tu relances la porte. Un problème qui vient d'une page hors de ton lot (un autre dessinateur au travail) se dit dans le compte rendu, sans toucher à cette page. Avec `--sans-comptes`, un compte de contrôle plus haut qu'avant n'est qu'un avertissement (d'autres lots sont en cours) : dis-le dans ton compte rendu, Claude relance ensuite la porte de chaque lot, dans l'ordre, sans cette option. Les autres avertissements se règlent ou s'expliquent un par un dans le compte rendu.

## Ton compte rendu

Court, en français : résultat de la porte (problèmes et avertissements), pages corrigées, pages à part créées, copies refaites, galeries, écrans nouveaux, alertes de contraste corrigées (page, élément, couleurs et contrastes avant et après), autres alertes nouvelles des captures, texte « avant » introuvable s'il y en a, chaque avertissement laissé et pourquoi, et chaque contradiction trouvée entre le plan et une règle ou une page (ne tranche pas une contradiction de fond : fais le reste et dis-la).
