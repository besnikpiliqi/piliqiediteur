# Lots WBa à WBj : la carte, l'abonnement, « Paiement par lien », la commission et la place des documents (vague B)

La société paie le forfait (13,00 € HT par mois : 1 établissement, 1 compte en plus de celui du propriétaire, 20 factures) et les fonctions qu'elle prend, sous un plafond de 79 € HT par mois (`abonnements-formules.md` l. 19 et l. 54). « Paiement par lien » est dans le forfait, sans case ni prix, avec sa bulle « i » ; Stripe retient pour PILIQI 0,22 € TTC sur chaque paiement réussi par un lien, la même somme dans tous les territoires, et rien n'est jamais rendu ; la facture du mois des commissions tire son HT et sa TVA de ce que Stripe a retenu, et se dit déjà payée (`abonnements-formules.md` l. 26 ; `commission-paiement-en-ligne.md` l. 22 à l. 24 et l. 28). La place des documents déposés est de 1 Go compris, sans limite avec « Stockage » (`place-des-documents.md` l. 21 et l. 22). Il n'y a plus de formule, ni de « neuf fonctions » : le forfait et huit fonctions.

Ces consignes valent pour les dix lots WBa à WBj de la vague B. Chaque page se dessine une seule fois, avec tous les changements qui la touchent : W29, W27i, la carte et W30 lot 1. Une page vue par un cabinet ou par l'expert-comptable déclaré n'est dans aucun lot : elle se dessine en vague C (questions.md Q44). Tu dessines un lot à la fois, seul, sans commit.

W = `/tmp/claude-0/s/776445562285/scratchpad/etude-w20`
EC = `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours`
PB = `W/travail/vague-b-dessin`
O = `W/travail/ecrans-vagues/vague-b-outils`

## À lire d'abord, en entier

- `W/consignes-w20.md` : interdits, nouvel écran et sa bande (l. 48), marques de travail (l. 47), page trop haute (l. 51), contraste (l. 67), captures, LISEZMOI.
- `W/lots/<lot>.json` : `pages_a_corriger`, `ecrans_nouveaux`, `pages_a_retirer` et `exclus`. Chaque entrée de `pages_a_corriger` donne :
  - `chemin`, `page`, `sorte`, `who`, `famille`, `societes` ;
  - `ce_qui_change` : tout ce que la page change, consigne de la carte comprise, déjà corrigée aux règles ;
  - `consigne_de_la_carte` : la ligne de `W/travail/carte/consignes-ecrans.md` (`source`), son texte d'origine (`texte_de_la_carte`), le texte suivi (`texte`) et les corrections faites (`corrigee_pour_la_vague_b`) ;
  - `calcul` : les cas de `O/calculs-vague-b.json` d'où vient chaque montant de la page ;
  - `doit_disparaitre`, `doit_apparaitre` et `deja_sur_la_page` (texte visible ; `deja_sur_la_page` : textes justes déjà là, qui restent) ;
  - `attributs_a_corriger` et `html_doit_contenir` ;
  - `menu_avant` et `menu_cible` ;
  - `bande_doit_disparaitre`, `bande_doit_apparaitre`, `bande_a_creer` et `ligne_changee_proposee` ;
  - `figees` et `raison`.
