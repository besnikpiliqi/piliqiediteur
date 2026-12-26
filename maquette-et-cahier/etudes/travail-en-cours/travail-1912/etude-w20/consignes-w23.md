# Lot W23 : « Suivi des pièces » à la disposition de l'écran d'origine, avec tous ses ajouts

Lis d'abord en entier `/tmp/claude-0/s/776445562285/scratchpad/etude-w20/consignes-w20.md` : ses interdits, ses captures (commande `cap-lot.sh`) et son aspect valent ici. Lis aussi la partie « B » de `/tmp/claude-0/s/776445562285/scratchpad/etude-w20/consignes-w21.md` (pages corrigées en place). Ce lot ne crée aucune page nouvelle : il corrige en place les sept pages de la liste fermée ci-dessous, et seulement elles.

Chemins : `EC` = `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/`, `W` = `/tmp/claude-0/s/776445562285/scratchpad/etude-w20/`.

Ne touche à rien dans `EC/images-module-16/` ni `EC/images-module-17/` (un autre lot y dessine). Ne fais aucun commit. Ne touche ni `.claude/`, ni `CLAUDE.md`, ni la maquette unique (`maquette-et-cahier/maquette/`, lecture seule).

## Pourquoi

L'éditeur a comparé l'écran d'origine (maquette unique, vue « Suivi des pièces » de « Ventes et achats » d'un dossier) à l'écran modernisé `R14.1-suivi-des-pieces` : l'origine est bien meilleure. Sa décision du 20/12/2026 : garder la disposition de l'origine **et** tout ce que l'écran modernisé y a ajouté. Le choix « Exercice 2027 » avec ses mois (Janv. … Déc. « en cours ») lui plaît : il reste tel quel.

