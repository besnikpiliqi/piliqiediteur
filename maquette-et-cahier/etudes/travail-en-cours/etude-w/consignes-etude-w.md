# Étude W : les écrans des fonctions QL et des formules d'abonnement

Deux travaux attendent leur dessin depuis la fin du plan U.

**Les fonctions QL** (QL1 à QL10, option a, décision de Claude) :
- leurs lignes de règles sont dans `/home/user/piliqiediteur/.claude/rules/` (commits 7ce99960 et 72d0745e) ;
- leurs données fixes sont aux l. 175 à 189 de `donnees-fixes-des-images.md` ;
- leurs écrans sont décrits dans `EC/../etudes/logiciels-comparables/regles/ecrans.md` : 25 écrans nouveaux et 30 fichiers à changer.

**Les formules d'abonnement** (Légère, Étendue, Complète : `abonnements.md` l. 24 à 31) :
- leurs écrans sont décrits dans `EC/../etudes/formules/etude-formules.md` § 9 et dans `pages-a-redessiner.json` : 62 pages existantes (dont 6 à relire seulement) et 14 pages nouvelles.
- La règle (`abonnements.md` l. 15) permet de les dessiner dans la maquette avec les prix proposés, en attendant l'accord écrit de l'éditeur (Q24.1).

Ton étude prépare le plan W, qui les dessine tous, sans erreur (décision de l'éditeur du 14/12/2026, `nouveau-piliqi.md`, lignes « zéro erreur »).

## Ce que tu fais et ne fais pas

Tu fais une étude, sans dessiner aucune page. Tu écris seulement dans `/tmp/claude-0/s/776445562285/scratchpad/etude-w/`.

Tu ne modifies rien d'autre :
- ni page, image, `m01.js`, ni `donnees-fixes-des-images.md` : tu proposes des lignes, voir plus bas ;
- ni rien sous `/home/user/piliqiediteur/` ;
- ni les dossiers `controles/`, `etude-u/`, `etude-v/`, `etude-caisses/`, `EC/../etudes/`.

Tu ne fais aucun commit, tu ne lances aucun agent et tu ne vas sur aucun site. Tu ne fais aucune capture : le disque est presque plein. Tu ne lances pas `controles/tout.py`, qui est lourd ; un contrôle seul (`controles/c-*.py`) se lance si tu en as besoin, avec sa sortie dans `etude-w/`. Lance Python avec `python3 -I`.

## État de la maquette

EC = `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/`. Lis l'arbre de travail.

**Depuis les brouillons, les plans U et V ont changé beaucoup de pages.**
- Toutes les pages à part que `ecrans.md` disait « nouvelles » existent maintenant dans `images-module-1d/` : la façon devient « corriger la page à part existante ».
- Des pages des formules ont pu changer aussi, ou avoir maintenant une page à part.
- Relis donc chaque page aujourd'hui avant d'écrire son changement.

**Deux travaux tournent en même temps que ton étude :**
- La passe C du plan V (`etude-v/passe-c/`) change des couleurs, sans changer de texte.
- L'étude des caisses (`etude-caisses/`) prépare des lots K sur des pages de caisse de SAS Mobile Express. Exemple : `images-module-1d/images-module-06-E6.2-factures-nature-et-recherche.html`, où QL1 ajoute aussi des onglets.

Tes lots passeront après les lots K. Pour chaque page que tu partages avec eux :
- marque-la « à revérifier après les lots K » ;
- range-la dans un lot W à part, le dernier.

Ne comptent pas :
- `depart-*` ;
- `essai-factures-recues/`.

`EC/site-public/` compte ici : QL9 et les formules y touchent SP1, SP8, SP10, SP14 et SP15.

## Lire d'abord

1. `EC/../etudes/logiciels-comparables/regles/` :
   - `ecrans.md`, `donnees-fixes.md`, `questions-ql.txt`, `a-soumettre.md` et `revue.md` ;
   - les règles telles qu'elles sont écrites aujourd'hui dans `.claude/rules/`, qui priment sur `regles-proposees.md`.
2. `EC/../etudes/formules/` :
   - `etude-formules.md`, en entier ;
   - `pages-a-redessiner.json` ;
   - `questions.txt` (QA1 à QA12) et `questions-stripe.txt` ;
   - `abonnements.md` aujourd'hui.
3. `EC/donnees-fixes-des-images.md`, 194 lignes, en entier. Surtout :
   - l. 175 à 189 : QL et formules ;
   - l. 188 : SAS Mobile Express en Complète ;
   - l. 170 et 174 : paiement en ligne, établissements des pages de l'abonnement.
4. Les façons et les consignes du dessin :
   - `etude-u/consignes-dessin-u.md` et celles qu'il fait lire ;
   - `etude-v/consignes-dessin-v.md`.

   Les originaux de la maquette unique ne changent pas : leur correction va sur une page à part de `images-module-1d/`. Les pages de Claude se corrigent à leur place. Les écrans de l'espace du cabinet se modernisent à leur place. Les copies se recopient. Les galeries s'ajoutent.
5. La forme d'un plan et sa porte :
   - `etude-v/plan.json` et `etude-v/plan.md` ;
   - `etude-v/verif/porte-lot-v.py`, qui vérifie chaque paire « texte d'avant » → « texte d'après » et chaque écran nouveau.
6. Les contrôles : `controles/LISEZMOI.md` (journal J1 à J31). Chaque page que tu changes ou crées doit rester à zéro erreur de chaque contrôle. Exemples :
   - les compteurs suivent les lignes ;
   - un état garde sa couleur (`etude-u/etats-et-couleurs.md`) ;
   - les dates sont justes ;
   - « Stripe » est nommé ;
   - le contraste AA est tenu (`ecrans.md` l. 64 et l. 65, palette de la passe P du plan V).

## Ce que ton plan contient

### 1. Chaque écran nouveau

Pour chacun, donne :
- son nom (les numéros libres de `ecrans.md` ; vérifie qu'ils le sont encore) ;
- son dossier et sa page de départ, qui existe ;
- le compte qui regarde ;
- ses états (vide, rempli, refus, téléphone, dont chaque état à part) ;
- le texte exact des éléments nouveaux, avec les valeurs des données fixes et les règles citées (fichier et ligne, relue).

Un écran nouveau qui montre un geste a ses états, comme `ecrans.md` le dit.

### 2. Chaque page à changer

Pour chacune, donne :
- sa façon ;
- chaque changement sous la forme « texte d'avant » → « texte d'après », ou « Ajout · » suivi du texte qui apparaît, avec les règles citées.

Un texte d'avant doit être présent tel quel aujourd'hui.

Les copies suivent leur source. Pour les formules, les 62 pages se relisent toutes aujourd'hui, et la liste se refait par une recherche sur toute la maquette (prix de 49 €, prix unique, 58,80 €…). Un montant qui change se recalcule en centimes entiers.

### 3. Ce qui se contredit

Comparez :
- un brouillon et une règle d'aujourd'hui ;
- un brouillon et une page d'aujourd'hui ;
- QL et les formules entre eux (exemple : une fonction QL réservée à une formule, `etude-formules.md` § 9).

Chaque contradiction se règle par la règle écrite, ou devient une question.

### 4. Les lots

Lots « W1 », « W2 »… :
- 35 pages au plus chacun, écrans nouveaux compris ;
- une page n'est que dans un lot ;
- une page et ses copies sont dans le même lot ;
- donne leur ordre.

Les pages partagées avec les lots K vont dans le dernier lot (voir plus haut).

### 5. Les questions

Elles se numérotent à partir de QM140 (la passe C prend QM106 et après, les caisses QM115 et après). Trois options au plus. L'option a est ta recommandation, que le plan applique tout de suite (« décision de Claude, option recommandée »). Une question de droit se tranche par la règle écrite ; si la règle se tait, dis-le.

### 6. Les données fixes

Une donnée nouvelle s'écrit en ligne proposée dans `etude-w/donnees-fixes-proposees.md`, sans numéro (« W1 », « W2 »…). Une ligne existante ne se réécrit pas.

## Fichiers à rendre dans `etude-w/`

- `plan.md` : la synthèse (pages, écrans nouveaux, changements), puis le détail par lot et les questions ;
- `plan.json` : même forme que `etude-v/plan.json` :
  - `lots` → pages avec `page`, `compte`, `facon`, `facon_texte`, `points`, `ids`, `changements` [`texte`, `regles`, `erreurs`], `lot` ;
  - `nouveaux_ecrans` et `pages_a_part_a_creer` s'il en faut ;
- `questions.txt` ;
- `donnees-fixes-proposees.md` ;
- les sorties de tes scripts en `o-*.txt`.

Rends un compte rendu court en français :
- les nombres ;
- les lots ;
- les questions et leur option a ;
- ce que tu n'as pas pu trancher.
