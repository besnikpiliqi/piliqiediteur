# Site public : le nouvel aspect, les formules et Stripe, sur les 13 pages

Décisions de l'éditeur du 14/12/2026 et du 15/12/2026 (`/home/user/piliqiediteur/.claude/rules/nouveau-piliqi.md`, lignes « Site public… » et « Fonctions écartées » ; `abonnements.md` ; `integrations-et-paiement-en-ligne.md`). Le site est très moderne, rapide et beau ; il présente tout PILIQI, relié, fondé sur les lois en vigueur ; chaque phrase reste vraie selon les règles.

Tu redessines les 13 pages de `EC/site-public/` avec l'aspect du prototype, tu y mets les formules d'abonnement et le paiement par Stripe, tu retires ce que l'éditeur a écarté, tu captures, puis tu refais la page de revue. Tu ne fais aucun commit, tu ne publies rien, tu ne lances aucun agent, tu ne touches ni aux règles, ni au cahier, ni à aucune page hors de `EC/site-public/`, et tu n'envoies rien à aucun site (aucun compte, aucun formulaire). Lance Python avec `python3 -I`.

EC = `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/`.
ETUDE = `/tmp/claude-0/s/776445562285/scratchpad/comparaison/site/`.

## Lire d'abord

- `ETUDE/principes.md` en entier : couleurs claires et sombres, Inter, grille, composants, captures du logiciel, mouvement, budget de vitesse, accessibilité AA. C'est la loi de l'aspect.
- `ETUDE/prototype/SP1-accueil-prototype.html` et ses captures : le modèle. L'accueil SP1 devient ce prototype, complété ; les 12 autres pages prennent le même aspect (même en-tête, même pied, mêmes composants, même police servie depuis `polices/`).
- `ETUDE/etude-aspect.md`, section « Comparaison du prototype », pour les mesures attendues.
- Les idées, mot pour mot : `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/cahier/9-site-public/idees-des-pages.md`. Elles valent toutes : 1 à 213, 214 à 238 (aspect), 300 à 307 (logiciels comparables), 400 à 410 (formules). Sans réponse de l'éditeur, chaque « Contenu » et chaque « Forme » est retenu, chaque question prend son option a. L'idée 238 a été corrigée : son option a donne les trois prix ensemble, jamais « dès » ni « à partir de ».
- Les consignes d'avant, qui valent sauf ce que celle-ci change : `/tmp/claude-0/s/776445562285/scratchpad/site-public/consignes-dessin.md`, `consignes-suite.md`, `consignes-dessin-tout.md` ; le générateur `/tmp/claude-0/s/776445562285/scratchpad/dessin-1d/SP1/gen/` et le générateur du prototype `ETUDE/outils/generer-prototype.py`.
- Les règles citées : `/home/user/piliqiediteur/.claude/rules/`. Relis chaque ligne avant de la citer.

## Ce qui change