La règle est écrite : lis `/home/user/piliqiediteur/.claude/rules/cabinet-hors-des-etablissements.md` l. 23 (en entier, jusqu'au bout de la ligne) et l. 24 à 35. Cite-la « cabinet-hors-des-etablissements.md l. 23 ».

## L'écran d'origine

- Son code (lecture seule) est extrait dans `W/travail/W23/origine-suivi.txt` : `cptFiltres`, `cptATraiter` (modèle C), `chip`, `fiBtn`, `STATUTS_CPT` et le CSS d'origine. Chaque page de la liste porte déjà ces classes dans sa `<style id="maquette">` (`cx-seg`, `cpt-card`, `cpt-hd`, `cpt-tys`, `cpt-ty`, `cpt-bulk`, `cpt-day`, `cpt-list`, `cpt-it`, `cpt-ck`, `cpt-ic`, `cpt-tx2`, `cpt-m`, `cpt-st`, `cpt-ac`, `cpt-qq`, `cpt-plus`, `cpt-vide`, `cpt-num`, `cpt-etabs`) : sers-t'en telles quelles. N'ajoute du CSS que pour ce que l'origine n'a pas (mention « Papier lu »…), court, dans un `<style>` ajouté après celui de la page, aux couleurs des variables de la page, clair et sombre.
- Pour avoir le rendu exact (balises, icônes SVG), ouvre la démonstration dans le navigateur, en lecture seule, comme `/tmp/claude-0/s/776445562285/scratchpad/correction-4/sonde-p19-dos.js` : `const { ouvrir } = require('<maquette>/tests/m1-outils')`, `ouvrir('<maquette>/piliqi-demo.html')`, puis `t.aller('claire', { v: 'dos', d: '<un dossier qui a des pièces>', t: 'vach' })`, puis clique « Suivi des pièces » (avec `<maquette>` = `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/maquette`). Enregistre le `outerHTML` de la carte `.cpt-card` du suivi et une capture dans `W/travail/W23/origine-rendu.html` et `W/travail/W23/origine.png`. Écris tes scripts dans `W/travail/W23/`, jamais dans la maquette.

## Ce que devient chaque page (de haut en bas)

Garde à l'identique, octet pour octet, tout ce qui vient avant le choix de l'exercice : barre du haut, menu, en-tête et onglets du dossier, ligne du rôle, encadré « Seulement les pièces comptables… », sélecteur « Journaux · Mois par mois · Suivi des pièces n ». Garde aussi tel quel le choix « Exercice 2027 » et ses mois, et le texte sous la liste.

Puis, à la place des puces « Tout / À traiter / Question / Traitée » et du tableau :

1. Les puces d'établissement de l'origine (`cx-seg cpt-etabs`, « Tous les établissements » puis chacun) seulement si la page en montrait déjà ou si le dossier en ouvre plusieurs dans ses autres pages ; sinon rien.
2. Une `section.cpt-card` qui commence par un petit titre « Suivi des pièces · novembre 2027 » (le mois de la page), puis `cpt-hd` :
   - les quatre onglets de l'origine, dans cet ordre et ces mots : « À traiter », « Questions au client », « Traitées », « Toutes », chacun avec son nombre (`span.n`) ; « Toutes » est la somme des trois autres ; le nombre suit le mois (règle des compteurs, dernière ligne de `ecrans.md`), jamais la puce de type ; l'onglet allumé est « Toutes » (la page montrait « Tout ») ;
   - les puces de type : « Toutes » (allumée), « Ventes », « Achats », « Avoirs », « Encaissements », « Journées de caisse ».
3. La barre `cpt-bulk` : « Tout sélectionner » (« Tout désélectionner » si toutes les cartes montrées sont cochées), le nombre des pièces choisies (« 3 pièces sélectionnées »), puis sur elles « Marquer traitées » (bouton principal), « Remettre à traiter » et « Poser une question ». Garde les mêmes pièces cochées que la page avait.
4. Les pièces en cartes `li.cpt-it` (classe d'état `todo`, `q` ou `ok`), rangées par jour sous un `h4.cpt-day` (« Vendredi 12 novembre 2027 »), les plus récentes d'abord. Chaque carte : case à cocher ; icône du type (reçu pour une vente, camion pour un achat, rachat et dépôt, flèche de retour pour un avoir, billets pour un encaissement, calculatrice pour une journée de caisse) ; en gras le type (« Rachat », « Facture d'achat », « Paiement du rachat », « Règlement du déposant », « Encaissement », « Journée de caisse · n ventes », « Charge »…) puis le numéro en bouton `cpt-num` ; dessous l'établissement, le nom écrit sur la pièce et le code de journal (`AC-NTE`, en police à chasse fixe) ; s'il y a lieu, une ligne « Papier lu » (vert, icône coche) ou « Papier manquant » (rouge, icône alerte) pour un rachat, un paiement de rachat et un règlement de déposant ; « Pièce jointe seule » ne s'écrit pas ; la question posée en `p.cpt-qq` (« … ») suivie de « Réponse reçue le 02/12 » quand la page la montrait ; « Pièce nouvelle d'un mois déjà traité » quand la page la montrait ; à droite le montant TTC (`cpt-m`, avec « TTC »), la pastille d'état (« À traiter », « Question au client », « Traitée ») et les gestes de l'origine : « Traitée » et « Question » pour une pièce à traiter, « Traitée » seul pour une pièce en question, « Remettre à traiter » et « Question » pour une pièce traitée.
5. « Afficher 40 de plus » seulement s'il y a plus de 40 pièces (pas dans ces pages).

Les pièces, leurs numéros, noms, montants, codes de journal, états, cochages, questions et réponses sont exactement ceux que la page montre. N'en invente aucune, n'en retire aucune, ne change aucun chiffre. La date de chaque pièce se prend dans une page du même dossier et du même mois qui la montre (`EC/images-module-14/R14.1-journal-achats.html` donne celles des achats du dossier 0655 : RB-NTE-2027-0412 le 02/11/2027, F-2027-0988 le 03/11/2027, RB-NTE-2027-0415 le 05/11/2027, DV-NTE-2027-0031 le 08/11/2027, F-2027-1011 le 12/11/2027 ; cherche les autres avec `timeout 60 grep -l` dans `EC/images-module-14/` et `EC/images-module-1d/`). Une date qu'aucune page ne donne se choisit dans le mois, et s'écrit dans ton compte rendu.

## La liste fermée et ce qui est propre à chacune

1. `EC/images-module-14/R14.1-suivi-des-pieces.html` (Inès B., dossier 0655, novembre 2027) : comme ci-dessus.
2. `EC/images-module-14/N14.1-ventes-et-achats-suivi-des-pieces.html` (Jean P., expert-comptable déclaré) : comme ci-dessus, avec ses propres pièces.
3. `EC/images-module-1d/images-module-14-N14.1-ventes-et-achats-suivi-des-pieces.html` : la copie de la page 2 que la maquette cliquable lit ; même redessin, en gardant ce qui la distingue de la page 2 (menus).
4. `EC/images-module-14/R14.1-role-assistante.html` (Sarah V., assistante) : aucune carte n'a « Traitée » ni « Remettre à traiter » ; « Question » reste ; dans `cpt-bulk`, « Tout sélectionner », le nombre choisi et « Poser une question », puis, à la place de « Marquer traitées », la ligne grisée qui dit pourquoi, déjà dans la page (même texte). Les pièces « Charge » avec le journal `CH` restent ainsi.
5. `EC/images-module-14/R14.1-mois-sans-piece.html` : onglets à 0, puces de type, pas de `cpt-bulk`, l'état vide de l'origine (`p.cpt-vide` avec l'icône) et le texte déjà dans la page (« Aucune pièce en septembre 2027 »).
6. `EC/images-module-14/R14.1-avant-votre-lien.html` : le bandeau gris « Exercice 2026 clos le 31/12/2026 » reste ; chaque carte porte la pastille « Traitée » et la mention « Avant votre lien », sans case à cocher ni geste (la page dit qu'aucun geste n'est offert : garde-le) ; pas de `cpt-bulk`.
7. `EC/images-module-14/R14.1-piece-et-questions.html` : la fenêtre ne change pas. Si la liste du suivi se voit derrière la fenêtre, redessine seulement cette liste de fond comme la page 1 ; sinon ne change que la bande (ligne « Corrigé ») et dis-le.

## Pour chaque page

- Sauvegarde d'abord une copie dans `W/travail/W23/avant/` (même nom ; la page 3 sous son nom `images-module-14-N14.1-ventes-et-achats-suivi-des-pieces.html`).
- Change la page par un script Python (dans `W/travail/W23/`), pas à la main dans un éditeur.
- Garde son `<title>` et sa bande `<aside class="annotation">`. En tête de la bande, ajoute `<li><b>Corrigé le 20/12/2026</b> · disposition de l'écran d'origine reprise (onglets d'état avec leur nombre, puces de type, pièces en cartes rangées par jour, « Traitée » et « Question » sur chaque pièce, « Tout sélectionner ») avec tout ce que l'écran modernisé y avait ajouté (exercice et mois, code du journal, papier, réponse reçue, pièce nouvelle d'un mois déjà traité, gestes sur les pièces choisies) (cabinet-hors-des-etablissements.md l. 23).</li>`. Dans les autres lignes de la bande, change seulement les mots qui décrivent l'ancien tableau (« la colonne « Papier » » devient « la mention « Papier lu » ou « Papier manquant » », etc.).
- Aucune marque de travail à l'écran (classes `ajout`, `correction…`, `data-etiquette` de travail).
- Recapture ses quatre images (clair et sombre, 1280 et 390), même nom de page, par `cap-lot.sh`, 12 noms au plus par appel. Aucune alerte « contraste ». À 390, rien ne déborde : la carte passe sur plusieurs lignes comme dans l'origine.
- Regarde toi-même la capture claire 1280 de chaque page : la disposition doit ressembler à `W/travail/W23/origine.png`.

## Vérification

Écris et lance `W/travail/W23/verifier.py`, qui, pour chaque page, vérifie et imprime :
- le `<title>` et tout le HTML avant le choix de l'exercice identiques à la copie de `avant/` (bande `<aside class="annotation">` mise à part) ;
- la présence de « Questions au client », « Traitées », « Toutes », « Journées de caisse », « Encaissements » (sauf la page 7 si sa liste ne se voit pas) ;
- le nombre de cartes `cpt-it` égal au nombre de lignes du tableau de la copie `avant/`, et les mêmes numéros de pièce ;
- aucune marque de travail hors de la bande ;
- les quatre images plus récentes que la page.
Il doit finir sans problème.

## Comparaison, sans rien changer

Ouvre aussi, dans la démonstration, les vues « Journaux » (modèle A) et « Mois par mois » (modèle B) du même onglet, et compare-les à `EC/images-module-14/R14.1-journal-achats.html` et `EC/images-module-14/R14.1-mois-par-mois.html`. Écris dans `W/travail/W23/comparaison-a-b.md`, en quelques lignes chacune, ce que l'origine a et que la page modernisée n'a pas, et l'inverse. Ne change aucune de ces pages.

## Compte rendu

Court, en français : pages corrigées, dates de pièces choisies faute de source, résultat de `verifier.py`, ce que dit `comparaison-a-b.md`, ce que tu n'as pas pu faire.
