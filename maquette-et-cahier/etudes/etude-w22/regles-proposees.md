# Règles proposées par l'étude W22 · méthodes du cabinet

Trois parties : (a) le nouveau fichier de règles, en entier ; (b) les ajouts en fin de puce ou en puce nouvelle dans des fichiers existants, puis, à part, les mots à remplacer, qui sont des contradictions à soumettre à l'éditeur ; (c) la ligne du tableau de `CLAUDE.md`.

Chaque règle se termine par « (décision de Claude, d'après la pratique des cabinets et <source courte>, 20/12/2026) ». Une règle qui applique l'option a d'une question de `questions.md` porte aussi son numéro (QW22-n) et « question posée à l'éditeur » : elle s'applique sans réponse, par son option a, et une réponse de l'éditeur la change.

Les tailles se mesurent avec `LC_ALL=C.UTF-8 wc -m` (caractères, pas octets). `equipe-du-cabinet.md` mesure aujourd'hui 25 388 caractères : les règles du lot (bloc (a) sans son en-tête, 19 217 caractères) le porteraient à 44 605, au-delà des 40 000, et dépassent les 12 000 de la consigne. Elles forment donc un fichier à part, `methodes-du-cabinet.md`, suite de `equipe-du-cabinet.md`, comme `production-comptable-du-cabinet.md` et `missions-du-cabinet.md` le sont de leur thème.

## (a) Nouveau fichier `.claude/rules/methodes-du-cabinet.md`

Taille du fichier entier (en-tête `paths` compris) : 20 014 caractères, sous 40 000.

````markdown
---
paths:
  - "app/Domain/Cabinets/**"
  - "app/Filament/Cabinet/**"
  - "tests/Feature/Cabinets/**"
  - "**/*{Methode,ModeleEcriture,RegleAffectation,CycleRevision,Revision,FeuilleMaitresse,Diligence,Visa,SeuilSignification,ModeleLettre,LettreMission}*"
  - "**/*{Methode,ModeleEcriture,RegleAffectation,CycleRevision,Revision,FeuilleMaitresse,Diligence,Visa,SeuilSignification,ModeleLettre,LettreMission}*/**"
---
# Méthodes du cabinet

Suite de « Équipe et dossiers du cabinet » (`equipe-du-cabinet.md`), mise à part le 20/12/2026 pour rester sous 40 000 caractères : ses règles sont de celles-là, et les deux se lisent ensemble. Décisions de l'éditeur : elles s'appliquent à tout le code ; une nouvelle décision de ce thème s'ajoute ici, courte et claire, sans la discussion qui l'a amenée.

## Décisions de l'éditeur

- Règles communes des méthodes :
  - Les méthodes du cabinet (modèles d'écritures, règles d'affectation, réglage des cycles de révision et ses seuils, modèles de lettres de mission) sont des tables du cabinet (`BelongsToSociete` sur le cabinet), contrôlées par `app:verifier-isolation`, chaque clé vers une autre table du cabinet composée (societe_id, …), chaque ligne désignée par son uuid ; elles ne nomment ni client, ni dossier, ni pièce, hors les règles d'affectation d'un dossier, qui visent leur dossier, et ne lisent rien d'un client (décision de Claude, d'après la pratique des cabinets et NP 2300, A8, 20/12/2026).
  - Seul le propriétaire du cabinet les crée, les change, les désactive et les réactive, sur la page « Méthodes du cabinet » de son menu, que le serveur refuse à tout autre compte (« Page introuvable. ») ; dans un dossier, les rôles que nomme chaque méthode ci-dessous l'appliquent, et n'en lisent que ce que leur geste montre (décision de Claude, d'après la pratique des cabinets et NP 2300, A8, 20/12/2026, QW22-1, question posée à l'éditeur).
  - Chaque changement d'une méthode crée une version datée, en ajout seul, la précédente restant lisible ; une méthode ne se supprime pas : « Désactiver » la retire des choix, « Réactiver » l'y remet ; ses versions se gardent dix ans, sans purge (décision de Claude, d'après la pratique des cabinets et NP 2300, A8, 20/12/2026).
  - Une méthode changée, désactivée ou réactivée ne touche ni une écriture enregistrée, brouillard compris, ni une feuille maîtresse visée, ni une lettre de mission, en brouillon ou signée : chacune garde l'uuid de la version qu'elle a suivie ; la méthode vaut pour les gestes qui suivent (décision de Claude, d'après la pratique des cabinets et PCG, art. 1021-1, 20/12/2026).
  - Chaque geste sur une méthode (créer, changer, désactiver, réactiver, changer l'ordre des règles) porte son jeton unique, lié au contenu de la demande, et s'inscrit au journal d'audit du cabinet avec l'avant et l'après ; sa fenêtre envoie la version qu'elle a lue, et une version changée depuis fait refuser sans rien écrire : « Cette méthode a changé depuis l'ouverture de la fenêtre. Fermez-la et rouvrez-la pour voir son état. » (décision de Claude, d'après la pratique des cabinets et NP 2300, A8, 20/12/2026).
  - Les modèles d'écritures et les règles d'affectation ne valent que dans la comptabilité d'un dossier (client non lié, ou exercice « Tenue par mon cabinet »), jamais dans celle d'une société, en « Tenue dans PILIQI » comme ailleurs ; la révision vaut pour chaque exercice dont le cabinet tient la comptabilité dans PILIQI, celle de son dossier ou celle de la société ; aucune méthode n'existe pour l'expert-comptable déclaré (décision de Claude, d'après la pratique des cabinets et PCG, art. 1121-1, 20/12/2026, QW22-4, question posée à l'éditeur).
- Modèles d'écritures :
  - Un modèle porte un nom (100 caractères au plus), un libellé d'écriture (100 au plus), le journal proposé (« OD » ou « IN ») et de deux à cinquante lignes, chacune avec un compte du plan standard du cabinet, son sens, un libellé facultatif et son montant : fixe, en centimes, non nul ; « à saisir » ; ou « équilibre », sur une ligne au plus ; une ligne d'un compte de tiers ne porte jamais de compte auxiliaire, choisi à l'application ; des montants tous fixes s'équilibrent, sinon : « Les montants fixes ne s'équilibrent pas : il manque [montant] au [débit | crédit]. » ; PILIQI n'en livre aucun (décision de Claude, d'après la pratique des cabinets et PCG, art. 1031-3, 20/12/2026).
  - Dans « Écritures » d'un dossier, « Depuis un modèle », pour les rôles qui saisissent (assistant compris), montre les modèles actifs ; le choix fait saisir la date, le journal, les montants « à saisir » et le compte auxiliaire de chaque ligne de tiers, la page calculant la ligne d'équilibre sans appeler le serveur ; « Créer le brouillard » crée un brouillard, jamais une écriture validée, qui dit « D'après le modèle « [nom] » du JJ/MM/AAAA » et suit toutes les règles du brouillard (voir « Comptabilité de la société », « Pièce et validation d'une écriture saisie ») (décision de Claude, d'après la pratique des cabinets et PCG, art. 1031-3, 20/12/2026).
  - Un modèle ne crée d'écriture qu'à son application, une date à la fois : aucune écriture ne naît seule d'un modèle, chaque mois ou à une date (abonnement) (décision de Claude, d'après la pratique des cabinets et PCG, art. 1031-1, 20/12/2026, QW22-3, question posée à l'éditeur).
- Règles d'affectation :
  - Une règle porte un nom (100 caractères au plus), son rang, ses conditions, toutes requises, et sa proposition. Conditions : le sens (débit ou crédit) ; un à trois textes de 2 à 60 caractères que le libellé de l'opération contient, sans tenir compte des majuscules, des accents ni des espaces répétés ; le montant, facultatif, égal à un montant ou compris entre deux, en centimes, comparé à l'opération sans son signe. Proposition : un compte du plan standard, jamais un compte de tiers dans une règle du cabinet, et un libellé facultatif, celui de l'opération sinon (décision de Claude, d'après la pratique des cabinets et PCG, art. 1031-3, 20/12/2026).
  - Une règle ne propose jamais de TVA : une opération qui en porte une déductible passe par sa pièce (charge ou facture d'achat), puis se rapproche d'elle (décision de Claude, d'après la pratique des cabinets et CGI, art. 271, II, 1, a, 20/12/2026).
  - Une règle ne crée rien : dans « Banque » d'un dossier, pour une opération à affecter qu'aucun document de PILIQI ne rapproche, ce rapprochement passant toujours avant, PILIQI propose le compte de la première règle active qui convient, dans l'ordre des rangs, les règles du dossier avant celles du cabinet : « Règle « [nom] » → [compte] [intitulé] » ; la proposition se calcule à la lecture, sans être gardée (décision de Claude, d'après la pratique des cabinets et PCG, art. 1031-3, 20/12/2026).
  - « Valider », seule ou dans « Valider les [n] propositions prêtes », par un rôle qui valide, crée l'écriture validée au journal du compte bancaire, à la date de l'opération, sa pièce l'opération, avec « Proposée par la règle « [nom] », validée par [nom] » ; « Affecter » ouvre le geste ordinaire ; la validation envoie la version de la règle qu'elle a lue, et une règle changée ou désactivée depuis fait refuser cette opération sans rien écrire, les autres du lot passant : « La règle « [nom] » a changé : [n] propositions n'ont pas été validées. » (décision de Claude, d'après la pratique des cabinets et PCG, art. 1031-3, 20/12/2026).
  - Règles du dossier : le propriétaire règle seul aussi celles d'un dossier, qui passent avant celles du cabinet, aux mêmes conditions, une règle du dossier pouvant proposer un compte de tiers avec son compte auxiliaire ; le chef de mission ou le signataire du dossier les lui propose, depuis la page « Banque » du dossier ou depuis une opération (« Proposer une règle »), préremplie du sens et du libellé de l'opération ; une règle proposée entre à l'« À faire » du propriétaire et ne propose rien tant qu'il ne l'a pas acceptée, telle quelle ou changée, dans « Règles d'affectation » des méthodes du cabinet ; il la refuse avec un motif écrit, que lit qui l'a proposée ; ce sont des tables du cabinet, chacune visant son dossier par (societe_id, dossier_id) ; chaque geste (proposer, accepter, refuser, puis ceux d'une règle du cabinet) porte son jeton et s'inscrit au journal d'audit du cabinet et à l'historique du dossier (décision de Claude, d'après la pratique des cabinets et PCG, art. 1031-3, 20/12/2026, QW22-2, question posée à l'éditeur).
- Réglage des cycles de révision :
  - Le réglage du cabinet part de celui de PILIQI, référentiel daté du site, ses racines relues au lot qui le code : Trésorerie (5) ; Ventes et clients (41, 70) ; Achats et fournisseurs (40, 60, 61, 62) ; Stocks et en-cours (3, 603, 71) ; Immobilisations (2, 657, 6811, 72, 757) ; Personnel (42, 43, 64) ; État (44, 63, 69) ; Capitaux propres (10, 11, 12, 13, 14) ; Provisions (15) ; Emprunts et dettes financières (16, 17, 66, 76) ; Autres comptes (décision de Claude, d'après la pratique des cabinets et NP 2300, A9, 20/12/2026).
  - Un cycle porte un nom (60 caractères au plus), son rang, ses racines (numéros de 1 à 12 chiffres) et son programme de travail, des diligences de 300 caractères au plus, dans leur ordre ; un compte appartient au cycle de sa plus longue racine, et une racine n'est qu'à un cycle du réglage : « Cette racine est déjà au cycle « [nom] ». » ; « Autres comptes », sans racine, reçoit les comptes qu'aucune racine ne prend et ne se désactive pas (décision de Claude, d'après la pratique des cabinets et NP 2300, A9, 20/12/2026).
  - Chaque contrôle de PILIQI (voir `comptabilite-cloture-banque-et-tresorerie.md`, « Contrôles de la comptabilité de la société ») se range dans un cycle par un référentiel daté du site et se lit sur sa feuille maîtresse avec la date de son calcul ; le cabinet n'en crée pas : son programme de travail les complète de diligences écrites (décision de Claude, d'après la pratique des cabinets et NP 2300, § 11, 20/12/2026).
  - Le propriétaire règle aussi, datés, en ajout seul : le pourcentage de la revue analytique, entier de 1 à 100 ; pour la proposition du seuil de signification, un pourcentage, au dixième, de chaque base qu'il coche parmi le chiffre d'affaires net, le total du bilan et le résultat de l'exercice ; PILIQI n'en propose aucun (décision de Claude, d'après la pratique des cabinets et NP 2300, § 13 à 15, 20/12/2026).
  - La révision d'un exercice suit la version du réglage en vigueur tant qu'aucun cycle n'y est visé ; le premier visa la fixe pour tout l'exercice (décision de Claude, d'après la pratique des cabinets et NP 2300, A8, 20/12/2026).
- Seuil de signification d'un exercice :
  - Facultatif, il se fixe par le chef de mission ou le signataire, dans « Contrôles » du dossier, en centimes : la fenêtre montre chaque base cochée par le cabinet, lue dans les comptes de l'exercice comme pour la catégorie des comptes annuels, son pourcentage et son produit, et propose le plus petit ; un autre montant demande un motif écrit ; il se garde daté, en ajout seul, avec sa base et son calcul, sans jamais se recalculer (décision de Claude, d'après la pratique des cabinets et NP 2300, § 11, 20/12/2026).
  - Il ne change plus dès qu'une feuille de l'exercice est visée au niveau 2 : « Le seuil ne change plus : une feuille est visée au niveau 2. Rouvrez-la d'abord. » ; sans seuil, aucun montant ne met une ligne « Sous le seuil » (décision de Claude, d'après la pratique des cabinets et NP 2300, § 11, 20/12/2026).