1. **L'aspect, sur les 13 pages** : celui du prototype et de `principes.md`. Garde chaque texte d'idée déjà placé, mot pour mot, et chaque section à sa place (dix sections au plus par page). Si un texte ne tient pas, change la mise en page, jamais le texte.
2. **Les images** (idées 221 et 234, option a pour l'instant : captures de la maquette recadrées) : chaque capture du logiciel est recadrée sans bande d'annotation et sans aucune marque « Ajout » en pointillés, en WebP clair et sombre avec `srcset`, 150 Ko au plus chacune, chargée tard sous le premier écran ; reprends `ETUDE/outils/recadrer.py` et `recadrages.json`. Une capture qui garde une marque « Ajout » ou une ligne d'en-tête restée claire en sombre ne s'utilise pas : prends un autre écran qui montre la même chose, ou recadre plus serré.
3. **SP8 « Abonnements » et le prix de l'accueil** : les trois formules des idées 400 à 410 (Légère 15 €, 50 factures ; Étendue 29 €, 300 factures, chiffres clés, graphiques, « Trésorerie » ; Complète 49 €, sans limite, toutes les fonctions et le paiement des factures par Stripe), les prix HT par établissement et par mois, toujours ensemble, jamais « dès », « à partir de », prix barré, compte à rebours, essai gratuit ni badge « populaire » ; aucune formule mise en avant ; ce qui compte et ne compte pas (402) ; au-delà de la limite rien ne s'arrête (403) ; le calculateur « Quelle formule pour vous ? » (404) qui ne change que l'affichage, sans serveur ; « Dans chaque formule » (405) ; aucune remise à l'année. Vérifie chaque phrase sur `abonnements.md` (lignes « Plusieurs formules » à « Aucune remise à l'année », et la ligne « L'API n'est dans aucune formule »). Sur l'accueil, l'idée 238 a.
4. **Le paiement par Stripe** (`integrations-et-paiement-en-ligne.md`, ligne « Prestataire accepté » et ses sous-lignes) : partout où le site parle du paiement en ligne, il dit que le client paie la facture par carte bancaire (Apple Pay et Google Pay compris), par un lien envoyé avec la facture, sur le compte Stripe de la société ; que la société paie ses commissions à Stripe et reçoit son argent chez Stripe ; que PILIQI ne touche jamais l'argent ; que c'est dans la Complète. Aucun autre moyen (ni banque, ni PayPal).
5. **Ce que l'éditeur a écarté le 15/12/2026** : retire de toutes les pages toute mention de l'API, des webhooks, des connecteurs vers d'autres outils et de la lecture automatique des pièces, et de chaque fonction de la ligne « Fonctions écartées » de `nouveau-piliqi.md` ; aucun « bientôt », aucun bouton grisé. Note chaque phrase retirée dans le LISEZMOI, avec la page.
6. **Le budget de vitesse** (idée 232, `principes.md` §8), pour chaque page : HTML et CSS sous 100 Ko compressés ; aucun cadriciel JavaScript ; aucune requête vers un autre site ; une seule police (Inter, fichier local) ; premier chargement sous 15 requêtes et 500 Ko sur ordinateur, 300 Ko sur téléphone ; CLS 0. Adapte `ETUDE/outils/verifier-prototype.js` aux 13 pages et garde son résultat dans `EC/site-public/verification-aspect.json`.
7. **Les erreurs du plan U sur le site** : si le fichier `/tmp/claude-0/s/776445562285/scratchpad/etude-u/site-public-erreurs.md` existe quand tu as fini les pages, corrige aussi chaque erreur qu'il liste (dates, identifiants, données des exemples), selon `EC/donnees-fixes-des-images.md`, et note chacune dans le LISEZMOI. S'il n'existe pas encore, dis-le dans ton compte rendu.

## Bandes

Une ligne de bande ne se réécrit jamais. Chaque changement s'ajoute en ligne nouvelle à la fin de la bande de sa page : elle cite l'idée (« Idée 214 · Forme · … ») et la règle relue (« fichier.md l. N »), ou dit « affichage seul ».

## Vérifier

- `verif.py`, étendu aux idées 214 à 238 et 400 à 410 : chaque texte d'idée placé se trouve sur sa page, chaque image et chaque lien relatif existent, aucune page n'a plus de dix sections.
- Le vérificateur adapté du prototype, sur les 13 pages : contraste AA dans les deux modes, aucun défilement de côté de 320 à 1440 px, ni avec le texte agrandi à 200 % ; clavier avec contour visible ; mouvement réduit respecté ; aucune adresse vers un autre site ; le budget du point 6.
- `grep` sur les 13 pages : aucun « API », « webhook », « connecteur », « dès », « à partir de », « tout compris » ; aucun « 49 € » seul sans les deux autres prix.

## Captures

Les 13 pages se capturent toutes avec `bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh`, lancé depuis EC, comme avant ; une page « TROP HAUTE » se capture en morceaux (`consignes-suite.md`) ; supprime les anciennes captures d'une page dont le découpage change, pour qu'aucune image périmée ne reste.

## Page de revue

Refais `/tmp/claude-0/s/776445562285/scratchpad/site-public/revue/` avec `site-public/generer-revue.py`, sans changer les identifiants des questions déjà publiées (QS1 à QS3 du site et les numéros d'idées), car la page garde sa base de réponses :
- les 13 pages, chacune avec « Tel qu'il est » (la capture d'avant ce travail) à côté de « Ce que je vais faire » (la nouvelle) ;
- en haut, un encadré court : « Le site a son nouvel aspect », avec les mesures (poids, requêtes, polices, LCP, CLS) avant et après, et les six points de l'éditeur tels que le site les dit ;
- en bas, les questions des idées 215, 222, 225, 234 et 238, chacune avec son option a marquée « appliquée sans réponse », après les questions déjà présentes.
Vérifie-la avec `node /tmp/claude-0/s/776445562285/scratchpad/revue-menus/verif-dg.js <chemin absolu>` à 390 et 1280 : aucun défilement de côté, aucune image cassée ; mets à jour `revue/fichiers.json`.

## Ce que tu rends

Un compte rendu court, en français simple : les pages changées ; le nombre d'idées placées ; les mesures par page (poids, requêtes, contraste le plus bas, débordement) ; les phrases retirées (API et fonctions écartées) ; ce qui change sur SP8 et l'accueil ; les captures et leurs morceaux ; la taille de la page de revue ; ce qui reste douteux.
