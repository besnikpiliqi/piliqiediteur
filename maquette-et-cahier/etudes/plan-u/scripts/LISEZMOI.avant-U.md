# Contrôles automatiques de la maquette

Ces scripts vérifient toutes les pages de la maquette pour chaque sorte d'erreur et en donnent le compte. Ils ne corrigent aucune page. Ils lisent le dépôt `/tmp/claude-0/s/776445562285/scratchpad/maquette`, dans `maquette-et-cahier/en-cours/` (EC).

- **Par défaut**, ils lisent le dossier de travail.
- **Avec `--commit <sha>`**, ils lisent ce commit par `git show` et `git cat-file`, sans rien extraire.

Ils ne comptent pas :
- `EC/site-public/`, les fichiers `depart-*`, `essai-factures-recues/` et `__pycache__` ;
- la bande de chaque page (`aside.annotation`), car seul l'écran compte.

## Lancer

Lancez toujours Python avec `-I`. La commande qui fait tout :

```
cd /tmp/claude-0/s/776445562285/scratchpad/controles
python3 -I tout.py --commit 4f55a495
```

`tout.py` lance trois étapes, dans cet ordre :
1. `pages.py` écrit `pages-suivies.json` et `pages-suivies.md`.
2. `registre.py` écrit `registre.json` et `conflits.md`.
3. Il lance ensuite chaque contrôle `c-<sorte>.py` sur le même commit.

Il écrit `resultats/<date>/<sorte>.json`, puis `resultats/<date>/resume.json` et `resume.md`.

Options de `tout.py` :
- `--date AAAA-MM-JJ` donne le nom du dossier de résultats (par défaut, la date du jour).
- `--sans-pages` et `--sans-registre` reprennent les fichiers déjà écrits.

Un contrôle se lance aussi seul :

```
python3 -I c-documents.py --commit 4f55a495
python3 -I c-documents.py --commit 4f55a495 --sortie resultats/x/documents.json
```

Sans `--sortie`, le contrôle affiche son compte et ses trente premières erreurs.

Chaque erreur donne quatre éléments :
- `page` : la page, relative à EC ;
- `ecran` : le texte à l'écran ;
- `attendu` : ce que la page devrait dire, selon le registre ou la règle ;
- `source` : la ligne de règle, la ligne des données fixes, `m01.js`, ou le conflit du registre.

S'ajoutent un `genre` et, selon le cas, `numero`, `dossier`, `personne` et `ou` (le tableau et la ligne).

Le cache `cache/vues.json.gz` garde la lecture de chaque page. Il est indexé par l'empreinte de la page, donc une page modifiée est relue d'elle-même. La lecture de toutes les pages prend environ une minute et demie ; un contrôle seul prend quelques secondes une fois le cache fait.

## Fichiers

| Fichier | Rôle |
|---|---|
| `commun.py` | Lecture du dépôt (dossier de travail ou commit) et lecture de chaque page (`vue`). Une vue donne l'écran sans la bande, les tableaux avec leurs en-têtes, les pastilles et leur couleur, les compteurs, les pieds, les piles d'avatars, le sélecteur du menu et le compte. Le module applique aussi les exceptions et écrit les résultats. |
| `pages.py` | Pages suivies et pages écartées, chacune avec sa raison et sa preuve. |
| `docs.py` | Lecture des documents vus sur une page : numéro, type, date, client, TTC, état. |
| `registre.py` | Registre des données d'exemple (`registre.json`) et conflits (`conflits.md`). |
| `c-<sorte>.py` | Un contrôle par sorte d'erreur. |
| `tout.py` | Lance tout et écrit le résumé. |
| `exceptions.json` | Exceptions justifiées, chacune citée. |

## Pages suivies

`pages.py` donne à chaque page écartée une seule raison : la première qui vaut, dans l'ordre suivant.