- Feuille maîtresse d'un cycle :
  - Chaque cycle d'un exercice révisé a sa feuille maîtresse, page du dossier ouverte depuis la révision de « Contrôles » : une ligne par compte du cycle qui a un solde à la clôture de l'exercice ou du précédent, avec ces deux soldes (le précédent vide pour un premier exercice), la variation en euros et en pourcentage, son état et sa justification ; puis les contrôles du cycle, les diligences de son programme, ses points en suspens, sa conclusion et ses visas (décision de Claude, d'après la pratique des cabinets et NP 2300, A9, 20/12/2026).
  - Tant qu'un visa ne la fige pas, ses soldes se lisent à l'ouverture de la page, écritures validées seules, dans les soldes du dossier ou, en « Tenue dans PILIQI », dans ceux de la société par le lien actif (décision de Claude, d'après la pratique des cabinets et NP 2300, § 13, 20/12/2026).
  - État d'une ligne : un compte des classes 1 à 5 est « À justifier » quand son solde dépasse le seuil de signification, ou n'est pas nul sans seuil ; un compte des classes 6 et 7, quand sa variation dépasse le pourcentage de la revue analytique, un solde précédent nul le dépassant toujours, et le seuil de signification s'il est fixé ; sinon « Sous le seuil » ; une justification écrite (2 000 caractères au plus), avec des pièces jointes ou des renvois facultatifs (état de rapprochement arrêté, balance âgée, contrôle), la rend « Justifiée » ; une question du dossier ouverte sur elle la rend « Point en suspens » jusqu'à sa clôture (décision de Claude, d'après la pratique des cabinets et NP 2300, § 13 à 15, 20/12/2026).
  - La revue analytique de l'exercice réunit les lignes des classes 6 et 7 de toutes ses feuilles, avec leur état et leur justification, qui s'écrit sur l'une ou sur l'autre (décision de Claude, d'après la pratique des cabinets et NP 2300, A7, 20/12/2026).
  - Un contrôle du cycle en anomalie s'explique par écrit sur la feuille ; une diligence se marque « Faite » ou « Sans objet » avec un motif ; ces gestes, la justification d'une ligne, la question au client et la conclusion (2 000 caractères au plus) se font par le collaborateur comptable, le chef de mission et le signataire, chacun avec son jeton et à l'historique du dossier (décision de Claude, d'après la pratique des cabinets et NP 2300, A8, 20/12/2026).
  - Une feuille sans aucune ligne est « Sans objet » et ne se vise pas (décision de Claude, d'après la pratique des cabinets et NP 2300, A9, 20/12/2026).
- Visas de la révision :
  - Niveau 1, par le collaborateur comptable, quand aucune ligne n'est « À justifier » ni « Point en suspens », chaque contrôle en anomalie expliqué, chaque diligence faite ou sans objet et la conclusion écrite, sinon : « Cette feuille ne se vise pas encore : [ce qui manque]. » ; niveau 2, par le chef de mission, après le niveau 1 ; niveau 3, par le signataire, sur toute la révision de l'exercice, quand chaque feuille qui n'est pas « Sans objet » est visée au niveau 2, avec sa note de synthèse (8 000 caractères au plus), exigée (décision de Claude, d'après la pratique des cabinets et NP 2300, A9, 20/12/2026).
  - Un niveau se vise par le titulaire de son rôle dans le dossier ; sans titulaire, par le rôle au-dessus, la feuille le disant : « Visée aux niveaux 1 et 2 par [nom] : le dossier n'a pas de collaborateur comptable. » (décision de Claude, d'après la pratique des cabinets et NP 2300, A8, 20/12/2026, QW22-5, question posée à l'éditeur).
  - Chaque visa porte son jeton unique et s'inscrit au journal d'audit du cabinet et à l'historique du dossier ; il fige la feuille dans une version en ajout seul, qui garde chaque ligne (compte, intitulé, soldes en centimes, variation, état, justification et renvois), les contrôles et la date de leur calcul, les diligences, les points, la conclusion, le seuil et la version du réglage, avec l'auteur, le niveau et l'instant du visa ; une version ne change plus (décision de Claude, d'après la pratique des cabinets et NP 2300, A8, 20/12/2026).
  - Une feuille visée dont un solde lu diffère de sa dernière version, ou dont un compte nouveau a un solde, est « À revoir » : ses visas restent à son historique sans plus compter, le visa de niveau 3 de l'exercice tombe (« La révision n'est plus visée au niveau 3 : la feuille [cycle] est à revoir. ») et elle se vise de nouveau depuis le niveau 1 ; cet état se lit à l'ouverture de la révision, jamais à chaque écriture (décision de Claude, d'après la pratique des cabinets et NP 2300, A8, 20/12/2026).
  - Le chef de mission ou le signataire rouvre une feuille visée avec un motif écrit, aux mêmes effets ; rien ne se rouvre après la signature de l'attestation de l'exercice : « L'attestation est signée : la révision de [exercice] ne se rouvre plus. » ; un exercice clos garde sa révision en lecture seule (décision de Claude, d'après la pratique des cabinets et NP 2300, A8, 20/12/2026).
  - Quand la lettre de mission signée du dossier prévoit la présentation des comptes, la clôture définitive de l'exercice attend aussi la révision visée au niveau 3 : « La clôture attend la révision visée au niveau 3. » ; ailleurs, la révision ne bloque rien (décision de Claude, d'après la pratique des cabinets et NP 2300, § 16, 20/12/2026, QW22-8, question posée à l'éditeur).
  - Dans la vue miroir de « Mon cabinet », le client lié lit de la révision ses feuilles (comptes, soldes, variations, états), leurs visas et les questions qui lui sont posées, jamais les justifications, les renvois, les diligences, les explications des contrôles, les conclusions, la note de synthèse ni le seuil de signification, notes internes du cabinet (décision de Claude, d'après la pratique des cabinets et NP 2300, § 16, 20/12/2026, QW22-6, question posée à l'éditeur).
