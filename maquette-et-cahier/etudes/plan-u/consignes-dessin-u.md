# Consignes communes des lots U (plan U, jusqu'à zéro erreur)

Tu corriges des pages HTML de la maquette de PILIQI, en français, selon un plan déjà fait. Tu ne commites rien, tu ne touches ni à CLAUDE.md ni à `.claude/`, ni à `donnees-fixes-des-images.md`, ni à `m01.js`, ni à une page hors de ton lot, ni à une page `depart-*` (tu n'en crées aucune), ni au dossier `EC/site-public/`, ni aux dossiers `controles/` et `etude-u/` (tu les lis seulement). D'autres dessinateurs travaillent en même temps sur d'autres lots U : ne touche à aucun de leurs fichiers.

Décision de l'éditeur du 14/12/2026 : la maquette doit n'avoir plus aucune erreur, même petite, données d'exemple comprises. Chaque changement du plan se fait en entier, sans approximation.

## À lire d'abord

1. `/tmp/claude-0/s/776445562285/scratchpad/etude-t/consignes-dessin-t.md`, en entier, et les consignes qu'il demande de lire (S, puis G, H, I, R) : elles valent ici pour le métier (façons, page à part, bande, copies, captures, hauteur à 390 px, LISEZMOI, gestes interdits), avec ces remplacements : « plan T » se lit « plan U » (fichiers ci-dessous) ; les lots se lisent U1 à U31 ; la vérification est la porte d'en bas, pas `verif-lot.py` ; les données fixes nouvelles sont celles d'en bas. Les avertissements propres aux plans S et T (avoirs, rachats, tickets de la détaxe, grands totaux de Montreuil) ne valent pas ici.
2. `/tmp/claude-0/s/776445562285/scratchpad/etude-u/plan.md` : « Résumé », « Méthode », « Par point » (U01 à U17), « Décisions de l'éditeur du 15/12/2026 » (pages retirées, Stripe), « Lignes ajoutées aux données fixes », « Questions à l'éditeur » (QM92 à QM100), « Douteux, non vérifié » (que tu ne règles pas), la liste des pages de ton lot (« Pages par lot ») et le « Catalogue des changements ».
3. `/tmp/claude-0/s/776445562285/scratchpad/etude-u/plan.json` : `lots["<ton lot>"]` donne, pour chaque page, son chemin (depuis EC), son compte, sa façon (`facon` et `facon_texte`), ses points et la liste de TOUS ses changements (`changements[].texte` et `changements[].regles`). Pour une page retirée : `lignes_lisezmoi_pages_retirees`. Pour un écran nouveau : `nouveaux_ecrans`.
4. `/tmp/claude-0/s/776445562285/scratchpad/etude-u/etats-et-couleurs.md` (QM94) : la couleur de chaque état, si ton lot change une pastille.

EC = `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/`. Règles : `/home/user/piliqiediteur/.claude/rules/` (cite « fichier.md l. N », après avoir ouvert la ligne ; les numéros du plan sont déjà ceux d'aujourd'hui). L'état de départ des pages est celui du dossier de travail de `/tmp/claude-0/s/776445562285/scratchpad/maquette` (aucune page de la maquette n'a changé depuis le commit `0d41c96e`, base des contrôles ; seuls les lots U déjà faits l'ont changée).

## Ce que tu fais

- Pour chaque page de ton lot, applique **tous** les changements que `plan.json` lui donne, et rien d'autre. Si le texte d'avant n'est pas à l'écran, dis-le dans ton compte rendu et ne l'invente pas.
- Les options « a » des questions QM92 à QM100 s'appliquent (décision de Claude, option recommandée) ; les changements du plan les suivent déjà.
- Une page déjà corrigée par un plan précédent garde ses corrections : tu ne changes que ce que le plan U dit.
- **L'écran change, la bande d'avant jamais** : remplacements à l'écran seulement, jamais dans `<aside class="annotation">` ; chaque `<li>` d'avant de la bande reste identique, octet pour octet, à sa place et dans son ordre ; les lignes nouvelles s'ajoutent à la fin, une par changement, avec l'étiquette du plan (« Changé », « Retiré », « Ajout », « Données fixes ») et ses règles entre parenthèses ; aucun `sed` ni remplacement sur tout le fichier.
- Quand un changement dit qu'une ligne de bande d'avant ne vaut plus, ou qu'un nom de la bande « se lit » autrement (QM100 : « Lyon » se lit « Créteil · Soleil »), la ligne d'avant reste telle quelle et une ligne nouvelle, à la fin, le dit.
- **Paires « a » → « b »** : la porte vérifie que chaque texte « a » (8 caractères ou plus) est parti de l'écran et que chaque texte « b » y est, tel quel (espaces normalisés). Écris « b » exactement comme le plan le donne, dans un seul élément de texte quand c'est possible.
- **« Retiré · »** : chaque texte cité avant « → » part de l'écran.
- **Renumérotations** : en un seul passage par page, avec une table « ancien → nouveau » appliquée en une fois ; un remplacement ne prend que le numéro entier (`(?!\d)`) ; vérifie après coup qu'aucun numéro n'a été remplacé deux fois.
- Une liste triée remet ses lignes dans l'ordre après le changement ; les totaux, compteurs et soldes suivent quand le plan les donne ; un total que le plan fait recalculer (« totaux recalculés ») se recalcule en centimes entiers. Ne recalcule rien d'autre ; si un total devient faux et que le plan ne dit rien, dis-le.

### Façons du plan U

- « claude » et « cabinet » : à leur place, quatre images recapturées.
- « part » : page à part de `images-module-1d/`. Existante : corrigée à sa place, sa page d'origine jamais changée. À créer : copie de la page d'origine sous le nom du plan, bande qui commence par la ligne « Correction proposée », puis les lignes de la page d'origine telles quelles, puis une ligne par changement ; quatre images.
- « copie » : après sa source (même lot), `cp` du HTML et des quatre WebP renommées, `cmp` identique, sans recapture.
- « copie » à bande propre (page listée dans `/tmp/claude-0/s/776445562285/scratchpad/etude-u/copies-a-bande-propre.json` : au commit `0d41c96e`, sa bande n'était pas celle de sa source) : pas de `cp`. Une fois la source corrigée, lance `python3 -I /tmp/claude-0/s/776445562285/scratchpad/etude-u/scripts/copies_bande_propre.py <ton lot>` : il prend le HTML de la source (écran corrigé) et y met la bande de la copie au commit de base, chaque `<li>` d'avant tel quel, suivie des lignes nouvelles de la source ; puis recapture les quatre images de la copie (`cap-lot.sh`). La porte vérifie : écran identique à la source, lignes d'avant de la copie gardées, puis exactement les lignes nouvelles de la source, quatre images plus récentes que la page.
- « galerie » : un `index.html` de dossier, corrigé à sa place, sans image.
- « retiree » : la page ne se redessine pas et ne se supprime pas, ses images non plus. Écris, à la fin du LISEZMOI que `facon_texte` nomme, la ligne « - Pages retirées … » de `plan.json` → `lignes_lisezmoi_pages_retirees` pour ton lot, telle quelle, une seule fois (si elle y est déjà, n'en écris pas une seconde). Si ce LISEZMOI n'existe pas, crée-le avec un titre d'une ligne puis cette ligne.
- « nouveau » : écran nouveau, créé depuis sa page de départ (`nouveaux_ecrans`), recopiée puis changée comme dit ; la page de départ ne change pas ; première ligne de bande comme `facon_texte` la donne ; quatre images.

### Données fixes du plan U

Elles sont déjà écrites dans `EC/donnees-fixes-des-images.md`, lignes 151 à 174 (n'y touche pas ; leur résumé est dans plan.md, « Lignes ajoutées aux données fixes »). Cite-les par leur numéro réel (`donnees-fixes-des-images.md` l. N), après avoir ouvert la ligne. La l. 173 dit que, dans les l. 151 à 172, `abonnements.md` l. 34 se lit l. 35, `ecrans.md` l. 64 se lit l. 65 et `integrations-et-paiement-en-ligne.md` l. 72 se lit l. 73 : dans tes lignes de bande, cite les numéros d'aujourd'hui. La l. 174 (QM100) fixe les établissements des pages de l'abonnement et du paiement en ligne de SAS Mobile Express (Créteil · Soleil CRS, Saint-Denis · Centre SDE) et d'Atelier Morel (Atelier Morel · Grands Champs ATM seul).

### Captures et LISEZMOI

Captures depuis EC : `cd /tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-<lot> <dossier> <noms sans .html…>` (par exemple `ECH-U1`, 12 noms au plus par appel). Si une capture échoue sans raison claire, relance-la une fois. Compare les alertes de `dessin-1d/ECH-<lot>/rapport-cumule.json` à celles des lots précédents et dis les nouvelles.

LISEZMOI : `EC/images-module-1d/LISEZMOI-ECH-<lot>.md` (par exemple `LISEZMOI-ECH-U1.md`), un court texte puis un tableau dont l'en-tête est exactement :
`| Dossier | Page | Compte | Façon | Ce qui change | Règles |`
Une ligne par page de ton lot, copies et pages retirées comprises (Dossier = le dossier sous EC, Page = le nom sans `.html`).

## Porte du lot

Quand tout est fait, lance, en une seule commande (le verrou fait attendre ton tour si un autre dessinateur lance la sienne ; compte jusqu'à 20 minutes) :

`flock /tmp/claude-0/s/776445562285/scratchpad/etude-u/verif/porte.lock python3 -I /tmp/claude-0/s/776445562285/scratchpad/etude-u/verif/porte-lot.py <ton lot> --sans-comptes --avant /tmp/claude-0/s/776445562285/scratchpad/controles/resultats/2026-12-14-U0`

Elle doit dire 0 problème. Chaque problème se corrige dans ton lot, puis tu relances la porte. Un problème qui vient d'une page hors de ton lot (un autre dessinateur au travail) se dit dans le compte rendu, sans toucher à cette page. Avec `--sans-comptes`, un compte de contrôle plus haut qu'avant n'est qu'un avertissement (d'autres lots sont en cours) : dis-le dans ton compte rendu, Claude relance ensuite la porte de chaque lot sans cette option. Les autres avertissements se règlent ou s'expliquent un par un dans le compte rendu.

## Ton compte rendu

Court, en français : résultat de la porte (problèmes et avertissements), pages corrigées, pages à part créées, copies recopiées, pages retirées et ligne de LISEZMOI écrite, écrans nouveaux, alertes nouvelles des captures, texte « avant » introuvable s'il y en a, chaque avertissement laissé et pourquoi, et chaque contradiction trouvée entre le plan et une règle ou une page (ne tranche pas une contradiction de fond : fais le reste et dis-la).