- Chaque entrée de `ecrans_nouveaux` donne `id`, `chemin`, `nom`, `depart` et `page_de_depart`, `compte`, `modele`, `regle`, `calcul`, `etats` (`rempli`, `vide`, `refus`), `doit_apparaitre` et `lien_maquette_cliquable` ; certains donnent aussi `espace` (« panneau » : le panneau d'un établissement ; « societe » : l'espace de la société) et `doit_manquer` (textes que l'écran ne montre jamais).
- `W/travail/ecrans-vagues/vague-b.md` (lots, ordre du dessin, ce qui reste à la vague C), `W/travail/ecrans-vagues/vague-b-ecarts.md` et `W/travail/ecrans-vagues/questions.md` (décisions de la vague : Q2, Q6, Q35 à Q74).
- `O/calculs-vague-b.json` : les cas de calcul (montants HT, TVA, TTC, plafond, commissions, place).
- Les règles au commit a38cd995, en lecture seule, par `git -C /home/user/piliqiediteur show a38cd995:.claude/rules/<fichier>` (jamais l'arbre de travail du dépôt, qui a pu avancer). Lignes citées par les lots :
  - `abonnements-formules.md` l. 19, l. 20, l. 21, l. 22, l. 23, l. 26, l. 28, l. 29, l. 30, l. 31, l. 32, l. 33, l. 35, l. 37, l. 41, l. 42, l. 43, l. 44, l. 45, l. 48, l. 49, l. 54, l. 55, l. 56, l. 57 ;
  - `abonnements.md` l. 33, l. 37, l. 45, l. 46, l. 50, l. 78, l. 82 ;
  - `administration-de-l-editeur.md` l. 30, l. 31, l. 32, l. 46, l. 69, l. 91 ;
  - `caisse-et-clotures.md` l. 18 ;
  - `commission-paiement-en-ligne.md` l. 22, l. 23, l. 24, l. 25, l. 27, l. 28, l. 30, l. 32, l. 36, l. 38 ;
  - `comptabilite-cloture-banque-et-tresorerie.md` l. 37 ;
  - `comptes-et-equipe.md` l. 33 ;
  - `developpement.md` l. 36 ;
  - `donnees-personnelles.md` l. 39 ;
  - `ecrans.md` l. 96 ;
  - `facture-electronique.md` l. 45, l. 101 ;
  - `guichet-unique-oss.md` l. 90 ;
  - `integrations-et-paiement-en-ligne.md` l. 16, l. 31, l. 48 ;
  - `place-des-documents.md` l. 18, l. 19, l. 21, l. 22, l. 23 ;
  - `regime-micro-et-reel.md` l. 29 ;
  - les autres lignes que cite la `raison` de chaque entrée.
- Chaque page de ton lot, avec sa capture claire 1280, et le modèle de chaque écran nouveau.

## Interdits

- Ne commite rien, ne pousse rien, ne publie rien.
- N'écris jamais dans :
  - `/home/user/piliqiediteur` (ni règles, ni `CLAUDE.md`, ni `.claude/`) ;
  - `/tmp/claude-0/s/776445562285/scratchpad/plan-parties/` ;
  - `/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/` (une intégration y tourne) ;
  - `/tmp/claude-0/s/776445562285/scratchpad/notes/` et `/tmp/claude-0/s/776445562285/scratchpad/historique/` ;
  - `maquette-et-cahier/cahier/`.
- Ne modifie jamais :
  - un fichier `depart-*`, `m01.js`, `piliqi-demo.html`, `maquette-et-cahier/maquette/`, les cahiers 6 et 7 ;
  - une variante figée (champ `figees` d'une entrée, `exclus` d'un lot) ;
  - une page hors de ton lot, ni une page des lots ou des portes de la vague A ;
  - la porte, les fichiers de lot, `W/lots/WB-liens.json`, `O/calculs-vague-b.json` et les fichiers d'empreintes ;
  - `donnees-fixes-des-images.md`, `TEXTES.md` et les LISEZMOI des modules (hors le `LISEZMOI-ECH-<lot>.md` de ton lot).
- Ne lance aucune chaîne de la maquette cliquable.
- N'efface jamais un fichier qui existait avant toi.
- Python : toujours `python3 -I`. Une longue recherche passe par `/usr/bin/rg`, par `grep` avec `timeout`, ou par un script Python.
- Aucune requête sur Internet. N'arrête que les programmes que tu lances.
- N'affaiblis jamais une porte, un contrôle ni un essai : ni exception, ni seuil, ni liste blanche ajoutés pour passer.
- Aucun prix inventé : chaque prix est celui des règles, chaque montant celui d'un cas de `O/calculs-vague-b.json`.
- Ne pose aucune question. Un point qu'aucune consigne ne tranche : prends l'option la plus conforme aux règles et écris-la dans ton compte rendu, suivie de « (décision de Claude, option recommandée) ».
- Aucune adresse e-mail réelle ni aucun identifiant de modèle d'IA dans ce que tu écris.

## Les dix lots

Il n'y a pas d'outil de dessin pour la vague B : chaque page se dessine à la main, entrée par entrée (questions.md Q49).

| Lot | Objet | Entrées | Écrans nouveaux | Variantes figées | Se dessine après |
|---|---|---|---|---|---|
| WBa | Page « Abonnement » de la société : le forfait et les fonctions au lieu de la formule, le plafond, la place des documents déposés. | 21 (19 vivantes, 2 variantes) | 4 | 0 | vague A commitée (maquette 28b7ae5c) ; règles a38cd995 |
| WBb | Choisir ses fonctions : fenêtre « Changer vos fonctions et vos options », premières étapes, passage à l'année, société invitée par son cabinet. | 21 (19 vivantes, 1 variante, 1 index) | 9 | 4 | vague A commitée (maquette 28b7ae5c) ; règles a38cd995 |
| WBc | Factures de PILIQI et leur paiement : lignes du forfait et des fonctions, montants de la carte, facture des commissions. | 20 (19 vivantes, 1 variante) | 3 | 4 | vague A commitée (maquette 28b7ae5c) ; règles a38cd995 |
| WBd | E-mails de l'abonnement et changement de prix. | 18 (18 vivantes) | 2 | 2 | vague A commitée (maquette 28b7ae5c) ; règles a38cd995 |
| WBe | États de la société (suspension, résiliation, réactivation, révocation) et index du module 24. | 20 (18 vivantes, 1 variante, 1 index) | 0 | 6 | WBa, WBb, WBc et WBd (l’index du module 24 montre leurs pages) |
| WBf | « Paiement en ligne » de l'établissement : la commission dite, la case de la connexion, « Caisse » en tête de « Ventes ». | 38 (20 vivantes, 17 variantes, 1 index) | 3 | 0 | vague A commitée (maquette 28b7ae5c) ; règles a38cd995 |
| WBg | Compte Stripe de la société, page « Intégrations » et versements de Stripe : la commission retenue par Stripe. | 24 (23 vivantes, 1 variante) | 0 | 4 | vague A commitée (maquette 28b7ae5c) ; règles a38cd995 |
| WBh | Espace de l'éditeur : « Factures de PILIQI », onglet « Commissions », « À traiter », forfait propre, statistiques. | 12 (11 vivantes, 1 index) | 5 | 0 | vague A commitée (maquette 28b7ae5c) ; règles a38cd995 |
| WBi | Les fonctions ailleurs dans PILIQI (achats, lien de paiement, guichet unique, régime micro, e-reporting par journée), pages d'une fonction non prise et place pleine. | 19 (16 vivantes, 3 index) | 16 | 6 | WBc (les écrans nouveaux C24, W30-PLACE-COMPTABLE et W30-FIN-STOCKAGE partent de la page E24.6-a-faire-retard-et-suspension, que WBc corrige) |
| WBj | Site public : les fonctions, la commission, plus de « moi-même ici », citation morte de la bande. | 12 (12 vivantes) | 0 | 0 | WBa (l’accueil SP1 montre l’image de la page « Abonnement ») |

Total : 175 pages vivantes et 7 index, 23 variantes à corriger, 26 variantes figées, 42 écrans nouveaux, 1 page à retirer (WBi).

## Sortes de pages

- **Page vivante.** C'est la copie de `images-module-1d`, sinon celle de `images-module-1c`, sinon l'original. Corrige ce fichier-là, au chemin exact de l'entrée.
- **Variante à corriger.** C'est une autre copie de la même page, au même texte visible, qui a sa propre entrée. Elle se corrige comme la page vivante, avec les consignes de son entrée.
- **Variante figée** (`figees` d'une entrée, `exclus` du lot). Son texte visible n'est pas celui de la page vivante : elle ne se touche jamais, même si elle dit encore une formule. La porte vérifie son empreinte.
- **Index** (`sorte` = `index`) :
  - corrige le sommaire et la galerie comme le dit l'entrée : légendes, attributs `alt`, textes ;
  - ajoute la vignette de chaque écran nouveau que nomme l'entrée, comme les autres vignettes de l'index : lien vers la page, image claire 1280, image sombre 1280 si les autres en ont, légende et attribut `alt` (questions.md Q48) ; `html_doit_contenir` nomme chaque page et chaque image ;
  - l'index du module 24 est dans WBe et montre les écrans nouveaux de WBa à WBd : WBe se dessine après eux ;
  - un index n'a ni bande, ni ligne « Changé », ni images à capturer.
- **Écran nouveau** (`ecrans_nouveaux`). Une page qui n'existe pas encore : voir « Écrans nouveaux ».
- **Page à retirer** (`pages_a_retirer` de WBi) : `images-module-05/N5.13-proposer-depuis-le-stock-bas-formule-legere.html`. Le coordinateur la retire après le dessin (porte, section F) ; ne la touche pas et ne la retire pas toi-même. L'index du module 05 (WBi) ôte son lien et sa vignette en se dessinant (questions.md Q50).

## Ordre de travail d'un lot

1. Lis ces consignes, ton fichier de lot, chaque page de ton lot et le modèle de chaque écran nouveau.
2. Lance la porte de ton lot : `cd /tmp/claude-0/s/776445562285/scratchpad/etude-w20 && flock verif/porte.lock python3 -I verif/porte-vague-b.py --lot <lot>`. Avant le dessin, A et B sont à 0 et toutes tes pages sont sous « Reste à dessiner ».
3. Pour chaque page, dans l'ordre du fichier de lot :
   - fais sa copie « avant », juste avant ta première modification ;
   - applique toutes les consignes de son entrée, et rien d'autre (voir « Ce qui change sur une page »).
4. Dessine chaque écran nouveau (voir « Écrans nouveaux »).
5. Captures, puis alertes.
6. LISEZMOI et liste à commiter.
7. Relance la porte de ton lot jusqu'à ce que le lot soit fait (voir « Quand un lot est fait »).

## Copie « avant »

La porte compte une page comme dessinée seulement si sa copie « avant » existe, et la compare à cette copie.

- Chemin de la copie : `PB/avant/<lot>/<chemin avec / remplacé par __>`, c'est-à-dire `W/` + `copies_avant` du lot + chemin.
- Exemple : `W/travail/vague-b-dessin/avant/WBa/images-module-24__N24.1-abonnement-actif.html`.
- Fais-la toi-même, octet pour octet, sans jamais écraser une copie déjà faite :

```
L=<lot> ; c=<chemin> ; d=/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/vague-b-dessin/avant/$L/$(echo "$c" | sed 's#/#__#g') ; mkdir -p "$(dirname "$d")" ; if [ ! -e "$d" ]; then cp -p "/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/$c" "$d"; fi
```

- Un écran nouveau n'a pas de copie « avant » : il compte comme dessiné dès que son fichier existe.

## Ce qui change sur une page

Une page se corrige avec toutes les consignes de son entrée, et rien d'autre ne change : ni date, ni état, ni nom, ni montant qui n'est pas dans `ce_qui_change`. Seules exceptions : les points que la porte exige et que cette page-ci rend nécessaires (marques de travail, citations mortes de la bande, alertes de capture), décrits plus bas.

- **Texte.** Chaque texte de `doit_disparaitre` quitte le texte visible. Chaque texte de `doit_apparaitre` y entre, mot pour mot.
- **HTML exigé.** Chaque texte de `html_doit_contenir` est dans le HTML de la page.
- **Montants.** Chaque montant vient d'un cas de `O/calculs-vague-b.json` nommé dans `calcul`, ou d'un prix des règles : jamais d'un calcul à la main. `ce_qui_change` donne chaque montant à remplacer et son cas (« « 205,00 € » devient « 215,00 € » (cas ME-DEC) »). La porte refuse tout montant nouveau qui n'est ni d'un cas de l'entrée ni des règles (section A). 145 entrées ont des cas.
- **Consigne de la carte** (130 entrées). Suis `texte`, déjà corrigé aux règles (huit fonctions, plafond de 79 €, « Changer vos fonctions et vos options », « Place des documents déposés », « Paiement par lien » dans le forfait ; questions.md Q36) ; `ce_qui_change` la détaille. Ne reprends jamais le texte d'origine quand il diffère.
- **Le forfait et les fonctions.** Jamais une formule (Simple, Essentielle, Étendue, Complète), jamais « neuf fonctions » : le forfait et huit fonctions, chacune à son prix ; la ligne « Plafond de 79 € HT par mois » quand le plafond joue. « 3 comptes et 20 factures compris » devient « 1 compte en plus de celui du propriétaire » (questions.md Q45). « Changer votre formule » devient « Changer vos fonctions et vos options » pour le propriétaire ; l'administrateur lit « Seul le propriétaire change les fonctions et les options. ».
- **Rien ne reste des formules** (questions.md Q52). Chaque texte de `doit_disparaitre` qui nomme une formule (« l'Étendue », « la Complète », « Formule de base Étendue », « la formule », « les formules », « Formule ou options », les cartes « Simple 13 € HT », « Essentielle 25 € HT », « Étendue 45 € HT », « Complète 79 € HT » et leurs « 2 comptes compris », « 3 comptes compris ») se récrit avec le forfait, les fonctions et les options, jamais laissé en blanc ni coupé au milieu d'une phrase. Une fenêtre ou une étape qui faisait choisir une formule fait choisir les fonctions : le forfait d'office, « Paiement par lien » nommé dedans avec sa bulle, puis les huit fonctions à cocher avec leurs prix. Les légendes des index se récrivent de même ; celles des pages du cabinet (vague C) perdent seulement le nom de la formule, en mots neutres (« les options du cabinet », « son abonnement »), sans rien annoncer de la page à venir ; les noms de fichiers ne changent pas. Un montant qui « disparaît, sans montant à sa place » laisse la place aux lignes du forfait et des fonctions de son cas, chacune à son prix HT (questions.md Q53). Restent, parce qu'ils ne sont pas de l'abonnement : « formule d'arrondi », « formule à prix unique », « formule de tableur », « formule de calcul », et le nombre de comptes d'un établissement ou d'une société. La porte refuse, sur une page dessinée, tout ancien nom de formule (C) et tout prix en euros entiers nouveau qui n'est ni des règles ni des cas de l'entrée (A).
- **« Paiement par lien ».** Il est dans le forfait : sans case, sans prix, jamais vendu à la carte ni à 20 €. Là où il se nomme avec le forfait, sa bulle « i » le suit (`abonnements-formules.md` l. 26) : fenêtre « Changer vos fonctions et vos options », page « Abonnement » d'une entreprise, page « Intégrations » (`commission-paiement-en-ligne.md` l. 28 ; la page publique des abonnements, SP8, est en vague C). Elle dit mot pour mot : « Chaque paiement réussi par un lien : 0,22 € TTC pour PILIQI, en plus des frais de Stripe. » (questions.md Q38). Jamais le texte du relevé « 0,20 € HT par paiement », ni un ancien texte de la commission (0,20 € HT, 0,24 € retenus, trop retenu à rendre, remise d'une hausse du taux) : la porte les refuse. Pour SAS Logistique Rivage, au forfait propre à 0 € : « Aucune commission pour PILIQI : seuls les frais de Stripe s'appliquent. » (questions.md Q37).
- **Commission ailleurs.** Aucune page d'un établissement ne montre la commission hors de la page « Paiement en ligne » : ni la fenêtre du lien, ni son e-mail, ni la fiche payée, ni le remboursement ou la contestation (`commission-paiement-en-ligne.md` l. 26 et l. 28).
- **Textes de règle, mot pour mot.** Quand une entrée en demande un, il est exactement l'un de ceux-ci (la porte les relit à leur ligne de règle) :
  - « Chaque paiement réussi par un lien : 0,22 € TTC pour PILIQI, en plus des frais de Stripe. » (`commission-paiement-en-ligne.md` l. 28) ;
  - « Aucune commission pour PILIQI : seuls les frais de Stripe s'appliquent. » (`commission-paiement-en-ligne.md` l. 28) ;
  - « J'accepte que Stripe retienne pour PILIQI, sur chaque paiement réussi par un lien, 0,22 € TTC, en plus de ses propres frais. » (`commission-paiement-en-ligne.md` l. 28) ;
  - « Chaque paiement réussi : 0,22 € TTC retenus par Stripe pour PILIQI, en plus des frais de Stripe. » (`commission-paiement-en-ligne.md` l. 28) ;
  - « Chaque paiement réussi : 0,22 € retenus par Stripe pour PILIQI, sans TVA, en plus des frais de Stripe. » (`commission-paiement-en-ligne.md` l. 28) ;
  - « Aucune commission pour PILIQI. » (`commission-paiement-en-ligne.md` l. 28) ;
  - « Ne comptent pas : les documents faits par PILIQI, les factures électroniques reçues et les fichiers que la loi demande, comme le livre de police. » (`place-des-documents.md` l. 22) ;
  - « Les documents que votre comptable dépose chez vous comptent dans cette place ; ses dépôts ne sont jamais refusés. » (`place-des-documents.md` l. 22) ;
  - « 1,4 Go utilisés · sans limite avec « Stockage » » (`place-des-documents.md` l. 22) ;
  - « Vos documents déposés occupent 819,2 Mo sur 1 Go compris. Au-delà, vos nouveaux dépôts seront refusés ; rien ne s'efface. » (`place-des-documents.md` l. 21) ;
  - « La place de vos documents déposés est pleine : un envoi a été refusé. Rien ne s'efface ; les documents faits par PILIQI et les factures électroniques reçues continuent sans limite. » (`place-des-documents.md` l. 21) ;
  - « Seul le propriétaire change les fonctions et les options. » (`abonnements-formules.md` l. 41) ;
  - « Changer vos fonctions et vos options » (`abonnements-formules.md` l. 30) ;
  - « Plafond de 79 € HT par mois » (`abonnements-formules.md` l. 54) ;
  - « 2,3 Go utilisés · sans limite avec « Stockage » » (`place-des-documents.md` l. 22) ;
  - « 860,5 Mo utilisés · sans limite avec « Stockage » » (`place-des-documents.md` l. 22) ;
  - « Ces fichiers n'ont pas été enregistrés : la place des documents déposés de la société est pleine. Rien ne s'efface. » (`place-des-documents.md` l. 18) ;
  - « Ce fichier n'a pas été enregistré : la place des documents déposés de la société est pleine. Rien ne s'efface. » (`place-des-documents.md` l. 18) ;
  - « Ajoutez « Stockage » dans l'espace de la société, page « Abonnement ». » (`place-des-documents.md` l. 18) ;
  - « Ces fichiers n'ont pas été enregistrés pour le moment. Rien ne s'efface. Demandez au propriétaire. » (`place-des-documents.md` l. 18) ;
  - « Il reste 0 Mo ; cet envoi pèse 4,2 Mo. » (`place-des-documents.md` l. 18) ;
  - « La place de vos documents déposés est pleine : vos prochains dépôts seront refusés ; ceux de votre comptable continuent. Rien ne s'efface ; les documents faits par PILIQI et les factures électroniques reçues continuent sans limite. » (`place-des-documents.md` l. 21) ;
  - « Vos documents déposés occupent 1,4 Go pour 1 Go compris. Sans « Stockage », rien ne s'efface, mais vos nouveaux dépôts seront refusés à partir du 01/01/2028 : vos documents se gardent dix ans, et la place utilisée ne redescendra presque jamais sous 1 Go. » (`place-des-documents.md` l. 23) ;
  - « Vos documents déposés occupent 900 Mo sur le 1 Go compris. Sans « Stockage », vos nouveaux dépôts seront refusés dès que la place sera pleine ; rien ne s'efface. » (`place-des-documents.md` l. 23) ;
  - « « Stockage » a pris fin : vos documents déposés occupent 1,4 Go pour 1 Go compris ; vos nouveaux dépôts sont refusés. Rien ne s'efface. » (`place-des-documents.md` l. 23) ;
  - « Le lien avec Cabinet Exemple prendra fin le 01/01/2028. » (`abonnements-formules.md` l. 45) ;
  - « Il reste 2,1 Mo ; cet envoi pèse 4,2 Mo. » (`place-des-documents.md` l. 18) ;
  - « 1,2 Go utilisés sur 1 Go compris » (`place-des-documents.md` l. 22) ;
  - « 37 Mo utilisés sur 1 Go compris » (`place-des-documents.md` l. 22) ;
  - « 3,1 Go utilisés sur 5 Go compris » (`place-des-documents.md` l. 22) ;
  - « 0 Mo restant » (`place-des-documents.md` l. 22) ;
  - « Commissions possibles de ce paiement, déjà nées chez PILIQI : » (`administration-de-l-editeur.md` l. 91) ;
  - « Vérifiez-les à l'onglet « Commissions » avant tout remboursement. » (`administration-de-l-editeur.md` l. 91) ;
  - « Aucune commission possible de ce paiement chez PILIQI. » (`administration-de-l-editeur.md` l. 91).
- **Place des documents déposés** : SARL Boulangerie des Quais à 819,2 Mo sur 1 Go (80 %) le 13/12/2027, puis un premier envoi refusé le 10/01/2028 (il reste 2,1 Mo, l'envoi pèse 4,2 Mo : C23, C23b, C27, EM-C2 et le bandeau de la page « Abonnement ») et « 1,2 Go utilisés sur 1 Go compris » le 20/01/2028 (W30-PLACE-PLEINE) ; chaque écran dit sa date (questions.md Q40, Q66). SAS Mobile Express « 1,4 Go utilisés · sans limite avec « Stockage » », EI Atelier Lemoine à 37 Mo, SAS Logistique Rivage « 3,1 Go utilisés sur 5 Go compris », place comprise de son forfait propre (questions.md Q67). Les alertes vont au propriétaire, avec « Ajouter « Stockage » », et à l'administrateur de tous les établissements sans bouton (`place-des-documents.md` l. 21).
- **Place dans le panneau d'un établissement.** Aucun écran d'un établissement ne montre la place : ni chiffre, ni barre, ni alerte, ni le bouton « Ajouter « Stockage » » ; seulement le refus d'un envoi, sans chiffre (`place-des-documents.md` l. 18 et l. 22). « Il reste [x] Mo ; cet envoi pèse [y] Mo. » et le bouton ne vont que dans l'espace de la société (C23b). La porte refuse dans un panneau tout chiffre de la place, et sur un écran nouveau chaque texte de son `doit_manquer`.
- **Factures de l'année** (SARL Hôtel des Tilleuls, payée à l'année) : les compteurs, les alertes et les factures au-delà se comptent sur l'année payée, jamais sur le mois : 240 factures, puis 305 après la hausse du 03/12/2027 (cas HT-FACTURES-ANNEE ; `abonnements-formules.md` l. 48 ; questions.md Q65). La porte refuse « Vos factures ce mois-ci » sur ses pages.
- **Factures en plus.** Par dizaine, de 30 à 480 en plus des 20 comprises (de 50 à 500 par mois) ; au-delà de 500 par mois, sur devis (« Devis pour plus de 500 factures par mois ») ; jamais 490 ni 510 (`abonnements-formules.md` l. 33 et l. 34 ; questions.md Q72).
- **« … moi-même ici » nulle part.** Aucune forme de « moi-même ici » ne reste dans le HTML de la page : texte, bande, attributs, commentaires, scripts, données.
- **Pas de citation à l'écran.** Aucune citation de règle ni de question hors de la bande. Jamais le mot « magasin ». Chaque tableau tient à 1 280 px, sans défilement de côté.

### Menu

- La porte lit chaque menu principal de la page (`<nav … class="side…">`, `id="side"` ou `aria-label="Menu principal"`) comme une liste : chaque entrée vaut le texte de son `<span class="nl">`, chaque titre de groupe vaut `#` suivi du texte de son `<div class="ng">`.
- Chaque menu doit être exactement `menu_cible`, avec les mêmes entrées, les mêmes groupes et le même ordre. 36 entrées changent leur menu ; les autres gardent le leur.
- « Caisse » ajouté juste après `#Ventes` reprend le balisage de l'entrée qui la suit dans le même menu (mêmes attributs, même code d'établissement, sans `on`), avec le libellé « Caisse », la cible `"t":"caisse"` et l'icône du panier de `images-module-1d/REF-8-menu-responsable-panneau-de-montreuil.html`.
- Quand `who` commence par « Propriétaire », « Caisse » est la première entrée de « Ventes » dans chaque menu de la page. La porte le vérifie.

### Liens vers la page retirée

- Aucune page de ton lot ne garde un `href` ou un `src` vers `images-module-05/N5.13-proposer-depuis-le-stock-bas-formule-legere.html` (ni `.html`, ni ses images `-clair-…`/`-sombre-….webp`).
- Documents qui la nomment :
  - `images-module-05/index.html` l. 1472, 1473, 1474 : ôter le lien et la vignette de la page retirée : fait par le lot WBi en dessinant cette page (WBi-C1).
  - `images-module-1d/LISEZMOI-ECH-W2.md` l. 18 : écrire « (retirée en vague B) » sur chaque ligne qui la nomme ; rien d'autre ne change.
- Le bouton « Proposer depuis le stock bas » de N5.13 mène, dans la maquette cliquable, à `05:N5.13-proposer-depuis-le-stock-bas` (questions.md Q41) ; le coordinateur le relie après le dessin (section G). Tu n'y touches pas.

### Marques de travail héritées

- Aucune marque de travail ne reste à l'écran, hors de la bande :
  - classes `ajout`, `ajout-col`, `ajout-ligne`, `correction`, `correction--ligne`, `correction--bloc`, `correction--suite` ;
  - `data-etiquette` « Ajout », « Correction proposée », « Nouvel écran », « Nouveau », « Changé », « Retiré ».
- Ôte la marque, garde l'élément (`W/consignes-w20.md` l. 47). L'attribut `class` s'ôte s'il reste vide. Un modificateur `ajout--…` ou `correction--…` qui ne faisait que la place du cadre s'ôte aussi, comme dans `W/consignes-w29.md` (« Marques de travail héritées »).
- La porte les refuse (section E).

## Écrans nouveaux

- Chaque écran nouveau part de son `modele` : copie-le à son `chemin`, puis change-le pour montrer ce que dit l'écran, avec le compte de `compte` et les montants de ses cas (`calcul`). Rien n'y reste de l'abonnement par formules : la porte refuse un écran identique à son modèle et tout ancien nom de formule (Simple, Essentielle, Étendue, Complète, « votre formule », « formule propre ») (questions.md Q51). Un modèle qu'un autre lot corrige se copie une fois ce lot dessiné (champ `apres_le_lot`).
- L'écran montre l'état `rempli`. Les états `vide` et `refus`, quand ils ne sont ni « sans objet » ni un autre écran nouveau, s'écrivent chacun en une ligne `<li><b>Ajout</b> · …</li>` de sa bande (questions.md Q49).
- Chaque texte de `doit_apparaitre` est à l'écran, mot pour mot ; aucun texte de `doit_manquer` n'y est.
- **Modèle d'une autre société.** Quand le modèle est la page d'une autre société (Mobile Express, Montreuil), il ne donne que la mise en page : société, établissement, compte, fournisseur et dates sont ceux de `compte` et des `etats` (questions.md Q70).
- **Bande.** Vide la liste de la bande du modèle et écris d'abord `<li><b class="marque marque--nouveau">Nouvel écran</b> · <nom> : <ce qu'il montre, en une phrase> (<règle de `regle`>).</li>`, puis une ligne `Ajout` par élément qui vient d'une règle, avec sa citation (`W/consignes-w20.md` l. 48). La porte veut la première ligne « Nouvel écran » et une citation de la règle de l'écran.
- Un écran nouveau vu par le propriétaire a « Caisse » en tête de « Ventes » dans chaque menu.
- Les écrans nouveaux d'un dossier de module prennent leur vignette dans l'index de ce module (voir « Index ») ; ceux de `images-module-1d`, qui n'a pas d'index, se nomment seulement dans le `LISEZMOI-ECH-<lot>.md`.
- Le lien qui ouvre chaque écran est dans `W/lots/WB-liens.json` ou, à défaut, dans `lien_maquette_cliquable` : le coordinateur l'écrit dans la maquette cliquable après le dessin. Tu n'y touches pas.

## Bande `<aside class="annotation">`

- **Nouvelle ligne « Changé ».** Chaque page corrigée, hors index, ajoute à la fin de la liste de sa bande une ligne `<li><b>Changé</b> · …</li>` nouvelle.
  - Prends la ou les lignes de `ligne_changee_proposee` de l'entrée, telles quelles. Toutes citent une règle de la `raison`.
  - La ligne ne nomme jamais un ancien texte : ni une formule, ni « neuf fonctions », ni « … moi-même ici ».
  - Elle ne recopie jamais une ligne ni une citation déjà dans la bande.
  - La porte veut plus de lignes « Changé » que dans la copie « avant », et une citation d'une règle de la `raison`.
- **Lignes à ôter ou à récrire** (`bande_doit_disparaitre`), chacune exactement comme le dit sa `consigne` :
  - 34 entrées ôtent la ligne entière « Retiré · « Caisse » … » : le propriétaire a « Caisse » (`comptes-et-equipe.md` l. 33) ;
  - une ligne qui nomme une formule se récrit sans elle, avec la règle de la `raison`.
- **Lignes à faire apparaître** (`bande_doit_apparaitre`) : elles sont dans la bande après ta correction.
- **Lignes à garder.** Toutes les autres lignes de la bande restent telles quelles. Seule exception : les citations mortes ci-dessous.
- **Bande à créer** : aucune page corrigée de la vague B n'est sans bande. Un écran nouveau garde la bande de son modèle, vidée et récrite (voir « Écrans nouveaux »).
- **Citations mortes.** La porte refuse, dans la bande d'une page corrigée, une citation vers une ligne vide ou au-delà de la fin d'un fichier de règles, ou vers un fichier qui n'est pas une règle au commit a38cd995 (section C), lue dans le texte de la bande, balises `<code>` ôtées, nombres nus compris (« comptabilite.md l. 103, 90 »). Chaque citation morte d'une bande est dans `bande_doit_disparaitre` de son entrée (110 textes cités dans 66 entrées), avec sa consigne, et la citation juste est dans `bande_doit_apparaitre`, sauf quand une autre ligne de la bande la cite déjà : remplace, dans la même ligne, seulement le texte cité par la citation juste, sans changer le reste de la ligne (questions.md Q42 et Q60). Les autres citations, vivantes au commit a38cd995, restent telles quelles.
- Aucune citation de règle ni de question hors de la bande. Jamais « magasin ».

## Captures

- Avant chaque série de captures : `df -h /`. S'il reste moins de 2 Go, arrête-toi et dis-le dans ton compte rendu.
- Captures depuis EC, avec un délai de 600 000 ms par appel. Chaque appel prend un seul dossier et 12 noms au plus :

  `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-<lot> <dossier> <noms sans .html…>`

  Chaque appel fait les quatre images de chaque page (clair et sombre, 1 280 et 390 px), en WebP, dans le dossier de la page : `<nom>-clair-1280.webp`, `-clair-390.webp`, `-sombre-1280.webp`, `-sombre-390.webp`. Les commandes exactes de chaque lot sont en fin de fichier, écrans nouveaux compris. Les index ne se capturent pas.
- La porte veut quatre images par page et par écran nouveau, plus récentes que la page. Une page modifiée après sa capture se recapture.
- **Langue.** Elle est déjà réglée par l'outil de capture (`--lang=fr-FR`, `LANG=fr_FR.UTF-8`, fuseau `Europe/Paris`). Ne change rien. Une date ou un champ en anglais sur une capture est un défaut de la page.
- **Rapport.** `/tmp/claude-0/s/776445562285/scratchpad/dessin-1d/ECH-<lot>/rapport-cumule.json` ne doit garder, pour tes pages, aucune alerte :
  - « contraste » : se corrige dans le `<style>` de la page (`W/consignes-w20.md` l. 67) ;
  - « page trop haute » : `W/consignes-w20.md` l. 51 ;
  - à 1 280 px, « défilement de côté » ou « élément hors de l'écran » : un tableau tient à 1 280 px sans défilement de côté ;
  - « texte coupé » : la porte ne le lit pas ; lis-le toi-même dans le rapport.
- Une page recapturée remplace ses alertes dans le rapport cumulé. Deux pages du même nom dans deux dossiers du lot n'y gardent que la dernière capture : lis le journal de chaque appel.
- **Alerte que la page avait déjà avant toi** : capture aussi sa copie « avant », dans un dossier à toi, jamais dans EC. Contraste, page trop haute, défilement de côté et élément hors de l'écran se corrigent quand même, dans le `<style>` de la page. Un « texte coupé ? » que la copie « avant » a déjà, sur le même élément, se nomme dans ton compte rendu (décision de Claude, option recommandée).
- Regarde au moins la capture 1 280 clair de chaque sorte d'écran de ton lot (outil Read sur le `.webp`) et corrige ce qui est cassé.

## LISEZMOI et liste à commiter

- **LISEZMOI** : `EC/images-module-1d/LISEZMOI-ECH-<lot>.md`.
  - Un court texte, puis un tableau dont l'en-tête est exactement `| Id | Dossier | Page | Titre | Compte | Sorte | Ce qui se montre | Règles |`.
  - Une ligne par page corrigée, index compris, avec l'id de son entrée, et une ligne par écran nouveau, avec son id (sorte « écran nouveau »).
- **Liste à commiter** : `PB/<lot>-a-commiter.txt`, un chemin par ligne, relatif au dépôt de la maquette (`maquette-et-cahier/en-cours/…`) :
  - chaque page corrigée et chaque écran nouveau ;
  - leurs quatre images (pas pour un index) ;
  - le LISEZMOI.
  Rien d'autre : ni copie « avant », ni rapport, ni fichier de travail.

## Ce que tu ne fais pas

- **Retrait.** Tu ne retires aucune page (section F). Le coordinateur déplace la page retirée et ses images dans `/tmp/claude-0/s/776445562285/scratchpad/retires/vague-b/` après le dessin, puis marque « (retirée en vague B) » la ligne 18 de `EC/images-module-1d/LISEZMOI-ECH-W2.md` (section D).
- **Maquette cliquable.** Tu ne la touches pas et ne lances aucune de ses chaînes (section G) : le coordinateur relie après le dessin, avec `W/lots/WB-liens.json`.
- **Vague C.** Tu ne touches à aucune page de l'espace du cabinet ni vue par l'expert-comptable déclaré, même si elle porte une formule ou un ancien prix : elle se dessine en vague C (questions.md Q44 ; liste dans `vague-b-ecarts.md`).
- **Hors de ton lot.** Tu ne touches ni les lots de la vague A ni leurs pages, ni `m01.js`, ni `donnees-fixes-des-images.md`.

## Quand un lot est fait

`cd /tmp/claude-0/s/776445562285/scratchpad/etude-w20 && flock verif/porte.lock python3 -I verif/porte-vague-b.py --lot <lot>`

- L'option `--lot` ne fait que filtrer l'affichage : la porte contrôle toujours tout. Le fichier de sortie `W/travail/ecrans-vagues/o-porte-vague-b.txt` reste complet.
- Le lot est fait quand :
  - aucune ligne du lot ne reste en A, B, C, D et E ;
  - aucune entrée ni aucun écran nouveau du lot ne reste sous « Reste à dessiner ».
- Le code de sortie reste 1 à cause des sections F (page à retirer) et G (liens à relier), qui sont le travail du coordinateur après le dessin.
- Un lot inconnu donne le code 2.

## Ton compte rendu

Court, en français :
- le résultat de la porte pour ton lot ;
- les pages corrigées et les écrans nouveaux dessinés ;
- les alertes que la page avait déjà, nommées ;
- les décisions prises, suivies de « (décision de Claude, option recommandée) » ;
- ce que tu n'as pas pu faire, et pourquoi.

## Captures de chaque lot (commandes exactes)

- **WBa** (25 pages et écrans)
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-WBa images-module-1d images-module-24-N24.1-abonnement-vue-de-l-administrateur`
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-WBa images-module-1c images-module-24-N24.1-abonnement-vue-de-l-administrateur`
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-WBa images-module-24 N24.1-abonnement-vue-de-l-administrateur N24.1-abonnement-a-l-annee N24.1-abonnement-actif N24.1-abonnement-annee-qui-se-renouvelle N24.1-abonnement-au-dela-du-nombre N24.1-abonnement-baisse-a-venir N24.1-abonnement-carte-expire N24.1-abonnement-en-retard N24.1-abonnement-formule-propre N24.1-abonnement-mandat-revoque N24.1-abonnement-nombre-de-factures-proche N24.1-abonnement-paiement-echoue`
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-WBa images-module-24 N24.1-abonnement-poste-reconnu N24.1-abonnement-prix-annonce N24.1-abonnement-resiliation-a-venir N24.1-abonnement-resiliee N24.1-abonnement-suspendue-par-l-editeur N24.1-abonnement-suspendue-pour-impaye N24.1-abonnement-suspension-annoncee N24.1-abonnement-forfait-seul N24.1-abonnement-fonction-ajoutee N24.1-abonnement-place-a-80 N24.1-abonnement-place-au-dela`
  - Même nom dans deux dossiers (le rapport cumulé ne garde que la dernière capture de ce nom ; lis le journal de chaque appel) : `images-module-24-N24.1-abonnement-vue-de-l-administrateur`.
- **WBb** (29 pages et écrans)
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-WBb images-module-1d images-module-24-E24.1-verification-validee-abonnement-administrateur images-module-24-E24.1-verification-validee-abonnement-proprietaire images-module-24-E24.5-creation-derniere-etape-apres-la-validation images-module-24-E24.8-premieres-etapes-rien-n-est-facture`
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-WBb images-module-1c images-module-24-E24.1-verification-validee-abonnement-administrateur`
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-WBb images-module-24 N24.10-changer-votre-formule-fenetre N24.10-changer-votre-formule-formule-propre N24.10-changer-votre-formule-refus-poste-reconnu N24.10-changer-votre-formule-sous-la-complete N24.10-prendre-plus-de-factures-a-l-annee N24.11-premieres-etapes-votre-formule N24.11-societe-invitee-par-son-cabinet N24.13-passer-a-l-annee-fenetre N24.13-revenir-au-mois-fenetre N24.14-a-faire-cabinet-attend-votre-lien N24.14-changer-votre-formule-prendre-la-complete N24.14-mon-cabinet-sarl-boulangerie-quais-avec-lien-ne`
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-WBb images-module-24 N24.14-refuser-l-invitation-fenetre N24.10-changer-vos-fonctions-plafond-atteint N24.10-changer-vos-fonctions-charges-ajoutee N24.10-changer-vos-fonctions-comptabilite-grisee N24.11-premieres-etapes-micro-entrepreneur N24.10-ajouter-une-fonction-fenetre N24.10-retirer-stockage-place-au-dela N24.10-retirer-votre-comptable N24.14-designer-un-cabinet-sans-votre-comptable N24.14-demande-de-rattachement-sans-votre-comptable`
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-WBb images-module-13 N13.5-invitation-du-cabinet-votre-abonnement-commence-sans-la-complete N13.5-invitation-du-cabinet-votre-abonnement-commence`
  - Même nom dans deux dossiers (le rapport cumulé ne garde que la dernière capture de ce nom ; lis le journal de chaque appel) : `images-module-24-E24.1-verification-validee-abonnement-administrateur`.
- **WBc** (23 pages et écrans)
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-WBc images-module-1d images-module-24-E24.10-apres-votre-depart-factures-de-piliqi images-module-24-E24.6-a-faire-retard-et-suspension images-module-24-E24.6-a-faire-vue-de-l-administrateur images-module-24-E24.7-a-attribuer-facture-de-piliqi images-module-24-E24.7-importer-en-charge-facture-de-piliqi`
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-WBc images-module-1c images-module-24-E24.6-a-faire-vue-de-l-administrateur`
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-WBc images-module-24 N24-confirmation-verifie-apres-appel-alerte N24.2-factures-de-piliqi-avec-factures-avoir-et-reste-du N24.3-fenetre-carte N24.3-fenetre-code-incorrect N24.3-fenetre-prelevement-sepa N24.3-regler-maintenant-choix N24.3-regler-maintenant-rien-a-payer N24.3-regler-maintenant-virement N24.6-avoir-de-piliqi N24.6-facture-de-l-annee N24.6-facture-de-piliqi-deux-territoires N24.6-facture-factures-au-dela`
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-WBc images-module-24 N24.6-facture-hausse-en-cours-d-annee N24.9-paiement-en-cours-de-confirmation N24.6-facture-des-commissions N24.6-facture-complementaire-des-commissions N24.6-avoir-d-une-commission-remboursee`
  - Même nom dans deux dossiers (le rapport cumulé ne garde que la dernière capture de ce nom ; lis le journal de chaque appel) : `images-module-24-E24.6-a-faire-vue-de-l-administrateur`.
- **WBd** (20 pages et écrans)
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-WBd images-module-1d images-module-24-E24.6-a-faire-changement-de-prix images-module-24-E24.9-conditions-changent-prix`
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-WBd images-module-24 EM24.1-email-votre-facture-carte EM24.1-email-votre-facture-prelevement EM24.11-email-le-prix-change EM24.15-email-formule-ou-options-changees EM24.16-email-annee-qui-se-renouvelle EM24.2-email-paiement-refuse EM24.3-email-facture-en-retard EM24.4-email-rappel-facture-carte EM24.4-email-rappel-facture EM24.5-email-mise-en-demeure-resolution EM24.5-email-mise-en-demeure EM24.6-email-societe-suspendue-pour-impaye`
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-WBd images-module-24 EM24.7-email-societe-de-nouveau-active N24.8-changement-de-prix EM24.13-email-nombre-de-factures-proche EM24.14-email-premiere-facture-au-dela EM24.17-email-place-des-documents-a-80 EM24.18-email-place-des-documents-pleine`
- **WBe** (19 pages et écrans)
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-WBe images-module-1b N1.1-etablissements-indiquer-comme-principal N1.3-ne-plus-indiquer-etablissement-comme-principal-c`
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-WBe images-module-1d images-module-24-E24.2-societe-suspendue-pour-impaye-administrateur images-module-24-E24.2-societe-suspendue-pour-impaye-proprietaire images-module-24-E24.3-societe-resiliee-factures-et-reactivation images-module-24-E24.5-etablissements-compte-ce-mois images-module-25-E25.3-societe-revoquee images-module-26-E26.6-journal-d-audit-heure-repetee`
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-WBe images-module-1c images-module-24-E24.2-societe-suspendue-pour-impaye-administrateur`
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-WBe images-module-24 N24.4-resilier-a-l-annee N24.4-resilier-date-future N24.4-resilier-fenetre N24.4-resilier-refus-code N24.4-resilier-refus-nom N24.4-resilier-refus-poste-reconnu N24.5-liste-etablissements-maison-ferrand-avec-nouvel N24.5-reactiver-fenetre N24.5-reactiver-refus-societe-effacee N24.5-reactiver-refus-societe-revoquee`
  - Même nom dans deux dossiers (le rapport cumulé ne garde que la dernière capture de ce nom ; lis le journal de chaque appel) : `images-module-24-E24.2-societe-suspendue-pour-impaye-administrateur`.
- **WBf** (40 pages et écrans)
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-WBf images-module-1d images-module-23-N23.1-compte-a-reconnecter images-module-23-N23.1-compte-branche images-module-23-N23.1-compte-coupe-d-office images-module-23-N23.1-compte-coupe images-module-23-N23.1-compte-en-attente-de-verification images-module-23-N23.1-compte-en-erreur images-module-23-N23.1-compte-non-branche images-module-23-N23.1-compte-poste-reconnu images-module-23-N23.1-compte-societe-suspendue images-module-23-N23.1-versements images-module-23-N23.2-notifications-vide images-module-23-N23.2-notifications`
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-WBf images-module-1d images-module-23-N23.6-fenetre-brancher-le-compte images-module-23-N23.6-fenetre-brancher-titulaire-refuse images-module-23-N23.6-fenetre-changer-le-secret images-module-23-N23.6-fenetre-couper-le-compte images-module-23-N23.6-fenetre-double-authentification`
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-WBf images-module-23 N23.1-compte-a-reconnecter N23.1-compte-branche N23.1-compte-coupe-d-office N23.1-compte-coupe N23.1-compte-en-attente-de-verification N23.1-compte-en-erreur N23.1-compte-non-branche N23.1-compte-poste-reconnu N23.1-compte-societe-suspendue N23.1-versements N23.2-notifications-vide N23.2-notifications`
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-WBf images-module-23 N23.6-fenetre-brancher-le-compte N23.6-fenetre-brancher-titulaire-refuse N23.6-fenetre-changer-le-secret N23.6-fenetre-couper-le-compte N23.6-fenetre-double-authentification N23.1-compte-debranche N23.1-compte-vue-du-responsable N23.9-paiement-en-ligne-compte-de-la-societe N23.1-compte-branche-cayenne N23.1-compte-branche-sans-commission N23.6-fenetre-brancher-case-cochee`
- **WBg** (24 pages et écrans)
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-WBg images-module-1c images-module-23-N23.5-integrations-administrateur`
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-WBg images-module-23 N23.5-integrations-administrateur N23.10-banque-versement-du-compte-de-la-societe N23.11-compte-stripe-refuse N23.11-confirmer-le-compte-stripe-nom-different N23.11-confirmer-le-compte-stripe N23.11-connexion-n-a-pas-abouti N23.12-compte-d-un-etablissement N23.12-fenetre-couper-compte-compte-propre-etablissemen-apres N23.12-fenetre-couper-compte-compte-propre-etablissemen N23.5-integrations-proprietaire N23.7-banque-societe-apres-affectation-versement-strip N23.8-compte-de-la-societe-branche`
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-WBg images-module-23 N23.8-compte-de-la-societe-non-branche N23.8-compte-de-la-societe-poste-reconnu N23.8-compte-stripe-propre-creteil-soleil-etat-coupe-m N23.8-compte-stripe-societe-etat-coupe-page-n23-8-apre N23.8-fenetre-brancher-le-compte-de-la-societe N23.8-fenetre-couper-le-compte-de-la-societe N23.8-fenetre-double-authentification`
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-WBg images-module-1d images-module-23-E23.7-affecter-versement-du-prestataire-attente images-module-23-E23.7-affecter-versement-du-prestataire-charge images-module-23-E23.7-affecter-versement-du-prestataire-choix images-module-23-E23.7-banque-versements-du-prestataire`
- **WBh** (16 pages et écrans)
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-WBh images-module-25 N25.16-avoir-de-piliqi N25.16-facture-de-piliqi N25.16-virement-recu N25.16-vue-du-mois N25.18-statistiques-jour N25.21-ecrire-formule-propre N25.21-fiche-abonnement-formule-propre-en-vigueur N25.21-fiche-abonnement-sans-formule-propre N25.21-geste-formule-propre-en-attente N25.21-geste-formule-propre-refus-meme-operateur N25.4-fiche-societe-validee-abonnement N25.16-commissions-totaux-du-mois`
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-WBh images-module-25 N25.16-commissions-liste-du-mois N25.16-commissions-refus-approbation N25.7-a-traiter-commissions N25.16-avoir-d-une-commission-remboursee`
- **WBi** (32 pages et écrans)
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-WBi images-module-06 N6.11-ecran-page-retiree-sp16-aide-enregistrer-paiemen`
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-WBi images-module-07 N7.15-guichet-unique-oss`
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-WBi images-module-11 N11.1-tenue-sortie-du-micro N11.14-bilan-d-ouverture-apres-le-micro N11.15-a-faire-passage-au-reel-formule N11.15-faire-r-lemoine-sans-rappel-formules-passage-ree`
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-WBi images-module-1d images-module-05-E5.4-liste-achats-lecture-seule images-module-05-E5.4-liste-achats-vide images-module-05-E5.4-liste-achats images-module-05-E5.9-prix-de-vente-lecture-seule images-module-05-E5.9-prix-de-vente images-module-06-E6.11-paiement-en-ligne-choisi images-module-06-E6.11-paiement-en-ligne-sans-compte-stripe images-module-07-E7.9-tva-de-la-societe-guichet-unique images-module-2b-N10-politique-de-confidentialite images-module-24-C08-fonction-non-prise-proprietaire images-module-24-C08b-fonction-non-prise-autre-compte images-module-24-C10-devis-sans-devis-en-ligne`
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-WBi images-module-1d images-module-24-C11-societe-au-forfait-seul images-module-24-C11b-etablissement-au-forfait-seul images-module-24-C12-autorisations-hors-abonnement images-module-24-C20-charges-apres-retrait images-module-24-C21-tva-apres-retrait images-module-24-C22-comptabilite-apres-retrait images-module-24-C23-depot-refuse-place-pleine images-module-24-C23b-depot-refuse-place-pleine-espace-de-la-societe images-module-24-C24-a-faire-place-a-80 images-module-24-W30-alerte-place-pleine-envoi-du-comptable images-module-24-W30-alerte-fin-de-stockage images-module-24-C25-tresorerie-sans-tva`
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-WBi images-module-1d images-module-24-C27-charge-en-attente-de-sa-piece`
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-WBi images-module-09 N9.6-e-reporting-attente-de-la-cloture`
- **WBj** (12 pages et écrans)
  - `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-WBj site-public SP1-accueil SP10-aide-et-contact SP13-avec-votre-comptable SP16-aide-enregistrer-un-paiement-recu SP2-ce-que-fait-piliqi SP9-commencer SP3-facture-electronique SP4-caisse-securisee SP5-pour-votre-activite SP7-securite-et-donnees SP11-demonstration SP12-etat-du-service`

Total : 240 pages et écrans à capturer.