- Modèles de lettres de mission :
  - Le cabinet a un ou plusieurs modèles, chacun avec un nom (100 caractères au plus) et ses textes : communs (droits et obligations, renvoi au code de déontologie et aux normes de l'Ordre, étendue du mandat, durée et renouvellement, conditions des honoraires, conditions générales), puis, pour chaque type de mission (tenue de la comptabilité, présentation des comptes annuels, déclarations fiscales, paie et DSN, juridique, conseil), ce qu'elle comprend, les pièces à fournir et leurs délais, et la répartition des tâches, ligne par ligne, « Cabinet » ou « Client » ; la paie y ajoute les clauses de l'article 28 du RGPD (décision de Claude, d'après la pratique des cabinets et décret n° 2012-432, art. 151, 20/12/2026).
  - Pour la présentation des comptes, le modèle porte aussi, chacune en rubrique, les mentions de NP 2300, A4 : nature et objectif, ni audit ni examen limité ; responsabilités de chacun ; renvoi au code de déontologie et à la norme ; la mission ne vise pas à déceler les erreurs, actes illégaux ou autres irrégularités ; ses diligences ne comprennent ni le contrôle de la réalité et de l'exhaustivité des opérations, ni celui des inventaires physiques, ni l'appréciation du contrôle interne ; l'entité répond de la fiabilité, de l'exhaustivité et de l'exactitude des informations fournies ; le référentiel comptable ; la conclusion par une attestation sur la cohérence et la vraisemblance des comptes (décision de Claude, d'après la pratique des cabinets et NP 2300, A4, 20/12/2026).
  - PILIQI ne remplit que ce que le dossier sait (identité du cabinet, son inscription et la mention du tableau de l'Ordre, le client, le signataire, le partenaire EDI, la case de l'article 163) ; il donne chaque autre rubrique vide, avec son titre, et ne livre aucun texte (décision de Claude, d'après la pratique des cabinets et décret n° 2012-432, art. 151, 20/12/2026, QW22-7, question posée à l'éditeur).
  - « Préparer la lettre », par le chef de mission ou le signataire, fait choisir un modèle actif et les missions, puis copie dans la lettre les textes de la version en vigueur, qui s'y changent tant qu'elle n'est pas signée, chaque changement à l'historique du dossier avec son jeton ; les honoraires, le budget de temps et la durée se saisissent dans la lettre ; une rubrique vide se signale avant la signature (voir « Équipe et dossiers du cabinet », « Lettre de mission ») (décision de Claude, d'après la pratique des cabinets et NP 2300, § 8, 20/12/2026).
  - Une nouvelle version d'une lettre part de la précédente ; « Repartir du modèle » y recopie les textes du modèle en vigueur, ce que remplit le dossier restant (décision de Claude, d'après la pratique des cabinets et décret n° 2012-432, art. 151, 20/12/2026).
