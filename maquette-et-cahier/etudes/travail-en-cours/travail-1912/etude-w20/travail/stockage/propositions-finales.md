# Place des documents déposés et « Stockage » : propositions finales

Texte exact à écrire dans `.claude/rules/` et dans `CLAUDE.md`, en deux versions qui ne se cumulent jamais :

- `propositions-finales-apres-carte.json` (recommandée) : ses lignes « ancien » sont celles des règles du dépôt (HEAD 369ce777) après les propositions de la carte (copie figée `final/carte-propositions-regles.json`, sha256 99d7e365…). Elle s'applique après la carte, puisque le passage à la carte est décidé.
- `propositions-finales.json` : ses lignes « ancien » sont celles des règles du dépôt sans la carte. Elle ne sert que si la carte ne s'applique pas. Appliquée avant la carte, elle casserait les lignes « ancien » de la carte sur vitesse-et-tables-de-totaux.md 18 et 61, abonnements.md 74, tableau-de-bord.md 59 et administration-de-l-editeur.md 69 et 97.

## Ordre d'application

1. Les propositions de la carte, telles quelles. Deux de leurs lignes « ancien » ne sont plus celles du dépôt, que le commit 0e2d87f8 (espace du cabinet) a changées depuis : administration-de-l-editeur.md 32 (480 au lieu de 490 factures en plus) et comptabilite.md 15. Ces deux objets de la carte se refont sur le texte du dépôt ; ils ne touchent aucune ligne de cette étude.
2. Puis `propositions-finales-apres-carte.json` : d'abord chaque objet en place (la ligne doit valoir exactement « ancien »), puis les objets « fin », dans l'ordre du fichier, avant le dernier retour à la ligne de chaque fichier.
3. Le premier objet « fin » de `place-des-documents.md` crée le fichier : en-tête `paths`, titre, présentation, `## Décisions de l'éditeur` et la première règle ; les quatorze suivants s'écrivent dessous.

Aucune proposition n'ajoute de saut de ligne dans une ligne en place ; chaque fichier garde ses lignes au même numéro ; chaque fichier de règles reste sous 40 000 caractères (vérifié par `verifier.py`, résultat dans `verification.txt`).

## Ce que décident ces règles, en bref

- Décidé par l'éditeur : 1 Go compris dans le forfait ; « Stockage » ôte la limite, une seule fois pour toute la société ; la place utilisée se met à jour à chaque dépôt et se compare à la place comprise ; les documents faits par PILIQI et les factures électroniques reçues ne comptent jamais ; rien ne s'efface pour faire de la place.
- Le calcul que demande l'éditeur : la table `place_documents`, une ligne par société, tient la place utilisée en octets ; avec ou sans « Stockage », chaque dépôt qui compte y ajoute sa taille dans la transaction qui l'enregistre ; sans « Stockage », la place utilisée plus l'envoi se compare d'abord à la place comprise, et l'envoi se refuse s'il la dépasse ; chaque nuit, la place se recompte depuis les fichiers et un écart se corrige.
- Place comprise : 1 Go = 1 073 741 824 octets, en unités binaires comme les 10 Mo d'un fichier, lue dans la ligne datée des prix (`place_comprise_octets`), jamais écrite dans le code ; une place comprise plus petite est une hausse.
- Ce qui compte : une liste fermée, celle de la case de l'éditeur, sans le fichier joint à une écriture : pièces et documents joints des achats et des avoirs fournisseurs, pièces des charges et des notes de frais, documents d'une fiche de fournisseur, dépôts et pièces jointes que la société met dans les échanges qu'elle garde. Tout le reste ne compte jamais et ne se refuse jamais : obligations légales (livre de police, assurance, paie…), avoir sur une charge validée, « Corriger », autoliquidation, dépôts du cabinet chez son client.
- Place pleine sans « Stockage » : tout l'envoi se refuse, rien ne s'efface ; l'achat se valide sans sa pièce, la charge attend la sienne ; le refus se valide en base avec sa ligne d'audit et son seuil, sous le jeton de l'envoi, et l'écran donne un jeton neuf.
- Isolation : dans un établissement, aucun chiffre pour personne ; le vendeur ne lit rien sur la place ; les chiffres se lisent dans l'espace de la société, page « Abonnement », pour le propriétaire et l'administrateur qui a accès à tous les établissements ; la somme de l'éditeur est cachée sous 10 sociétés.
- Alertes : 80 % et premier refus, une fois par seuil, au propriétaire (« Ajouter « Stockage » ») et à l'administrateur de tous les établissements (sans bouton) ; réévaluées à la fin de « Stockage » et après une correction de la nuit.
- Retrait de « Stockage » au-dessus de la place comprise : rien ne s'efface ; les dépôts qui comptent se refusent ; la confirmation le dit dès 80 %.

## Nombre de propositions et tailles après application

### Version recommandée : après les propositions de la carte

`propositions-finales-apres-carte.json` : 41 objets.

| Fichier | En place | À la fin | Caractères avant | Caractères après |
|---|---|---|---|---|
| CLAUDE.md | 2 | 0 | 22027 | 22269 |
| abonnements-formules.md | 6 | 0 | 31788 | 32461 |
| abonnements.md | 3 | 1 | 31080 | 32090 |
| administration-de-l-editeur.md | 2 | 0 | 31243 | 31445 |
| conservation-et-effacements.md | 1 | 1 | 12519 | 13181 |
| emails-audit-fichiers.md | 1 | 0 | 35519 | 33557 |
| isolation-et-lectures.md | 1 | 0 | 26882 | 26937 |
| nouveau-piliqi.md | 1 | 0 | 15847 | 15848 |
| place-des-documents.md | 0 | 15 | 0 | 19257 |
| tableau-de-bord.md | 1 | 0 | 26597 | 26560 |
| tables-de-la-base.md | 1 | 0 | 36973 | 37075 |
| vitesse-et-tables-de-totaux.md | 4 | 1 | 34656 | 37497 |

### Version de rechange : sur les règles du dépôt, sans la carte

`propositions-finales.json` : 36 objets.

| Fichier | En place | À la fin | Caractères avant | Caractères après |
|---|---|---|---|---|
| CLAUDE.md | 1 | 0 | 21947 | 22143 |
| abonnements-formules.md | 2 | 1 | 23422 | 25022 |
| abonnements.md | 4 | 1 | 30095 | 31096 |
| administration-de-l-editeur.md | 2 | 0 | 31091 | 31293 |
| conservation-et-effacements.md | 1 | 1 | 12519 | 13177 |
| emails-audit-fichiers.md | 0 | 1 | 33171 | 33555 |
| isolation-et-lectures.md | 1 | 0 | 26852 | 26907 |
| place-des-documents.md | 0 | 15 | 0 | 19224 |
| tableau-de-bord.md | 1 | 0 | 26480 | 26563 |
| vitesse-et-tables-de-totaux.md | 4 | 1 | 34263 | 37352 |

## Version recommandée : après les propositions de la carte : chaque objet

### 0. vitesse-et-tables-de-totaux.md, ligne 18, en place

Raison : G1 : la ligne de la carte renvoie à la table de la place, décrite ci-dessous.

Ancien :

~~~~text
  - Chaque table de totaux est une table d'établissement (`BelongsToEtablissement`, clés composées), sauf `totaux_temps_jour`, table du cabinet (`BelongsToSociete`, ci-dessous, « `totaux_temps_jour` (table du cabinet »), `lignes_a_lettrer`, table de la société, ou du cabinet pour un dossier (ci-dessous, « `lignes_a_lettrer` (table de la société »), la place des fichiers déposés, table de la société (voir « E-mails, journal d'audit, téléchargements, fichiers reçus », « Place des fichiers déposés »), et le compte des factures par jour, table de l'établissement, ou de la société (`BelongsToSociete`) pour une facture reçue « À attribuer » (`abonnements-formules.md`, « Le compte s'écrit dans la transaction ») ; la vue de la société n'additionne que les établissements où la personne voit tous les documents (décision de Claude, option recommandée ; compte des factures : décision de l'éditeur).
~~~~

Nouveau :

~~~~text
  - Chaque table de totaux est une table d'établissement (`BelongsToEtablissement`, clés composées), sauf `totaux_temps_jour`, table du cabinet (`BelongsToSociete`, ci-dessous, « `totaux_temps_jour` (table du cabinet »), `lignes_a_lettrer`, table de la société, ou du cabinet pour un dossier (ci-dessous, « `lignes_a_lettrer` (table de la société »), `place_documents`, la place des documents déposés, table de la société (`BelongsToSociete`, ci-dessous, « `place_documents` (table de la société »), et le compte des factures par jour, table de l'établissement, ou de la société (`BelongsToSociete`) pour une facture reçue « À attribuer » (`abonnements-formules.md`, « Le compte s'écrit dans la transaction ») ; la vue de la société n'additionne que les établissements où la personne voit tous les documents (décision de Claude, option recommandée ; compte des factures : décision de l'éditeur).
~~~~

### 1. vitesse-et-tables-de-totaux.md, ligne 61, en place

Raison : G1 : même renvoi, vers la table.

Ancien :

~~~~text
  - Pièces et fournisseurs (décision de Claude) : aucune table de totaux, hors la place des fichiers déposés, tenue à chaque dépôt (voir « E-mails, journal d'audit, téléchargements, fichiers reçus », « Place des fichiers déposés »), et aucune liste ni aucun compteur ne lit un fichier ;
~~~~

Nouveau :

~~~~text
  - Pièces et fournisseurs (décision de Claude) : aucune table de totaux, hors `place_documents`, la place des documents déposés, tenue à chaque dépôt (ci-dessous, « `place_documents` (table de la société »), et aucune liste ni aucun compteur ne lit un fichier ;
~~~~

### 2. vitesse-et-tables-de-totaux.md, ligne 89, en place

Raison : La page « Abonnement » lit la place ; un établissement ne la lit jamais.

Ancien :

~~~~text
  - Abonnements (décision de Claude ; voir « Abonnements ») : aucune table de totaux, hors le compte des factures (ci-dessus, « Chaque table de totaux est une table ») ; chaque lecture filtre par la société, et aucun écran d'un établissement ne lit l'abonnement ;
~~~~

Nouveau :

~~~~text
  - Abonnements (décision de Claude ; voir « Abonnements ») : aucune table de totaux, hors le compte des factures (ci-dessus, « Chaque table de totaux est une table ») et `place_documents` (ci-dessous, « `place_documents` (table de la société ») ; chaque lecture filtre par la société, et aucun écran d'un établissement ne lit l'abonnement ni la place utilisée ;
~~~~

### 3. vitesse-et-tables-de-totaux.md, ligne 96, en place

Raison : Les statistiques de l'éditeur lisent la somme de la place (M3 : cachée sous 10 sociétés).

Ancien :

~~~~text
  - Espace de l'éditeur (décision de Claude ; voir « Administration de l'éditeur ») : aucune table de totaux ; une société se cherche par SIREN, SIRET ou identifiant sur leur unicité, par dénomination sur un index trigramme (`pg_trgm`), par l'adresse de connexion du propriétaire sur un index de sa forme en minuscules ; files, procédures, gestes, ouvertures et journaux sur des index partiels de leur état et de leur date ; les statistiques additionnent, pour les seuls jours affichés, les nombres de `totaux_ventes_jour` sur un index (jour) qui les couvre, et comptent sociétés, établissements et comptes sur l'index de leur état.
~~~~

Nouveau :

~~~~text
  - Espace de l'éditeur (décision de Claude ; voir « Administration de l'éditeur ») : aucune table de totaux ; une société se cherche par SIREN, SIRET ou identifiant sur leur unicité, par dénomination sur un index trigramme (`pg_trgm`), par l'adresse de connexion du propriétaire sur un index de sa forme en minuscules ; files, procédures, gestes, ouvertures et journaux sur des index partiels de leur état et de leur date ; les statistiques additionnent, pour les seuls jours affichés, les nombres de `totaux_ventes_jour` sur un index (jour) qui les couvre, et comptent sociétés, établissements et comptes sur l'index de leur état ; la place de toutes les sociétés s'additionne sur `place_documents`, par une fonction de la base, montrée seulement à partir de 10 sociétés.
~~~~

### 4. abonnements.md, ligne 37, en place

Raison : G6 : seule exception à « aucun écran d'un établissement ne montre l'abonnement », sans chiffre ni bouton.

Ancien :

~~~~text
    - aucun autre compte n'en voit la page ni le menu (« Cette page n'est pas ouverte à votre compte. ») ; aucun écran d'un établissement ne montre l'abonnement, une facture de PILIQI ni le moyen de paiement, seulement le bandeau de la lecture seule, sans montant ni nom d'un autre établissement ;
~~~~

Nouveau :

~~~~text
    - aucun autre compte n'en voit la page ni le menu (« Cette page n'est pas ouverte à votre compte. ») ; aucun écran d'un établissement ne montre l'abonnement, une facture de PILIQI ni le moyen de paiement, seulement le bandeau de la lecture seule, sans montant ni nom d'un autre établissement, et, au propriétaire et à l'administrateur qui a accès à tous les établissements, le refus d'un dépôt faute de place, sans chiffre ni bouton (voir « Place des documents déposés », « Refus faute de place ») ;
~~~~

### 5. abonnements.md, ligne 74, en place

Raison : G1 : un seul nom, celui de l'éditeur : « documents déposés ».

Ancien :

~~~~text
  - Ni un impayé, ni une suspension, ni le nombre de factures choisi, ni le retrait d'une fonction, ni la place des fichiers déposés ne bloque jamais : la clôture de caisse et le ticket Z, l'e-reporting, la réception des factures, l'accusé de réception d'une rétractation, la consultation et le téléchargement de tout document, registre et journal, et de ce qu'un retrait laisse lisible (voir « Abonnements · forfait et fonctions », « Retirer une fonction n'efface rien »), l'export complet, le départ et son attestation, la réponse à une demande d'une personne, les effacements à leur terme, la gestion de l'équipe et le paiement du reste dû ; la CA3 et les charges d'une société suspendue s'arrêtent, comme le dit « Société et établissements » (décision de Claude, option recommandée).
~~~~

Nouveau :

~~~~text
  - Ni un impayé, ni une suspension, ni le nombre de factures choisi, ni le retrait d'une fonction, ni la place des documents déposés ne bloque jamais : la clôture de caisse et le ticket Z, l'e-reporting, la réception des factures, l'accusé de réception d'une rétractation, la consultation et le téléchargement de tout document, registre et journal, et de ce qu'un retrait laisse lisible (voir « Abonnements · forfait et fonctions », « Retirer une fonction n'efface rien »), l'export complet, le départ et son attestation, la réponse à une demande d'une personne, les effacements à leur terme, la gestion de l'équipe et le paiement du reste dû ; la CA3 et les charges d'une société suspendue s'arrêtent, comme le dit « Société et établissements » (décision de Claude, option recommandée).
~~~~

### 6. abonnements.md, ligne 97, en place

Raison : I8 : la place a son fichier ; « Stockage » reste avec les fonctions.

Ancien :

~~~~text
- Le forfait, les fonctions et leurs liens, le plafond, les options, les établissements, les comptes et les factures comptés, les alertes, l'ajout et le retrait d'une fonction, ce que cache un retrait, la place des fichiers déposés, les prix gardés et le paiement à l'année : voir « Abonnements · forfait et fonctions » (abonnements-formules.md), chaque règle se lisant dans un seul des deux fichiers (un fichier de règles reste sous 40 000 caractères, `CLAUDE.md`).
~~~~

Nouveau :

~~~~text
- Le forfait, les fonctions et leurs liens, le plafond, les options, les établissements, les comptes et les factures comptés, les alertes, l'ajout et le retrait d'une fonction, ce que cache un retrait, « Stockage », les prix gardés et le paiement à l'année : voir « Abonnements · forfait et fonctions » (abonnements-formules.md), chaque règle se lisant dans un seul des deux fichiers (un fichier de règles reste sous 40 000 caractères, `CLAUDE.md`) ; la place des documents déposés : voir « Place des documents déposés » (place-des-documents.md).
~~~~

