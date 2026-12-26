# Contrôles automatiques de la maquette

Ces scripts vérifient toutes les pages de la maquette pour chaque sorte d'erreur et en donnent le compte. Ils ne corrigent aucune page. Ils lisent le dépôt `/tmp/claude-0/s/776445562285/scratchpad/maquette`, dans `maquette-et-cahier/en-cours/` (EC).

- **Par défaut**, ils lisent le dossier de travail.
- **Avec `--commit <sha>`**, ils lisent ce commit par `git show` et `git cat-file`, sans rien extraire.

Ils ne comptent pas :
- les fichiers `depart-*`, `essai-factures-recues/` et `__pycache__` ;
- la bande de chaque page (`aside.annotation`), car seul l'écran compte.

`EC/site-public/` se contrôle à part : ses erreurs se comptent à part et n'entrent dans aucun lot (voir « Site public »).

## Lancer

Lancez toujours Python avec `-I`. La commande qui fait tout :

```
cd /tmp/claude-0/s/776445562285/scratchpad/controles
python3 -I tout.py --commit 4f55a495
```

`tout.py` lance trois étapes, dans cet ordre :
1. `pages.py` écrit `pages-suivies.json` et `pages-suivies.md`.
2. `registre.py` écrit `registre.json` et `conflits.md`.
3. Il lance ensuite chaque contrôle `c-<sorte>.py` sur le même commit, dont les dix venus du plan V (J24) : totaux, ordre-annonce, par-page, cellule-etat, filtre-couleur, stripe, dates-calculees, bande-ecran, api et contraste. Ces dix-là ne lisent pas le site public.

Il écrit `resultats/<date>/<sorte>.json`, puis `resultats/<date>/resume.json` et `resume.md`. Il lance ensuite sur le site public les contrôles qui s'y appliquent et écrit `resultats/<date>/site-public/<sorte>.json` ; le résumé les donne dans un tableau à part.

Options de `tout.py` :
- `--date AAAA-MM-JJ` donne le nom du dossier de résultats (par défaut, la date du jour).
- `--sans-pages` et `--sans-registre` reprennent les fichiers déjà écrits.

Un contrôle se lance aussi seul :

```
python3 -I c-documents.py --commit 4f55a495
python3 -I c-documents.py --commit 4f55a495 --sortie resultats/x/documents.json
python3 -I c-dates.py --site-public --sortie resultats/x/site-public/dates.json
```

Sans `--sortie`, le contrôle affiche son compte et ses trente premières erreurs. Avec `--site-public`, il lit les 13 pages de `EC/site-public/` au lieu des pages suivies. `c-contraste.py --fichiers <page.html> …` lit des pages hors de EC (essai de la passe P).

Chaque erreur donne quatre éléments :
- `page` : la page, relative à EC ;
- `ecran` : le texte à l'écran ;
- `attendu` : ce que la page devrait dire, selon le registre ou la règle ;
- `source` : la ligne de règle, la ligne des données fixes, `m01.js`, ou le conflit du registre.

S'ajoutent un `genre` et, selon le cas, `numero`, `dossier`, `personne` et `ou` (le tableau et la ligne).

Le cache `cache/vues.json.gz` garde la lecture de chaque page. Il est indexé par l'empreinte de la page et par la version de la lecture (`VERSION_VUE`, 10), donc une page modifiée, ou une lecture changée, est relue d'elle-même. La lecture de toutes les pages prend environ une minute et demie ; un contrôle seul prend quelques secondes une fois le cache fait.

## Fichiers

| Fichier | Rôle |
|---|---|
| `commun.py` | Lecture du dépôt (dossier de travail ou commit) et lecture de chaque page (`vue`). Une vue donne l'écran sans la bande, l'écran sans la valeur des champs de saisie, les tableaux avec leurs en-têtes, les pastilles, leur couleur et si elles sont d'une barre de filtres, les compteurs, les pieds, les piles d'avatars, le sélecteur du menu et le compte. Le module applique aussi les exceptions et écrit les résultats. |
| `pages.py` | Pages suivies et pages écartées, chacune avec sa raison et sa preuve. |
| `docs.py` | Lecture des documents vus sur une page : numéro, type, date, client, TTC, état. |
| `registre.py` | Registre des données d'exemple (`registre.json`) et conflits (`conflits.md`). |
| `outils_v.py` | Outils des dix contrôles du plan V : HTML brut d'une page au commit demandé, tableau des états, jour de l'écran. |
| `c-<sorte>.py` | Un contrôle par sorte d'erreur. |
| `tout.py` | Lance tout et écrit le résumé. |
| `exceptions.json` | Exceptions justifiées, chacune citée. |

## Pages suivies

`pages.py` donne à chaque page écartée une seule raison : la première qui vaut, dans l'ordre suivant.

