# Contrôles automatiques de toute la maquette (« zéro erreur »)

Décision de l'éditeur du 14/12/2026 (`/home/user/piliqiediteur/.claude/rules/nouveau-piliqi.md`, dernières lignes) : la maquette se corrige, avant le code, jusqu'à n'avoir plus aucune erreur, même petite, données d'exemple comprises. Chaque vérification porte sur toutes les pages, par un contrôle automatique pour chaque sorte d'erreur. Ton travail : construire ces contrôles, les lancer sur toute la maquette et donner leurs comptes. Tu ne corriges aucune page.

Tu n'écris que dans `/tmp/claude-0/s/776445562285/scratchpad/controles/`. Tu ne modifies aucune page, ni `donnees-fixes-des-images.md`, ni `m01.js`, ni rien sous `/home/user/piliqiediteur/` ; aucun commit ; aucun agent. Lance tout script avec `python3 -I`.

Maquette : dépôt `/tmp/claude-0/s/776445562285/scratchpad/maquette`, commit `4f55a495` ; pages : EC = `maquette-et-cahier/en-cours/`. Les contrôles lisent les pages du dossier de travail par défaut, ou d'un commit donné (`--commit 4f55a495`, lu par `git show`, sans rien extraire). Pendant ton travail, d'autres agents lisent la maquette, et un autre écrit seulement dans `EC/site-public/` (à ignorer). Les fichiers `depart-*`, le dossier `essai-factures-recues/` et `__pycache__` ne comptent pas. La bande de chaque page (`aside.annotation`) est exclue de tous les contrôles : seul l'écran compte.

## Lire d'abord

- `/home/user/piliqiediteur/.claude/rules/nouveau-piliqi.md`, `ecrans.md`, `organisation-du-travail.md`.
- `maquette-et-cahier/PARTIES-ET-ECRANS.md` (les écrans acceptés, par partie, avec leur état) et les `LISEZMOI*.md` des dossiers d'images.
- `EC/donnees-fixes-des-images.md` (137 lignes) et `maquette-et-cahier/maquette/demo/fictif/m01.js`.
- Les restes et douteux des derniers plans, qui montrent les sortes d'erreurs déjà trouvées : `/tmp/claude-0/s/776445562285/scratchpad/etude-s/restes-apres-s.md`, `etude-s/plan.md` (« Douteux, non vérifié »), `etude-r/plan.md`.
- Les outils déjà faits, à reprendre plutôt qu'à refaire : `/tmp/claude-0/s/776445562285/scratchpad/etude-s/scripts/` et `etude-s/verif/verif-numeros.py`.

## Ce que tu construis

1. **Les pages suivies** (`pages-suivies.json` et `pages-suivies.md`) : la liste des pages que le code suivra, chacune avec son écran et sa partie. Puis chaque page écartée, avec sa raison et sa preuve :
   - un écran venu de la maquette unique, gardé tel quel, qui a une page à part dans `images-module-1d/` (nom `images-module-XX-<nom>.html` pour `images-module-XX/<nom>.html`) : se contrôle par sa page à part ;
   - une copie identique d'une autre page : se contrôle comme sa source (donne les groupes) ;
   - une version remplacée : seulement si un LISEZMOI, `PARTIES-ET-ECRANS.md` ou une ligne de bande le dit (cite-le) ; sans preuve, la page reste suivie ;
   - les pages qui ne sont pas des écrans (pages de revue, outils, exemples de documents reçus de fournisseurs) : dis lesquelles et pourquoi.
2. **Le registre** (`registre.json`) : une seule source lisible par un script de toutes les données d'exemple : sociétés, établissements (nom, code, SIRET, territoire, activités, état), comptes et personnes (nom, initiales, rôles par société et par dossier), clients, fournisseurs, produits, documents (type, numéro, date, client, montants, état), dossiers du cabinet (client, missions, lettre de mission, honoraires, DSN), séries de numéros. Il part des données fixes (qui priment, ligne citée) et de `m01.js`, puis de ce que les pages montrent quand elles s'accordent. Chaque désaccord entre les données fixes et `m01.js`, ou entre pages sans source qui tranche, va dans `conflits.md` (ce qui est montré où, et une proposition), sans rien trancher dans les pages.
3. **Un contrôle par sorte d'erreur** (`c-<sorte>.py`), et `tout.py` qui les lance tous et écrit `resultats/<date>/<sorte>.json` et un résumé. Au moins :
   - documents : un même numéro (FAC-, AV-, TK-, DEV-, et les autres séries) a partout un seul type, une seule date, un seul client, les mêmes montants et un état possible ;
   - personnes : une personne a partout le même nom, les mêmes initiales et, dans un même dossier ou une même société, le même rôle ; une pile d'avatars montre l'équipe du registre ;
   - dossiers du cabinet : un seul client, les mêmes missions (paie ou non), les mêmes honoraires, la même DSN partout ; ce que dit la société de sa paie s'accorde avec la lettre de mission ;
   - compteurs : le nombre d'un onglet, d'une pastille ou d'une pagination (« 1–20 sur 52 ») s'accorde avec les lignes montrées quand la liste est entière ;
   - calculs : un total est la somme de ses lignes, HT + TVA = TTC, la TVA d'une ligne est son HT fois son taux, arrondie une fois au centime (`prix-et-tva.md`) ;
   - ordre : une liste rangée par date l'est vraiment ; dans une série, les numéros croissent avec les dates ;
   - états : chaque libellé d'état a sa pastille de couleur, et un même état a la même couleur partout (`ecrans.md`) ;
   - noms et identifiants : une même société, un même établissement, un même client s'écrivent partout pareil ; SIREN et SIRET passent la clé de Luhn (sauf les exceptions connues des règles, citées) ; un numéro de TVA a la bonne clé pour son SIREN ;
   - dates : dates qui existent, jour de la semaine juste, ordre possible (émission avant échéance, etc.).
   Chaque erreur trouvée donne : la page, le texte à l'écran, ce qu'il devrait être selon le registre, et la source.
4. **Les exceptions** (`exceptions.json`) : seulement ce qu'une ligne de règle ou des données fixes justifie, citée ; jamais pour faire baisser un compte.
5. **`LISEZMOI.md`** : comment lancer, ce que couvre chaque contrôle, et ce qu'aucun contrôle ne couvre (à relire à la main).

## Lancer et rendre

Lance `tout.py` sur le commit `4f55a495`. Regarde un échantillon des erreurs de chaque contrôle pour écarter les fausses alertes de l'outil lui-même (corrige l'outil, pas le compte). Rends un compte rendu court, en français : nombre de pages suivies et écartées, nombre d'erreurs par contrôle, les dix erreurs les plus parlantes, les conflits du registre, ce qu'aucun contrôle ne couvre.