````

### Lois à relire avant le lot

À ajouter à `lois-a-relire.md` (bloc (b), point 6) : la nouvelle norme de management de la qualité (arrêté du 30/05/2024), non lue ; les articles 150 et 151 du décret n° 2012-432, lus dans la compilation du Conseil national de l'Ordre et non sur Légifrance ; l'article 271, II, 1, a du CGI, à relire avec le CIBS.

## (b) Ajouts dans des fichiers existants

Chaque ajout est donné avec la taille du fichier avant et après (`LC_ALL=C.UTF-8 wc -m`), le texte exact à ajouter et sa place.

### 1. `equipe-du-cabinet.md` (25 388 → 25 511 caractères)

En fin de la puce de la ligne 52 (« Le propriétaire règle seul les méthodes du cabinet… »), après « …qui remplace QW15-11). », ajouter (123 caractères, espace de tête compris) :

```text
 Méthodes du cabinet : voir `methodes-du-cabinet.md` (« Méthodes du cabinet »), dont chaque règle fait partie de celles-ci.
```

Les mots de cette ligne qui contredisent le nouveau fichier sont plus bas, « Mots à remplacer ».

### 2. `production-comptable-du-cabinet.md` (13 536 → 13 797 caractères)

Nouvelle sous-puce, à la fin de la puce « Comptabilité d'un dossier du cabinet » (après la sous-puce « Elle se garde dix ans… ») (261 caractères, retour à la ligne compris) :