1. **Pas un écran.** Ce sont les galeries `index.html` et les `page-de-revue/`. La preuve est leur structure : ni bande ni `data-sp`. Au commit `4f55a495`, il y en a 39 : 35 galeries et 4 pages de revue. Hors de `essai-factures-recues/`, aucune autre page HTML d'outil ni de document de fournisseur n'existe, et aucune page suivie n'est sans bande et sans `data-sp`.
2. **Version remplacée.** La page n'est écartée que si un LISEZMOI, `PARTIES-ET-ECRANS.md` ou une ligne de bande le dit, cité. Sans preuve, la page reste suivie. Les pages « -v2 » sans preuve sont listées comme candidates dans `pages-suivies.md` et restent suivies.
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

## Ce que couvre chaque contrôle

### documents (`c-documents.py`)

Un numéro (FAC-, AV-, TK-, DEV-, RAC-, Z-, ACH-…) a partout un seul type, une date, un client, un TTC et un état possible.

- **forme** : le numéro ne suit pas la forme des séries, `PRÉFIXE-CODE-ANNÉE-6 chiffres` (`documents-de-vente.md` l. 28 à 33). Cela vise aussi les formes que les données fixes interdisent : « FAC-LYS- » (l. 88), « CE- » (l. 120), Z à 6 chiffres (l. 105).
- **hors série** : le numéro est au-delà du dernier de sa série (« Rien après … »).
- **type** : le type ne suit pas le préfixe.
- **date**, **client**, **montant TTC** : la valeur diffère du registre. Les genres « (conflit) » désignent les pages minoritaires d'un numéro dont les pages se contredisent.
- **état impossible** : l. 25 et l. 34 (un numéro n'est jamais un brouillon), un devis payé, un ticket envoyé, etc.

### personnes (`c-personnes.py`)

- **graphie** et **initiales** : nom et initiales des personnes du registre. Les initiales se comparent sans les accents.
- **rôle (en-tête)** : rôle donné dans le menu du compte.
- **rôle (dossier)** : rôle dans un dossier, d'après l'équipe de R13.4 (données fixes l. 66). Un dossier n'a qu'un rôle principal (`equipe-du-cabinet.md` l. 25). Le contrôle lit les formes « Nom · Rôle », « Nom, rôle » et « Rôle : Nom » ; un rôle nié (« pas de », « sans ») ne compte pas.
- **pile** : une pile d'avatars d'un dossier ne montre pas son équipe du registre.

### dossiers (`c-dossiers.py`)

Le dossier d'une page se lit dans le fil « Dossiers › Dossier 0427 », sinon dans le titre, sinon dans la société du sélecteur.

- **client** : le numéro d'un dossier est suivi du nom du client d'un autre dossier.
- **paie** : le bloc « Mission » ne s'accorde pas avec la lettre de mission (données fixes l. 81), ou cite la paie d'un dossier « sans salarié ».
- **salariés** : « Paie et DSN (N salariés) » ne s'accorde pas avec la lettre (l. 123, l. 137) ou avec l'en-tête de la page.
- **honoraires** : honoraires mensuels du bloc « Mission » différents du registre (l. 120, l. 123). Pour un dossier sans source, la valeur retenue est celle du plus de pages.
- **DSN** : la DSN de novembre de 0641 ou 0655 est dite « Déposée par le prestataire de paie » (l. 137).
- **DSN montant** : montant différent du registre (0655, l. 107) ou hors du conflit de 0641.
- **paie société** : une page de la société de 0641 ou 0655 dit sa paie confiée à un prestataire (l. 81 et l. 137). Le contrôle compte une erreur par page, ses phrases réunies.

Une même page de 0655 compte donc souvent deux erreurs : sa ligne DSN (« DSN ») et sa phrase sur la paie (« paie société »). Ce sont deux textes à corriger.

### compteurs (`c-compteurs.py`)

- **pied** : « de A à B sur N » impossible, ou qui ne vaut pas les lignes montrées.
- **onglet** : l'onglet actif ne vaut pas le « sur N » du pied.
- **liste entière** : sans pied ni pagination, la seule liste de la page montre plus de lignes que n'en compte l'onglet actif. Moins de lignes ne prouve rien, car l'image peut couper la liste. Les filtres des cartes « À faire » (Tout · Urgent · En attente · Pour information) comptent des cartes, pas les lignes d'un aperçu : ils sont laissés.
- **somme** : un onglet « Tout » ne vaut pas la somme des onglets de type.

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

- **sans pastille** : un mot d'état écrit en texte nu dans une colonne « État » ou « Statut » (`ecrans.md` l. 64 : chaque état a une couleur et un mot). Une erreur compte par mot d'état et par tableau ; le nombre de lignes est donné.
- **couleur** : dans une même partie, un même mot d'état d'une couleur différente de celle de la majorité des pages de la partie.
- **couleur (mot partagé)** : un même mot d'une couleur dans certaines parties et d'une autre ailleurs, chaque partie étant d'une seule couleur, comme « Déposée » d'une déclaration et « Déposée » d'une facture reçue. C'est à trancher : soit c'est le même état, et la couleur des parties minoritaires est fausse ; soit le mot nomme deux états, et l'un doit changer de mot. Ce genre est compté à part.

En cas d'égalité, l'état est noté sans être compté. Une pastille BEM à modificateur (`x__etat`) compte comme pastille, mais sa couleur propre au dessin n'est pas comparée.

### identifiants (`c-identifiants.py`)

- **clé SIREN** et **clé SIRET** : la clé de Luhn est fausse (`catalogue.md` l. 20 ; `demonstration.md` l. 33 et 35).
- **SIREN réel possible** : le SIREN ne commence pas par 00 (`numeros-fictifs.json`, « regle » ; `demonstration.md` l. 34).
- **clé TVA** : (12 + 3 × (SIREN mod 97)) mod 97.
- **clé IBAN** : `catalogue.md` l. 101.
- **EAN** : la clé est fausse, ou le préfixe n'est pas entre 20 et 29 (`demonstration.md` l. 36).
- **SIRET**, **SIREN** ou **TVA du registre** : le numéro écrit juste après le nom d'un établissement ou d'une société du registre n'est pas le sien.
- **graphie** : un nom du registre (société, établissement, client, fournisseur) est écrit autrement. La comparaison ignore les accents, la casse et les séparateurs. Les écritures toutes en capitales et les adresses e-mail sont laissées.
- **sélecteur** : le sélecteur du menu ne s'accorde pas avec le registre (code, société, SIREN).
- **sélecteur écriture** et **sélecteur avatar** : un même sélecteur est écrit de deux façons. Les pages hors de l'écriture la plus montrée sont comptées. Pour l'avatar, aucune règle ne fixe les lettres ; c'est un conflit du registre.

### dates (`c-dates.py`)

- **date impossible** et **jour de la semaine** faux.
- **échéance avant l'émission**.
- **fait passé après le jour des images** : un verbe au passé suivi d'une date postérieure au 03/12/2027 (données fixes l. 103 et l. 121). Une date à venir que l'écran refuse (« ne peut pas être à venir ») n'est pas comptée.
- **avant la validation** de la société, ou avant les premières ventes de Mobile Express (l. 112).

## Exceptions

`exceptions.json` ne couvre qu'une erreur justifiée par une ligne de règle ou des données fixes, citée. Chaque entrée vise une sorte, un motif de page et un motif du texte à l'écran ; l'erreur doit répondre aux trois pour être couverte. Les erreurs couvertes restent dans `couvertes_par_exception` de chaque résultat.

Deux lignes des données fixes ne sont jamais des exceptions :
- **l. 137** dit au contraire que les pages « Déposée par le prestataire de paie » restent à revoir.
- **l. 135** ne rend illustrative que la tenue du dossier 0641, pas ses honoraires, sa paie ni sa DSN.

## Ce qu'aucun contrôle ne couvre (à relire à la main)

- **Dessin** : mise en page, alignements, gestes et ce qu'ils ouvrent, mode sombre, contraste AA, clavier, accessibilité.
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
- **Versions** : les 44 pages « -v2 » sont candidates à « version remplacée » sans preuve et restent suivies. Leur double compte avec la première version n'est pas retiré.
- **Copies proches** : une page presque identique à une autre (pas octet pour octet) est suivie et comptée à part, comme une page distincte.