1. **Pas un écran.** Ce sont les galeries `index.html` et les `page-de-revue/`. La preuve est leur structure : ni bande ni `data-sp`. Au commit `4f55a495`, il y en a 39 : 35 galeries et 4 pages de revue. Hors de `essai-factures-recues/`, aucune autre page HTML d'outil ni de document de fournisseur n'existe, et aucune page suivie n'est sans bande et sans `data-sp`.
2. **Version remplacée.** La page n'est écartée que si un LISEZMOI, `PARTIES-ET-ECRANS.md` ou une ligne de bande le dit, cité. Sans preuve, la page reste suivie. Les pages « -v2 » sans preuve sont listées comme candidates dans `pages-suivies.md` et restent suivies. Deux lignes, proposées par le plan U et pas encore écrites, seront lues dès qu'elles le seront :
   - dans `images-module-2b/LISEZMOI.md`, une ligne qui dit que « chaque écran « -v2 » de ce dossier remplace l'écran du même nom » de `images-module-2/` (point P-V2 du plan U) ;
   - dans un LISEZMOI d'un dossier d'images (`LISEZMOI.md`, ou `LISEZMOI-*.md` dans images-module-1d), une ligne qui commence par « - Pages retirées » et nomme chaque page entre accents graves : ces pages sont écartées sans écran qui les remplace (plan U : points U14, transferts, `achats-et-stock.md` l. 118, et U16, API et webhooks, `api-et-webhooks.md` l. 21) ; la copie d'une page retirée se nomme aussi, dans le LISEZMOI de son propre dossier, sinon elle deviendrait la page suivie de son groupe.
3. **Page à part.** Un écran venu de la maquette unique, gardé tel quel, qui a sa page à part dans `images-module-1d/` (`images-module-XX-<nom>.html`), se contrôle par cette page à part.
4. **Copie identique.** Même écran octet pour octet, bande, titre et description ôtés. La page se contrôle par sa source ; les groupes sont donnés.