```text
  - Modèles d'écritures, règles d'affectation, cycles de révision, seuil de signification, feuilles maîtresses et visas : voir `methodes-du-cabinet.md` (« Méthodes du cabinet ») (décision de Claude, d'après la pratique des cabinets et NP 2300, A9, 20/12/2026).
```

### 3. `demandes-repetees.md` (20 257 → 21 269 caractères)

Nouvelle sous-puce, après celle de la ligne 27 (« …le dépôt des pièces de paie d'un mois… ») (1 012 caractères, retour à la ligne compris) :

```text
  - Portent aussi chacun leur jeton unique, lié au contenu de la demande, et s'inscrivent au journal d'audit du cabinet : la création, le changement, la désactivation et la réactivation d'une méthode du cabinet ou d'une règle d'affectation d'un dossier, la proposition d'une règle d'un dossier, son acceptation et son refus, et le changement de l'ordre des règles ; dans un dossier, le brouillard créé depuis un modèle, la validation d'une proposition d'une règle, la fixation du seuil de signification, la justification d'une ligne d'une feuille maîtresse, l'explication d'un contrôle, la marque d'une diligence, la question posée depuis une feuille, sa conclusion, chaque visa, la réouverture d'une feuille, la préparation d'une lettre de mission, chaque changement de ses textes et « Repartir du modèle » ; une version visée d'une feuille est protégée par son unicité (feuille, niveau, version) (voir « Méthodes du cabinet ») (décision de Claude, d'après la pratique des cabinets et NP 2300, A8, 20/12/2026).
```

### 4. `isolation-cabinets.md` (29 258 → 29 914 caractères)

a) Nouvelle sous-puce de « Espace d'un cabinet d'expertise comptable vérifié et actif », après celle qui commence par « dans le dossier d'un client lié, sa comptabilité tenue dans PILIQI » (ligne 30) (430 caractères, retour à la ligne compris) :