### 7. isolation-et-lectures.md, ligne 79, en place

Raison : La vérification de chaque nuit et la somme de l'éditeur lisent hors de la portée courante.

Ancien :

~~~~text
  - Abonnements (tâche de facturation du mois, notifications du prestataire d'encaissement, relances et suspension pour impayé, page publique des abonnements, page « Abonnement » et factures de PILIQI) : voir `abonnements.md`, dont chaque lecture fait partie de celles-ci (décision de Claude).
~~~~

Nouveau :

~~~~text
  - Abonnements (tâche de facturation du mois, notifications du prestataire d'encaissement, relances et suspension pour impayé, page publique des abonnements, page « Abonnement » et factures de PILIQI, place des documents et sa vérification de chaque nuit) : voir `abonnements.md`, dont chaque lecture fait partie de celles-ci (décision de Claude).
~~~~

### 8. tableau-de-bord.md, ligne 59, en place

Raison : G1 : l'entrée de l'« À faire » renvoie aux alertes du fichier de la place.

Ancien :

~~~~text
  - Abonnement, dans l'« À faire » de l'espace de la société, jamais dans un établissement, pour le propriétaire et l'administrateur qui a accès à tous les établissements (voir « Abonnements ») (décision de Claude) : moyen de paiement à ajouter avant le 15, carte qui expire, mandat révoqué ou caduc, facture de PILIQI en retard, suspension annoncée, changement de prix annoncé et, après la résiliation, plateforme agréée à désigner ; y entrent aussi, chacune pour les seuls comptes que sa règle nomme, les entrées de « Abonnements · forfait et fonctions » (seuils des factures : « À 80 % du nombre de factures du mois » ; renouvellement de l'année : « Passer à l'année prend effet » ; compte de plus : « Un compte suspendu compte »), de « E-mails, journal d'audit, téléchargements, fichiers reçus » (place des fichiers : « Place des fichiers déposés ») et de « Cabinets d'expertise comptable » (« [Cabinet] attend votre lien » : « Sur la page de son invitation » ; demande de rattachement sans « Votre comptable » : « Une demande de rattachement reçue ») ; chaque entrée s'arrête quand son fait cesse, le bouton suivant la garde de son geste, que seul le propriétaire fait.
~~~~

Nouveau :

~~~~text
  - Abonnement, dans l'« À faire » de l'espace de la société, jamais dans un établissement, pour le propriétaire et l'administrateur qui a accès à tous les établissements (voir « Abonnements ») (décision de Claude) : moyen de paiement à ajouter avant le 15, carte qui expire, mandat révoqué ou caduc, facture de PILIQI en retard, suspension annoncée, changement de prix annoncé et, après la résiliation, plateforme agréée à désigner ; y entrent aussi, chacune pour les seuls comptes que sa règle nomme, les entrées de « Abonnements · forfait et fonctions » (seuils des factures : « À 80 % du nombre de factures du mois » ; renouvellement de l'année : « Passer à l'année prend effet » ; compte de plus : « Un compte suspendu compte »), de « Place des documents déposés » (seuils de la place : « Alertes de la place ») et de « Cabinets d'expertise comptable » (« [Cabinet] attend votre lien » : « Sur la page de son invitation » ; demande de rattachement sans « Votre comptable » : « Une demande de rattachement reçue ») ; chaque entrée s'arrête quand son fait cesse, le bouton suivant la garde de son geste, que seul le propriétaire fait.
~~~~

### 9. administration-de-l-editeur.md, ligne 69, en place

Raison : L'éditeur paie le stockage objet : il voit le total, jamais une société, et pas sous 10 sociétés (M3).

Ancien :

~~~~text
  - Aucune table du site ne les garde : la page des statistiques compte, pour les seuls jours affichés, les tickets, factures et avoirs des `totaux_ventes_jour` de tous les établissements, jamais un montant ni une ligne d'un vendeur, et les sociétés, cabinets, établissements (par territoire et par activité), comptes et fonctions prises sur l'index de leur état ou de leurs périodes ; un nombre inférieur à 10 s'affiche « moins de 10 » ; aucun nombre ne se montre ni ne se garde par société ; elle ne lit ni une table de documents ni une table de totaux par client, vendeur ou produit, et sa lecture s'inscrit au journal de l'éditeur.
~~~~

Nouveau :

~~~~text
  - Aucune table du site ne les garde : la page des statistiques compte, pour les seuls jours affichés, les tickets, factures et avoirs des `totaux_ventes_jour` de tous les établissements, jamais un montant ni une ligne d'un vendeur, et les sociétés, cabinets, établissements (par territoire et par activité), comptes et fonctions prises sur l'index de leur état ou de leurs périodes, et, par une fonction de la base, la place utilisée par toutes les sociétés, additionnée, montrée seulement à partir de 10 sociétés (« moins de 10 sociétés » sinon) ; un nombre inférieur à 10 s'affiche « moins de 10 » ; aucun nombre ne se montre ni ne se garde par société ; elle ne lit ni une table de documents ni une table de totaux par client, vendeur ou produit, et sa lecture s'inscrit au journal de l'éditeur.
~~~~

### 10. administration-de-l-editeur.md, ligne 97, en place

Raison : La fiche d'une société ne dit rien de son activité hors d'une ouverture.

Ancien :

~~~~text
- De l'abonnement d'une société, la fiche montre son forfait, ses fonctions prises avec leurs dates, son forfait propre s'il en a un, son paiement (chaque mois ou à l'année, jusqu'au …), ses établissements, ses comptes et son nombre de factures choisis, ses dates et son état, jamais le nombre de factures d'un mois ni un montant ; ses factures de PILIQI se lisent dans « Factures de PILIQI » de l'espace de l'éditeur (décision de Claude, option recommandée). Les factures et avoirs de PILIQI sont des pièces de l'éditeur ; ils se lisent dans « Factures de PILIQI », par tout opérateur, jamais par un compte limité à l'approbation (ci-dessus, « L'éditeur a toujours deux personnes »), avec leurs lignes, leurs montants et le nombre de factures au-delà qu'ils facturent ; c'est la seule donnée de l'activité d'une société que l'éditeur lit hors d'une ouverture (décision de Claude, option recommandée).
~~~~

Nouveau :

~~~~text
- De l'abonnement d'une société, la fiche montre son forfait, ses fonctions prises avec leurs dates, son forfait propre s'il en a un, son paiement (chaque mois ou à l'année, jusqu'au …), ses établissements, ses comptes et son nombre de factures choisis, ses dates et son état, jamais le nombre de factures d'un mois, la place utilisée par ses documents ni un montant ; ses factures de PILIQI se lisent dans « Factures de PILIQI » de l'espace de l'éditeur (décision de Claude, option recommandée). Les factures et avoirs de PILIQI sont des pièces de l'éditeur ; ils se lisent dans « Factures de PILIQI », par tout opérateur, jamais par un compte limité à l'approbation (ci-dessus, « L'éditeur a toujours deux personnes »), avec leurs lignes, leurs montants et le nombre de factures au-delà qu'ils facturent ; c'est la seule donnée de l'activité d'une société que l'éditeur lit hors d'une ouverture (décision de Claude, option recommandée).
~~~~

### 11. CLAUDE.md, ligne 68, en place

Raison : I8 : la place a son fichier.

Ancien :

~~~~text
| Abonnements, suite : le forfait et les neuf fonctions, leurs liens et leur plafond, cabinet à part, menus et contrôle des fonctions, options (établissements, comptes, factures en plus), factures comptées et alertes, place des fichiers déposés, ajout et retrait d'une fonction et leurs gardes, ce que cache un retrait, prix gardés, paiement à l'année, conditions générales | `abonnements-formules.md` |
~~~~

Nouveau :

~~~~text
| Abonnements, suite : le forfait et les neuf fonctions, leurs liens et leur plafond, cabinet à part, menus et contrôle des fonctions, options (établissements, comptes, factures en plus), factures comptées et alertes, « Stockage » (la place des documents déposés : `place-des-documents.md`), ajout et retrait d'une fonction et leurs gardes, ce que cache un retrait, prix gardés, paiement à l'année, conditions générales | `abonnements-formules.md` |
~~~~

### 12. CLAUDE.md, ligne 85, en place

Raison : I8 : le sommaire nomme le fichier de la place, sur la même ligne pour garder les numéros.

Ancien :

~~~~text
| E-mails, journal d'audit, téléchargement des documents par période, fichiers reçus | `emails-audit-fichiers.md` |
~~~~

Nouveau :

~~~~text
| E-mails, journal d'audit, téléchargement des documents par période, fichiers reçus ; et, à part, place des documents déposés : ce qui y compte, place comprise, contrôle à chaque dépôt, refus faute de place, alertes, page « Abonnement », tests | `emails-audit-fichiers.md` ; à part : `place-des-documents.md` |
~~~~

### 13. abonnements-formules.md, ligne 15, en place

Raison : I8 : la place a son fichier.

Ancien :

~~~~text
Décisions de l'éditeur sur le forfait, les fonctions, leurs liens et leur plafond, les options (établissements, comptes, factures en plus), le compte des factures, la place des fichiers déposés, l'ajout et le retrait d'une fonction et le paiement à l'année ; elles s'appliquent à tout le code et se lisent avec « Abonnements » (abonnements.md), qui garde l'abonnement et ses prix datés, les jours comptés, les factures de PILIQI et leur TVA, le paiement, l'impayé et la suspension, la résiliation, la réactivation, le changement de prix et les lectures permises ; chaque règle des abonnements se lit dans un seul des deux fichiers ; une nouvelle décision de ce thème s'écrit ici, courte et claire, à la place de celle qu'elle change (décision de Claude, option recommandée).
~~~~

Nouveau :

~~~~text
Décisions de l'éditeur sur le forfait, les fonctions, leurs liens et leur plafond, les options (établissements, comptes, factures en plus), le compte des factures, « Stockage » (la place des documents déposés : « Place des documents déposés », place-des-documents.md), l'ajout et le retrait d'une fonction et le paiement à l'année ; elles s'appliquent à tout le code et se lisent avec « Abonnements » (abonnements.md), qui garde l'abonnement et ses prix datés, les jours comptés, les factures de PILIQI et leur TVA, le paiement, l'impayé et la suspension, la résiliation, la réactivation, le changement de prix et les lectures permises ; chaque règle des abonnements se lit dans un seul des deux fichiers ; une nouvelle décision de ce thème s'écrit ici, courte et claire, à la place de celle qu'elle change (décision de Claude, option recommandée).
~~~~

### 14. abonnements-formules.md, ligne 20, en place

Raison : G1 : un seul nom, celui de l'éditeur : « documents déposés ».

Ancien :

~~~~text
- Dans le forfait : tout ce que la page des abonnements range « dans votre forfait » : vendre, relances, remise de fidélité, factures répétées, bons de commande et de livraison et logo compris ; devis, acomptes et chantiers ; encaisser, avec la caisse de chaque établissement et sa caisse sécurisée (registre, ticket Z, clôtures, attestation et e-reporting) ; acheter et stocker, avec le stock, les commandes aux fournisseurs, les quantités proposées depuis le stock bas, la marchandise reçue avant sa facture, l'inventaire et la casse ; facture électronique ; équipe et établissements ; votre activité ; garder, avec les documents par période (fichier prêt 7 jours, refait quand on veut), les documents faits par PILIQI sans limite et 1 Go de place pour les fichiers déposés (ci-dessous, « Stockage ») ; une fonction qu'aucune ligne ci-dessous ne range est dans le forfait ; les cumuls de la franchise en base, leurs alertes, la certification et les déclarations de dépassement, la liste des documents émis en franchise après la date de fin, le rythme de la CA3 et son alerte, le régime d'imposition des bénéfices d'une entreprise individuelle, les cumuls du plafond du régime micro et leurs alertes font partie des réglages fiscaux et sont dans le forfait : ils se lisent dans l'espace de la société par le propriétaire et l'administrateur qui peut modifier les réglages fiscaux, même sans la page « TVA » (relances, réglages fiscaux et régime micro : décision de Claude, option recommandée ; remise de fidélité, stock et 1 Go : décision de l'éditeur ; caisse dans le forfait : décision de l'éditeur). Le guichet unique (OSS) est dans le forfait (voir « Guichet unique OSS », « Guichet unique dans le forfait ») (décision de Claude, option recommandée).
~~~~

Nouveau :

~~~~text
- Dans le forfait : tout ce que la page des abonnements range « dans votre forfait » : vendre, relances, remise de fidélité, factures répétées, bons de commande et de livraison et logo compris ; devis, acomptes et chantiers ; encaisser, avec la caisse de chaque établissement et sa caisse sécurisée (registre, ticket Z, clôtures, attestation et e-reporting) ; acheter et stocker, avec le stock, les commandes aux fournisseurs, les quantités proposées depuis le stock bas, la marchandise reçue avant sa facture, l'inventaire et la casse ; facture électronique ; équipe et établissements ; votre activité ; garder, avec les documents par période (fichier prêt 7 jours, refait quand on veut), les documents faits par PILIQI sans limite et 1 Go de place pour les documents déposés (ci-dessous, « Stockage ») ; une fonction qu'aucune ligne ci-dessous ne range est dans le forfait ; les cumuls de la franchise en base, leurs alertes, la certification et les déclarations de dépassement, la liste des documents émis en franchise après la date de fin, le rythme de la CA3 et son alerte, le régime d'imposition des bénéfices d'une entreprise individuelle, les cumuls du plafond du régime micro et leurs alertes font partie des réglages fiscaux et sont dans le forfait : ils se lisent dans l'espace de la société par le propriétaire et l'administrateur qui peut modifier les réglages fiscaux, même sans la page « TVA » (relances, réglages fiscaux et régime micro : décision de Claude, option recommandée ; remise de fidélité, stock et 1 Go : décision de l'éditeur ; caisse dans le forfait : décision de l'éditeur). Le guichet unique (OSS) est dans le forfait (voir « Guichet unique OSS », « Guichet unique dans le forfait ») (décision de Claude, option recommandée).
~~~~

### 15. abonnements-formules.md, ligne 24, en place

Raison : G1 : un seul nom, celui de l'éditeur : « documents déposés ».

Ancien :

~~~~text
- « Chiffres clés » ajoute les chiffres clés, les graphiques et la marge brute, par établissement ou pour tous, comparés à l'année précédente ; « Trésorerie » ajoute la page « Trésorerie » (banque, espèces, factures à encaisser, échéances connues) et ses semaines à venir ; l'import des relevés de banque et ses propositions viennent avec « Trésorerie » ou « Comptabilité », le lettrage, le compte d'attente et l'affectation en écritures avec « Comptabilité » ; « Stockage » lève la limite de place des fichiers déposés (ci-dessous, « Stockage ») ; les fonctions nées de l'étude des logiciels se rangent ainsi : les semaines à venir dans « Trésorerie », les indemnités kilométriques dans « Charges », les quantités proposées depuis le stock bas, la remise de fidélité, les factures récurrentes, les variantes, le bon de commande, le logo, le bon de livraison et « Écrire à l'éditeur » dans le forfait, l'aide publique pour tous (décision de l'éditeur, précisée par Claude, option recommandée ; banque : décision de Claude, option recommandée).
~~~~

Nouveau :

~~~~text
- « Chiffres clés » ajoute les chiffres clés, les graphiques et la marge brute, par établissement ou pour tous, comparés à l'année précédente ; « Trésorerie » ajoute la page « Trésorerie » (banque, espèces, factures à encaisser, échéances connues) et ses semaines à venir ; l'import des relevés de banque et ses propositions viennent avec « Trésorerie » ou « Comptabilité », le lettrage, le compte d'attente et l'affectation en écritures avec « Comptabilité » ; « Stockage » lève la limite de place des documents déposés (ci-dessous, « Stockage ») ; les fonctions nées de l'étude des logiciels se rangent ainsi : les semaines à venir dans « Trésorerie », les indemnités kilométriques dans « Charges », les quantités proposées depuis le stock bas, la remise de fidélité, les factures récurrentes, les variantes, le bon de commande, le logo, le bon de livraison et « Écrire à l'éditeur » dans le forfait, l'aide publique pour tous (décision de l'éditeur, précisée par Claude, option recommandée ; banque : décision de Claude, option recommandée).
~~~~

### 16. abonnements-formules.md, ligne 53, en place

Raison : I9 : les conditions générales disent la place comprise et le refus, pour qu'ils soient opposables.

Ancien :

~~~~text
- Les conditions générales, acceptées avant la validation et avant tout paiement, disent dans leur partie « Abonnement » le forfait, chaque fonction et son prix HT, le plafond, les options, les factures au-delà, le devis au-delà de 500 factures par mois, la place des fichiers déposés, le paiement à l'année d'avance et non remboursé, la date d'effet de chaque ajout, retrait et résiliation ; tous les prix s'affichent hors taxes, PILIQI ne s'adressant qu'à des professionnels pour leur activité (C. civ., art. 1119 et 1127-1 ; C. com., L. 441-1 ; C. conso., article liminaire) (décision de l'éditeur, précisée par Claude, option recommandée).
~~~~

Nouveau :

~~~~text
- Les conditions générales, acceptées avant la validation et avant tout paiement, disent dans leur partie « Abonnement » le forfait, chaque fonction et son prix HT, le plafond, les options, les factures au-delà, le devis au-delà de 500 factures par mois, la place comprise des documents déposés, le refus d'un dépôt qui la dépasserait et que rien ne s'efface, le paiement à l'année d'avance et non remboursé, la date d'effet de chaque ajout, retrait et résiliation ; tous les prix s'affichent hors taxes, PILIQI ne s'adressant qu'à des professionnels pour leur activité (C. civ., art. 1119 et 1127-1 ; C. com., L. 441-1 ; C. conso., article liminaire) (décision de l'éditeur, précisée par Claude, option recommandée).
~~~~

### 17. abonnements-formules.md, ligne 55, en place

Raison : G1 : renvoi au fichier de la place et nom de la table.

Ancien :

~~~~text
- Fonctions prises et garde commune (chaque case dans une table de la base et garde commune : décision de l'éditeur ; le reste : décision de Claude, option recommandée) : les prix du forfait, des options et la place comprise vivent, datés, dans `tarifs_abonnement`, ceux des fonctions dans `tarifs_fonctions`, tables de l'éditeur ; chaque fonction prise par une société vit en périodes datées dans `fonctions_societe` (début, fin, prise pour elle-même ou ajoutée d'elle-même, qui l'ajoute, qui la retire, retrait à venir), son paiement et ses factures en plus dans `reglages_abonnement`, tables de la société (`BelongsToSociete`) et la place utilisée dans sa ligne de la société (voir « E-mails, journal d'audit, téléchargements, fichiers reçus », « Place des fichiers déposés ») ; avant la validation de la société, les choix se changent librement et aucune période ne commence ; une seule période est ouverte par fonction, figée sauf sa fin et son retrait à venir, jamais supprimée, ce que la base garantit, comme elle refuse une période d'une fonction grisée (ci-dessous, « Ce qui ne sert pas à une société ») ; tout le logiciel (menus, pages, boutons, gestes, tâches en file, limites des factures, des comptes, des établissements et de la place) décide d'après ces lignes en vigueur ce jour-là, lues dans la transaction de l'écriture, jamais d'après une liste ou un prix écrits dans le code, par une seule garde commune que chaque route, action et tâche appelle, avec un test par fonction prise et non prise ; un cabinet d'expertise comptable suit sa page dédiée.
~~~~

Nouveau :

~~~~text
- Fonctions prises et garde commune (chaque case dans une table de la base et garde commune : décision de l'éditeur ; le reste : décision de Claude, option recommandée) : les prix du forfait, des options et la place comprise vivent, datés, dans `tarifs_abonnement`, ceux des fonctions dans `tarifs_fonctions`, tables de l'éditeur ; chaque fonction prise par une société vit en périodes datées dans `fonctions_societe` (début, fin, prise pour elle-même ou ajoutée d'elle-même, qui l'ajoute, qui la retire, retrait à venir), son paiement et ses factures en plus dans `reglages_abonnement`, tables de la société (`BelongsToSociete`) et la place utilisée dans `place_documents` (voir « Place des documents déposés ») ; avant la validation de la société, les choix se changent librement et aucune période ne commence ; une seule période est ouverte par fonction, figée sauf sa fin et son retrait à venir, jamais supprimée, ce que la base garantit, comme elle refuse une période d'une fonction grisée (ci-dessous, « Ce qui ne sert pas à une société ») ; tout le logiciel (menus, pages, boutons, gestes, tâches en file, limites des factures, des comptes, des établissements et de la place) décide d'après ces lignes en vigueur ce jour-là, lues dans la transaction de l'écriture, jamais d'après une liste ou un prix écrits dans le code, par une seule garde commune que chaque route, action et tâche appelle, avec un test par fonction prise et non prise ; un cabinet d'expertise comptable suit sa page dédiée.
~~~~

### 18. abonnements-formules.md, ligne 56, en place

Raison : G1, G2, I6b, M1 : la ligne « Stockage » de la carte, réécrite : prix lu dans sa table, prise d'effet à la validation, règles communes des fonctions, renvoi au fichier de la place.

Ancien :

~~~~text
- Stockage (décision de l'éditeur, précisée par Claude, option recommandée) : le forfait comprend 1 Go de place pour les fichiers que la société dépose, et « Stockage », prise une fois pour toute la société, lève cette limite ; la place, ce qui y compte, son alerte et la place pleine suivent « E-mails, journal d'audit, téléchargements, fichiers reçus », « Place des fichiers déposés » ; tout fichier se garde dix ans, avec ou sans « Stockage », et retirer « Stockage » n'en efface aucun : au-delà de 1 Go, les dépôts suivants sont refusés comme à la place pleine.
~~~~

Nouveau :

~~~~text
- Stockage (place sans limite, une seule pour toute la société : décision de l'éditeur ; le reste : décision de Claude, option recommandée) : la fonction qui ôte la limite de la place des documents déposés (voir « Place des documents déposés ») : pièces en PDF ou en photo, dix fichiers au plus par pièce et par envoi, 10 Mo au plus par fichier, sans limite de place, gardées dix ans ; une seule pour toute la société, à son prix lu dans `tarifs_fonctions`, jamais écrit dans le code (5 € HT par mois à sa création) ; choisie aux premières étapes, elle prend effet à la validation de la société, la place comprise s'appliquant jusque-là ; ensuite, le propriétaire seul l'ajoute ou la retire, avec les dates d'effet, les gardes, la ligne de facture, la TVA et le plafond de toute fonction (ci-dessus, « Le propriétaire choisit aux premières étapes », « Changer les fonctions, les options » et « Plafond ») ; avec ou sans elle, la place utilisée se tient à jour à chaque dépôt ; la retirer n'efface aucun fichier, et au-delà de la place comprise les dépôts suivants se refusent (voir « Place des documents déposés », « Place au-delà de la place comprise »).
~~~~

### 19. emails-audit-fichiers.md, ligne 124, en place

Raison : G1, I8 : la règle de la place de la carte part dans son fichier ; ici, un renvoi.

Ancien :

~~~~text
- Place des fichiers déposés (1 Go et place comparée à chaque dépôt : décision de l'éditeur ; le reste : décision de Claude, option recommandée) : comptent dans la place d'une société « Entreprise » les seuls fichiers que ses comptes déposent comme pièce d'un achat, d'un avoir fournisseur, d'une charge ou d'une note de frais, document joint ou document d'une fiche de fournisseur, ou pièce jointe d'un échange avec son comptable, chacun pour sa taille reçue, jamais sa copie nettoyée ni son PDF ; ne comptent jamais les documents faits par PILIQI, les factures électroniques reçues, jamais bloquées, les fichiers que la loi fait garder (pièces du livre de police, de la vérification de la société et d'un chantier, attestation d'assurance), le logo, le fichier d'un import, les pièces d'une fiche de stock, la carte grise ni ce que dépose le comptable, ni aucun fichier que l'on télécharge depuis PILIQI (fichier d'une période, export, PDF) ; sans « Stockage », la place est de 1 Go (1 000 000 000 octets) pour toute la société ; à 80 %, l'« À faire » de l'espace de la société et un e-mail le disent au propriétaire, avec « Ajouter « Stockage » », et à l'administrateur qui a accès à tous les établissements, sans bouton ; un dépôt qui la dépasserait est refusé par le serveur, sans rien écrire : « Votre place de 1 Go est pleine : ajoutez « Stockage » pour déposer ce fichier. », le propriétaire y voyant « Ajouter cette fonction » ; l'achat se valide alors sans sa pièce, marqué « pièce du fournisseur manquante » (voir « Achats et stock »), et la charge reste à valider jusqu'à sa pièce (voir « Charges et TVA ») ; rien ne s'efface jamais pour faire de la place ; la place utilisée est une ligne de la société (`BelongsToSociete`), tenue avec comme sans « Stockage » : dans la transaction de chaque dépôt compté, sous le verrou de cette ligne, elle plus la taille du fichier se compare à la place comprise (`tarifs_abonnement`), puis le fichier s'enregistre et elle monte, avec son test du groupe `concurrence` ; elle ne baisse que dans la transaction d'un effacement de la liste fermée qui retire un fichier compté (voir « Conservation et effacements »), et le contrôle de chaque nuit la refait depuis les fichiers comptés, sous le même verrou (voir « Vitesse et tables de totaux ») ; un cabinet d'expertise comptable suit sa page dédiée.
~~~~

Nouveau :

~~~~text
- Place des documents déposés : ce qui compte dans la place de la société, la place comprise, son contrôle à chaque dépôt, le refus faute de place et ses messages, et les alertes suivent « Place des documents déposés » (place-des-documents.md) ; les limites de chaque fichier restent celles de ce fichier (ci-dessus, « Pièces jointes d'un échange entre le comptable et la société »).
~~~~

### 20. nouveau-piliqi.md, ligne 31, en place

Raison : G1 : un seul nom, celui de l'éditeur : « documents déposés ».

Ancien :

~~~~text
- Relevé des lots : avant « commence à créer le code », un relevé des lots (`cahier/5-plan-de-construction.md`, partie 4, refaite une fois) range chaque section de chaque fichier de règles dans un lot, retire L81 (API refusée), réécrit L82 (compte Stripe de la société, Stripe seul) et L83 (forfait, fonctions et plafond, options, factures comptées, place des fichiers déposés, paiement à l'année), et ajoute les lots qui manquent, au moins : tables de totaux et vérification de chaque nuit ; comptabilité générale de la société (journaux, écritures générées, clôture, comptes annuels, FEC) ; factures répétées et bon de livraison ; déclinaisons par modèle et remise de fidélité ; rapprochement des achats et de la banque ; commandes aux fournisseurs ; barème kilométrique et notes de frais ; pages d'aide et « Écrire à l'éditeur » ; compteurs des listes ; hébergement chez Scaleway et test de restauration trimestriel (sans page de l'état du service) ; passage sous faketime aux changements d'heure et d'année ; réservation non honorée ; éco-contribution et copie privée ; garantie légale de conformité sur le ticket ; devis signé hors de l'établissement et rétractation ; registre des métaux précieux et fiche individuelle de police ; procédures à l'écran de l'éditeur. Ensuite, chaque lot suit le fichier de sa partie dans le plan par partie et, à son début, y vérifie les lois en vigueur ; « le plan » de `CLAUDE.md` et de `organisation-du-travail.md` est ce plan par partie (décision de Claude).
~~~~

Nouveau :

~~~~text
- Relevé des lots : avant « commence à créer le code », un relevé des lots (`cahier/5-plan-de-construction.md`, partie 4, refaite une fois) range chaque section de chaque fichier de règles dans un lot, retire L81 (API refusée), réécrit L82 (compte Stripe de la société, Stripe seul) et L83 (forfait, fonctions et plafond, options, factures comptées, place des documents déposés, paiement à l'année), et ajoute les lots qui manquent, au moins : tables de totaux et vérification de chaque nuit ; comptabilité générale de la société (journaux, écritures générées, clôture, comptes annuels, FEC) ; factures répétées et bon de livraison ; déclinaisons par modèle et remise de fidélité ; rapprochement des achats et de la banque ; commandes aux fournisseurs ; barème kilométrique et notes de frais ; pages d'aide et « Écrire à l'éditeur » ; compteurs des listes ; hébergement chez Scaleway et test de restauration trimestriel (sans page de l'état du service) ; passage sous faketime aux changements d'heure et d'année ; réservation non honorée ; éco-contribution et copie privée ; garantie légale de conformité sur le ticket ; devis signé hors de l'établissement et rétractation ; registre des métaux précieux et fiche individuelle de police ; procédures à l'écran de l'éditeur. Ensuite, chaque lot suit le fichier de sa partie dans le plan par partie et, à son début, y vérifie les lois en vigueur ; « le plan » de `CLAUDE.md` et de `organisation-du-travail.md` est ce plan par partie (décision de Claude).
~~~~

### 21. tables-de-la-base.md, ligne 225, en place

Raison : Nomme la table de la place, décrite dans « Vitesse et tables de totaux ».

Ancien :

~~~~text
- Abonnement (chaque case dans une table : décision de l'éditeur ; le reste : décision de Claude, option recommandée) : le forfait, chaque fonction, chaque option et la place comprise sont des lignes de tables, jamais des valeurs écrites dans le code : `tarifs_abonnement` et `tarifs_fonctions`, tables de l'éditeur, datées, figées et sans suppression, que PILIQI lit seulement ; `reglages_abonnement` et `fonctions_societe`, tables de la société, et la place utilisée, table de la société, chacune avec ses clés composées, ses unicités, son refus des chevauchements, sa sécurité au niveau des lignes et ses tests ; leurs fiches s'écrivent au lot du plan qui les crée (voir « Abonnements · forfait et fonctions », « Fonctions prises et garde commune »).
~~~~

Nouveau :

~~~~text
- Abonnement (chaque case dans une table : décision de l'éditeur ; le reste : décision de Claude, option recommandée) : le forfait, chaque fonction, chaque option et la place comprise sont des lignes de tables, jamais des valeurs écrites dans le code : `tarifs_abonnement` et `tarifs_fonctions`, tables de l'éditeur, datées, figées et sans suppression, que PILIQI lit seulement ; `reglages_abonnement` et `fonctions_societe`, tables de la société, et `place_documents`, la place utilisée, table de la société (voir « Vitesse et tables de totaux », « `place_documents` (table de la société »), chacune avec ses clés composées, ses unicités, son refus des chevauchements, sa sécurité au niveau des lignes et ses tests ; leurs fiches s'écrivent au lot du plan qui les crée (voir « Abonnements · forfait et fonctions », « Fonctions prises et garde commune »).
~~~~

### 22. conservation-et-effacements.md, ligne 41, en place

Raison : G4 : le fichier accepté jamais joint s'efface avec sa ligne d'envoi et rend sa place.

Ancien :

~~~~text
      - un fichier reçu refusé, aussitôt, seule sa trace restant au journal d'audit, sans son contenu ; la ligne d'un envoi de fichier, accepté ou refusé, après 30 jours (décision de Claude) ;
~~~~

Nouveau :

~~~~text
      - un fichier reçu refusé, aussitôt, seule sa trace restant au journal d'audit, sans son contenu ; la ligne d'un envoi de fichier, accepté ou refusé, après 30 jours, avec le fichier accepté qui n'a rejoint aucune pièce, resté jusque-là dans le compartiment sans verrou (voir « Sécurité du code »), sa place rendue (voir « Place des documents déposés », « La place ne baisse que ») (décision de Claude ; fichier jamais joint : décision de Claude, option recommandée) ;
~~~~

### 23. place-des-documents.md, à la fin

Raison : Création du fichier de la place (I8) : en-tête, chemins, titre, présentation, et la règle d'entrée (place unique, 1 Go, mise à jour et comparaison à chaque dépôt, rien ne s'efface).

Nouveau :

~~~~text
---
paths:
  - "**/*{PlaceDocuments,Stockage,Piece,Fichier,Upload}*"
  - "**/*{PlaceDocuments,Stockage,Piece,Fichier,Upload}*/**"
---
# Place des documents déposés

Décisions de l'éditeur sur la place des documents que la société dépose : ce qui y compte, la place comprise, son contrôle à chaque dépôt, le refus faute de place et ses messages, les alertes, la page « Abonnement », la place à la fermeture, à la cession et au départ, le cabinet et les tests ; elles s'appliquent à tout le code et se lisent avec « E-mails, journal d'audit, téléchargements, fichiers reçus » (emails-audit-fichiers.md), qui garde les fichiers reçus, leurs limites et leurs contrôles, « Abonnements · forfait et fonctions » (abonnements-formules.md), qui garde « Stockage », son prix, son ajout et son retrait, et « Vitesse et tables de totaux », qui garde la table `place_documents` et sa vérification de chaque nuit ; une nouvelle décision de ce thème s'écrit ici, courte et claire, à la place de celle qu'elle change (décision de Claude, option recommandée).

## Décisions de l'éditeur

- Place des documents déposés (1 Go compris, place mise à jour à chaque dépôt et comparée à la place comprise : décision de l'éditeur ; le reste : décision de Claude, option recommandée) : une seule place pour toute la société et tous ses établissements, la somme des tailles des fichiers qui y comptent (ci-dessous, « Comptent, seuls ») ; le forfait en comprend 1 Go (ci-dessous, « Place comprise ») et « Stockage » en ôte la limite (voir « Abonnements · forfait et fonctions », « Stockage ») ; avec ou sans « Stockage », la place utilisée se met à jour à chaque dépôt qui compte, dans la transaction qui l'enregistre, et, sans « Stockage », elle s'y compare à la place comprise avant que rien ne s'enregistre (ci-dessous, « Le contrôle se fait ») ; un fichier que l'on télécharge depuis PILIQI (documents par période, export, PDF) ne compte jamais ; rien ne s'efface jamais pour faire de la place : tout fichier déposé se garde dix ans (voir « Conservation et effacements »).
~~~~

### 24. place-des-documents.md, à la fin

Raison : Liste fermée de ce qui compte (I1 : sans le fichier joint à une écriture ; G7a : sans l'avoir sur une charge ; I4a : les seuls fichiers rangés dans les tables de la société).

Nouveau :

~~~~text
  - Comptent, seuls, les fichiers que déposent les comptes de la société et qui se rangent dans ses tables : la pièce, les pages ajoutées et les documents joints d'un achat ou d'un avoir fournisseur, « Joindre la facture » compris ; la pièce d'une charge ou d'une note de frais ; les documents d'une fiche de fournisseur ; les dépôts et les pièces jointes que la société met elle-même dans les échanges qu'elle garde (dépôts, même à l'endroit d'une demande de son cabinet, réponses aux questions sur ses pièces, échanges avec l'expert-comptable déclaré) (décision de Claude, option recommandée).
~~~~

### 25. place-des-documents.md, à la fin

Raison : Ce qui ne compte jamais (G7b, I2, I3, I4, autoliquidation) : aucune obligation légale ni aucun flux jamais bloqué ne dépend de la place.

Nouveau :

~~~~text
  - Ne comptent jamais dans la place de la société, et ne s'y refusent donc jamais faute de place : les documents faits par PILIQI et leurs copies (PDF, copie nettoyée d'une photo, JPEG d'un HEIC, PDF des photos d'une facture papier ou d'un envoi « Une seule pièce », état d'un trajet) ; les factures électroniques reçues et les fichiers de la plateforme, même devenus la pièce d'une charge, et les factures de PILIQI ; la pièce d'un avoir sur une charge validée et la pièce lisible que joint « Corriger » (voir « Charges et TVA ») ; la pièce jointe à une charge déjà enregistrée avec l'autoliquidation, lue sur la charge enregistrée à la réception du fichier, jamais sur le formulaire ; ce que déposent chez leur client le cabinet lié et l'expert-comptable déclaré ; la pièce jointe que la société met dans un fil, un message, une demande ou une question du dossier de son cabinet, rangée chez le cabinet (ci-dessous, « Cabinet d'expertise comptable ») ; les fichiers prêts à télécharger (documents par période, exports, export complet du départ) ; les fichiers d'import et les relevés bancaires ; les pièces de la vérification de la société ; tout autre fichier reçu (livre de police, bon de rachat signé compris, même devenu la pièce de l'achat du rachat, contrat de dépôt, casse et don, assurance, chantiers, devis et rétractation, carte grise, logo, preuve d'exportation, pièce d'un réglage fiscal, fichier joint à une écriture, déclarations et accusés, paie, décisions des associés) (décision de Claude, option recommandée).
~~~~

### 26. place-des-documents.md, à la fin

Raison : Mesure : la taille de l'original, sur sa ligne ; s'il compte, d'après le geste et la charge enregistrée.

Nouveau :

~~~~text
  - Chaque fichier reçu porte sur sa ligne, dès sa réception et sans jamais changer, sa taille en octets (`bigint`), celle de l'original gardé octet pour octet, mesurée par le serveur, jamais lue dans ce qu'annonce le navigateur, et s'il compte, d'après le geste qui l'a reçu et, pour une charge, d'après la charge enregistrée, jamais d'après la table où il est rangé ; il compte une seule fois, à sa réception, sa reprise dans une charge, un achat ou une écriture ne comptant pas de nouveau ; retiré ou remplacé, il reste gardé dix ans et reste compté (décision de Claude, option recommandée).
~~~~

### 27. place-des-documents.md, à la fin

Raison : Contrôle sous verrou dans la transaction de l'envoi (G3a ordre des verrous, G3b refus validé et jeton, G4b compartiment sans verrou et objets orphelins).

Nouveau :

~~~~text
  - Le contrôle se fait dans la transaction qui enregistre l'envoi, avant les contrôles de ses fichiers : la ligne de la société dans `place_documents` (voir « Vitesse et tables de totaux », « `place_documents` (table de la société ») se verrouille en dernier, après la ou les lignes de tête du journal d'audit que le geste écrit, refus compris, dans le même ordre que tout geste qui change la place (effacement d'un fichier, fin de « Stockage », vérification de chaque nuit), puis la place utilisée plus la taille de tous les fichiers de l'envoi qui comptent se compare à la place comprise, « Stockage » et la place comprise lus en vigueur ce jour-là dans cette transaction ; sans « Stockage », si elle la dépasse, tout l'envoi se refuse : aucune ligne de fichier ne s'écrit, et la transaction se valide, jamais annulée par une exception, avec la seule ligne du journal d'audit du refus et le seuil de la place pleine, que note la fonction de la base ; le refus s'enregistre sous le jeton de l'envoi comme toute réponse (voir « Demandes répétées »), et l'écran qui le montre donne un jeton neuf : l'envoi refait, après l'ajout de « Stockage » ou un effacement, est une demande neuve ; sinon ses fichiers s'enregistrent en contrôle et leur taille s'ajoute, une place égale à la place comprise passant ; aucun verrou ne se tient pendant l'écriture dans le stockage objet ni pendant l'antivirus ; les objets d'un envoi s'écrivent dans le compartiment sans verrou, où ils restent tant que leur pièce n'est pas définitive (voir « Sécurité du code »), un envoi refusé effaçant aussitôt ses objets déjà écrits, et la tâche de chaque nuit effaçant, une société à la fois, un objet de ce compartiment sans ligne depuis plus d'un jour ; un envoi rejoué sous son jeton ne compte jamais deux fois (refus de tout l'envoi : décision de Claude, option recommandée).
~~~~

### 28. place-des-documents.md, à la fin

Raison : Seuls les effacements de la liste fermée rendent de la place (G4a fichier jamais joint, M2 doublon).

Nouveau :

~~~~text
  - La place ne baisse que dans la transaction qui efface un fichier compté : refusé par ses contrôles, comme doublon (même empreinte de l'original, voir « Achats et stock ») ou sans réponse de l'antivirus ; d'une charge supprimée avant sa validation ou d'un brouillon d'achat ou d'avoir supprimé ; accepté quand son document n'existe plus (supprimé pendant ses contrôles) ou jamais joint (formulaire abandonné), effacé avec sa ligne d'envoi au bout des 30 jours (voir « Conservation et effacements ») ; d'un exercice effacé au bout des dix ans ; ou au départ ; un fichier accepté qui rejoint sa pièce ne la change pas (décision de Claude, option recommandée).
~~~~

### 29. place-des-documents.md, à la fin

Raison : Messages du refus selon l'écran et le compte (G6, I3a, F3) : rien sur la place pour qui ne voit pas tous les établissements.

Nouveau :

~~~~text
  - Refus faute de place (décision de Claude, option recommandée) : le navigateur ne contrôle jamais la place et la page n'en porte aucun chiffre ; dans le panneau d'un établissement, sans aucun chiffre pour personne, le propriétaire et l'administrateur qui a accès à tous les établissements lisent seuls « Ces fichiers n'ont pas été enregistrés : la place des documents déposés de la société est pleine. Rien ne s'efface. », le propriétaire avec « Ajoutez « Stockage » dans l'espace de la société, page « Abonnement ». », sans bouton, l'administrateur avec « Seul le propriétaire change les fonctions et les options. », et tout autre compte lit seulement « Ces fichiers n'ont pas été enregistrés pour le moment. Rien ne s'efface. Demandez au propriétaire. », sans parler de la place ; dans l'espace de la société, le propriétaire et cet administrateur lisent le même message, avec en plus « Il reste [x] Mo ; cet envoi pèse [y] Mo. », la place restante écrite « 0 Mo » dès que la place utilisée atteint ou dépasse la place comprise, et la taille de l'envoi arrondie au dixième du dessus, le propriétaire avec le bouton « Ajouter « Stockage » », qui ouvre « Changer vos fonctions et vos options » sur elle, et tout autre compte le message sans la place ; pour un seul fichier, « Ce fichier n'a pas été enregistré : … ».
~~~~

### 30. place-des-documents.md, à la fin

Raison : Ce que devient l'achat ou la charge sans sa pièce (F1), et les pièces jamais refusées (G7).

Nouveau :

~~~~text
  - Quand sa pièce est refusée faute de place, un achat ou un avoir fournisseur se valide quand même, « pièce du fournisseur manquante » (voir « Achats et stock »), la TVA d'un achat « Facture à recevoir » attend sa facture, et une charge reste à valider, sans TVA déduite (voir « Charges et TVA »), jusqu'à ce que sa pièce soit déposée ; une charge enregistrée avec l'autoliquidation, l'avoir sur une charge validée et « Corriger » reçoivent toujours leur pièce (ci-dessus, « Ne comptent jamais ») ; une facture reçue par la plateforme, jamais refusée, sert de pièce (décision de Claude, option recommandée).
~~~~

### 31. place-des-documents.md, à la fin

Raison : 1 Go compris (décision de l'éditeur), valeur datée, en unités binaires comme les 10 Mo d'un fichier (G1), hausse si elle baisse (I6a), écriture des tailles (F2).

Nouveau :

~~~~text
- Place comprise (1 Go : décision de l'éditeur ; le reste : décision de Claude, option recommandée) : le forfait comprend 1 Go de place pour les documents déposés (ci-dessus, « Place des documents déposés »), une seule pour toute la société et tous ses établissements ; elle se lit dans la ligne datée des prix de l'abonnement en vigueur ce jour-là (`tarifs_abonnement.place_comprise_octets` ; voir « Abonnements · forfait et fonctions », « Fonctions prises et garde commune »), jamais écrite dans le code, une place comprise plus petite étant une hausse (voir « Abonnements », « Changement de prix ») ; 1 Go vaut 1 073 741 824 octets et 1 Mo 1 048 576 octets, comme les 10 Mo d'un fichier ; une taille de la place s'écrit en Mo sous 1 Go et en Go au-delà, à une décimale, arrondie au dixième du dessous, sauf la taille d'un envoi refusé, arrondie au dixième du dessus (ci-dessus, « Refus faute de place »), sans décimale quand elle est nulle (« 1 Go », « 614,4 Mo »).
~~~~

### 32. place-des-documents.md, à la fin

Raison : Seuils, destinataires, messages exacts (F3), réarmement et réévaluation à la fin de « Stockage » et après la nuit (I5).

Nouveau :

~~~~text
- Alertes de la place, sans « Stockage » (décision de Claude, option recommandée) : à 80 % de la place comprise (place utilisée × 10 ≥ place comprise × 8, en nombres entiers : 858 993 460 octets pour 1 Go) et au premier envoi refusé faute de place, une seule fois par seuil, l'« À faire » de l'espace de la société, la cloche, un bandeau de la page « Abonnement » et un e-mail le disent au propriétaire, avec « Ajouter « Stockage » », et à l'administrateur qui a accès à tous les établissements, sans bouton, avec « Seul le propriétaire change les fonctions et les options. », à eux seuls, sans nommer d'établissement : « Vos documents déposés occupent [819,2 Mo] sur [1 Go] compris. Au-delà, les nouveaux dépôts seront refusés ; rien ne s'efface. », puis « La place de vos documents déposés est pleine : un envoi a été refusé. Rien ne s'efface ; les documents faits par PILIQI et les factures électroniques reçues continuent sans limite. » ; un seuil se réarme quand la place repasse sous 80 % ou quand « Stockage » est ajouté ; à la fin de « Stockage » et après une correction de la nuit, chaque seuil se réévalue aussitôt sur la place utilisée, dans la même transaction : celui de 80 % part s'il est atteint, celui de la place pleine part, avec son message de fin de « Stockage » (ci-dessous, « Place au-delà de la place comprise »), si la place utilisée atteint la place comprise ; l'entrée de l'« À faire » s'arrête quand son fait cesse.
~~~~

### 33. place-des-documents.md, à la fin

Raison : Où se lit la place : la page « Abonnement » seule (M4 : zéro et ce qui ne compte pas).

Nouveau :

~~~~text
- Page « Abonnement », section « Place des documents déposés » (décision de Claude, option recommandée) : une barre et « [614,4 Mo] utilisés sur [1 Go] compris », ou, avec « Stockage », « [1,4 Go] utilisés · sans limite avec « Stockage » », sans barre, chaque taille écrite comme le dit « Place comprise » (ci-dessus), « 0 Mo » à zéro et « moins de 0,1 Mo » au-dessus ; la barre change de couleur à 80 % et pleine ; dessous, « Ne comptent pas : les documents faits par PILIQI, les factures électroniques reçues et les fichiers que la loi demande, comme le livre de police. » ; elle lit la seule ligne de sa société dans `place_documents`, la place comprise en vigueur et « Stockage » ; aucun écran d'un établissement ne montre la place, ni chiffre, ni barre, ni alerte, seulement le refus d'un envoi (ci-dessus, « Refus faute de place ») ; chaque écran attend son image acceptée (voir « Écrans »).
~~~~

### 34. place-des-documents.md, à la fin

Raison : Retrait au-dessus de la place comprise : rien d'effacé, dépôts refusés, confirmation dès 80 % (I5).

Nouveau :

~~~~text
- Place au-delà de la place comprise après le retrait de « Stockage » (décision de Claude, option recommandée) : le retrait n'efface rien, et dès la fin de « Stockage » chaque envoi qui compte se refuse tant que la place utilisée plus l'envoi dépasse la place comprise ; les documents se gardant dix ans, elle ne baisse que par les effacements de la liste fermée (voir « Conservation et effacements ») et, en pratique, les dépôts restent refusés ; la confirmation du retrait le dit dès que la place utilisée atteint 80 % de la place comprise, à la place comprise ou au-delà : « Vos documents déposés occupent [1,4 Go] pour [1 Go] compris. Sans « Stockage », rien ne s'efface, mais aucun nouveau document ne se déposera à partir du JJ/MM/AAAA : vos documents se gardent dix ans, et la place utilisée ne redescendra presque jamais sous [1 Go]. », et entre 80 % et la place comprise : « Vos documents déposés occupent [900 Mo] sur le [1 Go] compris. Sans « Stockage », les nouveaux dépôts seront refusés dès que la place sera pleine ; rien ne s'efface. » ; à la fin de « Stockage », l'alerte de la place pleine part aussitôt, avec « « Stockage » a pris fin : vos documents déposés occupent [1,4 Go] pour [1 Go] compris ; les nouveaux dépôts sont refusés. Rien ne s'efface. ».
~~~~

### 35. place-des-documents.md, à la fin

Raison : Suspension, résiliation, fermeture, cession et départ (G5b : la ligne n'est jamais supprimée).

Nouveau :

~~~~text
- La place suit la société (décision de Claude, option recommandée) : les fichiers d'un établissement fermé, cédé ou passé à la cession restent à la société et restent comptés, rien ne passant à l'acquéreur ; une société suspendue ou résiliée, en lecture seule, ne dépose plus rien et reçoit toujours ses factures électroniques ; le retrait d'une fonction n'efface jamais rien (voir « Abonnements · forfait et fonctions », « Retirer une fonction n'efface rien ») ; « Effacer maintenant » remet la place à zéro sans supprimer sa ligne, gardée comme celle de la société (voir « Données personnelles », « Départ ») ; avec « Garder jusqu'aux délais légaux », chaque effacement à son terme la baisse.
~~~~

### 36. place-des-documents.md, à la fin

Raison : Le cabinet : ce qu'il dépose chez son client ne compte jamais (I3b), les pièces jointes de ses fils comptent chez lui (I4).

Nouveau :

~~~~text
- Cabinet d'expertise comptable, dont l'abonnement est à part (décision de Claude, option recommandée) : sa place se compte de même, sur sa ligne de `place_documents`, avec les fichiers rangés dans ses tables : ses propres pièces, les pièces jointes de ses échanges, celles que ses clients y mettent comprises, et les fichiers que son équipe dépose dans ses dossiers ; tant que son abonnement ne fixe pas sa place comprise, aucun de ses envois ne se refuse faute de place et aucune alerte ne part, sa page d'abonnement disant « [x] utilisés », sans barre ; ce que son équipe dépose chez un client se range chez le client et ne compte dans aucune place (ci-dessus, « Ne comptent jamais »).
~~~~

### 37. place-des-documents.md, à la fin

Raison : Tests de chaque cas, protocole de rigueur n° 3 (avec les tests manquants de la relecture).

Nouveau :

~~~~text
- Tests de la place des documents (décision de Claude, option recommandée) : un envoi permis et un refusé de chaque sorte qui compte, et un envoi de chaque sorte qui ne compte jamais, accepté à place pleine (facture électronique reçue, import en charge, livre de police et bon de rachat, assurance, avoir sur une charge validée, pièce de « Corriger », pièce d'une charge enregistrée avec l'autoliquidation, dépôt du cabinet lié et de l'expert-comptable déclaré chez un client, sans un mot sur la place) ; les copies (JPEG d'un HEIC, photo nettoyée, PDF « Une seule pièce ») jamais comptées, seul l'original comptant, à la taille mesurée par le serveur, jamais celle qu'annonce le navigateur ; place après l'envoi à la place comprise moins un octet, égale et plus un octet ; un envoi de dix fichiers qui dépasse, refusé en entier, sans ligne de fichier ni objet gardé, avec sa ligne d'audit et son seuil gardés ; deux envois simultanés de deux établissements qui ne tiennent pas ensemble, un seul accepté, un dépôt pendant la vérification de la nuit et un dépôt en même temps qu'un effacement, sans interblocage ni écart, un fichier accepté pendant la vérification de la nuit compté une seule fois (groupe `concurrence`) ; un fichier refusé par ses contrôles, comme doublon ou sans réponse qui rend sa place, un fichier accepté qui ne la change pas, un fichier retiré qui reste compté, une charge ou un brouillon supprimé qui la rend, un document supprimé pendant le contrôle de son fichier et un formulaire abandonné, place rendue au bout des 30 jours, objet effacé et aucun écart la nuit, un exercice effacé au bout des dix ans qui la baisse ; un objet du compartiment sans verrou resté sans ligne, effacé par la tâche de la nuit, une société à la fois ; un jeton rejoué qui ne compte pas deux fois, et l'envoi refait sous un jeton neuf après l'ajout de « Stockage », accepté ; « Stockage » ajouté (envoi au-delà accepté le jour même), retiré au-dessus de la place comprise (envoi refusé dès sa fin, rien d'effacé), retiré en paiement à l'année (fin à la fin de l'année payée), retrait annulé, choisi avant la validation (place comprise jusqu'à la validation) ; chaque seuil une seule fois, réarmé sous 80 %, réévalué à la fin de « Stockage » entre 80 % et 100 % et au-delà, et après une correction de la nuit ; chaque message selon l'écran et le compte : dans un établissement, le propriétaire, l'administrateur qui a accès à tous les établissements et le vendeur chacun son texte, aucun chiffre pour personne, aucun mot sur la place pour le vendeur, les chiffres dans l'espace de la société pour le propriétaire et cet administrateur seuls ; un fichier effacé sur une place déjà à zéro qui s'efface quand même ; un refus dans l'espace de la société après le retrait de « Stockage » au-delà de la place comprise, qui dit « Il reste 0 Mo », jamais un nombre négatif, et un envoi refusé qui dépasse de peu la place restante, sa taille écrite au dixième du dessus et toujours plus grande que la place restante écrite (« Il reste 5 Mo ; cet envoi pèse 5,1 Mo. ») ; les messages du retrait et de la fin de « Stockage » à la place comprise exactement, à 1,05 Go et au-delà, qui disent « pour [1 Go] compris » ; la place d'une société jamais lue ni changée depuis une autre ou par l'uuid d'une autre, la fonction de la base ne rendant que oui ou non dans un établissement, la lecture de `place_documents` refusée dans le contexte d'un établissement, `app:verifier-isolation` sur `place_documents` ; la ligne née avec la société, gardée à zéro quand la société est effacée et sautée par la nuit ; un établissement fermé ou cédé dont les fichiers restent dans la somme de la nuit ; la pièce jointe d'un client dans un fil du cabinet, jamais comptée chez le client, comptée dans la place du cabinet ; la vérification de chaque nuit qui corrige un écart sous verrou ; la somme de l'éditeur cachée sous 10 sociétés ; en navigateur, chaque geste : envoi refusé et son message, « Ajouter « Stockage » », la barre, la confirmation du retrait et son annulation, l'alerte de l'« À faire ».
~~~~

### 38. vitesse-et-tables-de-totaux.md, à la fin

Raison : La table de la place, ses trois fonctions, son verrou, sa lecture et sa vérification de chaque nuit (G3c, G4c, G5a, I5, I7).

Nouveau :

~~~~text
  - `place_documents` (table de la société, `BelongsToSociete`, une ligne par société, sans établissement ; voir « Place des documents déposés ») (décision de Claude, option recommandée) : la place utilisée en octets (`bigint`, jamais négative, par une contrainte de contrôle) et l'état de ses deux alertes ; unicité (societe_id), que `app:verifier-isolation` contrôle ; la ligne naît dans la fonction qui crée la société et n'est jamais supprimée, une ligne absente étant une erreur, jamais un zéro ; à l'effacement de la société, elle passe à zéro avec ses alertes, et la vérification de chaque nuit saute une société effacée ; sa politique de lecture du rôle de PILIQI exige un contexte sans établissement actif dont les établissements lisibles sont tous ceux de la société (page « Abonnement », vérification de chaque nuit), toute autre lecture passant par ses fonctions ; trois fonctions de la base, `SECURITY DEFINER`, la tiennent, « Stockage » pris ou non : l'une ajoute un envoi, rend oui ou non et note elle-même, sous le même verrou, le seuil qu'il franchit (80 % ou premier refus) ; l'autre retire un fichier effacé sans jamais bloquer l'effacement, une place qui passerait sous zéro s'arrêtant à zéro, l'écart écrit aux journaux du système et repris la nuit ; la troisième réévalue les seuils, appelée par la tâche qui applique la fin de « Stockage » et par la vérification de chaque nuit ; l'alerte d'un seuil noté part après la transaction, dans le contexte de la société ; chacune verrouille en dernier, après la ligne de tête du journal d'audit que le geste écrit, s'il en écrit, la ligne de la société du contexte (`FOR UPDATE`) et lève une erreur si elle ne touche aucune ligne, avec les politiques du rôle des migrations qu'elle demande (voir « Tables de la base ») ; chaque nuit, une société à la fois, sous le même verrou, la vérification, dans un contexte dont les établissements lisibles sont tous ceux de la société, ouverts, fermés ou cédés, compare la place à la somme, lue après le verrou en une seule requête, donc sur un seul instantané, des tailles des fichiers qui comptent (fichiers joints à leur pièce, retirés ou remplacés compris, et fichiers d'un envoi en contrôle ou accepté pas encore joint, jamais la ligne d'envoi d'un fichier déjà joint), sur un index partiel de chaque table de fichiers, corrige l'écart et l'écrit aux journaux du système ; pendant 30 jours, la page « Abonnement » dit « La place utilisée a été recomptée cette nuit depuis vos fichiers : un écart de [taille] a été corrigé. Vos fichiers n'ont pas changé. » ; une correction au-dessus de la place comprise n'efface rien.
~~~~

### 39. abonnements.md, à la fin

Raison : Lectures de la place hors de la portée courante, explicites et limitées (I3d, M3).

Nouveau :

~~~~text
- La place des documents (voir « Place des documents déposés ») : dans le panneau d'un établissement, et pour tout compte qui ne voit pas tous les établissements, la fonction de la base qui ajoute un envoi ne rend que oui ou non, jamais la place utilisée ni la place comprise ; la page « Abonnement » lit la seule ligne de sa société ; la vérification de chaque nuit lit la liste des sociétés par la fonction qui liste ce qu'une tâche traite, puis travaille une société à la fois, dans son contexte ; les statistiques de l'éditeur n'en lisent, par une fonction de la base, qu'une somme de toutes les sociétés, montrée à partir de 10 sociétés (voir « Administration de l'éditeur ») (décision de Claude, option recommandée).
~~~~

### 40. conservation-et-effacements.md, à la fin

Raison : La conservation de dix ans prime sur la place.

Nouveau :

~~~~text
- Place des documents (décision de Claude, option recommandée) : ni une place pleine, ni le retrait de « Stockage », ni le retrait d'une fonction n'effacent un fichier ; la place ne baisse que par les effacements de la liste fermée ci-dessus, et aucun écran ne propose d'effacer un document pour faire de la place (voir « Place des documents déposés », « La place ne baisse que »).
~~~~

## Version de rechange : sur les règles du dépôt, sans la carte : chaque objet

### 0. vitesse-et-tables-de-totaux.md, ligne 18, en place

Raison : La place utilisée est une table de totaux de la société : elle entre dans la liste fermée des exceptions.

Ancien :

~~~~text
  - Chaque table de totaux est une table d'établissement (`BelongsToEtablissement`, clés composées), sauf `totaux_temps_jour`, table du cabinet (`BelongsToSociete`, ci-dessous, « `totaux_temps_jour` (table du cabinet »), `lignes_a_lettrer`, table de la société, ou du cabinet pour un dossier (ci-dessous, « `lignes_a_lettrer` (table de la société »), et le compte des factures par jour, table de l'établissement, ou de la société (`BelongsToSociete`) pour une facture reçue « À attribuer » (`abonnements-formules.md`, « Le compte s'écrit dans la transaction ») ; la vue de la société n'additionne que les établissements où la personne voit tous les documents (décision de Claude, option recommandée ; compte des factures : décision de l'éditeur).
~~~~

Nouveau :

~~~~text
  - Chaque table de totaux est une table d'établissement (`BelongsToEtablissement`, clés composées), sauf `totaux_temps_jour`, table du cabinet (`BelongsToSociete`, ci-dessous, « `totaux_temps_jour` (table du cabinet »), `lignes_a_lettrer`, table de la société, ou du cabinet pour un dossier (ci-dessous, « `lignes_a_lettrer` (table de la société »), `place_documents`, table de la société (`BelongsToSociete`, ci-dessous, « `place_documents` (table de la société »), et le compte des factures par jour, table de l'établissement, ou de la société (`BelongsToSociete`) pour une facture reçue « À attribuer » (`abonnements-formules.md`, « Le compte s'écrit dans la transaction ») ; la vue de la société n'additionne que les établissements où la personne voit tous les documents (décision de Claude, option recommandée ; compte des factures : décision de l'éditeur).
~~~~

### 1. vitesse-et-tables-de-totaux.md, ligne 61, en place

Raison : Sinon la ligne dirait qu'aucune table de totaux ne touche les pièces.

Ancien :

~~~~text
  - Pièces et fournisseurs (décision de Claude) : aucune table de totaux, et aucune liste ni aucun compteur ne lit un fichier ;
~~~~

Nouveau :

~~~~text
  - Pièces et fournisseurs (décision de Claude) : aucune table de totaux, hors `place_documents`, tenue à chaque dépôt (ci-dessous, « `place_documents` (table de la société »), et aucune liste ni aucun compteur ne lit un fichier ;
~~~~

### 2. vitesse-et-tables-de-totaux.md, ligne 89, en place

Raison : La page « Abonnement » lit la place ; un établissement ne la lit jamais.

Ancien :

~~~~text
  - Abonnements (décision de Claude ; voir « Abonnements ») : aucune table de totaux, hors le compte des factures (ci-dessus, « Chaque table de totaux est une table ») ; chaque lecture filtre par la société, et aucun écran d'un établissement ne lit l'abonnement ;
~~~~

Nouveau :

~~~~text
  - Abonnements (décision de Claude ; voir « Abonnements ») : aucune table de totaux, hors le compte des factures (ci-dessus, « Chaque table de totaux est une table ») et `place_documents` (ci-dessous, « `place_documents` (table de la société ») ; chaque lecture filtre par la société, et aucun écran d'un établissement ne lit l'abonnement ni la place utilisée ;
~~~~

### 3. vitesse-et-tables-de-totaux.md, ligne 96, en place

Raison : Les statistiques de l'éditeur lisent la somme de la place (M3 : cachée sous 10 sociétés).

Ancien :

~~~~text
  - Espace de l'éditeur (décision de Claude ; voir « Administration de l'éditeur ») : aucune table de totaux ; une société se cherche par SIREN, SIRET ou identifiant sur leur unicité, par dénomination sur un index trigramme (`pg_trgm`), par l'adresse de connexion du propriétaire sur un index de sa forme en minuscules ; files, procédures, gestes, ouvertures et journaux sur des index partiels de leur état et de leur date ; les statistiques additionnent, pour les seuls jours affichés, les nombres de `totaux_ventes_jour` sur un index (jour) qui les couvre, et comptent sociétés, établissements et comptes sur l'index de leur état.
~~~~

Nouveau :

~~~~text
  - Espace de l'éditeur (décision de Claude ; voir « Administration de l'éditeur ») : aucune table de totaux ; une société se cherche par SIREN, SIRET ou identifiant sur leur unicité, par dénomination sur un index trigramme (`pg_trgm`), par l'adresse de connexion du propriétaire sur un index de sa forme en minuscules ; files, procédures, gestes, ouvertures et journaux sur des index partiels de leur état et de leur date ; les statistiques additionnent, pour les seuls jours affichés, les nombres de `totaux_ventes_jour` sur un index (jour) qui les couvre, et comptent sociétés, établissements et comptes sur l'index de leur état ; la place de toutes les sociétés s'additionne sur `place_documents`, par une fonction de la base, montrée seulement à partir de 10 sociétés.
~~~~

### 4. abonnements.md, ligne 37, en place

Raison : G6 : seule exception à « aucun écran d'un établissement ne montre l'abonnement », sans chiffre ni bouton.

Ancien :

~~~~text
    - aucun autre compte n'en voit la page ni le menu (« Cette page n'est pas ouverte à votre compte. ») ; aucun écran d'un établissement ne montre l'abonnement, une facture de PILIQI ni le moyen de paiement, seulement le bandeau de la lecture seule, sans montant ni nom d'un autre établissement ;
~~~~

Nouveau :

~~~~text
    - aucun autre compte n'en voit la page ni le menu (« Cette page n'est pas ouverte à votre compte. ») ; aucun écran d'un établissement ne montre l'abonnement, une facture de PILIQI ni le moyen de paiement, seulement le bandeau de la lecture seule, sans montant ni nom d'un autre établissement, et, au propriétaire et à l'administrateur qui a accès à tous les établissements, le refus d'un dépôt faute de place, sans chiffre ni bouton (voir « Place des documents déposés », « Refus faute de place ») ;
~~~~

### 5. abonnements.md, ligne 45, en place

Raison : G2 : « Stockage », option sans la carte, a sa ligne de facture.

Ancien :

~~~~text
  - Une ligne par prix : la formule, avec chaque établissement compris du mois nommé, avec ses jours ; chaque établissement en plus (nom et code figés, du … au …, « n jours sur N ») ; les comptes en plus ; les factures en plus ; les factures au-delà ; chaque ligne porte sa quantité et son prix unitaire HT ; un mois incomplet : prix × jours comptés ÷ jours du mois, arrondi une fois au centime ; à l'année, chaque ligne : prix d'un mois × 12, puis la remise « Paiement à l'année, 15 % » chiffrée ; la facture est faite une seule fois, ligne par ligne, et jamais recalculée ; son PDF garde son empreinte SHA-256 (CGI, ann. II, art. 242 nonies A, I, 8° et 9° ; C. com., L. 441-9, I) (décision de Claude, option recommandée).
~~~~

Nouveau :

~~~~text
  - Une ligne par prix : la formule, avec chaque établissement compris du mois nommé, avec ses jours ; chaque établissement en plus (nom et code figés, du … au …, « n jours sur N ») ; les comptes en plus ; « Stockage » ; les factures en plus ; les factures au-delà ; chaque ligne porte sa quantité et son prix unitaire HT ; un mois incomplet : prix × jours comptés ÷ jours du mois, arrondi une fois au centime ; à l'année, chaque ligne : prix d'un mois × 12, puis la remise « Paiement à l'année, 15 % » chiffrée ; la facture est faite une seule fois, ligne par ligne, et jamais recalculée ; son PDF garde son empreinte SHA-256 (CGI, ann. II, art. 242 nonies A, I, 8° et 9° ; C. com., L. 441-9, I) (décision de Claude, option recommandée).
~~~~

### 6. abonnements.md, ligne 51, en place

Raison : G2 : la ligne de « Stockage » prend le territoire du siège.

Ancien :

~~~~text
  - TVA : la ligne de chaque établissement en plus prend le territoire de cet établissement, lu sur sa fiche à la fin de la période facturée, l'établissement étant celui auquel le service est fourni ; la formule, les comptes en plus, les factures en plus et au-delà et la ligne « Espace du cabinet » prennent le territoire du siège : 20 % en métropole et en Corse ; 8,5 % en Guadeloupe, en Martinique et à La Réunion, due par l'éditeur ; aucune TVA en Guyane, à Mayotte, à Saint-Martin, à Saint-Barthélemy et à Saint-Pierre-et-Miquelon, avec la mention de la « prestation à un professionnel établi dans un territoire tiers » de « Documents de vente » (CGI, art. 259, 1°, 294, 1, et 296, 1°, b) (décision de Claude, option recommandée).
~~~~

Nouveau :

~~~~text
  - TVA : la ligne de chaque établissement en plus prend le territoire de cet établissement, lu sur sa fiche à la fin de la période facturée, l'établissement étant celui auquel le service est fourni ; la formule, les comptes en plus, « Stockage », les factures en plus et au-delà et la ligne « Espace du cabinet » prennent le territoire du siège : 20 % en métropole et en Corse ; 8,5 % en Guadeloupe, en Martinique et à La Réunion, due par l'éditeur ; aucune TVA en Guyane, à Mayotte, à Saint-Martin, à Saint-Barthélemy et à Saint-Pierre-et-Miquelon, avec la mention de la « prestation à un professionnel établi dans un territoire tiers » de « Documents de vente » (CGI, art. 259, 1°, 294, 1, et 296, 1°, b) (décision de Claude, option recommandée).
~~~~

### 7. abonnements.md, ligne 74, en place

Raison : La place pleine ne refuse que les dépôts qui comptent ; tout le reste de la liste continue.

Ancien :

~~~~text
  - Ni un impayé, ni une suspension, ni le nombre de factures choisi, ni une baisse de formule ne bloque jamais : la clôture de caisse et le ticket Z, l'e-reporting, la réception des factures, l'accusé de réception d'une rétractation, la consultation et le téléchargement de tout document, registre et journal, et de ce qu'une baisse laisse lisible (voir « Abonnements · formules », « Baisser n'efface rien »), l'export complet, le départ et son attestation, la réponse à une demande d'une personne, les effacements à leur terme, la gestion de l'équipe et le paiement du reste dû ; la CA3 et les charges d'une société suspendue s'arrêtent, comme le dit « Société et établissements » (décision de Claude, option recommandée).
~~~~

Nouveau :

~~~~text
  - Ni un impayé, ni une suspension, ni le nombre de factures choisi, ni une baisse de formule, ni une place des documents déposés pleine ne bloque jamais : la clôture de caisse et le ticket Z, l'e-reporting, la réception des factures, l'accusé de réception d'une rétractation, la consultation et le téléchargement de tout document, registre et journal, et de ce qu'une baisse laisse lisible (voir « Abonnements · formules », « Baisser n'efface rien »), l'export complet, le départ et son attestation, la réponse à une demande d'une personne, les effacements à leur terme, la gestion de l'équipe et le paiement du reste dû ; la CA3 et les charges d'une société suspendue s'arrêtent, comme le dit « Société et établissements » (décision de Claude, option recommandée).
~~~~

### 8. isolation-et-lectures.md, ligne 79, en place

Raison : La vérification de chaque nuit et la somme de l'éditeur lisent hors de la portée courante.

Ancien :

~~~~text
  - Abonnements (tâche de facturation du mois, notifications du prestataire d'encaissement, relances et suspension pour impayé, page publique des abonnements, page « Abonnement » et factures de PILIQI) : voir `abonnements.md`, dont chaque lecture fait partie de celles-ci (décision de Claude).
~~~~

Nouveau :

~~~~text
  - Abonnements (tâche de facturation du mois, notifications du prestataire d'encaissement, relances et suspension pour impayé, page publique des abonnements, page « Abonnement » et factures de PILIQI, place des documents et sa vérification de chaque nuit) : voir `abonnements.md`, dont chaque lecture fait partie de celles-ci (décision de Claude).
~~~~

### 9. tableau-de-bord.md, ligne 59, en place

Raison : Les alertes de la place entrent dans l'« À faire » de l'abonnement, liste fermée.

Ancien :

~~~~text
  - Abonnement, dans l'« À faire » de l'espace de la société, jamais dans un établissement, pour le propriétaire et l'administrateur qui a accès à tous les établissements (voir « Abonnements ») (décision de Claude) : moyen de paiement à ajouter avant le 15, carte qui expire, mandat révoqué ou caduc, facture de PILIQI en retard, suspension annoncée, changement de prix annoncé et, après la résiliation, plateforme agréée à désigner ; y entrent aussi, chacune pour les seuls comptes que sa règle nomme, les entrées de « Abonnements · formules » (seuils des factures : « À 80 % du nombre de factures du mois » ; renouvellement de l'année : « Passer à l'année prend effet » ; compte de plus : « Les comptes de membre d'un établissement cédé ») et de « Cabinets d'expertise comptable » (« [Cabinet] attend votre lien » : « Sur la page de son invitation » ; demande de rattachement hors de la Complète : « Une demande de rattachement reçue ») ; chaque entrée s'arrête quand son fait cesse, le bouton suivant la garde de son geste, que seul le propriétaire fait.
~~~~

Nouveau :

~~~~text
  - Abonnement, dans l'« À faire » de l'espace de la société, jamais dans un établissement, pour le propriétaire et l'administrateur qui a accès à tous les établissements (voir « Abonnements ») (décision de Claude) : moyen de paiement à ajouter avant le 15, carte qui expire, mandat révoqué ou caduc, facture de PILIQI en retard, suspension annoncée, changement de prix annoncé et, après la résiliation, plateforme agréée à désigner ; y entrent aussi, chacune pour les seuls comptes que sa règle nomme, les entrées de « Abonnements · formules » (seuils des factures : « À 80 % du nombre de factures du mois » ; renouvellement de l'année : « Passer à l'année prend effet » ; compte de plus : « Les comptes de membre d'un établissement cédé »), de « Place des documents déposés » (seuils de la place : « Alertes de la place ») et de « Cabinets d'expertise comptable » (« [Cabinet] attend votre lien » : « Sur la page de son invitation » ; demande de rattachement hors de la Complète : « Une demande de rattachement reçue ») ; chaque entrée s'arrête quand son fait cesse, le bouton suivant la garde de son geste, que seul le propriétaire fait.
~~~~

### 10. administration-de-l-editeur.md, ligne 69, en place

Raison : L'éditeur paie le stockage objet : il voit le total, jamais une société, et pas sous 10 sociétés (M3).

Ancien :

~~~~text
  - Aucune table du site ne les garde : la page des statistiques compte, pour les seuls jours affichés, les tickets, factures et avoirs des `totaux_ventes_jour` de tous les établissements, jamais un montant ni une ligne d'un vendeur, et les sociétés, cabinets, établissements (par territoire et par activité) et comptes sur l'index de leur état ; un nombre inférieur à 10 s'affiche « moins de 10 » ; aucun nombre ne se montre ni ne se garde par société ; elle ne lit ni une table de documents ni une table de totaux par client, vendeur ou produit, et sa lecture s'inscrit au journal de l'éditeur.
~~~~

Nouveau :

~~~~text
  - Aucune table du site ne les garde : la page des statistiques compte, pour les seuls jours affichés, les tickets, factures et avoirs des `totaux_ventes_jour` de tous les établissements, jamais un montant ni une ligne d'un vendeur, et les sociétés, cabinets, établissements (par territoire et par activité) et comptes sur l'index de leur état, et, par une fonction de la base, la place utilisée par toutes les sociétés, additionnée, montrée seulement à partir de 10 sociétés (« moins de 10 sociétés » sinon) ; un nombre inférieur à 10 s'affiche « moins de 10 » ; aucun nombre ne se montre ni ne se garde par société ; elle ne lit ni une table de documents ni une table de totaux par client, vendeur ou produit, et sa lecture s'inscrit au journal de l'éditeur.
~~~~

### 11. administration-de-l-editeur.md, ligne 97, en place

Raison : La fiche d'une société ne dit rien de son activité hors d'une ouverture.

Ancien :

~~~~text
- De l'abonnement d'une société, la fiche montre sa formule, son paiement (chaque mois ou à l'année, jusqu'au …), ses établissements, ses comptes et son nombre de factures choisis, ses dates et son état, jamais le nombre de factures d'un mois ni un montant ; ses factures de PILIQI se lisent dans « Factures de PILIQI » de l'espace de l'éditeur (décision de Claude, option recommandée). Les factures et avoirs de PILIQI sont des pièces de l'éditeur ; ils se lisent dans « Factures de PILIQI », par tout opérateur, jamais par un compte limité à l'approbation (ci-dessus, « L'éditeur a toujours deux personnes »), avec leurs lignes, leurs montants et le nombre de factures au-delà qu'ils facturent ; c'est la seule donnée de l'activité d'une société que l'éditeur lit hors d'une ouverture (décision de Claude, option recommandée).
~~~~

Nouveau :

~~~~text
- De l'abonnement d'une société, la fiche montre sa formule, son paiement (chaque mois ou à l'année, jusqu'au …), ses établissements, ses comptes et son nombre de factures choisis, ses dates et son état, jamais le nombre de factures d'un mois, la place utilisée par ses documents ni un montant ; ses factures de PILIQI se lisent dans « Factures de PILIQI » de l'espace de l'éditeur (décision de Claude, option recommandée). Les factures et avoirs de PILIQI sont des pièces de l'éditeur ; ils se lisent dans « Factures de PILIQI », par tout opérateur, jamais par un compte limité à l'approbation (ci-dessus, « L'éditeur a toujours deux personnes »), avec leurs lignes, leurs montants et le nombre de factures au-delà qu'ils facturent ; c'est la seule donnée de l'activité d'une société que l'éditeur lit hors d'une ouverture (décision de Claude, option recommandée).
~~~~

### 12. CLAUDE.md, ligne 85, en place

Raison : I8 : le sommaire nomme le fichier de la place, sur la même ligne pour garder les numéros.

Ancien :

~~~~text
| E-mails, journal d'audit, téléchargement des documents par période, fichiers reçus | `emails-audit-fichiers.md` |
~~~~

Nouveau :

~~~~text
| E-mails, journal d'audit, téléchargement des documents par période, fichiers reçus ; et, à part, place des documents déposés : ce qui y compte, place comprise, contrôle à chaque dépôt, refus faute de place, alertes, page « Abonnement », tests | `emails-audit-fichiers.md` ; à part : `place-des-documents.md` |
~~~~

### 13. abonnements-formules.md, ligne 33, en place

Raison : G2 : sans la carte, « Stockage » est une option, au même prix dans chaque formule.

Ancien :

~~~~text
- Options, au même prix dans chaque formule : chaque établissement ouvert en plus de celui compris, 20 € HT par mois ; chaque compte en plus des comptes compris, 5 € HT par mois ; les factures en plus, par 10, de 30 à 480 par mois, 0,20 € HT chacune, un nombre tapé entre deux dizaines montant à la dizaine du dessus : le nombre choisi s'ajoute aux 20 comprises, et le nombre de factures du mois est 20 plus ce nombre (30 en plus font 50 factures par mois et coûtent 6,00 € HT ; 480 en plus font 500 factures et coûtent 96,00 € HT) ; chaque facture au-delà du nombre de factures du mois, 20 sans l'option, 0,30 € HT, comptée à la fin du mois (à l'année, au-delà du nombre de l'année : ci-dessous, « Paiement chaque mois ou à l'année ») ; au-delà de 480 factures en plus par mois (plus de 500 factures par mois) : sur devis, un nombre tapé au-dessus de 480 ouvrant « Demander un devis » (décision de l'éditeur, précisée par Claude, option recommandée).
~~~~

Nouveau :

~~~~text
- Options, au même prix dans chaque formule : chaque établissement ouvert en plus de celui compris, 20 € HT par mois ; chaque compte en plus des comptes compris, 5 € HT par mois ; « Stockage », 5 € HT par mois, pour toute la société (ci-dessous, « Stockage ») ; les factures en plus, par 10, de 30 à 480 par mois, 0,20 € HT chacune, un nombre tapé entre deux dizaines montant à la dizaine du dessus : le nombre choisi s'ajoute aux 20 comprises, et le nombre de factures du mois est 20 plus ce nombre (30 en plus font 50 factures par mois et coûtent 6,00 € HT ; 480 en plus font 500 factures et coûtent 96,00 € HT) ; chaque facture au-delà du nombre de factures du mois, 20 sans l'option, 0,30 € HT, comptée à la fin du mois (à l'année, au-delà du nombre de l'année : ci-dessous, « Paiement chaque mois ou à l'année ») ; au-delà de 480 factures en plus par mois (plus de 500 factures par mois) : sur devis, un nombre tapé au-dessus de 480 ouvrant « Demander un devis » (décision de l'éditeur, précisée par Claude, option recommandée).
~~~~

### 14. abonnements-formules.md, ligne 53, en place

Raison : I9 : les conditions générales disent la place comprise et le refus, pour qu'ils soient opposables.

Ancien :

~~~~text
- Les conditions générales, acceptées avant la validation et avant tout paiement, disent dans leur partie « Abonnement » les formules et leurs prix HT, le forfait, les factures au-delà, le paiement à l'année d'avance et non remboursé, la date d'effet de chaque hausse, baisse et résiliation ; tous les prix s'affichent hors taxes, PILIQI ne s'adressant qu'à des professionnels pour leur activité (C. civ., art. 1119 et 1127-1 ; C. com., L. 441-1 ; C. conso., article liminaire) (décision de l'éditeur, précisée par Claude, option recommandée).
~~~~

Nouveau :

~~~~text
- Les conditions générales, acceptées avant la validation et avant tout paiement, disent dans leur partie « Abonnement » les formules et leurs prix HT, le forfait, les factures au-delà, l'option « Stockage » et son prix HT, la place comprise des documents déposés, le refus d'un dépôt qui la dépasserait et que rien ne s'efface, le paiement à l'année d'avance et non remboursé, la date d'effet de chaque hausse, baisse et résiliation ; tous les prix s'affichent hors taxes, PILIQI ne s'adressant qu'à des professionnels pour leur activité (C. civ., art. 1119 et 1127-1 ; C. com., L. 441-1 ; C. conso., article liminaire) (décision de l'éditeur, précisée par Claude, option recommandée).
~~~~

### 15. conservation-et-effacements.md, ligne 41, en place

Raison : G4 : le fichier accepté jamais joint s'efface avec sa ligne d'envoi et rend sa place.

Ancien :

~~~~text
      - un fichier reçu refusé, aussitôt, seule sa trace restant au journal d'audit, sans son contenu ; la ligne d'un envoi de fichier, accepté ou refusé, après 30 jours (décision de Claude) ;
~~~~

Nouveau :

~~~~text
      - un fichier reçu refusé, aussitôt, seule sa trace restant au journal d'audit, sans son contenu ; la ligne d'un envoi de fichier, accepté ou refusé, après 30 jours, avec le fichier accepté qui n'a rejoint aucune pièce, resté jusque-là dans le compartiment sans verrou (voir « Sécurité du code »), sa place rendue (voir « Place des documents déposés », « La place ne baisse que ») (décision de Claude ; fichier jamais joint : décision de Claude, option recommandée) ;
~~~~

### 16. place-des-documents.md, à la fin

Raison : Création du fichier de la place (I8) : en-tête, chemins, titre, présentation, et la règle d'entrée (place unique, 1 Go, mise à jour et comparaison à chaque dépôt, rien ne s'efface).

Nouveau :

~~~~text
---
paths:
  - "**/*{PlaceDocuments,Stockage,Piece,Fichier,Upload}*"
  - "**/*{PlaceDocuments,Stockage,Piece,Fichier,Upload}*/**"
---
# Place des documents déposés

Décisions de l'éditeur sur la place des documents que la société dépose : ce qui y compte, la place comprise, son contrôle à chaque dépôt, le refus faute de place et ses messages, les alertes, la page « Abonnement », la place à la fermeture, à la cession et au départ, le cabinet et les tests ; elles s'appliquent à tout le code et se lisent avec « E-mails, journal d'audit, téléchargements, fichiers reçus » (emails-audit-fichiers.md), qui garde les fichiers reçus, leurs limites et leurs contrôles, « Abonnements · formules » (abonnements-formules.md), qui garde « Stockage », son prix, son ajout et son retrait, et « Vitesse et tables de totaux », qui garde la table `place_documents` et sa vérification de chaque nuit ; une nouvelle décision de ce thème s'écrit ici, courte et claire, à la place de celle qu'elle change (décision de Claude, option recommandée).

## Décisions de l'éditeur

- Place des documents déposés (1 Go compris, place mise à jour à chaque dépôt et comparée à la place comprise : décision de l'éditeur ; le reste : décision de Claude, option recommandée) : une seule place pour toute la société et tous ses établissements, la somme des tailles des fichiers qui y comptent (ci-dessous, « Comptent, seuls ») ; chaque formule en comprend 1 Go (ci-dessous, « Place comprise ») et « Stockage » en ôte la limite (voir « Abonnements · formules », « Stockage ») ; avec ou sans « Stockage », la place utilisée se met à jour à chaque dépôt qui compte, dans la transaction qui l'enregistre, et, sans « Stockage », elle s'y compare à la place comprise avant que rien ne s'enregistre (ci-dessous, « Le contrôle se fait ») ; un fichier que l'on télécharge depuis PILIQI (documents par période, export, PDF) ne compte jamais ; rien ne s'efface jamais pour faire de la place : tout fichier déposé se garde dix ans (voir « Conservation et effacements »).
~~~~

### 17. place-des-documents.md, à la fin

Raison : Liste fermée de ce qui compte (I1 : sans le fichier joint à une écriture ; G7a : sans l'avoir sur une charge ; I4a : les seuls fichiers rangés dans les tables de la société).

Nouveau :

~~~~text
  - Comptent, seuls, les fichiers que déposent les comptes de la société et qui se rangent dans ses tables : la pièce, les pages ajoutées et les documents joints d'un achat ou d'un avoir fournisseur, « Joindre la facture » compris ; la pièce d'une charge ou d'une note de frais ; les documents d'une fiche de fournisseur ; les dépôts et les pièces jointes que la société met elle-même dans les échanges qu'elle garde (dépôts, même à l'endroit d'une demande de son cabinet, réponses aux questions sur ses pièces, échanges avec l'expert-comptable déclaré) (décision de Claude, option recommandée).
~~~~

### 18. place-des-documents.md, à la fin

Raison : Ce qui ne compte jamais (G7b, I2, I3, I4, autoliquidation) : aucune obligation légale ni aucun flux jamais bloqué ne dépend de la place.

Nouveau :

~~~~text
  - Ne comptent jamais dans la place de la société, et ne s'y refusent donc jamais faute de place : les documents faits par PILIQI et leurs copies (PDF, copie nettoyée d'une photo, JPEG d'un HEIC, PDF des photos d'une facture papier ou d'un envoi « Une seule pièce », état d'un trajet) ; les factures électroniques reçues et les fichiers de la plateforme, même devenus la pièce d'une charge, et les factures de PILIQI ; la pièce d'un avoir sur une charge validée et la pièce lisible que joint « Corriger » (voir « Charges et TVA ») ; la pièce jointe à une charge déjà enregistrée avec l'autoliquidation, lue sur la charge enregistrée à la réception du fichier, jamais sur le formulaire ; ce que déposent chez leur client le cabinet lié et l'expert-comptable déclaré ; la pièce jointe que la société met dans un fil, un message, une demande ou une question du dossier de son cabinet, rangée chez le cabinet (ci-dessous, « Cabinet d'expertise comptable ») ; les fichiers prêts à télécharger (documents par période, exports, export complet du départ) ; les fichiers d'import et les relevés bancaires ; les pièces de la vérification de la société ; tout autre fichier reçu (livre de police, bon de rachat signé compris, même devenu la pièce de l'achat du rachat, contrat de dépôt, casse et don, assurance, chantiers, devis et rétractation, carte grise, logo, preuve d'exportation, pièce d'un réglage fiscal, fichier joint à une écriture, déclarations et accusés, paie, décisions des associés) (décision de Claude, option recommandée).
~~~~

### 19. place-des-documents.md, à la fin

Raison : Mesure : la taille de l'original, sur sa ligne ; s'il compte, d'après le geste et la charge enregistrée.

Nouveau :

~~~~text
  - Chaque fichier reçu porte sur sa ligne, dès sa réception et sans jamais changer, sa taille en octets (`bigint`), celle de l'original gardé octet pour octet, mesurée par le serveur, jamais lue dans ce qu'annonce le navigateur, et s'il compte, d'après le geste qui l'a reçu et, pour une charge, d'après la charge enregistrée, jamais d'après la table où il est rangé ; il compte une seule fois, à sa réception, sa reprise dans une charge, un achat ou une écriture ne comptant pas de nouveau ; retiré ou remplacé, il reste gardé dix ans et reste compté (décision de Claude, option recommandée).
~~~~

### 20. place-des-documents.md, à la fin

Raison : Contrôle sous verrou dans la transaction de l'envoi (G3a ordre des verrous, G3b refus validé et jeton, G4b compartiment sans verrou et objets orphelins).

Nouveau :

~~~~text
  - Le contrôle se fait dans la transaction qui enregistre l'envoi, avant les contrôles de ses fichiers : la ligne de la société dans `place_documents` (voir « Vitesse et tables de totaux », « `place_documents` (table de la société ») se verrouille en dernier, après la ou les lignes de tête du journal d'audit que le geste écrit, refus compris, dans le même ordre que tout geste qui change la place (effacement d'un fichier, fin de « Stockage », vérification de chaque nuit), puis la place utilisée plus la taille de tous les fichiers de l'envoi qui comptent se compare à la place comprise, « Stockage » et la place comprise lus en vigueur ce jour-là dans cette transaction ; sans « Stockage », si elle la dépasse, tout l'envoi se refuse : aucune ligne de fichier ne s'écrit, et la transaction se valide, jamais annulée par une exception, avec la seule ligne du journal d'audit du refus et le seuil de la place pleine, que note la fonction de la base ; le refus s'enregistre sous le jeton de l'envoi comme toute réponse (voir « Demandes répétées »), et l'écran qui le montre donne un jeton neuf : l'envoi refait, après l'ajout de « Stockage » ou un effacement, est une demande neuve ; sinon ses fichiers s'enregistrent en contrôle et leur taille s'ajoute, une place égale à la place comprise passant ; aucun verrou ne se tient pendant l'écriture dans le stockage objet ni pendant l'antivirus ; les objets d'un envoi s'écrivent dans le compartiment sans verrou, où ils restent tant que leur pièce n'est pas définitive (voir « Sécurité du code »), un envoi refusé effaçant aussitôt ses objets déjà écrits, et la tâche de chaque nuit effaçant, une société à la fois, un objet de ce compartiment sans ligne depuis plus d'un jour ; un envoi rejoué sous son jeton ne compte jamais deux fois (refus de tout l'envoi : décision de Claude, option recommandée).
~~~~

### 21. place-des-documents.md, à la fin

Raison : Seuls les effacements de la liste fermée rendent de la place (G4a fichier jamais joint, M2 doublon).

Nouveau :

~~~~text
  - La place ne baisse que dans la transaction qui efface un fichier compté : refusé par ses contrôles, comme doublon (même empreinte de l'original, voir « Achats et stock ») ou sans réponse de l'antivirus ; d'une charge supprimée avant sa validation ou d'un brouillon d'achat ou d'avoir supprimé ; accepté quand son document n'existe plus (supprimé pendant ses contrôles) ou jamais joint (formulaire abandonné), effacé avec sa ligne d'envoi au bout des 30 jours (voir « Conservation et effacements ») ; d'un exercice effacé au bout des dix ans ; ou au départ ; un fichier accepté qui rejoint sa pièce ne la change pas (décision de Claude, option recommandée).
~~~~

### 22. place-des-documents.md, à la fin

Raison : Messages du refus selon l'écran et le compte (G6, I3a, F3) : rien sur la place pour qui ne voit pas tous les établissements.

Nouveau :

~~~~text
  - Refus faute de place (décision de Claude, option recommandée) : le navigateur ne contrôle jamais la place et la page n'en porte aucun chiffre ; dans le panneau d'un établissement, sans aucun chiffre pour personne, le propriétaire et l'administrateur qui a accès à tous les établissements lisent seuls « Ces fichiers n'ont pas été enregistrés : la place des documents déposés de la société est pleine. Rien ne s'efface. », le propriétaire avec « Ajoutez « Stockage » dans l'espace de la société, page « Abonnement ». », sans bouton, l'administrateur avec « Seul le propriétaire change la formule et les options. », et tout autre compte lit seulement « Ces fichiers n'ont pas été enregistrés pour le moment. Rien ne s'efface. Demandez au propriétaire. », sans parler de la place ; dans l'espace de la société, le propriétaire et cet administrateur lisent le même message, avec en plus « Il reste [x] Mo ; cet envoi pèse [y] Mo. », la place restante écrite « 0 Mo » dès que la place utilisée atteint ou dépasse la place comprise, et la taille de l'envoi arrondie au dixième du dessus, le propriétaire avec le bouton « Ajouter « Stockage » », qui ouvre « Changer votre formule et vos options » sur elle, et tout autre compte le message sans la place ; pour un seul fichier, « Ce fichier n'a pas été enregistré : … ».
~~~~

### 23. place-des-documents.md, à la fin

Raison : Ce que devient l'achat ou la charge sans sa pièce (F1), et les pièces jamais refusées (G7).

Nouveau :

~~~~text
  - Quand sa pièce est refusée faute de place, un achat ou un avoir fournisseur se valide quand même, « pièce du fournisseur manquante » (voir « Achats et stock »), la TVA d'un achat « Facture à recevoir » attend sa facture, et une charge reste à valider, sans TVA déduite (voir « Charges et TVA »), jusqu'à ce que sa pièce soit déposée ; une charge enregistrée avec l'autoliquidation, l'avoir sur une charge validée et « Corriger » reçoivent toujours leur pièce (ci-dessus, « Ne comptent jamais ») ; une facture reçue par la plateforme, jamais refusée, sert de pièce (décision de Claude, option recommandée).
~~~~

### 24. place-des-documents.md, à la fin

Raison : 1 Go compris (décision de l'éditeur), valeur datée, en unités binaires comme les 10 Mo d'un fichier (G1), hausse si elle baisse (I6a), écriture des tailles (F2).

Nouveau :

~~~~text
- Place comprise (1 Go : décision de l'éditeur ; le reste : décision de Claude, option recommandée) : chaque formule comprend 1 Go de place pour les documents déposés (ci-dessus, « Place des documents déposés »), une seule pour toute la société et tous ses établissements ; elle se lit dans la formule datée en vigueur ce jour-là, qui la porte (`place_comprise_octets`, 1 Go dans chaque formule ; voir « Abonnements », « Formule »), jamais écrite dans le code, une place comprise plus petite étant une hausse (voir « Abonnements », « Changement de prix ») ; 1 Go vaut 1 073 741 824 octets et 1 Mo 1 048 576 octets, comme les 10 Mo d'un fichier ; une taille de la place s'écrit en Mo sous 1 Go et en Go au-delà, à une décimale, arrondie au dixième du dessous, sauf la taille d'un envoi refusé, arrondie au dixième du dessus (ci-dessus, « Refus faute de place »), sans décimale quand elle est nulle (« 1 Go », « 614,4 Mo »).
~~~~

### 25. place-des-documents.md, à la fin

Raison : Seuils, destinataires, messages exacts (F3), réarmement et réévaluation à la fin de « Stockage » et après la nuit (I5).

Nouveau :

~~~~text
- Alertes de la place, sans « Stockage » (décision de Claude, option recommandée) : à 80 % de la place comprise (place utilisée × 10 ≥ place comprise × 8, en nombres entiers : 858 993 460 octets pour 1 Go) et au premier envoi refusé faute de place, une seule fois par seuil, l'« À faire » de l'espace de la société, la cloche, un bandeau de la page « Abonnement » et un e-mail le disent au propriétaire, avec « Ajouter « Stockage » », et à l'administrateur qui a accès à tous les établissements, sans bouton, avec « Seul le propriétaire change la formule et les options. », à eux seuls, sans nommer d'établissement : « Vos documents déposés occupent [819,2 Mo] sur [1 Go] compris. Au-delà, les nouveaux dépôts seront refusés ; rien ne s'efface. », puis « La place de vos documents déposés est pleine : un envoi a été refusé. Rien ne s'efface ; les documents faits par PILIQI et les factures électroniques reçues continuent sans limite. » ; un seuil se réarme quand la place repasse sous 80 % ou quand « Stockage » est ajouté ; à la fin de « Stockage » et après une correction de la nuit, chaque seuil se réévalue aussitôt sur la place utilisée, dans la même transaction : celui de 80 % part s'il est atteint, celui de la place pleine part, avec son message de fin de « Stockage » (ci-dessous, « Place au-delà de la place comprise »), si la place utilisée atteint la place comprise ; l'entrée de l'« À faire » s'arrête quand son fait cesse.
~~~~

### 26. place-des-documents.md, à la fin

Raison : Où se lit la place : la page « Abonnement » seule (M4 : zéro et ce qui ne compte pas).

Nouveau :

~~~~text
- Page « Abonnement », section « Place des documents déposés » (décision de Claude, option recommandée) : une barre et « [614,4 Mo] utilisés sur [1 Go] compris », ou, avec « Stockage », « [1,4 Go] utilisés · sans limite avec « Stockage » », sans barre, chaque taille écrite comme le dit « Place comprise » (ci-dessus), « 0 Mo » à zéro et « moins de 0,1 Mo » au-dessus ; la barre change de couleur à 80 % et pleine ; dessous, « Ne comptent pas : les documents faits par PILIQI, les factures électroniques reçues et les fichiers que la loi demande, comme le livre de police. » ; elle lit la seule ligne de sa société dans `place_documents`, la place comprise en vigueur et « Stockage » ; aucun écran d'un établissement ne montre la place, ni chiffre, ni barre, ni alerte, seulement le refus d'un envoi (ci-dessus, « Refus faute de place ») ; chaque écran attend son image acceptée (voir « Écrans »).
~~~~

### 27. place-des-documents.md, à la fin

Raison : Retrait au-dessus de la place comprise : rien d'effacé, dépôts refusés, confirmation dès 80 % (I5).

Nouveau :

~~~~text
- Place au-delà de la place comprise après le retrait de « Stockage » (décision de Claude, option recommandée) : le retrait n'efface rien, et dès la fin de « Stockage » chaque envoi qui compte se refuse tant que la place utilisée plus l'envoi dépasse la place comprise ; les documents se gardant dix ans, elle ne baisse que par les effacements de la liste fermée (voir « Conservation et effacements ») et, en pratique, les dépôts restent refusés ; la confirmation du retrait le dit dès que la place utilisée atteint 80 % de la place comprise, à la place comprise ou au-delà : « Vos documents déposés occupent [1,4 Go] pour [1 Go] compris. Sans « Stockage », rien ne s'efface, mais aucun nouveau document ne se déposera à partir du JJ/MM/AAAA : vos documents se gardent dix ans, et la place utilisée ne redescendra presque jamais sous [1 Go]. », et entre 80 % et la place comprise : « Vos documents déposés occupent [900 Mo] sur le [1 Go] compris. Sans « Stockage », les nouveaux dépôts seront refusés dès que la place sera pleine ; rien ne s'efface. » ; à la fin de « Stockage », l'alerte de la place pleine part aussitôt, avec « « Stockage » a pris fin : vos documents déposés occupent [1,4 Go] pour [1 Go] compris ; les nouveaux dépôts sont refusés. Rien ne s'efface. ».
~~~~

### 28. place-des-documents.md, à la fin

Raison : Suspension, résiliation, fermeture, cession et départ (G5b : la ligne n'est jamais supprimée).

Nouveau :

~~~~text
- La place suit la société (décision de Claude, option recommandée) : les fichiers d'un établissement fermé, cédé ou passé à la cession restent à la société et restent comptés, rien ne passant à l'acquéreur ; une société suspendue ou résiliée, en lecture seule, ne dépose plus rien et reçoit toujours ses factures électroniques ; une baisse de formule ou le retrait de « Stockage » n'efface jamais rien (voir « Abonnements · formules », « Baisser n'efface rien ») ; « Effacer maintenant » remet la place à zéro sans supprimer sa ligne, gardée comme celle de la société (voir « Données personnelles », « Départ ») ; avec « Garder jusqu'aux délais légaux », chaque effacement à son terme la baisse.
~~~~

### 29. place-des-documents.md, à la fin

Raison : Le cabinet : ce qu'il dépose chez son client ne compte jamais (I3b), les pièces jointes de ses fils comptent chez lui (I4).

Nouveau :

~~~~text
- Cabinet d'expertise comptable (décision de Claude, option recommandée) : sa place se compte de même, sur sa ligne de `place_documents`, avec les fichiers rangés dans ses tables : ses propres pièces, les pièces jointes de ses échanges, celles que ses clients y mettent comprises, et les fichiers que son équipe dépose dans ses dossiers ; sa formule lui donne la place comprise et l'option « Stockage » comme à toute société, mais la pièce jointe qu'un client met dans un fil, un message, une demande ou une question du dossier ne se refuse jamais faute de place, même place pleine, et compte ; ce que son équipe dépose chez un client se range chez le client et ne compte dans aucune place (ci-dessus, « Ne comptent jamais »).
~~~~

### 30. place-des-documents.md, à la fin

Raison : Tests de chaque cas, protocole de rigueur n° 3 (avec les tests manquants de la relecture).

Nouveau :

~~~~text
- Tests de la place des documents (décision de Claude, option recommandée) : un envoi permis et un refusé de chaque sorte qui compte, et un envoi de chaque sorte qui ne compte jamais, accepté à place pleine (facture électronique reçue, import en charge, livre de police et bon de rachat, assurance, avoir sur une charge validée, pièce de « Corriger », pièce d'une charge enregistrée avec l'autoliquidation, dépôt du cabinet lié et de l'expert-comptable déclaré chez un client, sans un mot sur la place) ; les copies (JPEG d'un HEIC, photo nettoyée, PDF « Une seule pièce ») jamais comptées, seul l'original comptant, à la taille mesurée par le serveur, jamais celle qu'annonce le navigateur ; place après l'envoi à la place comprise moins un octet, égale et plus un octet ; un envoi de dix fichiers qui dépasse, refusé en entier, sans ligne de fichier ni objet gardé, avec sa ligne d'audit et son seuil gardés ; deux envois simultanés de deux établissements qui ne tiennent pas ensemble, un seul accepté, un dépôt pendant la vérification de la nuit et un dépôt en même temps qu'un effacement, sans interblocage ni écart, un fichier accepté pendant la vérification de la nuit compté une seule fois (groupe `concurrence`) ; un fichier refusé par ses contrôles, comme doublon ou sans réponse qui rend sa place, un fichier accepté qui ne la change pas, un fichier retiré qui reste compté, une charge ou un brouillon supprimé qui la rend, un document supprimé pendant le contrôle de son fichier et un formulaire abandonné, place rendue au bout des 30 jours, objet effacé et aucun écart la nuit, un exercice effacé au bout des dix ans qui la baisse ; un objet du compartiment sans verrou resté sans ligne, effacé par la tâche de la nuit, une société à la fois ; un jeton rejoué qui ne compte pas deux fois, et l'envoi refait sous un jeton neuf après l'ajout de « Stockage », accepté ; « Stockage » ajouté (envoi au-delà accepté le jour même), retiré au-dessus de la place comprise (envoi refusé dès sa fin, rien d'effacé), retiré en paiement à l'année (fin à la fin de l'année payée), retrait annulé, choisi avant la validation (place comprise jusqu'à la validation) ; chaque seuil une seule fois, réarmé sous 80 %, réévalué à la fin de « Stockage » entre 80 % et 100 % et au-delà, et après une correction de la nuit ; chaque message selon l'écran et le compte : dans un établissement, le propriétaire, l'administrateur qui a accès à tous les établissements et le vendeur chacun son texte, aucun chiffre pour personne, aucun mot sur la place pour le vendeur, les chiffres dans l'espace de la société pour le propriétaire et cet administrateur seuls ; un fichier effacé sur une place déjà à zéro qui s'efface quand même ; un refus dans l'espace de la société après le retrait de « Stockage » au-delà de la place comprise, qui dit « Il reste 0 Mo », jamais un nombre négatif, et un envoi refusé qui dépasse de peu la place restante, sa taille écrite au dixième du dessus et toujours plus grande que la place restante écrite (« Il reste 5 Mo ; cet envoi pèse 5,1 Mo. ») ; les messages du retrait et de la fin de « Stockage » à la place comprise exactement, à 1,05 Go et au-delà, qui disent « pour [1 Go] compris » ; la place d'une société jamais lue ni changée depuis une autre ou par l'uuid d'une autre, la fonction de la base ne rendant que oui ou non dans un établissement, la lecture de `place_documents` refusée dans le contexte d'un établissement, `app:verifier-isolation` sur `place_documents` ; la ligne née avec la société, gardée à zéro quand la société est effacée et sautée par la nuit ; un établissement fermé ou cédé dont les fichiers restent dans la somme de la nuit ; la pièce jointe d'un client dans un fil du cabinet, jamais comptée chez le client, comptée dans la place du cabinet ; la vérification de chaque nuit qui corrige un écart sous verrou ; la somme de l'éditeur cachée sous 10 sociétés ; en navigateur, chaque geste : envoi refusé et son message, « Ajouter « Stockage » », la barre, la confirmation du retrait et son annulation, l'alerte de l'« À faire ».
~~~~

### 31. emails-audit-fichiers.md, à la fin

Raison : I8 : la place a son fichier ; ici, un renvoi.

Nouveau :

~~~~text
- Place des documents déposés : ce qui compte dans la place de la société, la place comprise, son contrôle à chaque dépôt, le refus faute de place et ses messages, et les alertes suivent « Place des documents déposés » (place-des-documents.md) ; les limites de chaque fichier restent celles de ce fichier (ci-dessus, « Pièces jointes d'un échange entre le comptable et la société »).
~~~~

### 32. abonnements-formules.md, à la fin

Raison : « Stockage », option sans la carte (G2) : prix daté (I6b), prise d'effet à la validation (M1), dates, facture et TVA.

Nouveau :

~~~~text
- Stockage (place sans limite, une seule pour toute la société : décision de l'éditeur ; le reste : décision de Claude, option recommandée) : l'option qui ôte la limite de la place des documents déposés (voir « Place des documents déposés ») : pièces en PDF ou en photo, dix fichiers au plus par pièce et par envoi, 10 Mo au plus par fichier, sans limite de place, gardées dix ans ; une seule pour toute la société, au même prix dans chaque formule, à son prix daté avec ceux des options, jamais écrit dans le code (5 € HT par mois à sa création), hors de la formule ; choisie aux premières étapes, elle prend effet à la validation de la société, la place comprise s'appliquant jusque-là ; ensuite, le propriétaire seul l'ajoute ou la retire, avec les gardes de « Changer la formule, les options » (ci-dessus) ; ajoutée, elle vaut le jour même ; retirée, elle finit le dernier jour du mois, au calendrier du siège, à l'année à la fin de l'année payée, le retrait s'annulant jusque-là ; elle se facture sur sa ligne, au territoire du siège, avec la remise du paiement à l'année (voir « Abonnements », « Une ligne par prix ») ; avec ou sans elle, la place utilisée se tient à jour à chaque dépôt ; la retirer n'efface aucun fichier, et au-delà de la place comprise les dépôts suivants se refusent (voir « Place des documents déposés », « Place au-delà de la place comprise »).
~~~~

### 33. vitesse-et-tables-de-totaux.md, à la fin

Raison : La table de la place, ses trois fonctions, son verrou, sa lecture et sa vérification de chaque nuit (G3c, G4c, G5a, I5, I7).

Nouveau :

~~~~text
  - `place_documents` (table de la société, `BelongsToSociete`, une ligne par société, sans établissement ; voir « Place des documents déposés ») (décision de Claude, option recommandée) : la place utilisée en octets (`bigint`, jamais négative, par une contrainte de contrôle) et l'état de ses deux alertes ; unicité (societe_id), que `app:verifier-isolation` contrôle ; la ligne naît dans la fonction qui crée la société et n'est jamais supprimée, une ligne absente étant une erreur, jamais un zéro ; à l'effacement de la société, elle passe à zéro avec ses alertes, et la vérification de chaque nuit saute une société effacée ; sa politique de lecture du rôle de PILIQI exige un contexte sans établissement actif dont les établissements lisibles sont tous ceux de la société (page « Abonnement », vérification de chaque nuit), toute autre lecture passant par ses fonctions ; trois fonctions de la base, `SECURITY DEFINER`, la tiennent, « Stockage » pris ou non : l'une ajoute un envoi, rend oui ou non et note elle-même, sous le même verrou, le seuil qu'il franchit (80 % ou premier refus) ; l'autre retire un fichier effacé sans jamais bloquer l'effacement, une place qui passerait sous zéro s'arrêtant à zéro, l'écart écrit aux journaux du système et repris la nuit ; la troisième réévalue les seuils, appelée par la tâche qui applique la fin de « Stockage » et par la vérification de chaque nuit ; l'alerte d'un seuil noté part après la transaction, dans le contexte de la société ; chacune verrouille en dernier, après la ligne de tête du journal d'audit que le geste écrit, s'il en écrit, la ligne de la société du contexte (`FOR UPDATE`) et lève une erreur si elle ne touche aucune ligne, avec les politiques du rôle des migrations qu'elle demande (voir « Tables de la base ») ; chaque nuit, une société à la fois, sous le même verrou, la vérification, dans un contexte dont les établissements lisibles sont tous ceux de la société, ouverts, fermés ou cédés, compare la place à la somme, lue après le verrou en une seule requête, donc sur un seul instantané, des tailles des fichiers qui comptent (fichiers joints à leur pièce, retirés ou remplacés compris, et fichiers d'un envoi en contrôle ou accepté pas encore joint, jamais la ligne d'envoi d'un fichier déjà joint), sur un index partiel de chaque table de fichiers, corrige l'écart et l'écrit aux journaux du système ; pendant 30 jours, la page « Abonnement » dit « La place utilisée a été recomptée cette nuit depuis vos fichiers : un écart de [taille] a été corrigé. Vos fichiers n'ont pas changé. » ; une correction au-dessus de la place comprise n'efface rien.
~~~~

### 34. abonnements.md, à la fin

Raison : Lectures de la place hors de la portée courante, explicites et limitées (I3d, M3).

Nouveau :

~~~~text
- La place des documents (voir « Place des documents déposés ») : dans le panneau d'un établissement, et pour tout compte qui ne voit pas tous les établissements, la fonction de la base qui ajoute un envoi ne rend que oui ou non, jamais la place utilisée ni la place comprise ; la page « Abonnement » lit la seule ligne de sa société ; la vérification de chaque nuit lit la liste des sociétés par la fonction qui liste ce qu'une tâche traite, puis travaille une société à la fois, dans son contexte ; les statistiques de l'éditeur n'en lisent, par une fonction de la base, qu'une somme de toutes les sociétés, montrée à partir de 10 sociétés (voir « Administration de l'éditeur ») (décision de Claude, option recommandée).
~~~~

### 35. conservation-et-effacements.md, à la fin

Raison : La conservation de dix ans prime sur la place.

Nouveau :

~~~~text
- Place des documents (décision de Claude, option recommandée) : ni une place pleine, ni le retrait de « Stockage », ni une baisse de formule n'effacent un fichier ; la place ne baisse que par les effacements de la liste fermée ci-dessus, et aucun écran ne propose d'effacer un document pour faire de la place (voir « Place des documents déposés », « La place ne baisse que »).
~~~~