Chaque page suivie porte sa partie (d'après son dossier) et son repère d'écran (E3.11, N7.4…). Seules 1 236 des 2 728 pages suivies sont rattachées, par leur route, à l'un des 229 écrans de `PARTIES-ET-ECRANS.md` (`numero_229`). Les autres ne portent que leur partie et leur repère.

## Registre et conflits

`registre.py` part de quatre sources, de la plus forte à la plus faible :
1. les données fixes, qui priment, ligne citée ;
2. `m01.js` et `numeros-fictifs.json` ;
3. la page de référence que les données fixes désignent (R13.4 pour les équipes) ;
4. ce que les pages suivies montrent quand elles concordent.

Chaque désaccord entre deux sources, ou entre pages sans source pour trancher, va dans `conflits.md` : ce qui est montré où, et une proposition. Les contrôles comptent les pages hors du groupe le plus nombreux en citant le conflit. Les numéros des conflits (C01…) changent quand un conflit s'ajoute : lisez-les toujours dans le `conflits.md` du dernier lancement.

Un désaccord qu'une ligne des données fixes ajoutée par l'étude U (l. 151 à 168) tranche n'est plus un conflit : `registre.py` le range dans « Réglés par les données fixes » de `conflits.md` (puces `R01`…, jamais un titre `## `), avec la ligne citée, et la valeur de la ligne devient celle du registre. Les pages qui montrent une autre valeur restent comptées par leur contrôle.

Le registre lit aussi, dans ces lignes :
- la règle des avatars (l. 156) : `avatars` ;
- le tableau des états et de leurs couleurs (l. 160, `etude-u/etats-et-couleurs.md`) : `etats` ;
- les jours illustratifs des écrans qui montrent un état d'après le 03/12/2027 (l. 84, l. 158, l. 161 à 163, l. 165) : `jours_illustratifs` ;
- les numéros que les données fixes remplacent (l. 157, chantiers de Rennes ; l. 167, tickets de Vannes du 01/11/2027) : `numeros_interdits`, genre « numéro remplacé » ;
- les numéros, dates et clients que la l. 167 fixe (tickets TK-VGO-2027-004736 à 004741, FAC-RRN-2027-000124 du 14/09/2027) : `documents` ;
- les honoraires et la paie du dossier 0388 (l. 168 : 220,00 € HT par mois, sans paie) : `dossiers`.

## Ce que couvre chaque contrôle

### documents (`c-documents.py`)

Un numéro (FAC-, AV-, TK-, DEV-, RAC-, Z-, ACH-…) a partout un seul type, une date, un client, un TTC et un état possible.

- **forme** : le numéro ne suit pas la forme des séries, `PRÉFIXE-CODE-ANNÉE-6 chiffres` (`documents-de-vente.md` l. 28 à 33). Cela vise aussi les formes que les données fixes interdisent : « FAC-LYS- » (l. 88), « CE- » (l. 120), Z à 6 chiffres (l. 105).
- **hors série** : le numéro est au-delà du dernier de sa série (« Rien après … »).
- **type** : le type ne suit pas le préfixe.
- **date**, **client**, **montant TTC** : la valeur diffère du registre. Les genres « (conflit) » désignent les pages minoritaires d'un numéro dont les pages se contredisent.
- **état impossible** : l. 25 et l. 34 (un numéro n'est jamais un brouillon), un devis payé, un ticket envoyé, etc.
- **numéro remplacé** : un numéro que les données fixes remplacent par un autre (l. 157 : les devis et factures de 2026 des chantiers de Rennes deviennent ceux de 2027) ; l'attendu donne le nouveau numéro.

Une ligne où une autre référence précède le numéro PILIQI dans sa cellule (le bordereau PABLO-2027-1182 de N7.5, par exemple) est une ligne liée : elle compte comme un événement du document, mais ni son client ni sa date ne se lisent sur elle.

### personnes (`c-personnes.py`)

- **graphie** et **initiales** : nom et initiales des personnes du registre. Les initiales se comparent sans les accents.
- **rôle (en-tête)** : rôle donné dans le menu du compte.
- **rôle (dossier)** : rôle dans un dossier, d'après l'équipe de R13.4 (données fixes l. 66). Un dossier n'a qu'un rôle principal (`equipe-du-cabinet.md` l. 25). Le contrôle lit les formes « Nom · Rôle », « Nom, rôle » et « Rôle : Nom » ; un rôle nié (« pas de », « sans ») ne compte pas.
- **pile** : une pile d'avatars d'un dossier ne montre pas son équipe du registre.
- **rôle (dossier)**, carte « Votre équipe » ou « Votre équipe au cabinet » d'une page de société : chaque membre de la carte a le rôle que l'équipe du dossier de cette société lui donne. Le dossier se lit par la société de la page, comme pour « dossiers ».

### dossiers (`c-dossiers.py`)

Le dossier d'une page se lit dans le fil « Dossiers › Dossier 0427 », sinon dans le titre, sinon dans la société du sélecteur.

- **client** : le numéro d'un dossier est suivi du nom du client d'un autre dossier.
- **paie** : le bloc « Mission » ne s'accorde pas avec la lettre de mission (données fixes l. 81), ou cite la paie d'un dossier « sans salarié ».
- **salariés** : « Paie et DSN (N salariés) » ne s'accorde pas avec la lettre (l. 123, l. 137) ou avec l'en-tête de la page.
- **honoraires** : honoraires mensuels du bloc « Mission » différents du registre (l. 120, l. 123 ; l. 168 pour 0388). Pour un dossier sans source, la valeur retenue est celle du plus de pages. Quand une ligne ajoutée par l'étude U fixe la valeur, l'erreur la cite en premier.
- **DSN** : la DSN de novembre de 0641 ou 0655 est dite « Déposée par le prestataire de paie » (l. 137).
- **DSN montant** : montant différent du registre (0655, l. 107) ou hors du conflit de 0641.
- **paie société** : une page de la société de 0641 ou 0655 dit sa paie confiée à un prestataire (l. 81 et l. 137). Le contrôle compte une erreur par page, ses phrases réunies.

Une même page de 0655 compte donc souvent deux erreurs : sa ligne DSN (« DSN ») et sa phrase sur la paie (« paie société »). Ce sont deux textes à corriger.

Sur une page de 0655 où paraît Jean P., la société est dans l'état sans cabinet lié des données fixes l. 83 et l. 141 : sa paie y est faite par un prestataire, qui dépose la DSN. Les genres « paie société » et « DSN » ne s'y appliquent pas.

### compteurs (`c-compteurs.py`)

- **pied** : « de A à B sur N » impossible, ou qui ne vaut pas les lignes montrées.
- **onglet** : l'onglet actif ne vaut pas le « sur N » du pied.
- **liste entière** : sans pied ni pagination, la seule liste de la page montre plus de lignes que n'en compte l'onglet actif. Moins de lignes ne prouve rien, car l'image peut couper la liste. Les filtres des cartes « À faire » (Tout · Urgent · En attente · Pour information) comptent des cartes, pas les lignes d'un aperçu : ils sont laissés.
- **somme** : un onglet « Tout » ne vaut pas la somme des onglets de type.
- **en-tête** (depuis J31) : l'en-tête « N entrées » d'un journal ne dit pas le même nombre que le « sur N » du pied de la liste.

Les lignes « Solde d'ouverture », « Solde de clôture », « Report », « Total », « Totaux », « Totaux de la période » et « Sous-total » ne sont pas des lignes de la liste : elles ne se comptent pas.

### calculs (`c-calculs.py`)

- HT + TVA = TTC, par ligne, par bloc de totaux et dans les phrases.
- TVA d'une ligne de vente = TTC × t ÷ (1 + t), arrondie une fois, à un centime près (`prix-et-tva.md` l. 79 à 81).
- Quantité × PU TTC − remise = total (l. 73). Quantité × PU HT = total sur les pages d'achat.
- Total de colonne d'une liste entière, et débit = crédit d'une écriture.

La TVA d'un fournisseur (achats, factures reçues, charges) n'est pas recalculée : elle est celle de sa facture.

### ordre (`c-ordre.py`)

- **liste** : une liste ne suit pas le sens de sa flèche de tri, ou, sans flèche, celui d'au moins 75 % des paires de lignes voisines. Les listes triées sur une autre colonne ou par numéro sont laissées.
- **série (page)** et **série (registre)** : les numéros d'une série doivent croître avec les dates (`documents-de-vente.md` l. 27). Les ACH et AVF sont laissés, car leurs dates sont celles des fournisseurs.
- **ticket Z** : un Z doit porter le rang de sa journée (données fixes l. 105 et l. 112 ; `caisse-et-clotures.md` l. 47).

### états (`c-etats.py`)

La source est le tableau des états et de leurs couleurs, `etude-u/etats-et-couleurs.md` (données fixes l. 160, QM94) : un mot, une couleur dans tout PILIQI, et un mot nouveau là où le sens diffère.

- **sans pastille** : un mot d'état écrit en texte nu dans une colonne « État » ou « Statut » (`ecrans.md` l. 64 : chaque état a une couleur et un mot). Une erreur compte par mot d'état et par tableau ; le nombre de lignes est donné. Une cellule qui est une phrase (sept mots ou plus, dont le début n'est pas un mot du tableau) n'est pas un mot d'état.
- **couleur** : une pastille d'état dont la couleur n'est pas celle du tableau.
- **mot** : un mot que le tableau change dans une partie (colonne « Nouveau mot ») et que la page de cette partie montre encore.
- **hors tableau** : un mot d'état lu dans les pages et absent du tableau (à y ajouter avec sa couleur).

Les pastilles d'une barre de filtres ne sont pas des états : une pastille dont le parent direct porte au moins deux pastilles, dont « Tous », « Toutes » ou « Tout » (avec ou sans son compte), ne compte pas. Les marques « Ajout », « Nouveau », le tri et le type de client ne comptent pas non plus. Une pastille BEM à modificateur (`x__etat`) compte comme pastille, mais sa couleur propre au dessin n'est pas comparée.

Sans le tableau, l'ancienne lecture s'applique : couleur de la majorité des pages de la partie (« couleur »), puis entre parties (« couleur (mot partagé) »).

### identifiants (`c-identifiants.py`)

- **clé SIREN** et **clé SIRET** : la clé de Luhn est fausse (`catalogue.md` l. 20 ; `demonstration.md` l. 33 et 35).
- **SIREN réel possible** : le SIREN ne commence pas par 00 (`numeros-fictifs.json`, « regle » ; `demonstration.md` l. 34).
- **clé TVA** : (12 + 3 × (SIREN mod 97)) mod 97.
- **clé IBAN** : `catalogue.md` l. 101.
- **EAN** : la clé est fausse, ou le préfixe n'est pas entre 20 et 29 (`demonstration.md` l. 36).
- **SIRET**, **SIREN** ou **TVA du registre** : le numéro écrit juste après le nom d'un établissement ou d'une société du registre n'est pas le sien.
- **graphie** : un nom du registre (société, établissement, client, fournisseur) est écrit autrement. La comparaison ignore les accents, la casse et les séparateurs. Les écritures toutes en capitales et les adresses e-mail sont laissées. L'écriture du répertoire Sirene ne vaut que sur les écrans du répertoire et dans le sélecteur (données fixes l. 159).
- **sélecteur** : le sélecteur du menu ne s'accorde pas avec le registre (code, société, SIREN).
- **sélecteur écriture** : un même sélecteur est écrit de deux façons. Les pages hors de l'écriture la plus montrée sont comptées.
- **sélecteur avatar** : l'avatar du sélecteur ne suit pas la règle des données fixes l. 156 (QM92) : pour un établissement, les deux premières lettres de son code ; pour une société ou un cabinet, les deux premières lettres de son nom sans sa forme (SAS, SARL…). Dans l'espace de l'éditeur, le sélecteur montre l'opérateur (« Opérateur A ») et garde ses initiales : il est laissé (même ligne).

### dates (`c-dates.py`)

- **date impossible** et **jour de la semaine** faux.
- **échéance avant l'émission**.
- **fait passé après le jour des images** : un verbe au passé suivi d'une date postérieure au jour de l'écran (données fixes l. 103 et l. 121). Le jour de l'écran est le 03/12/2027, sauf pour un écran que les données fixes disent illustratif d'un autre jour (l. 84, l. 158, l. 161 à 163, l. 165) : la ligne est citée dans l'erreur. Une date à venir que l'écran refuse (« ne peut pas être à venir ») n'est pas comptée. La valeur d'un champ de saisie n'est pas un fait : elle n'est pas lue pour ce genre.
- **avant la validation** de la société, ou avant les premières ventes de Mobile Express (l. 112).
- **jour de référence** : « Texte à jour au <date> » autre que le jour de l'écran.

### etablissements (`c-etablissements.py`, depuis J20)

Un établissement nommé avec sa société (« Mobile Express · Vincennes · Château ») est un établissement de cette société, d'après le registre (`m01.js` l. 93 à l. 107, données fixes l. 21 à l. 29 et l. 35) et Créteil · Soleil (CRS, données fixes l. 174, QM100).

- **autre société** : le nom entier, ou le début du nom avant « · », n'est que celui d'établissements d'autres sociétés (« Mobile Express · Fort-de-France · Centre » : FDF est de SAS Maison Ferrand).
- **nom court ambigu** : le début du nom (« Lyon », « Nantes », « Marigot ») est celui de plusieurs établissements du registre ; le nom entier lève le doute.
- **code d'une autre société** : « <SOCIÉTÉ> · <CODE> » ou « <début du nom> <CODE> » dont le code est celui d'un établissement d'une autre société (« Mobile Express · Lyon LYO »).
- **nom inconnu** : « <début de nom> · <Suite> » dont le début est celui d'un établissement du registre et le nom entier celui d'aucun (« Territoire corrigé Fort-de-France · Centre »), hors de la forme « <Société> · … » et des listes de noms séparés par « · ».
- **page d'une autre société** : sur une page de l'espace d'une entreprise (son panneau ou l'espace de la société), « <Autre société> · … » montre un établissement d'une autre entreprise (CLAUDE.md, « Produit »). Les pages du cabinet, de l'éditeur et sans locataire sont laissées.
- Une société sans établissement au registre (EI Atelier Lemoine) garde le nom d'établissement que ses pages lui donnent : seul son nom entier est comparé.

### Contrôles du plan V (depuis J24)

Le détail de chacun est en tête de son fichier.

| Contrôle | Erreur | Règle |
|---|---|---|
| totaux | total du pied d'une liste, tuile active ou tuile d'état qui ne suit pas les lignes | `nouveau-piliqi.md` l. 35 ; QM95 a |
| ordre-annonce | ligne d'une liste datée hors de l'ordre que la page annonce (flèche, texte, journal) | `nouveau-piliqi.md` l. 35 ; QM95 a |
| par-page | plus de lignes, ou un pied plus long, que le « Par page » choisi | `nouveau-piliqi.md` l. 35 ; `ecrans.md` l. 33 ; QM95 a |
| cellule-etat | mot d'état en texte nu à côté d'une pastille, dans une colonne « État » ou « Statut » | `ecrans.md` l. 65 |
| filtre-couleur | point d'un filtre ou icône d'une tuile d'une autre couleur que l'état qu'il nomme | `ecrans.md` l. 65 ; tableau `etude-u/etats-et-couleurs.md` |
| stripe | « prestataire », « PSP »… pour le prestataire de paiement en ligne, nommé Stripe | `integrations-et-paiement-en-ligne.md` l. 17 et l. 28 |
| dates-calculees | date ou nombre de jours qui ne suit plus sa date de départ | `nouveau-piliqi.md` l. 35 ; `territoires-et-ventes-hors-de-france.md` l. 85, l. 86 et l. 97 |
| bande-ecran | ligne « « X » → « Y » » de la bande que l'écran contredit ; `ecran` vaut « « X » → « Y » » | `nouveau-piliqi.md` l. 35 ; `ecrans.md` l. 17 |
| api | « API », jeton ou webhook encore à l'écran | `api-et-webhooks.md` l. 21 ; `outillage.md` l. 30 |
| contraste | voir ci-dessous | `ecrans.md` l. 64 et l. 65 |

### contraste (`c-contraste.py`, depuis J25)

Il lit, sans navigateur, le style de chaque page suivie, en clair et en sombre (préférence sombre du système, comme les captures), à 1 280 px, et mesure chaque paire de la palette que l'écran montre : pastilles, boutons, texte blanc sur la couleur du panneau (page en cours, filtre choisi, avatars, logo), liens sur le fond et sur la carte, nombre d'un filtre, « Parcourir ». Erreur : une paire sous 4,5:1 (3:1 pour un grand texte), une par page, paire et mode. Un élément désactivé ne compte pas. Ses mesures concordent avec celles du navigateur sur l'essai de la passe P.

## Site public

`tout.py` contrôle les 13 pages de `EC/site-public/`. Leurs erreurs se comptent à part (`resultats/<date>/site-public/`) et n'entrent dans aucun lot : un autre travail redessine le site public, que l'étude ne touche pas.

| Contrôle | S'applique ? | Pourquoi |
|---|---|---|
| documents | oui | Un numéro de document montré en exemple doit suivre la forme des séries et le registre. |
| compteurs | oui | Une liste d'exemple et son compte doivent s'accorder. |
| calculs | oui | Un prix ou un exemple chiffré doit être juste. |
| ordre | oui | Une liste d'exemple suit son tri. |
| états | oui | Une pastille d'état montrée en exemple suit le tableau des états. |
| identifiants | oui | Les SIREN, SIRET, TVA et EAN d'exemple doivent être fictifs et à clé juste. |
| dates | oui | Une date d'exemple ne peut pas être impossible, et « Texte à jour au » doit valoir le jour des images. |
| personnes | non | Le site public ne montre ni l'en-tête d'un compte, ni un dossier de cabinet, ni une équipe : ce contrôle lit le menu du compte et les dossiers. |
| dossiers | non | Le site public ne montre aucun dossier de cabinet : ce contrôle lit le fil « Dossiers › Dossier 0427 ». |
| établissements | oui | Un établissement d'exemple nommé avec sa société doit être le sien (J20). |

## Exceptions

`exceptions.json` ne couvre qu'une erreur justifiée par une ligne de règle ou des données fixes, citée. Chaque entrée vise une sorte, un motif de page et un motif du texte à l'écran ; l'erreur doit répondre aux trois pour être couverte. Les erreurs couvertes restent dans `couvertes_par_exception` de chaque résultat.

- X01 à X05 : voir `exceptions.json`.
- X06 (étude U) : la pile « CD IB SV ML » du dossier 0427 sur `images-module-17/R17.1-tva-sans-chef-de-mission.html`, état illustratif sans chef de mission (données fixes l. 166 ; `declaration-de-tva.md` l. 37).
- X07 (J20) et X08 (J22) : voir le journal. X04 couvre aussi la page à part de son écran que crée la passe P (J29).
- X09 à X13 (plan V, J27) : cinq lignes de bande que `c-bande-ecran.py` lit comme contredites alors que l'écran est juste. X09 à X11 : journaux d'Atelier Morel · Grands Champs sur R16.2, F18.2-R16.2 et F26.2-fiche-chef-de-mission-atelier-morel (données fixes l. 101, QM46 a). X12 : « F2027-0188 » → « FAC-ATM-2027-000188 » sur N18.8, forme des numéros (`documents-de-vente.md` l. 33). X13 : mission « Paie et DSN (2 salariés) » de 0655 sur F26.2-fiche-collaboratrice-troc-multimedia (données fixes l. 137, QM84 a).

Deux lignes des données fixes ne sont jamais des exceptions :
- **l. 137** dit au contraire que les pages « Déposée par le prestataire de paie » restent à revoir.
- **l. 135** ne rend illustrative que la tenue du dossier 0641, pas ses honoraires, sa paie ni sa DSN.

## Journal des changements des contrôles

Un contrôle ne change que s'il lit mal une page. Chaque changement dit la page mal lue et pourquoi. Aucun n'a été fait pour baisser un compte.

### Étude U (14/12/2026, base `f521a7a1`)

| N° | Fichier | Changement | Pourquoi |
|---|---|---|---|
| J01 | `registre.py` | Un conflit tranché par une ligne des données fixes l. 151 à 166 se range dans « Réglés par les données fixes », la valeur de la ligne devient celle du registre. | Les 17 conflits de l'étude T sont tranchés par ces lignes. Les pages qui montrent une autre valeur restent comptées : le compte de « documents » passe de 18 à 53. |
| J02 | `registre.py`, `c-documents.py` | Les anciens numéros des chantiers de Rennes (l. 157) sont des « numéros remplacés » ; l'attendu donne le nouveau. | Les devis et factures de 2026 ne pouvaient pas exister avant la validation de la société (règle « aucune opération commerciale réelle avant la validation »). |
| J03 | `registre.py`, `c-identifiants.py` | L'avatar du sélecteur se compare à la règle de la l. 156, non plus à la majorité des pages. Le sélecteur d'un opérateur de l'éditeur est laissé. | La règle remplace le conflit sans source. L'espace de l'éditeur garde les initiales de l'opérateur (même ligne). |
| J04 | `registre.py`, `c-etats.py` | La couleur d'un état se compare au tableau `etude-u/etats-et-couleurs.md` (l. 160), non plus à la majorité de la partie. Genres nouveaux : « mot », « hors tableau ». | Une couleur prise parce qu'elle est la plus fréquente n'a pas de source. Pour le genre « mot », la couleur attendue est celle du mot nouveau dans le tableau (« À valider », orange). |
| J05 | `commun.py`, `c-etats.py` | Les pastilles d'une barre de filtres (« Tous », « Toutes », « Tout ») ne sont pas des états. | Mal lu sur N11.7, N8.7, N7.2 et d'autres : un filtre « En retard » n'est pas l'état d'une ligne. |
| J06 | `c-etats.py` | Une cellule « État » qui est une phrase de sept mots ou plus n'est pas un mot d'état sans pastille. | Mal lu sur N25.4 : « Possible à partir du … » est une phrase, pas un état. |
| J07 | `commun.py`, `c-dates.py` | La valeur d'un champ de saisie n'est pas lue pour « fait passé ». | Mal lu sur N6.8 : « Reçu le 28/02/2028 » est la valeur tapée dans un champ, pas un fait montré. Douteux : voir le plan U. |
| J08 | `registre.py`, `c-dates.py` | Le jour de l'écran vient des données fixes pour les écrans illustratifs (l. 84, l. 158, l. 161 à 163, l. 165). | Ces lignes disent que ces écrans montrent un état d'après le 03/12/2027 ; chaque écran et sa raison sont dans le plan U. |
| J09 | `c-dates.py` | Genre nouveau « jour de référence ». | « Texte à jour au 14/12/2026 » du site public n'est pas le jour des images. |
| J10 | `c-compteurs.py` | Les lignes de solde, de report et de total ne sont pas des lignes de la liste. | Mal lu sur le grand livre : « Solde d'ouverture » et « Totaux de la période » se comptaient comme des écritures. |
| J11 | `docs.py` | Une ligne où une autre référence précède le numéro PILIQI est une ligne liée : ni client ni date lus. | Mal lu sur N7.5 : la ligne du bordereau PABLO-2027-1182 nomme le voyageur, pas le client du ticket. |
| J12 | `c-dossiers.py` | Sur une page de 0655 où paraît Jean P., « paie société » et « DSN » ne s'appliquent pas. | Données fixes l. 83 et l. 141 : dans cet état sans cabinet lié, la paie est faite par un prestataire. Jean P. se cherche dans tout l'écran, en-tête compris : sur N18.1 et N18.2 « expert-comptable », il n'est nommé que dans l'en-tête du compte. |
| J13 | `exceptions.json` | X06. | Données fixes l. 166. |
| J14 | `tout.py`, `commun.py` | Le site public se contrôle à part. | Consigne de l'étude U ; ses erreurs n'entrent dans aucun lot. |
| J15 | `pages.py` | Lecture des deux lignes proposées (P-V2, P-TRF). | Rien ne change tant qu'elles ne sont pas écrites. |
| J16 | `registre.py`, `c-dossiers.py` | Le registre lit les l. 167 et 168 des données fixes. La clé du jour illustratif des trois e-mails EM25.7 devient « EM25.7-email- » ; l'entrée du 22/12/2027 de R17.1-tva-rejetee-apres-l-echeance est retirée. Une erreur d'honoraires ou de paie cite d'abord la ligne de l'étude U qui fixe la valeur. | La clé d'avant, ancrée, ne trouvait pas les pages EM25.7. La l. 162 ne nomme pas R17.1-tva-rejetee-apres-l-echeance : la page relève de la l. 163 (« R17.1-tva- », 31/12/2027). Sans la citation, l'erreur de 0388 citait les l. 120 et 123, qui ne parlent pas de 0388. |
| J17 | `c-personnes.py` | « rôle (dossier) » lit aussi la carte « Votre équipe » ou « Votre équipe au cabinet » d'une page de société. Le compte passe de 4 à 14. | Mal lu : sur F15.7-088, F15.7-090 et leurs pages F17.22 et F21b.2 (0641), la carte donne à Claire D. « Expert-comptable signataire » et à Paul R. « Chef de mission », contre R13.4 et les données fixes l. 66 et l. 139 (Paul R. signataire, Claire D. cheffe de mission). Le contrôle ne lisait que les pages où le numéro du dossier paraît. |
| J18 | `etude-u/etats-et-couleurs.md` (lu par `registre.py`) | « Échue » a un nouveau mot dans la partie 25 : « Expirée ». Les quatre erreurs « couleur » de N25.11, N25.19 et N25.4 deviennent des erreurs « mot » ; le compte reste 337. | Dans la partie 25, « Échue » veut dire « n'est plus valable » (ouverture arrivée à son terme, demande pas prise dans les sept jours), pas « reste à encaisser » comme la retenue de garantie (`tableau-de-bord.md` l. 38). Le critère du tableau veut alors un autre mot (QM94). |
| J19 | `registre.py` | Le registre lit aussi la l. 170 des données fixes (Stripe, décision de l'éditeur du 15/12/2026) : le jour illustratif de N23.10-banque-versement-du-compte-de-la-societe, nouvel écran du plan U, est le 06/12/2027. Aucun compte ne change (la page n'existe pas encore). | Sans cette entrée, le contrôle des dates lirait cet écran au 03/12/2027, alors que la l. 170 le dit au 06/12/2027 : il lirait mal la page une fois dessinée. |
| J20 | `c-etablissements.py`, `tout.py`, `etude-u/verif/porte-lot.py` | Nouveau contrôle « établissements » (15/12/2026, QM100) : il relie chaque établissement nommé avec sa société, et chaque code, à sa société, et voit une page d'une entreprise qui montre les établissements d'une autre. Son compte de départ est écrit dans `resultats/2026-12-14-U0/etablissements.json` (144 erreurs sur 50 pages, toutes dans des lots U : W273 à W277 ; une exception, X07, pour l'établissement d'exemple que crée E8.8) et `site-public/etablissements.json` (0), lancé le 15/12/2026 sur les mêmes pages que U0 (aucune page de la maquette n'a changé depuis ; seul le site public a changé, contrôlé à part). | Des pages de SAS Mobile Express montraient « Lyon LYO » et « Fort-de-France · Centre FDF », établissements de SAS Maison Ferrand, et des pages d'Atelier Morel les établissements de Mobile Express : aucun contrôle ne le voyait (« Ce qu'aucun contrôle ne couvre », « Établissement nommé ailleurs »). |
| J21 | `exceptions.json` | X01 couvre aussi la page à part de T3 dans `images-module-1d/` (lot U1). | Recopie de T3-transmission-acceptee, même état après la transmission (`donnees-fixes-des-images.md` l. 84). |
| J22 | `exceptions.json`, `etude-u/plan.json` | X08 : sur la page à part `images-module-1d/images-remises-p1-p2-A-etablissements` (et son origine), « Fort-de-France Martinique » n'est pas un nom mal écrit : ce sont deux cellules voisines, colonnes « Ville » et « Territoire », que le texte de l'écran lit à la suite ; la colonne « Nom » écrit bien « Fort-de-France · Martinique ». Le changement W91 du plan U (lot U14), né de cette fausse lecture, est ôté du plan (copie d'avant : `etude-u/plan.avant-W91.json`). | `m01.js` l. 102 (`maquette/demo/fictif`) : nom de l'établissement FDF de SAS Maison Ferrand. |
| J23 | `c-etats.py`, `etude-u/plan.json` | Le mot nouveau d'un état dans une partie (« Déposée » → « À valider » en parties 10 et 20) ne vaut plus sur une page de facture reçue (`facture-recue` dans son nom) : dans l'historique d'une facture reçue, « Déposée » est le dépôt sur la plateforme (statut 200), un fait, en vert. W87 du plan U (E20.8, F20.5 et sa copie) devient « Déposée » dans sa pastille verte (copies d'avant : `controles/c-etats.avant-J23.py`, `etude-u/plan.avant-W87.json`). | `donnees-fixes-des-images.md` l. 160 : « À valider » pour une note de frais déposée et pas encore validée ; « Déposée » reste le mot d'un dépôt auprès de l'administration ou de la plateforme (vert). |

### Plan V (15/12/2026, base `866d690c`)

Copies d'avant : `tout.avant-v.py`, `LISEZMOI.avant-v.md`, `exceptions.avant-v.json`, `c-compteurs.avant-v.py`. Comptes de départ : `resultats/2026-12-15-V0/`.

| N° | Fichier | Changement | Pourquoi |
|---|---|---|---|
| J24 | `tout.py`, `outils_v.py`, `c-totaux.py`, `c-ordre-annonce.py`, `c-par-page.py`, `c-cellule-etat.py`, `c-filtre-couleur.py`, `c-stripe.py`, `c-dates-calculees.py`, `c-bande-ecran.py`, `c-api.py` | Les neuf contrôles de l'étude V (`etude-v/controles/`) sont branchés : `tout.py` les lance, chacun prend `--commit` et lit le HTML brut de ce commit (`outils_v.brut`). | Consigne du plan V : les portes des lots V les lancent. Dans l'étude, ils lisaient toujours le dossier de travail. |
| J25 | `c-contraste.py`, `tout.py` | Nouveau contrôle « contraste ». Compte sur `866d690c` : 1 589 erreurs sur 627 pages ; la passe P doit le mettre à 0. | QM101 a : contraste AA (`ecrans.md` l. 64) ; « contraste AA » était dans « Ce qu'aucun contrôle ne couvre ». |
| J26 | `c-bande-ecran.py` | Chaque erreur porte `ecran`, la paire entière « « X » → « Y » », et `attendu`, comme celles des autres contrôles. | Sans `ecran`, aucune exception ne pouvait viser l'erreur : `commun.py` les applique par la page et le texte de l'écran. |
| J27 | `exceptions.json` | X09 à X13 (voir « Exceptions »). Le compte de bande-ecran passe de 7 à 2. | Les cinq erreurs sans suite de l'étude V : l'écran est juste, la ligne de bande est d'avant et ne se réécrit pas. |
| J28 | `c-compteurs.py` | La source citée devient `nouveau-piliqi.md` l. 35 au lieu de `ecrans.md` l. 65 (P18). Aucun compte ne change. | `ecrans.md` l. 65 parle des états et du WCAG, pas des compteurs ; l. 35 de `nouveau-piliqi.md` dit « zéro erreur » pour les compteurs, totaux et ordre des listes. |
| J29 | `exceptions.json` | X04 (E4.2-creer-client-siren-inexistant) couvre aussi sa page à part, `images-module-1d/images-module-04-E4.2-…`, que crée la passe P (copie d'avant : `exceptions.avant-v.json`). X07 ne change pas : E8.8 est un des écrans sans page à part (`etude-v/scripts/passe-p-sans-page-a-part.json`). | Même écran, même justification, comme J21 pour X01. Sans cela, la passe déplace ces deux erreurs couvertes de l'origine, écartée, vers la page à part, suivie : « identifiants » monterait de 0 à 2 et la porte de la passe refuserait. |
| J30 | `c-bande-ecran.py` | Une paire dont un côté contient un modificateur de classe (« chiffre--attention ») ne se compte plus, comme les autres paires de code (copie d'avant : `c-bande-ecran.avant-classes.py`). Aucune erreur d'avant ne disparaît : 0 paire de ce genre à V0 et à la porte P. | X15 du plan V (tuiles N8.3) écrit « « chiffre chiffre--attention » → « chiffre » » : un nom de classe, qui ne se lit pas à l'écran. |
| J31 | `c-compteurs.py` | Nouvelle erreur « en-tête » : l'en-tête « N entrées » d'un journal d'audit doit dire le même nombre que le pied de la liste (copie d'avant : `c-compteurs.avant-entrees.py`). Au commit 9d3c173b, elle trouvait 7 pages (E14.5, E20.12, E23.11, E24.11, E25.1 ×2, E26.6, pages à part de 1d), corrigées avec le lot V6 : le compte ne change pas (16). | Vu à la relecture du lot V6 : « 18 entrées » au-dessus de « Affichage de 1 à 25 sur 28 résultats ». `nouveau-piliqi.md` l. 35 (zéro erreur : compteurs). |

## Ce qu'aucun contrôle ne couvre (à relire à la main)

- **Dessin** : mise en page, alignements, gestes et ce qu'ils ouvrent, mode sombre, clavier, accessibilité.
- **Contraste AA hors de la palette** : `c-contraste.py` ne lit que les paires de la palette. Restent à voir dans les images : règles propres à un contexte, survol, couleurs mêlées (color-mix, dégradé), boutons et tris du gabarit des remises (« rf-tri », boutons natifs), texte de la bande.
- **Pagination, graphiques et tuiles** : boutons de pagination, graphiques (barres, courbes, axes), sens des tuiles et des chiffres clés, et leur accord avec les tables de totaux.
- **Texte libre** : texte non structuré (phrases d'aide, bulles « i », e-mails), sauf les motifs lus par les contrôles. Justesse juridique et fiscale des textes, mentions obligatoires, citations de lois.
- **Menus** : menus permis à chaque rôle et à chaque activité d'un établissement.
- **États dans le temps** : suite des états d'un même document au fil des pages (un état est seulement « possible » pour son type), et partition des onglets qui ne sont pas des types de documents.
- **Données fixes** :
  - prix des produits ;
  - arithmétique interne des documents des fournisseurs ;
  - SIRET des établissements d'exemple de Mobile Express (l. 21 à 29), qui n'ont pas de SIRET dans les données ;
  - présence de chaque SIREN, SIRET, IBAN et EAN dans les données (`demonstration.md` l. 35) : `numeros-fictifs.json` ne liste que 10 SIREN et 24 SIRET, et aucun IBAN.
- **Montants des documents** : d'une page à l'autre, seul le TTC d'un numéro est comparé ; le HT, la TVA et le reste dû ne le sont pas. Dans une même page, HT + TVA = TTC est vérifié par le contrôle des calculs.
- **Écrans** : le rattachement de chaque page suivie à son écran de `PARTIES-ET-ECRANS.md` n'est fait que pour 1 236 pages sur 2 728.
- **Libellés** : un même nombre écrit avec deux mots, comme « Paie et DSN (7 bulletins) » et « (7 salariés) » pour 0427. Seul le nombre est comparé.
- **Versions** : les 44 pages « -v2 » sont candidates à « version remplacée ». La preuve proposée (point P-V2 du plan U) n'est pas encore écrite dans un LISEZMOI : les deux versions restent suivies, et leur double compte n'est pas retiré.
- **Transferts** : aucun contrôle ne cherche un transfert de marchandises entre établissements à l'écran (`achats-et-stock.md` l. 118). Le relevé est fait à la main dans le plan U (point P-TRF).
- **API, connecteurs, Stripe** : aucun contrôle ne cherche l'API, ses jetons et webhooks, un connecteur, la lecture automatique des pièces ou le nom du prestataire de paiement à l'écran (décisions de l'éditeur du 15/12/2026). Le relevé est fait par script dans le plan U (`etude-u/scripts/scan_15-12.py` et `scan_bandes_15-12.py`, points U16 et U17).
- **Établissement nommé ailleurs** : depuis J20, le contrôle « établissements » voit un établissement nommé avec une autre société que la sienne et une page d'une entreprise qui montre les établissements d'une autre ; un établissement nommé seul (sans sa société ni son code) sur la page d'une autre société n'est toujours pas vu.
- **Copies proches** : une page presque identique à une autre (pas octet pour octet) est suivie et comptée à part, comme une page distincte.