```text
    - dans la révision d'un exercice « Tenue dans PILIQI » d'un client lié, pour les rôles comptables du dossier, les soldes de sa comptabilité par compte, lus par le lien actif dans `soldes_comptes_jour` et copiés dans la feuille maîtresse à chaque visa ; la révision vise cet exercice par sa date de clôture, jamais par une clé vers la société (décision de Claude, d'après la pratique des cabinets et NP 2300, A8, 20/12/2026) ;
```

b) En fin de la sous-puce « la production que le cabinet tient sur ce seul dossier (vue miroir) », avant son « ; » final, ajouter (226 caractères, espace de tête compris) :

```text
 ; de la révision, seulement ce que dit « Méthodes du cabinet », « Dans la vue miroir de « Mon cabinet » » (décision de Claude, d'après la pratique des cabinets et NP 2300, § 16, 20/12/2026, QW22-6, question posée à l'éditeur)
```

### 5. `vitesse-et-tables-de-totaux.md` (34 593 → 35 379 caractères)

En fin de la sous-puce « production d'un dossier » (ligne 42), avant son point final, ajouter (786 caractères, espace de tête compris) :

```text
 ; les soldes d'une feuille maîtresse, pour les seuls comptes de ses racines, sommés par compte sur l'exercice et le précédent dans `soldes_comptes_dossier_jour` ou, par le lien actif, dans `soldes_comptes_jour`, sur (dossier ou établissement, exercice, compte), et son état « À revoir », comparé à sa dernière version visée, à l'ouverture de la révision, jamais à chaque écriture ; les propositions des règles d'affectation, calculées à la lecture pour les seules opérations à affecter que la page montre, sur les règles actives du cabinet et du dossier lues une fois par page, jamais gardées ; les méthodes du cabinet sur (societe_id, actif), et leur dernière version sur (societe_id, méthode, version) (décision de Claude, d'après la pratique des cabinets et NP 2300, A8, 20/12/2026)
```

### 6. `lois-a-relire.md` (36 360 → 37 291 caractères)

Sous « ### L47 · Équipe du cabinet », après l'élément **S309**, ajouter (931 caractères, retours à la ligne compris) :

```text
- **W22-1** (source non officielle) · Arrêté du 30/05/2024 portant agrément de la norme professionnelle de management de la qualité de l'Ordre (Bulletin officiel ou Journal officiel), qui remplace la NPMQ agréée le 01/09/2016 : supervision, revue des dossiers, documentation et délais. Règle : `methodes-du-cabinet.md`, « Visas de la révision ». Aussi L63.
- **W22-2** · Décret n° 2012-432, art. 150 (rédaction du décret n° 2022-1732) et 151, sur Légifrance, et arrêté qui agrée la norme professionnelle NP 2300 (§ 8, 11 à 16, A4, A6 à A9) : contenu de la lettre de mission, diligences, dossier de travail. Règles : `methodes-du-cabinet.md`, « Modèles de lettres de mission » et « Feuille maîtresse d'un cycle ». Aussi L55, L57, L63 et L69.
- **W22-3** · CGI, art. 271, II, 1, a, relu avec le CIBS : déduction de la TVA subordonnée à la facture. Règle : `methodes-du-cabinet.md`, « Une règle ne propose jamais de TVA ». Aussi L57.
```

### Mots à remplacer : contradictions

Ces mots contredisent le nouveau fichier ou une option a de `questions.md`. Ils ne se changent que sur la décision de l'éditeur.

1. `equipe-du-cabinet.md`, ligne 52 : « chaque définition écrite dans ce fichier avant tout dessin ni code » contredit la taille : les définitions dépassent ce que le fichier peut recevoir (25 388 + 19 217 > 40 000). Mots proposés : « chaque définition écrite dans `methodes-du-cabinet.md` (« Méthodes du cabinet ») avant tout dessin ni code ». Taille après ce remplacement et l'ajout du point 1 : 25 551 caractères ; avec aussi le remplacement 2 : 25 563.
2. `equipe-du-cabinet.md`, ligne 52 : « Le propriétaire règle seul les méthodes du cabinet (plans standards, modèle de la plaquette, modèles d'écritures, règles d'affectation, … ) ». Les règles proposées la respectent : par l'option a de QW22-2, le propriétaire règle seul aussi les règles d'un dossier, que le chef de mission ou le signataire ne font que lui proposer. Ces mots ne changent que si l'éditeur choisit l'option c ou d de QW22-2, qui donne les règles d'un dossier à des rôles du dossier, contre cette ligne : « règles d'affectation du cabinet » au lieu de « règles d'affectation ». Sans réponse, rien ne change ici.

## (c) Ligne du tableau de `CLAUDE.md`

À placer juste après la ligne de `equipe-du-cabinet.md` :

```text
| Méthodes du cabinet, suite de « Équipe et dossiers du cabinet » : modèles d'écritures, règles d'affectation, réglage des cycles de révision et seuils, seuil de signification, feuille maîtresse et visas, modèles de lettres de mission | `methodes-du-cabinet.md` |
```
