# Plan · la base de PILIQI dans le navigateur

8 décembre 2026

Ce plan applique la décision de l'éditeur du 08/12/2026 (`demonstration.md`, « Sa base est dans le navigateur ») : la maquette se comporte comme PILIQI en production. Il dit comment la construire, module par module, assez précisément pour qu'un agent développeur la code sans rien deviner. Il ne touche pas au code de PILIQI.

Ce qui prime, dans l'ordre : le protocole de rigueur de `CLAUDE.md`, puis la maquette et le cahier, puis `.claude/rules/`. Une règle de `.claude/rules/` que ce plan contredit se réécrit dans le module qui fait le changement (colonne « Règles » de chaque module).

## Sommaire

1. Architecture
   - 1.1 Ce qui change, en bref
   - 1.2 Fichiers
   - 1.3 Le schéma, tiré de `cahier/2`
   - 1.4 Le moteur
   - 1.5 Les déclencheurs
   - 1.6 La session et les portées
   - 1.7 Les lectures permises hors portée
   - 1.8 Les autorisations
   - 1.9 La fonction serveur et son compteur
   - 1.10 Le catalogue des messages
   - 1.11 Les services simulés
   - 1.12 L'horloge, le calendrier et le planificateur
   - 1.13 L'enregistrement dans IndexedDB
   - 1.14 Deux onglets, deux postes
   - 1.15 Les données fictives
   - 1.16 Les contrôles de chaque construction
   - 1.17 Les tests
   - 1.18 Le passage de `S` aux tables
   - 1.19 Le tableau de correspondance `cahier/6`
2. Les modules, dans l'ordre (19 modules)
3. Les modèles des agents
4. Les risques et leurs parades
5. Les questions à l'éditeur
6. Couverture

---

## 1. Architecture

### 1.1 Ce qui change, en bref

| Aujourd'hui | Demain |
| --- | --- |
| Un objet `S`, enregistré dans `localStorage` (`piliqi-demo-state`), qui sature : `md` y est abandonné quand le quota est plein (`app-etab2.js`, vers la ligne 531). | Des tables en mémoire, celles de `cahier/2`, lues sans attente, enregistrées en arrière-plan dans IndexedDB. |
| Chaque écran lit `S.<clé>` et le modifie. | Un écran lit par `Lire` (portée de la session) ou par une lecture permise nommée (`LP`), et n'écrit que par `serveur(geste, données)`. |
| Les droits se calculent par `CROLE`, `scope()`, `droitsEtab()`, `RIGHTS`, `can()`, `AUT`. | Les autorisations sont lues dans les tables (`affectations`, `autorisations_affectations`, `autorisations_societe`, `equipes_dossier`, `autorisations_cabinet`, `partages_dossier`) et dans les référentiels fermés. |
| Les refus sont écrits dans chaque écran. | Les refus viennent du moteur, des autorisations et des actions, avec un message d'un seul catalogue (`messages-fr.json`). |
| Les établissements viennent de `genEtab(d, g)` et de `MD_CACHE`. | Les données fictives deviennent des lignes des tables, générées à l'ouverture depuis `seed.json`, toujours les mêmes pour un même jour d'ancrage. |
| « Qui regarde » change `S.per`. | « Qui regarde » connecte le compte choisi, par le geste `connexion.demonstration`. |

La maquette reste une seule page HTML, construite par `python3 maquette/demo/build.py`. Rien ne part vers un serveur après son chargement.

### 1.2 Fichiers

Tous les nouveaux fichiers sont dans `maquette/demo/`, sauf mention contraire. Les fichiers du dossier `base/` n'utilisent ni le DOM ni `window` (sauf `persistance.js` et `onglets.js`) : ils se chargent aussi dans Node par `vm`, pour les tests rapides.

| Fichier | Rôle | Fonctions et objets publics |
| --- | --- | --- |
| `base/schema.js` | Schéma généré depuis `cahier/2`, jamais écrit à la main. | `SCHEMA` (objet gelé) |
| `base/tables-en-service.json` | Liste des tables que la maquette écrit et dont les déclencheurs sont codés. | — |
| `base/sql.js` | Interprète des prédicats SQL de `cahier/2` (contrôles et unicités partielles). | `SqlPredicat.compiler(texte)`, `SqlPredicat.evaluer(arbre, ligne)` |
| `base/moteur.js` | Tables en mémoire, index, transactions, clés, unicités, contrôles, déclencheurs, séquences, jetons. | `Moteur.creer(schema, enService)`, `moteur.transaction(fn)`, `moteur.lignes(table)` (privé au dossier `base/`) |
| `base/declencheurs.js` | Les familles de déclencheurs et le registre des déclencheurs nommés. | `DECLENCHEURS` |
| `base/declencheurs/<partie>.js` | Les déclencheurs nommés d'une partie de `cahier/2` (`p01.js` à `p16.js`). | `DECLENCHEURS.ajouter(nom, definition)` |
| `base/session.js` | Le compte connecté, l'espace, la société, l'établissement ou le dossier actifs, leur portée. | `Session.courante()`, `Session.portee()` |
| `base/lire.js` | Les lectures dans la portée de la session, projetées (uuid, jamais d'id) ; le lecteur interne des gestes. | `Lire.ici`, `Lire.parUuid`, `Lire.ou`, `Lire.compter` |
| `base/lectures-permises.js` | Une fonction par lecture permise hors portée (LP-01 à LP-65). | `LP.<nom>()` |
| `base/autorisations.js` | Ce que le compte connecté peut faire, et les gestes que les écrans proposent, décidés par les gardes des gestes, qui ne reçoivent qu'un lecteur sans écriture (1.8). | `Autorisations.peut(cle, cible)`, `Autorisations.raison(cle, cible)`, `Autorisations.dans(etablissement)`, `Autorisations.deLaSociete()`, `Autorisations.gestesSur(compte, etablissement)`, `Autorisations.casesModifiables(compte, etablissement)`, `Autorisations.gestesSurLEtablissement(etablissement)`, `Autorisations.gestesDeLaSociete()` |
| `base/referentiels.js` | Les lignes des référentiels fermés (autorisations, partages, motifs d'exonération, NAF, taux). | `REFERENTIELS` |
| `base/gestes.js` et `base/gestes/<module>.js` | Le catalogue fermé des gestes qui écrivent : autorisation, portée, jeton, lecture d'un service avant la transaction (`avant`), cible, action, rejeu, forme de la réponse et table du résultat, confirmation. | `GESTES.declarer(nom, definition)`, `GESTES.definition(nom)`, `GESTES.noms()`, `GESTES.sceller()` (par `build.py` seulement) ; les écrans n'en ont que la façade `GESTES_DES_ECRANS` (ci-dessous) |
| `base/serveur.js` | La seule fonction qui écrit. | `serveur(geste, donnees, options)` |
| `base/messages.js` et `messages-fr.json` | Le catalogue des messages. | `Messages.texte(cle, parametres)` |
| `base/horloge.js` | L'heure de la maquette, en UTC. | `Horloge.maintenant()`, `Horloge.avancer(minutes)` (mode test seulement) |
| `base/calendrier.js` | Le seul code qui connaît un fuseau. | `Calendrier.jour(etablissement, instant)`, `Calendrier.minuit(etablissement, jour)`, `Calendrier.libelleHeure(instant, fuseau)` |
| `base/planificateur.js` | Les tâches planifiées de PILIQI (ticket Z, relances, échéances). | `Planificateur.tourner()` |
| `base/empreinte.js` | SHA-256 synchrone, JSON canonique, identifiants déterministes. | `Empreinte.sha256(texte)`, `Empreinte.json(objet)`, `Empreinte.uuid(graine)` |
| `base/numeros.js` | Clés des SIREN, SIRET, IBAN, numéro de TVA. | `Numeros.sirenValide`, `Numeros.siretValide`, `Numeros.ibanValide`, `Numeros.tvaDuSiren` |
| `base/persistance.js` | IndexedDB : surcouche des lignes, journal, rattrapage. | `Persistance.ouvrir()`, `Persistance.ecrire(changements)`, `Persistance.reinitialiser()` |
| `base/onglets.js` | BroadcastChannel et rattrapage au retour sur l'onglet. | `Onglets.annoncer(n)`, `Onglets.ecouter(fn)` |
| `base/services-simules.js` | INSEE, INPI, recommandé, annuaire de l'Ordre, banque, SUPER PDP, VIES, e-mails, application d'authentification (1.11). | `Services.<service>.<appel>()` ; les écrans n'en ont que `Services.insee.etablissements()`, sans argument (`SERVICES_DES_ECRANS`, ci-dessous) |
| `fictif/<module>.js` | Les lignes fictives des tables d'un module. | `FICTIF.ajouter(module, generateur)` |
| `fictif/numeros-fictifs.json` | La liste vérifiée des SIREN, SIRET et IBAN fictifs. | — |
| `demonstration.js` | Ce qui n'existe que pour la démonstration : bandeau, « Qui regarde », « Parcours guidé », « Réinitialiser », « Courriers et e-mails envoyés ». | `Demonstration.comptes()` (seulement ce que « Qui regarde » affiche, ses neuf champs dont `role_etablissement` : jamais l'identifiant ni l'état du mot de passe) |
| `outils/generer_schema.py` (dans `maquette/`) | Lit `cahier/2`, écrit `base/schema.js`. | — |
| `outils/verifier.py` (dans `maquette/`) | Les contrôles de chaque construction (1.16). | — |
| `tests/base/*.test.js` (dans `maquette/`) | Tests Node du moteur, des portées, des autorisations, des gestes. | — |

`build.py` concatène, avant les `app-*.js` et dans cet ordre : `base/empreinte.js`, `base/numeros.js`, `base/schema.js`, `base/sql.js`, `base/declencheurs.js`, `base/declencheurs/p*.js` (ordre des parties), `base/moteur.js`, `base/horloge.js`, `base/calendrier.js`, `base/referentiels.js`, `base/session.js`, `base/lire.js`, `base/lectures-permises.js`, `base/autorisations.js`, `base/messages.js`, `base/services-simules.js`, `base/gestes.js`, `base/gestes/*.js` (ordre des modules), `base/serveur.js`, `base/planificateur.js`, `base/persistance.js`, `base/onglets.js`, `fictif/*.js` (ordre des modules), `demonstration.js`. Il intègre `messages-fr.json`, `tables-en-service.json`, `numeros-fictifs.json` et `seed.json` comme constantes JSON.

**Une seule fermeture.** `build.py` enferme tout cela dans une seule fonction, appelée une fois : la base, les lignes fictives et `demonstration.js`. Leurs noms internes (`__base`, `Moteur`, `SCHEMA`, `FICTIF`, `Persistance`, `DECLENCHEURS`, `Empreinte`, `SqlPredicat`…) ne sont ni des propriétés de `window` ni des noms globaux, sur la page de travail comme sur la page publique.
- Seuls sortent les noms de `NOMS_PUBLICS` (`build.py`) : `ErreurTechnique`, `RefusBase`, `RefusMetier`, `RefusAutorisation`, `Introuvable`, `GESTES`, `serveur`, `Lire`, `LP`, `Autorisations`, `Session`, `Messages`, `Demonstration`, `Horloge`, `Services`, `Recherche` et `Calendrier` (gelé, sans donnée : le jour qu'un instant donne au territoire d'un établissement, que les écrans lisent comme une vue de PILIQI lit la classe Calendrier ; la carte d'une nomination dans l'« À faire » de la société en date le jour).
- `Horloge` n'y est qu'une façade réduite à `maintenant`, `jourUtc` et `avancer` (mode test).
- `GESTES` n'y est qu'une façade gelée (`GESTES_DES_ECRANS`, D2 de la correction du second contrôle) : `definition(nom)` rend du geste son nom et ses espaces seulement, dans un objet gelé (le même à chaque appel), jamais `avant`, la cible, l'action, le rejeu ni la confirmation ; `noms()`, `ESPACES` et `estScelle()` restent ; `declarer` lève, le catalogue scellé. Un écran ne peut donc ni lire le répertoire Sirene par `avant`, ni appeler une action.
- `Services` n'y est qu'une façade gelée réduite à `insee.etablissements()` (`SERVICES_DES_ECRANS`, D3), pour les tuiles de la création d'un établissement : sans argument, elle rend les établissements actifs du SIREN de la société de la session, au seul compte à qui `Autorisations.gestesDeLaSociete()` propose `etablissement.creer` ; un argument, l'absence de session ou un autre compte ne rendent rien (une liste vide gelée). L'entrée d'un SIRET ne se lit que par le serveur.
- La construction échoue quand un nom public manque, ou quand il porte le nom d'une variable des `app-*.js`.
- `window.__piliqi` n'existe qu'en mode test de la page de travail ; la page publique ne l'a jamais.
- Le catalogue se scelle dans la fermeture, après les gestes et les lignes fictives, avant `demonstration.js`. `GESTES.declarer` lève ensuite une `ErreurTechnique` (motif `gestes_scelles`), pour un écran comme pour la console.
- Les tests Node déclarent leurs gestes d'essai avant le scellement (`avantLeScellement` de `tests/base/charger.js` et de `ouvrirUnePage`).
- `tests/publique.js` vérifie, sur les deux pages et avec ou sans `?test=1`, ce qui manque : les noms fermés, le scellement, les clés de la façade `Horloge`, la façade de `GESTES` (nom et espaces seulement, sans `avant`), celle de `Services` (sans argument : la liste au propriétaire, rien avec un SIREN passé, rien à un membre) et les champs de `Demonstration.comptes()`.

### 1.3 Le schéma, tiré de `cahier/2`

`cahier/2` (le dossier `cahier/2-base-de-donnees/`, un fichier par table) est la seule déclaration des tables et de leurs règles. La maquette ne les recopie jamais à la main.

`maquette/outils/generer_schema.py cahier/2-base-de-donnees maquette/demo/base/schema.js` :

1. Lit l'index (`0-index.md`), le tableau de chaque fichier de partie (`partie-NN-….md`, de 1 à 17) et le fichier de chaque table de ces parties (`nom.md` : un en-tête, puis sa description sous « ## Description »), et vérifie que l'en-tête de chaque table dit ce que dit l'index (partie, niveau, nom dans le code existant, état, ce qui change) et que sa description dit le même niveau et le même ancien nom.
2. Lit, pour chacune, dans sa description :
   - le niveau (« - Niveau : X · portée `Y` ») ;
   - les colonnes du tableau « | Colonne | Type | Nul | Défaut | Rôle | » ;
   - les listes « - Unicités : », « - Clés étrangères : », « - Contraintes : », « - Déclencheurs : » (« aucune » ou « aucun » quand elles sont vides).
3. Écarte toute la partie 18 (`0-tables-supprimees.md`) et toute la partie 17, sauf `password_reset_tokens`. Lit la liste des noms polymorphes dans `0-controle-verifier-isolation.md`. Contrôle la section « ## Contrôle de la nuit » qui finit le fichier de chaque table (phrase d'introduction, puis un bloc SQL qui a au moins une requête) sans la mettre dans le schéma ni dans sa version, exige cette section pour toute table d'une société, d'un établissement, d'un lien ou du cabinet, et refuse toute section « ### `table` » restée sous « Contrôles par table » du fichier commun.
4. Écrit `base/schema.js` : `const SCHEMA = Object.freeze({ version: '<sha256 du texte des descriptions des tables lues, chacune sous « ### `nom` », et de la liste des noms polymorphes>', tables: { … } })`, les tables dans l'ordre alphabétique, les clés de chaque objet dans un ordre fixe, une table par bloc, pour que chaque changement se lise dans le diff de git.

Forme d'une table dans `SCHEMA.tables` :

```js
factures: {
  partie: 6,
  niveau: 'etablissement',          // racine, societe, etablissement, lien, lien_etablissement, cabinet, derivee, site, technique
  colonnes: {
    id: { type: 'identite', nul: false, defaut: null },
    etablissement_id: { type: 'bigint', nul: false, defaut: null },
    numero: { type: 'varchar', longueur: 40, nul: true, defaut: null },
    // …
  },
  unicites: [
    { nom: 'factures_etablissement_id_numero_unique', colonnes: ['etablissement_id', 'numero'], ou: null },
    { nom: 'factures_etablissement_id_id_unique', colonnes: ['etablissement_id', 'id'], ou: null },
  ],
  cles: [
    { nom: 'factures_etablissement_id_client_id_foreign', colonnes: ['etablissement_id', 'client_id'],
      table: 'clients', vers: ['etablissement_id', 'id'] },
  ],
  controles: [ { nom: 'factures_devis_d_origine', sql: '(devis_id IS NULL AND …)' } ],
  declencheurs: [ 'factures_cloture_caisse_id_figee', 'garde_documents_emis_factures', 'garde_vente_factures' ],
}
```

Règles de lecture, toutes strictes : une ligne que le script ne sait pas classer arrête le script, avec le numéro de la ligne, et la construction échoue. Le script ne saute jamais une ligne.

- **Types** :
  - `bigint identité` devient `identite` ;
  - `varchar(n)` devient `varchar` avec `longueur` ;
  - `char(n)` devient `char` avec `longueur` ;
  - les autres types se gardent tels quels (`bigint`, `integer`, `smallint`, `boolean`, `date`, `timestamptz`, `text`, `json`, `jsonb`, `uuid`).
  - Un autre type arrête le script.
- **Défauts** :
  - « — » et une case vide valent « pas de défaut » ;
  - `true` et `false` deviennent des booléens ;
  - un nombre devient un nombre ;
  - un texte JSON (`["loyer","electricite"]`) devient sa valeur ;
  - tout autre texte devient une chaîne.
- **Unicités** :
  - « clé primaire (a, b) » donne une unicité de nom `<table>_pkey` ;
  - « nom : (a, b) où prédicat » donne une unicité nommée partielle ;
  - « (a, b) » donne le nom de Laravel `<table>_<a>_<b>_unique` ;
  - une expression `md5(colonne)` (aujourd'hui seulement `ecarts_sirene_motif_unique`) se garde comme `{ expression: 'md5', colonne }` ;
  - le script compte les expressions qu'il rencontre et arrête la lecture si l'une n'est pas `md5(colonne)`.
- **Clés étrangères** :
  - « a → t (id) » et « (a, b) → t (c, d) » donnent le nom de Laravel `<table>_<a>_<b>_foreign` ;
  - le suffixe « ; en cascade » donne `suppression: 'cascade'` ;
  - le script connaît exactement un autre suffixe, « ; clé simple : <raison> ; gardée par `<déclencheur>` », qui déclare une clé simple vers `users (id)` pour un compte de l'autre côté d'un lien entre un cabinet et son client, qu'une clé composée vers `users (societe_id, id)` refuserait, puisqu'il est d'une autre société : la clé se garde dans `SCHEMA` avec son `exception` (raison et déclencheur), et ses contrôles sont ceux de « Contrôles de structure faits par le script » ci-dessous. `remboursements_credit_tva.saisi_par` se déclare ainsi depuis les corrections de `cahier/6` du module 1 (08/12/2026), gardée par `remboursements_credit_tva_compte_de_la_societe_ou_de_son_cabinet`. Tout autre suffixe arrête le script.
- **Contraintes** : « `nom` : `sql` ». Le SQL passe par `SqlPredicat.compiler` (1.4) au moment de la génération (le script appelle Node) ; un prédicat qu'il refuse arrête le script.
- **Niveau** : la correspondance est fermée :
  - Racine donne `racine` ;
  - Société donne `societe` ;
  - Établissement donne `etablissement` ;
  - Lien donne `lien` ;
  - Lien et établissement donne `lien_etablissement` ;
  - Cabinet donne `cabinet` ;
  - Dérivée donne `derivee` ;
  - Site donne `site` ;
  - Technique donne `technique` ;
  - Autre base arrête le script (elle n'existe qu'en partie 18).

**Contrôles de structure faits par le script**, chacun bloquant (`cahier/2` les passe tous aujourd'hui, vérifié pour ce plan) :
- chaque clé étrangère part de colonnes de sa table et vise une table générée, sur les colonnes d'une unicité non partielle ou de la clé primaire de cette table ;
- une table de niveau établissement a `etablissement_id` non nul (RG-BD-03) ;
- une table de niveau société ou cabinet a `societe_id` non nul (RG-BD-02) ;
- une clé d'une table d'un établissement, d'une société, d'un cabinet ou d'un lien vers une table d'un établissement contient `etablissement_id` : clé composée (etablissement_id, …) vers une unicité (etablissement_id, id) (`CLAUDE.md`, point 2) ; seule passe l'ancre, la clé `etablissement_id → etablissements (id)` d'une table d'un établissement qui n'a pas `societe_id` ;
- une clé d'une de ces tables vers une table d'une société porte la société de la ligne : une paire de ses colonnes va de `societe_id`, `cabinet_id` ou `client_societe_id` à la colonne de la société de la cible (clé composée (societe_id, …) vers une unicité (societe_id, id)). Seule passe la clé simple vers `users (id)` que `cahier/2` déclare par le suffixe « ; clé simple : <raison> ; gardée par `<déclencheur>` » : le déclencheur est un déclencheur nommé de la table, jamais d'une famille, et sa phrase refuse tout compte d'une autre société (14 clés aujourd'hui, chacune pour le compte de l'autre côté d'un lien entre un cabinet et son client, listées par `isolation.test.js`). Une déclaration sur une autre clé, sans raison, sans déclencheur, avec un déclencheur absent ou d'une famille, ou sur une clé qui n'a pas à porter de société, arrête le script, comme une clé simple non déclarée (`isolation.test.js`, mutations de `cahier/2`) ;
- aucune clé d'une table du cabinet ne vise une table d'un établissement (RG-BD-05) ;
- l'en-tête de chaque fichier de table dit ce que dit l'index, et la description le même niveau et le même ancien nom ; chaque fichier de partie liste les mêmes tables que l'index ; chaque table de l'index a son fichier, et chaque fichier de table est dans l'index.

Un échec cite le fichier du dossier et sa ligne : `periodes_activite.md, ligne 1 : …`.

Compte attendu aujourd'hui : 215 tables lues, 199 hors partie 18 (celles de « Tables connues »), 192 générées (199 moins six tables techniques de la partie 17 et la table supprimée `controles_livre_cabinet`) ; la correction 7 a ajouté `annulations_preuve_operation`, `annulations_bordereau_detaxe` et `frais_approche_achat`. Le script imprime ce compte. Chaque module qui ajoute ou retire une table dans `cahier/2` donne le nouveau compte attendu, et `verifier.py` le compare.

**Tables en service.** `base/tables-en-service.json` liste les tables que la maquette remplit et écrit, module par module.
- Toutes les tables générées existent dans le moteur dès le module 1.
- Une table hors service refuse toute écriture (`ErreurTechnique('table pas encore en service : <nom>')`) et se lit vide.
- Le dernier module vérifie que la liste est celle de toutes les tables générées.

### 1.4 Le moteur

`base/moteur.js` reproduit ce que fera PostgreSQL 18, règle par règle, dans une transaction.

**Stockage.**
- Chaque table est une `Map` de `id` vers une ligne gelée (`Object.freeze`), avec un index par unicité et un index par clé étrangère entrante (pour refuser la suppression d'une ligne visée).
- `id` d'une colonne `identite` : un compteur par table, qui ne recule jamais, même après une annulation, comme une séquence PostgreSQL.
- Une colonne `uuid` que l'écriture ne donne pas reçoit un uuid (version 4) tiré du secret du jeu de données par le tirage du moteur (`Empreinte.uuidDuTirage(Empreinte.tirage(secret, 'moteur', n))`), jamais calculé depuis l'`id` ni lu dans la demande (1.15) : déterministe pour un secret donné, sans rien qui se devine d'une base à l'autre.

**Transaction.** `moteur.transaction(fn)` :
1. ouvre une surcouche vide (lignes ajoutées, modifiées, supprimées) ;
2. appelle `fn(tx)` de façon synchrone ;
3. si `fn` lève une erreur, jette la surcouche : rien n'a changé, aucun compteur de séquence de document n'avance (les compteurs `identite` avancent, comme en PostgreSQL) ;
4. sinon applique la surcouche aux tables et rend la liste des changements (pour IndexedDB et pour les autres onglets).

`tx` offre `inserer(table, valeurs)`, `modifier(table, id, valeurs)`, `supprimer(table, id)`, `verrouiller(table, id)` (sans effet dans un seul fil ; il existe pour que l'action se lise comme son équivalent de PILIQI, `lockForUpdate`) et les lectures internes `tx.lire(table, filtre)`. Seuls `base/serveur.js` et les actions de `base/gestes/` reçoivent `tx`. `tx.enLectureSeule(fn)` appelle `fn` comme dans une transaction `READ ONLY` de PostgreSQL : toute écriture, tout vidage, tout verrou, tout numéro suivant et tout tirage y lève avant d'agir (`ErreurTechnique`, motif `lecture_seule`), sans qu'aucun compteur n'avance, et met la transaction en échec ; les lectures restent (le serveur y fait ses contrôles, la cible d'un geste et le rejeu, 1.9).

**Ordre de chaque écriture**, le même que PostgreSQL :
1. colonnes connues (une colonne inconnue est une `ErreurTechnique`) ;
2. défauts, longueur des `varchar` et `char`, type (entier sûr pour `bigint`, `integer` et `smallint` dans leurs bornes, date `AAAA-MM-JJ`, instant ISO 8601 en UTC finissant par `Z`, booléen) ;
3. déclencheurs `avant` de la table (BEFORE ROW), dans l'ordre alphabétique de leur nom, comme PostgreSQL ;
4. `NOT NULL`, sur la ligne que les déclencheurs ont pu compléter (PostgreSQL le vérifie après eux) ;
5. contrôles ;
6. unicités ;
7. clés étrangères (sortantes à l'insertion et à la modification, entrantes à la suppression) ;
8. inscription des déclencheurs différés de la table, qui passeront à la fin de la transaction.

Toutes les règles sont immédiates, sauf les déclencheurs que `cahier/2` dit « différé à la fin de la transaction (CONSTRAINT TRIGGER … DEFERRABLE INITIALLY DEFERRED) » (`differe: true`, 1.5) : aujourd'hui `users_administrateur_avec_une_portee` et `affectations_portee_de_l_administrateur`, qui laissent l'action donner à un administrateur ses affectations dans la même transaction que sa création ou que son changement de rôle ou de portée. Le moteur inscrit chacun une fois par écriture faite et le fait passer à la fin de la transaction, avant sa validation, dans l'ordre d'inscription, sur l'état final ; son refus annule toute la transaction, même les écritures faites après ; `charger` les fait passer avec les déclencheurs, et pas sans eux (`declencheurs.test.js`, « déclencheur différé : … »). Aucune unicité ni aucune clé n'est différée : une action insère le parent avant ses lignes, exactement comme l'action de PILIQI le fera.

**Sémantique du NULL de PostgreSQL**, à suivre à la lettre (chaque point a son test Node, module 1) :
- un contrôle passe quand son prédicat vaut vrai **ou inconnu** (NULL) : `x > 0` avec `x` nul passe, `NULL IN (…)` passe ;
- une unicité partielle ne couvre une ligne que si son `où` vaut vrai ;
- dans une unicité, deux NULL sont différents : deux lignes `(etablissement_id, NULL)` ne se heurtent pas ;
- une clé étrangère composée dont une colonne est nulle n'est pas vérifiée (MATCH SIMPLE) ;
- `IS DISTINCT FROM` et `IS NOT DISTINCT FROM` traitent NULL comme une valeur ;
- `AND`, `OR` et `NOT` suivent la logique à trois valeurs.

**Interprète SQL** (`base/sql.js`). La grammaire est fermée : exactement ce qu'utilisent les 176 prédicats de `cahier/2` (148 contrôles et 28 unicités partielles) :
- littéraux (entiers, chaînes entre apostrophes, `TRUE`, `FALSE`, `NULL`), noms de colonnes, parenthèses ;
- comparaisons `=`, `<>`, `<`, `>`, `<=`, `>=` ;
- `AND`, `OR`, `NOT` ;
- `IS NULL`, `IS NOT NULL`, `IS DISTINCT FROM`, `IS NOT DISTINCT FROM` ;
- `IN (…)`, `NOT IN (…)`, `BETWEEN … AND …` ;
- `~` (expression régulière, compilée en `RegExp` JavaScript ancrée telle qu'écrite) ;
- `+`, `-` sur des entiers ;
- les fonctions `num_nonnulls(…)`, `jsonb_typeof(…)`, `substr(texte, début, longueur)`.

Tout autre mot, opérateur ou fonction fait échouer `SqlPredicat.compiler`, donc la génération du schéma : un changement de `cahier/2` qui sort de la grammaire ne passe jamais en silence. Les comparaisons de dates et d'instants se font sur leurs chaînes ISO, qui s'ordonnent comme les valeurs.

**Suppression.**
- Toute clé est `restrictOnDelete` : supprimer une ligne visée est refusé.
- `suppression: 'cascade'` n'est pas codé : les modules 1, 5, 6, 7 et 9 retirent de `cahier/2` les dix « ; en cascade » de leurs tables (voir chaque module), et l'action qui supprime un brouillon supprime d'abord ses lignes, puis le brouillon, dans la même transaction. Le moteur refuse de démarrer si `SCHEMA` contient encore une cascade dans une table en service.

**Séquences des documents.** `tx.numeroSuivant(etablissement_id, type_document, cle_de_periode)` lit et incrémente la ligne de `sequences_documents` dans la transaction. Une transaction annulée ne consomme aucun numéro : la numérotation est sans trou, comme le veut `documents-de-vente.md`.

**Erreurs.**
- `RefusBase({ regle, table, cle_message, parametres })` : une règle de la base refuse. `regle` est le nom de l'unicité, de la clé, du contrôle ou du déclencheur.
- `RefusMetier({ cle_message, parametres })` : une action refuse avant d'écrire.
- `RefusAutorisation({ autorisation })` : une autorisation manque.
- `Introuvable()` : la donnée n'existe pas ou n'est pas dans la portée.
- `ErreurTechnique(texte)` : un défaut de la maquette, jamais montré au visiteur tel quel (1.10).

### 1.5 Les déclencheurs

`cahier/2` ne donne que le nom de chaque déclencheur. Son comportement s'écrit dans `cahier/2`, sous la table, dans une liste « - Ce que font ses déclencheurs : » (une phrase par déclencheur), par le module qui met la table en service, avant de le coder. Les familles se reconnaissent à leur nom et se codent une seule fois.

| Famille | Noms | Nombre aujourd'hui | Ce qu'elle refuse |
| --- | --- | --- | --- |
| `ajoutSeul` | `<table>_ajout_seul_delete`, `_update`, `_truncate` | 107 | toute modification et toute suppression |
| `sansSuppression` | `<table>_sans_suppression_delete`, `_truncate` | 34 | toute suppression |
| `figee` | `<table>_<colonne>_figee` (et `_fige`, `_figes`, `_figees`) | 24 | tout changement de la colonne nommée, une fois remplie |
| `effacementApresExpiration` | `<table>_effacement_apres_expiration_delete`, `_update`, `_truncate` | 15 | toute modification ; une suppression avant la fin de la conservation de la ligne |
| `suppressionApresConservation` | `<table>_suppression_apres_conservation_delete`, `_truncate` | 2 | une suppression avant la fin de la conservation |
| `gardeDocumentsEmis` | `garde_documents_emis_<table>` | 4 | toute modification d'un document émis, hors les colonnes que sa phrase nomme ; toute suppression d'un document émis |
| `gardeVente` | `garde_vente_<table>` | 3 | une vente ou un encaissement au nom du propriétaire qui ne vend pas dans cet établissement, d'un compte d'un cabinet ou d'un expert-comptable de la société ; le module 8 en ajoute un quatrième, `garde_vente_depots_garantie`. |
| `gardeRegimeTva` | `garde_regime_tva_<table>` | 2 | un document de vente d'une société sans régime de TVA choisi, ou membre d'un assujetti unique |

Ces huit familles comptent 191 des 286 déclencheurs de `cahier/2`. Les 95 autres, nommés un par un, s'écrivent dans `base/declencheurs/pNN.js` :

```js
DECLENCHEURS.ajouter('produits_nes_sans_stock', {
  table: 'produits',
  moments: ['insertion'],              // insertion, modification, suppression
  verifier(ancienne, nouvelle, tx) {   // lève RefusBase si la règle est violée
    if (nouvelle.suivi_stock && nouvelle.stock !== 0) {
      throw new RefusBase({ regle: 'produits_nes_sans_stock', table: 'produits', cle_message: 'refus.produits.nes_sans_stock' });
    }
  },
});
```

Un déclencheur nommé est différé (`differe: true`, 1.4) seulement quand sa phrase de `cahier/2` le dit ; une famille ne l'est jamais, et un déclencheur différé ne vaut pas pour le vidage (le registre refuse la déclaration). Un déclencheur ne lit que par `tx.lire` et n'écrit jamais : les écritures qui en suivent d'autres (un mouvement de stock après une ligne d'achat) se font dans l'action, et le déclencheur vérifie qu'elles sont cohérentes. Chaque module liste ses déclencheurs nommés par leur nom, pour qu'un relecteur les compare un par un.

### 1.6 La session et les portées

**Session.**
- `Session.courante()` rend `{ user_id, espace, societe_id, etablissement_id, dossier_id, deux_facteurs_le }`.
- `espace` vaut :
  - `etablissement` : panneau d'un établissement ;
  - `societe` : espace de la société ;
  - `cabinet` : espace du cabinet ;
  - `public` : avant toute connexion ;
  - `lien` : page d'un lien, comme une réponse à un devis.
- La session vit dans `sessionStorage` (clé `piliqi-session`), une par onglet, comme un vrai poste. Une session écrite par un geste ne se lit qu'à la validation de sa transaction ; d'ici là, l'onglet lit la session d'avant, et une session d'un geste annulé que le stockage refuse de remettre et d'effacer ne se lit plus (1.9, étapes 6 et 7).
- Elle ne change que par les gestes `connexion.*`, `espace.ouvrir` et `deconnexion`. Ce sont des gestes du serveur, parce qu'ils sont inscrits (dernière connexion, journal d'audit) ou refusés (compte suspendu).
- Elle porte le numéro des sessions du compte (`users.numero_des_sessions`), reçu à sa connexion, et ne tient que tant qu'il est le même. La suspension, le retrait et l'accès redonné l'augmentent de un, dans la même écriture que le statut ou l'accès : toutes les sessions du compte se ferment aussitôt, dans tous les onglets, et ne reviennent pas à la réactivation ni à la réintégration, qui ne le changent pas (`comptes-et-equipe.md`, « Suspension et retrait » et « Accès perdu »).

**Portée**, calculée par `Session.portee()` à chaque lecture, depuis les tables :

| Espace | Ce qui est dans la portée |
| --- | --- |
| `etablissement` | les lignes de niveau `etablissement` dont `etablissement_id` est celui de la session ; les lignes de niveau `societe` de la société de cet établissement que l'écran a le droit de lire (fournisseurs, par `Lire.ici('fournisseurs')`) ; les lignes `derivee` par leur parent |
| `societe` | les lignes de niveau `societe` et `lien` dont `societe_id` est celui de la session ; aucune ligne d'un établissement hors des lectures permises (1.7) |
| `cabinet` | les lignes de niveau `cabinet` de la société du cabinet, filtrées par les dossiers où le compte a un rôle et par ce que ses rôles ouvrent (`cabinets.md`), sauf pour le propriétaire (tous les dossiers en lecture, hors les données personnelles des salariés) et pour le responsable du dispositif anti-blanchiment (la vigilance de tous les dossiers) |
| `public`, `lien` | rien : seules les lectures permises de cet espace (LP-08 à LP-14) |

**Lectures** (`base/lire.js`). Elles rendent des lignes gelées, **projetées** : aucun identifiant interne ne sort de la base (`isolation-et-lectures.md` ; `cahier/2`, « Désignation d'une ligne »). Chaque ligne se désigne par son `uuid` (ou par son `id` quand la clé primaire est un uuid, comme `notifications`) ; chaque référence vers une autre ligne (clé étrangère, référence polymorphe, colonne d'un compte comme `cree_par`) se rend sous le nom de la colonne sans `_id`, avec l'uuid de la ligne visée quand la session la voit et `null` sinon ; ni `id`, ni colonne `*_id`, ni colonne secrète. Les gestes et les lectures permises gardent un lecteur interne, avec les `id` (`__base.lectures.creer`), qu'aucun écran ne reçoit.

Deux sortes de colonnes se projettent à part, d'après leur déclaration dans `cahier/2` :
- **Références dans une colonne JSON** (« références json : `chemin` → `table` », `[]` pour une liste). Une telle référence se projette comme une colonne : un uuid que la session voit reste, un autre devient `null`, et l'élément d'une liste que la session ne voit pas disparaît de la liste. Un uuid qu'aucune déclaration ne nomme ne s'écrit jamais dans une colonne JSON : un test parcourt toutes les valeurs JSON du monde fictif et des gestes.
- **Colonnes « vue de la société »** : une colonne d'un établissement qui dit quelque chose des autres établissements (`est_etablissement_principal`). Seuls le propriétaire et un administrateur de tous les établissements la lisent ; tout autre compte lit `null`, par `Lire` comme par LP-01, que l'établissement principal soit le sien ou non.
- **Colonnes « vue de l'équipe »** (dans `users` seulement) : une colonne d'un compte que seuls ceux qui gèrent ce compte lisent (`mot_de_passe_est_l_identifiant`). Par `Lire`, le compte lui-même, le propriétaire et, dans le panneau d'un établissement, son responsable pour un vendeur ou un observateur de cet établissement ; par LP-01, le propriétaire seul. Tout autre compte lit `null` (troisième contrôle, LP-01).

| Fonction | Ce qu'elle rend |
| --- | --- |
| `Lire.ici(table, filtre)` | les lignes projetées de la table dans la portée, filtrées par l'objet `filtre` (égalités sur des clés de la projection : une autre clé, comme `id` ou `societe_id`, est une `ErreurTechnique`) puis par la politique de lecture de la table (ci-dessous) |
| `Lire.parUuid(table, uuid)` | la ligne, ou `null` quand elle n'existe pas **ou** n'est pas dans la portée : les deux cas sont indiscernables ; un `id` interne ne désigne jamais rien |
| `Lire.ou(table, predicat)` | les lignes projetées dans la portée pour lesquelles `predicat(ligne)` est vrai |
| `Lire.compter(table, filtre)` | le nombre de lignes dans la portée |

Dans PILIQI, la même règle : les routes et les gestes désignent une ligne par son uuid (`getRouteKeyName()` rend `uuid`), aucun ne reçoit ni ne rend un `id`, et chaque modèle met `id`, ses colonnes `*_id` et ses colonnes secrètes dans `$hidden` ; une ressource d'API ou une réponse JSON ne nomme une autre ligne que par son uuid. Un test de PILIQI parcourt chaque route et chaque geste de chaque type de compte et vérifie qu'aucune réponse ne porte une clé `id`, `*_id` ni une colonne secrète.

**Politiques de lecture.** Dans la portée, certaines lignes ne se montrent qu'à certains comptes : un vendeur sans « Factures : voir celles de toute l'équipe » ne voit que ses factures (`facture.view` et `facture.view_toutes`). Ces politiques se déclarent une fois par table dans `base/lire.js`, comme une policy de PILIQI : `POLITIQUES.factures = (session, ligne) => …`. Une ligne qu'une politique cache est introuvable, avec la même réponse qu'une ligne qui n'existe pas.

**Pages.**
- Une adresse qui vise une donnée introuvable, de n'importe quel établissement ou société, affiche « Page introuvable ».
- Un écran de l'espace courant que le compte n'a pas affiche « Cette page n'est pas ouverte à votre compte. » (`ecrans.md`).
- Un établissement que le compte ne peut pas ouvrir est introuvable, même s'il existe.

**Interdits, vérifiés par `verifier.py`** (1.16, C7) :
- aucun fichier `app-*.js` ne nomme `moteur`, `SCHEMA.tables`, `tx.` ni `__base`, ni rien de ce qui ouvre la base sans portée : `Demonstration.comptes` (les comptes de toutes les sociétés, réservés à « Qui regarde », dans `demonstration.js`), `__piliqi`, `FICTIF`, `Persistance`, `Moteur`, `DECLENCHEURS`, `GESTES.declarer`, `sessionStorage`, `indexedDB`, `Session.brancherStockage`, ni un accès calculé `globalThis[…]`, `window[…]` ou `self[…]` ;
- ni rien qui contournerait cette liste :
  - le code évalué (`Function(`, `eval`, même pris comme une valeur, `import(`, `constructor`, `setTimeout` ou `setInterval` d'un texte) ;
  - `Reflect.` et `defaultView` ;
  - la fenêtre prise comme une valeur, pour en faire un alias, un argument ou une déstructuration : `self`, `window` ou `globalThis` sans membre nommé, `window.top` et ses semblables, `top`, `parent`, `frames` ou `opener`, et `this`, qui la donne au premier niveau d'un script et dans une flèche qui y est écrite ; chaque `app-*.js` commence de plus par `'use strict'`, si bien qu'une fonction n'y reçoit jamais la fenêtre pour `this` (troisième contrôle, F4) ;
  - le compteur du serveur (`__appelsServeur`, `remettreLeCompteur`, `serveur.appels`), que seul l'accès des tests lit et remet ;
  - `Demonstration` hors de `.etat`, `.prete` et `.bandeau`, et `GESTES` hors de `.definition`, `.noms` et `.ESPACES` : ni alias, ni déstructuration, ni chaînage optionnel ;
- seuls `base/lire.js`, `base/lectures-permises.js`, `base/autorisations.js`, `base/declencheurs*`, `base/gestes*`, `base/serveur.js` et `base/planificateur.js` lisent le moteur. Les gestes (`base/gestes.js`, `base/gestes/*.js`) ne le lisent que par la transaction (`tx`) dans leur cible et leur action, et par leurs outils dans leur rejeu ; ils ne nomment jamais `moteur`, même par `__base.moteur()`, qui lirait hors de la transaction et de toute portée ;
- `demonstration.js` le fait aussi, seulement dans `Demonstration.comptes()` et `__piliqi.lire`, nommées dans la liste blanche de `verifier.py` ; `Demonstration.comptes()` désigne chaque compte et sa société par leur uuid, jamais par un id, et ne rend de chaque compte que ce que « Qui regarde » affiche, neuf champs (uuid, nom, rôle dans la société, rôle d'établissement, statut, société, raison sociale, type de société, codes de ses établissements), jamais son identifiant ni l'état de son mot de passe (`demonstration.md`) ; le rôle d'établissement (`role_etablissement` : `responsable`, `vendeur`, `observateur` ou rien) est celui de son affectation, que « Qui regarde » écrit sous le nom (« Responsable », « Vendeur », « Observateur »). La page publique (`build.py --publique`) n'a jamais de mode test : ni `__piliqi`, ni `?horloge=`, ni `Horloge.avancer`, même avec `?test=1` (`tests/publique.js`).

### 1.7 Les lectures permises hors portée

Chaque lecture permise de `isolation-et-lectures.md` (« Seules lectures permises… ») devient une fonction de `base/lectures-permises.js`, une par entrée feuille de la règle (LP-08 en a quatre, une par objet ; LP-65 est la garde de la fonction de LP-29, marquée à part). Chacune :
- vérifie d'abord la session : l'espace, le compte et son rôle, comme le dit la règle ;
- sinon lève `Introuvable`, ou `RefusAutorisation` quand l'écran est de l'espace courant ;
- lit les tables par le moteur, filtrées par société, établissement, lien ou dossier ;
- ne rend que les champs que la règle nomme (un objet construit champ par champ, jamais une ligne entière), chaque ligne désignée par son uuid ;
- a son test Node d'isolation (module qui la crée) : les champs rendus et rien de plus, le filtre, le refus hors de la portée, une autre société et un autre établissement.

Numérotation : une ligne par entrée feuille de la règle (les puces de deuxième niveau, et les puces de premier niveau sans sous-puce), dans l'ordre de `isolation-et-lectures.md`. Le numéro d'une entrée ne change pas quand la règle en ajoute une : la nouvelle prend le numéro qui suit le plus grand. LP-62 à LP-65 sont ainsi les trois entrées de « Société » ajoutées le 08/12/2026 (franchise en base, remboursement forfaitaire agricole, CA3 notées) et la puce « jamais » des graphiques, séparée de LP-29.

| N° | Fonction | Objet (lecteurs, ce qui est lu, filtre, champs rendus) | Module |
| --- | --- | --- | --- |
| LP-01 | `LP.adminEtablissementsEtMembres()` | Espace d'administration (espace `societe`), pour le propriétaire et, dans sa portée, un administrateur : la liste et le tableau de bord des établissements et des membres. Lit `etablissements`, `periodes_activite`, `affectations` et `users`, filtrés par la société de la session et la portée d'administration du compte. Rend, pour chaque établissement de la portée : uuid, code, nom, ville, territoire, statut, motif de fermeture, « Je vends moi-même ici », les six activités, une période d'activité ouverte ou non, le jour de sa fermeture (`ferme_le` : pour un établissement fermé, la fin de la dernière de ses périodes d'activité au calendrier de son territoire, par `Calendrier.jour` de `base/calendrier.js`, « AAAA-MM-JJ », jamais l'instant ; `null` pour un établissement ouvert, fermé sans période d'activité ou sans territoire), le nombre de ses responsables, vendeurs et observateurs actifs, et `est_etablissement_principal` (vue de la société, 1.6) au propriétaire et à l'administrateur de tous les établissements seulement, `null` pour les autres. Rend, pour chaque compte géré (pour le propriétaire : les administrateurs et les membres ; pour un administrateur : les membres de sa portée ; jamais le propriétaire lui-même ni l'expert-comptable de la société) : uuid, nom, rôle dans la société, rôle et établissement (uuid) d'un membre, établissements (uuid) d'un administrateur d'une sélection, statut, dernière connexion, et `mot_de_passe_est_l_identifiant` (vue de l'équipe) au propriétaire seulement, `null` pour un administrateur. Hors de l'espace de la société : `Introuvable` ; un autre compte de cet espace : `RefusAutorisation`. | 1 |
| LP-02 | `LP.adminFacturesAEncaisser()` | Tableau de bord de l'espace d'administration, pour le propriétaire et, dans sa portée, l'administrateur qui voit toutes les factures de l'établissement : pour chaque établissement de la portée où la personne voit toutes les factures, le nombre, le restant dû et le retard des factures à encaisser, en centimes, lus des factures et de leurs paiements filtrés par cet établissement ; aucun nom de client ni numéro de document. | 6 |
| LP-03 | `LP.adminAvoirsNonUtilises()` | Même tableau de bord, pour le propriétaire et, dans sa portée, l'administrateur qui voit les avoirs de l'établissement : pour chaque établissement de la portée où la personne voit les avoirs, le nombre et le montant restant, en centimes, des avoirs non utilisés, lus des avoirs filtrés par cet établissement ; aucun nom de client ni numéro de document. | 6 |
| LP-04 | `LP.adminChosesAFaire()` | Même tableau de bord, mêmes lecteurs : pour chaque établissement de la portée, le nombre des choses à faire par groupe (preuves d'exonération et visas de détaxe, brouillons de facture, devis, achats et inventaires à valider, pièces du fournisseur manquantes, stock négatif ou bas), chaque groupe compté seulement dans un établissement où la personne voit les documents qu'il compte ; des nombres seulement, aucun nom de client ni numéro de document. | 5 (complétée aux modules 6 et 7) |
| LP-05 | `LP.adminLesCaisses()` | Page « Les caisses » de l'espace de la société, pour le propriétaire et, dans sa portée, l'administrateur : de chaque établissement de la portée où la personne voit les relevés de toute l'équipe, les relevés de caisse (nom figé du vendeur, période, mode de fermeture, nom figé de qui l'a fermée, totaux du relevé) et les caisses encore ouvertes (nom du vendeur), filtrés par cet établissement. | 6 |
| LP-06 | `LP.adminFournisseurs()` | Page « Fournisseurs » de l'espace de la société, pour le propriétaire et l'administrateur coché « Gérer les fournisseurs de la société » : chaque fournisseur de la société, archivé compris, filtré par la société de la session ; l'établissement de sa création et celui de sa dernière modification, avec le nom figé de leur auteur, seulement quand cet établissement est dans la portée (« La société » pour une fiche née dans l'espace de la société ; rien d'une écriture faite dans un établissement hors de la portée, ni cet établissement, ni son auteur, ni sa date) ; pour chaque établissement de la portée, le nombre et le montant hors taxe des achats validés et des avoirs fournisseur émis de ce fournisseur et le jour de son dernier achat validé ; aucun autre document, ni nom, ni nombre, ni montant d'un établissement hors de la portée. | 4 (complétée au module 5) |
| LP-07 | `LP.caissesOuvertesAilleurs()` | Caisses, pour un compte autorisé à vendre dans plusieurs établissements de sa société : ses caisses encore ouvertes dans les autres établissements de la société, filtrées par ce compte et par sa société, pour qu'il n'en tienne qu'une à la fois ; aucune caisse d'un autre compte. | 6 |
| LP-08 | `LP.connexionCompte()`, `LP.connexionPostesReconnus()`, `LP.connexionTransmission()`, `LP.connexionConfirmationAdresse()` | Espace `public`, avant qu'aucune société ne soit ouverte, à la connexion (quatre fonctions, une par objet) : le compte que désigne un identifiant ou l'adresse de connexion d'un propriétaire ; les postes reconnus des établissements de ce compte que désigne le témoin du navigateur ; la demande de transmission de la propriété que désigne son lien ; le compte dont le lien confirme une adresse de connexion. Chacune ne lit que la ligne désignée, sans aucune autre donnée de la société. | 2 |
| LP-09 | `LP.codesCourrierActifs()` | Espace `public`, pages du code du courrier recommandé : les codes encore actifs du SIREN saisi pour le motif de la page (la vérification ou une procédure de l'éditeur), filtrés par ce SIREN et ce motif, comparés à leur empreinte ; rend seulement si le code saisi est bon, rien d'un code ni de la société. | 2 |
| LP-10 | `LP.declarationDuCompteExpertComptable()` | À la connexion et pour son nom figé dans l'historique, pour un compte d'expert-comptable d'une société : la déclaration à laquelle ce compte est attaché, lue par lui (le SIREN et la dénomination de son cabinet), et ses autorisations ; rien d'une autre déclaration. | 14 |
| LP-11 | `LP.invitationParLien()` | Espace `lien` : l'invitation d'un cabinet que désigne son lien (le cabinet qui invite, le SIREN, les établissements et les activités que le cabinet a choisis) et, de son dossier, le seul e-mail et le seul téléphone saisis par le cabinet, copiés à l'activation dans la société qui naît ; à l'activation, le seul fait que l'adresse de l'invitation est déjà l'adresse de connexion d'un propriétaire, qui la fait refuser sans rien dire d'autre. | 13 |
| LP-12 | `LP.demandeRattachementParLien()` | Espace `lien` : la demande de rattachement que désigne son lien : le cabinet qui la fait ; jamais la société à laquelle elle s'adresse, qui ne se montre qu'à son propriétaire connecté. | 13 |
| LP-13 | `LP.compteExpertComptableParLien()` | Espace `lien` : le compte d'expert-comptable d'une société que désigne le lien de son mot de passe (le premier, celui d'un accès redonné ou celui qui suit une adresse corrigée), comparé à son empreinte : son nom, la dénomination et le SIREN de sa société, le SIREN et la dénomination du cabinet déclaré et les autorisations de la déclaration, puis, une fois son mot de passe choisi, son identifiant. | 14 |
| LP-14 | `LP.devisParJeton()` | Espace `lien`, avant qu'aucun établissement ne soit ouvert : le lien de réponse à un devis que désigne son jeton et le seul devis qu'il porte, tel qu'il a été envoyé, avec tout ce que son PDF imprime (établissement qui l'envoie, identité de la société et assurance professionnelle, client, lignes avec leur taux, récapitulatif par taux, totaux, validité, conditions de paiement, notes, mentions du dépannage à domicile et droit de rétractation d'un particulier), sans PDF avant sa réponse ; après une acceptation par ce lien, sa confirmation et le PDF du devis signé. | 7 |
| LP-15 | `LP.premiereVenteDeLaSociete()` | Société : le seul fait qu'une première vente existe dans un établissement de la société, filtré par la société ; ni établissement, ni date, ni montant. | 6 |
| LP-16 | `LP.destinatairesNotifications()` | Société : les destinataires des notifications d'un événement de la liste (compte créé par un administrateur, nomination par un administrateur, accès redonné, première connexion) : le propriétaire actif de la société de l'acteur, sauf quand il est l'acteur, filtré par cette société ; chacun désigné par son rôle (`{ destinataire: 'proprietaire' }`), jamais par l'uuid d'un compte ; l'établissement nommé est cherché dans la portée de la session, `Introuvable` sinon, comme un établissement absent. | 1 |
| LP-17 | `LP.adressesDeReception()` | Société, pour attribuer une facture reçue à son établissement : les SIRET, adresses de réception SUPER PDP, codes de routage, adresses et références d'acheteur des établissements de la société, filtrés par la société. | 9 |
| LP-18 | `LP.exportComptableSociete()` | Société, à l'étape 5 : les écritures et les documents de tous les établissements de la société, filtrés par la société, pour l'export comptable de la société produit par le propriétaire ou par l'expert-comptable de la société, et par personne d'autre. | 11 |
| LP-19 | `LP.identifiantsEtablissementsPourTva()` | Société : pour savoir si la TVA d'un écran compte toute la société (le report du crédit), les identifiants de tous les établissements de la société, filtrés par la société ; lecture interne du calcul, jamais montrée. | 10 |
| LP-20 | `LP.depassementChiffreAffaires()` | « À faire » de l'espace de la société, pour le propriétaire et l'administrateur qui peut modifier les réglages fiscaux, au trimestriel : le seul fait que le chiffre d'affaires HT de tous les établissements de la société, ventes nettes des avoirs, dépasse 1 000 000 € sur l'année civile précédente ou 1 100 000 € sur l'année en cours, avec le mois du dépassement ; aucun montant. | 10 |
| LP-21 | `LP.ventesADistanceCumul()` | Société : le cumul, en centimes HT, des ventes à distance de biens et des services électroniques, de télécommunication ou de radiodiffusion à des particuliers d'autres pays de l'Union de tous les établissements de la société, filtré par la société, sur l'année civile précédente et sur l'année en cours (seuil de 10 000 €), et la case datée du seuil dépassé. Dans un établissement, seuls l'avertissement à 8 000 € et le refus de la vente qui ferait dépasser 10 000 €, ou de toute vente à distance l'année qui suit un dépassement, sans aucun montant ni aucun autre établissement ; le cumul ne se lit que dans l'espace de la société, par qui y voit la TVA de la société. | 7 |
| LP-22 | `LP.prorataDeDeduction()` | Espace de la société, par qui y voit la TVA de la société : le prorata de déduction d'une société qui fait à la fois des ventes taxées et des ventes exonérées, calculé pour l'année civile sur les bases hors TVA de ses établissements des territoires de la TVA dont la TVA est devenue exigible dans l'année (opérations ouvrant droit à déduction, export et livraison intracommunautaire comprises, ÷ toutes ces opérations, en centimes, arrondi par excès au centième), et son prorata prévisionnel ; il s'applique aux charges de chaque établissement sans y montrer les ventes d'un autre établissement. | 10 |
| LP-62 | `LP.franchiseEnBaseCumuls()` | Société : les cumuls de la franchise en base de toute la société, en centimes, filtrés par la société (opérations situées en métropole, Corse comprise, en Guadeloupe, en Martinique et à La Réunion, et services, et, pour un avocat, un auteur ou un artiste-interprète, opérations métier et autres opérations, sur l'année précédente et l'année en cours). Dans l'« À faire » de l'espace de la société, pour le propriétaire et l'administrateur qui peut modifier les réglages fiscaux, le seul fait que le plafond de l'année précédente est atteint, sans montant ; dans un établissement, seul le refus de la vente qui dépasse, avec son message, sans montant ni autre établissement ; les cumuls ne se lisent que dans l'espace de la société, par qui y voit la TVA de la société. | 6 (complétée au module 10) |
| LP-63 | `LP.encaissementsForfaitAgricole()` | Société au remboursement forfaitaire agricole, page « TVA » de l'espace de la société, par qui y voit la TVA de la société : la liste des encaissements de l'année civile, restitutions déduites, des livraisons de biens à des clients assujettis de tous les établissements de la société, filtrée par la société (date de l'encaissement, document, client, montant encaissé), à télécharger en PDF et en Excel. | 10 |
| LP-64 | `LP.ca3Notees()` | Espace de la société, par qui y voit la TVA de la société : les CA3 notées par la société, données de la société, filtrées par elle (période, ligne 27 ou crédit à reporter, TVA nette due, date de dépôt, accusé de la DGFiP en pièce jointe). | 10 |
| LP-23 | `LP.etatTgcaSociete()` | Société qui a des établissements à Saint-Martin, page « TVA et TGCA » de l'espace de la société, par qui y voit la TVA de la société : l'état de la TGCA, qui réunit les montants enregistrés de ses seuls établissements de Saint-Martin, filtrés par la société et ce territoire ; jamais dans un établissement. | 10 |
| LP-24 | `LP.ventesEtRecettesSociete()` | Espace de la société, écrans « Ventes » et « Recettes » : pour chaque établissement de la portée où la personne voit ces documents, le résumé de chaque document (numéro, date, établissement, client tel qu'il est écrit sur le document, montants, état), chaque ligne menant au document dans son établissement par son uuid ; dans « Recettes », aussi les recettes arrivées par la banque sans document de PILIQI. | 6 |
| LP-25 | `LP.ventesEtAchatsExpertComptable()` | Page « Ventes et achats » de l'espace de la société, pour l'expert-comptable déclaré, en lecture seule : les pièces des établissements de sa déclaration en cours, sous les cases qu'elle accorde, filtrées par la société, la déclaration en cours, la case et ses établissements, avec les mêmes champs et les mêmes exclusions que LP-39. | 14 |
| LP-26 | `LP.telechargementSociete()` | Téléchargement des documents par période, dans l'espace de la société : les documents des établissements de la portée de la personne qu'elle peut voir, filtrés par ces établissements et par ce qu'elle y voit. | 11 |
| LP-27 | `LP.telechargementExpertComptable()` | Téléchargement des documents par période, pour l'expert-comptable déclaré à qui sa déclaration l'accorde : les documents des établissements de cette déclaration, filtrés par la déclaration en cours et ses établissements. | 14 |
| LP-28 | `LP.telechargementCabinet()` | Téléchargement des documents par période, dans l'espace d'un cabinet vérifié et actif, pour son propriétaire et le signataire, le chef de mission et le collaborateur comptable du dossier d'un client lié qui le lui accorde : les documents des établissements de ce client, filtrés par le lien actif, sa case et les établissements qu'il ouvre. | 14 |
| LP-29 | `LP.graphiquesSociete()` | Chiffres clés et graphiques du tableau de bord, dans l'espace de la société, pour le propriétaire et, dans sa portée, l'administrateur à qui il coche les graphiques : de chaque établissement où la personne voit tous les documents que le graphique compte, des montants agrégés lus par des requêtes filtrées par établissement et limitées aux colonnes nommées ; la carte « Écart des prix d'achat » lit, dans les établissements où la personne voit les achats, les lignes des factures d'achat validées (jour, quantité, coût unitaire net en centimes, nom actuel du produit), par une seule requête filtrée par ces établissements ; aucun nom de client hors des « Meilleurs clients », montrés seulement à qui voit les fiches clients de l'établissement ; le graphique des meilleurs fournisseurs lit en plus, filtrés par la société des établissements comptés et par les fournisseurs de leurs achats, l'identifiant et le seul nom de ces fournisseurs de la société, archivés compris, sans aucun nom d'établissement. | 11 |
| LP-65 | garde de `LP.graphiquesSociete()` (marque `/* LP-65 */` à part) | Chiffres clés et graphiques, jamais, pour un client, à un compte de son cabinet lié ni à son expert-comptable déclaré : ni dans l'espace d'un cabinet, ni sur aucune page de l'espace de la société cliente. La garde lève `Introuvable` pour tout compte d'un cabinet et pour l'expert-comptable déclaré avant toute lecture, et aucune autre fonction ne lit les graphiques d'une société ; rien n'est lu ni rendu. | 11 (garde vérifiée de nouveau au module 14, avec les comptes du cabinet) |
| LP-30 | `LP.chargesPourCabinet()` | Charges de la société, lues par sa société et limitées aux colonnes nommées, dans l'espace d'un cabinet vérifié et actif : celles de « Toute la société » et des établissements d'un client lié qui lui accorde « Charges : voir, ajouter, saisir et valider », avec leurs pièces, filtrées par le lien actif, sa case et les établissements qu'il ouvre ; pour son propriétaire, en lecture, et les membres de l'équipe du dossier de ce client selon leurs rôles (signataire, chef de mission et collaborateur comptable, qui les valident ; assistant, qui les saisit sans les valider ; consultation, qui les voit). | 14 |
| LP-31 | `LP.chargesPourExpertComptable()` | Charges de la société, pour l'expert-comptable déclaré, sous l'autorisation « Charges : voir, ajouter, saisir et valider » : celles de sa société et des établissements de sa déclaration, filtrées par la société et la déclaration en cours, limitées aux colonnes nommées. | 14 |
| LP-32 | `LP.nomsDesFournisseurs()` | Charges de la société, pour proposer le fournisseur d'une charge, à quiconque la saisit : le seul nom des fournisseurs non archivés de la société, filtrés par la société de la charge. | 10 |
| LP-33 | `LP.chargeEnDoublon()` | Charges de la société, pour éviter un doublon : le seul fait qu'il existe dans la société une charge du même fournisseur avec le même numéro de pièce, ou du même fournisseur, du même mois et du même TTC, filtré par la société ; rien de cette charge. | 10 |
| LP-34 | `LP.creditsTvaPourCabinet()` | Déclarations du crédit de TVA de la société, lues par sa société et limitées aux colonnes nommées, dans l'espace d'un cabinet vérifié et actif, pour son propriétaire et les membres de l'équipe du dossier qui lisent les charges de ce client : celles d'un client lié qui lui accorde « Charges : voir, ajouter, saisir et valider », filtrées par le lien actif et sa case ; au tableau de bord du cabinet, avec le type d'activité, le régime de TVA, l'appartenance à un assujetti unique et la date d'arrivée dans PILIQI de chacun de ces clients, le seul fait que la plus récente attend sa vérification. | 14 |
| LP-35 | `LP.creditsTvaPourExpertComptable()` | Déclarations du crédit de TVA de la société, pour l'expert-comptable déclaré : celles de sa société, filtrées par elle, limitées aux colonnes nommées. | 14 |
| LP-36 | `LP.clientsLies()` | Espace d'un cabinet vérifié et actif, pour son propriétaire et, pour chaque client lié, les membres de l'équipe de son dossier : la liste de ses clients liés (dénomination, SIREN, ville du siège, date du lien) et de leurs établissements (nom, code, ville, statut), filtrés par les liens actifs du cabinet et les dossiers du membre. | 13 |
| LP-37 | `LP.identiteClientLie()` | Même espace, mêmes lecteurs : l'identité légale, le type d'activité et les réglages fiscaux communs de chaque client lié, et les autorisations qu'il accorde au cabinet, filtrés par le lien actif. | 13 |
| LP-38 | `LP.facturesAEncaisserClient()` | Tableau de bord du cabinet, pour le propriétaire et les membres dont le rôle lit les pièces : de chacun des établissements que le client lui ouvre avec « Factures : voir toutes celles de l'établissement », le nombre, le restant dû et le retard des factures à encaisser, en centimes, filtrés par le lien actif, sa case et ces établissements ; aucun nom de client ni numéro de document. | 14 |
| LP-39 | `LP.ventesEtAchatsCabinet()` | « Ventes et achats » du dossier d'un client lié, pour le propriétaire et les membres de l'équipe dont le rôle lit les pièces (signataire, chef de mission, collaborateur comptable, assistant, consultation) : les pièces des établissements que le lien ouvre, sous chaque case accordée (factures et tickets, paiements, avoirs, clôtures de caisse, factures d'achat, rachats du livre de police compris avec leur bon signé, et avoirs fournisseur), avec le PDF émis ou le fichier reçu du fournisseur ; filtrées dans la requête comme dans la politique par le lien actif, la case et les établissements ouverts (tous, ou la sélection du lien), limitées aux champs de la pièce, un nom de client ou de fournisseur seulement tel qu'il est écrit sur elle ; jamais une fiche, la valeur du stock, un devis, le registre ni le journal des événements de la caisse, le livre de police, le registre des objets ni la pièce d'identité d'un vendeur. | 14 |
| LP-40 | `LP.partagesDuClient()` | Même espace, selon les partages que le client accorde au lien : sa banque en lecture seule, ses justificatifs déposés et ses factures électroniques reçues, pour les rôles comptables du dossier ; ses données de paie, pour le gestionnaire de paie et le signataire ; son juridique, pour le juriste et le signataire ; le propriétaire du cabinet les lit, hors les données personnelles des salariés ; filtrés par le lien actif et chaque partage. | 15 |
| LP-41 | `LP.identitePourFicheClient()` | Dans un établissement du cabinet, pour créer la fiche client d'un client lié depuis la lettre de mission de son dossier, pour le propriétaire et le membre de l'équipe de ce dossier qui la crée : l'identité légale de ce client (dénomination, SIREN, n° de TVA, adresse du siège), lue par le lien actif, copiée dans la fiche. | 17 |
| LP-42 | `LP.demandesDeLienRecues()` | Pour le propriétaire d'un cabinet : les demandes de lien que des sociétés lui adressent (dénomination, SIREN, ville du siège), filtrées par le cabinet. | 13 |
| LP-43 | `LP.sirenDesDemandesEnvoyees()` | Pour le propriétaire d'un cabinet : le seul SIREN de chaque demande qu'il a envoyée, filtré par le cabinet. | 13 |
| LP-44 | `LP.liensActifsPourFin()` | Pour le propriétaire d'un cabinet, même quand son cabinet n'est plus vérifié : la liste de ses liens actifs (dénomination, SIREN, date du lien), filtrée par le cabinet, pour y mettre fin. | 13 |
| LP-45 | `LP.rechercheCabinetsVerifies()` | Pour le propriétaire d'une société : la recherche des cabinets vérifiés (dénomination, SIREN, code postal et ville du siège), vingt au plus ; jamais un cabinet inscrit qui n'est pas vérifié. | 13 |
| LP-46 | `LP.cabinetQuiDemande()` | Pour le propriétaire d'une société : du cabinet qui lui demande le lien, son identité, son état de vérification et son n° d'inscription à l'Ordre, lus par la demande adressée à sa société. | 13 |
| LP-47 | `LP.rechercheParSirenDeclare()` | Pour le propriétaire d'une société, quand il déclare son expert-comptable ou ajoute une personne à sa déclaration : la même recherche, par le SIREN déclaré, qui refuse de déclarer un cabinet vérifié et invite à le désigner, sans jamais révéler qu'un cabinet de ce SIREN est inscrit sans être vérifié. | 14 |
| LP-48 | `LP.monCabinetIdentiteEtEquipe()` | « Mon cabinet » d'une société liée, tant que le lien est actif, pour son propriétaire et, en lecture, l'administrateur de tous les établissements, lu par le lien et limité aux colonnes nommées : du cabinet lié, son identité, son état de vérification et son n° d'inscription à l'Ordre ; de l'équipe du dossier de la société, le nom et le rôle de chaque membre, avec la qualité vérifiée, le n° d'inscription et le conseil régional du signataire ; jamais une qualité déclarée et non vérifiée, un autre dossier ni le reste de l'équipe du cabinet. | 13 |
| LP-49 | `LP.monCabinetProduction()` | « Mon cabinet », mêmes lecteurs, lu par le lien : la production que le cabinet tient sur ce seul dossier (vue miroir) : exercices, écritures (brouillards marqués « en cours »), banque et lettrage, déclarations en préparation et leur accord, révision, clôture, temps passé, livrables en cours, questions et demandes de documents ; jamais la vigilance anti-blanchiment, la rentabilité, les notes internes ni l'organisation du cabinet. | 16 (complétée aux modules 17 et 18) |
| LP-50 | `LP.monCabinetPaieEtFoyer()` | « Mon cabinet », lu par le lien : les données de paie et le foyer fiscal du dirigeant, pour les seuls comptes que désigne `comptes-et-equipe.md` (le propriétaire ; l'administrateur de tous les établissements qui a l'autorisation « Paie »). | 18 |
| LP-51 | `LP.monCabinetMessages()` | « Mon cabinet », lu par le lien : les fils de messages du dossier, selon les droits sur « Mon cabinet ». | 15 |
| LP-52 | `LP.declarationsEnAttenteDuSiren()` | Quand un cabinet devient vérifié et actif, et chaque heure pour rattraper un rattachement manqué : les déclarations encore en attente de son SIREN dans les autres sociétés (l'identifiant de chacune et de sa société) et les demandes en cours entre chacune de ces sociétés et ce cabinet, pour rattacher chaque déclaration depuis le contexte de sa société et créer ou relier, sans équipe, le dossier de ce SIREN dans le cabinet ; le cabinet n'apprend rien d'une société avant que son lien soit actif, ni une société qu'une autre a déclaré le même SIREN. | 14 |
| LP-53 | `LP.etablissementsOuvertsAuLien()` | Pour inscrire l'événement 130 au journal des événements de chaque établissement d'un client dont les pièces s'ouvrent ou se retirent à un lien ou à une déclaration, y compris quand le geste vient du cabinet (acceptation d'une demande, fin du lien, révocation) : le lien et les identifiants des établissements qu'il ouvre, l'écriture faite depuis le contexte de la société cliente. | 13 |
| LP-54 | `LP.societeDuSirenInvite()` | Pour adresser la demande de rattachement d'un cabinet qui invite un SIREN déjà inscrit : la société qui tient ce SIREN et son type d'activité, jamais montrés ; seul le refus d'inviter le SIREN d'une société inscrite comme cabinet (LP-60) en apprend ce fait au cabinet qui invite. | 13 |
| LP-55 | `LP.invitationsACaducer()` | Pour les rendre caduques : les invitations ouvertes d'autres cabinets pour un SIREN désormais inscrit (identifiant et cabinet seulement). | 13 |
| LP-56 | `LP.dossierDuLienTermine()` | À la fin d'un lien décidée du côté du client : le dossier du cabinet qu'il relie (identifiant seulement), marqué « lien terminé » depuis le contexte du cabinet. | 13 |
| LP-57 | `LP.liensDuCabinetRevoque()` | À la révocation d'un cabinet par l'éditeur ou au constat de sa radiation de l'Ordre : ses liens actifs et, à sa révocation, ses demandes de lien en cours (identifiant, client, état, origine), pour y mettre fin. | 13 |
| LP-58 | `LP.examenExceptionnelSiren()` | Éditeur : l'examen exceptionnel d'un SIREN. | 19 (fonction et test ; l'écran de l'éditeur reste hors de la démonstration publique) |
| LP-59 | `LP.autreInscriptionDuSiren()` | Pour un même SIREN : le seul fait qu'il existe une autre inscription, sans jamais son identité, y compris pour le cabinet qui invite ce SIREN (jamais quand il crée un dossier, qui ne lit aucune société inscrite) et pour la personne qui reçoit le lien de sa demande de rattachement, la demande allant alors au propriétaire de la société inscrite, sans que le cabinet en apprenne rien d'autre tant que le lien n'est pas actif. | 2 (complétée au module 13) |
| LP-60 | `LP.sirenDUnCabinetInscrit()` | Pour un même SIREN, à la place de LP-59 quand ce SIREN est celui d'une société inscrite comme cabinet : le seul fait qu'il l'est, appris par le cabinet qui l'invite (« Ce SIREN ne peut pas être invité par votre cabinet. »). | 13 |
| LP-61 | `LP.codeEtablissementDejaEmis()` | Pour un même SIREN : le seul fait qu'existe un code d'établissement d'une autre société qui a porté un SIRET de ce SIREN, révoquée ou dont l'éditeur a corrigé le SIREN, pour ne jamais redonner un numéro déjà émis sous ce SIREN. | 2 |

`isolation-et-lectures.md` change en même temps qu'une lecture : le module qui change une entrée change sa fonction, son test et cette table. C10 (`verifier.py`) échoue quand le nombre d'entrées feuilles de la section « Seules lectures permises » diffère de `LECTURES_PERMISES_DE_LA_REGLE`, quand cette table saute ou double un numéro, quand une lecture d'un module livré n'a pas sa marque `/* LP-NN */` dans `base/lectures-permises.js`, et quand une marque y vise une lecture absente de cette table ou d'un module pas encore livré.

### 1.8 Les autorisations

`base/autorisations.js` ne connaît aucun rôle par son nom d'écran. Il lit :
- `users.role_societe` ;
- `affectations` (compte, établissement, rôle dans l'établissement) ;
- `autorisations_affectations` (cases d'un compte dans un établissement) ;
- `autorisations_societe` (cases d'un administrateur) ;
- `etablissements.proprietaire_vend` (après le module 1) ;
- et, aux modules 13 et 14, `equipes_dossier`, `autorisations_cabinet`, `etablissements_cabinet`, `partages_dossier`, `comptes_expert_comptable`.

Les référentiels fermés sont des tables de niveau `site` :
- `referentiel_autorisations_etablissement` ;
- `referentiel_autorisations_societe` ;
- `referentiel_autorisations_cabinet` (les huit cases, `cabinets.md`) ;
- `referentiel_partages_dossier` (les cinq partages).

Leurs lignes sont dans `base/referentiels.js`, une seule fois. Le module qui met un référentiel en service écrit ses lignes dans `cahier/2`, sous la table (liste « - Lignes : »), et `verifier.py` compare les deux. Les constantes `AUT`, `AUT_ARTICLES`, `AUT_VENTE`, `AUT_PROPRIO`, `AUT_JAMAIS_VO`, `MODELE_AUT` (`app-auts.js`), `RIGHTS` et `can()` (`app-core.js`), `CROLE` et `scope()` (`app-fin.js`), `droitsEtab()` (`app-etab.js`) disparaissent dans le module qui les remplace (1 pour l'établissement et la société, 13 pour le cabinet).

`Autorisations.peut(cle, cible)` rend vrai ou faux pour le compte de la session ; `cible` donne l'établissement, le dossier ou la ligne visée. `Autorisations.raison(cle, cible)` rend la clé du message qui dit quelle autorisation manque (`ecrans.md` : « Un geste refusé dit quelle autorisation manque »).

Les écrans ne montrent un geste que si la garde du geste lui-même le laisse passer, jamais d'après le nom d'un rôle (S133 ; revue du rebranchement, I1) :
- chaque geste qu'un écran propose sur un compte, sur un établissement ou dans la société déclare sa garde dans le registre `__base.gardes` (`base/gestes/m01.js`) : les tables `compte`, `etablissement` et `societe` (une entrée par geste proposé, avec le nom du geste et sa garde), `casesModifiables` (les cases d'une grille qu'un compte peut changer) et `passe(fn)`, vrai quand la garde ne lève pas ;
- la garde est la fonction même que l'action du geste appelle avant d'écrire : ce que l'écran propose et ce que le serveur accepte ne peuvent pas diverger ;
- `Autorisations.gestesSur(compte, etablissement)`, `Autorisations.casesModifiables(compte, etablissement)`, `Autorisations.gestesSurLEtablissement(etablissement)` et `Autorisations.gestesDeLaSociete()` rendent ce que les gardes laissent passer pour le compte de la session, dans l'espace de la session (`GESTES.definition(geste).espaces`), sur une cible lue dans sa portée ; une cible hors de la portée ne donne rien ;
- une garde appelée pour un écran ne reçoit qu'un lecteur sans écriture (`__base.lecteurSansEcriture`, D6) : `lire`, `un` et `lignes` seulement ; toute écriture (`inserer`, `modifier`, `supprimer`, `transaction`, `preparer`, un numéro, un tirage, un uuid…) lève une `ErreurTechnique` (motif `lecture_seule`) avant d'agir, et `Autorisations` ne change jamais la base ;
- la société propose `etablissement.creer` (propriétaire, ou administrateur autorisé avec l'accès à tous) et `administrateur.creer` (propriétaire seul, société de type « Entreprise », D7) ; « Créer un établissement » et « Créer un administrateur » se montrent par `gestesDeLaSociete()` ;
- un établissement propose `etablissement.modifier.adresse` quand sa voie, son complément et son code postal se modifient : la garde de `etablissement.modifier` sur ces trois champs passe et l'établissement est en diffusion partielle ; la fiche montre alors leur formulaire, et seulement alors ;
- `Autorisations.peut` et `Autorisations.raison` restent la réponse pour une case d'un référentiel ;
- le serveur vérifie de nouveau, toujours.

Tests : `tests/base/gestes-des-ecrans.test.js` fait, sur les données fictives, chaque geste proposé et chaque geste caché, pour chaque compte et chaque cible (gestes de la société compris, `administrateur.creer` avec un jeton) : un geste proposé est accepté, un geste caché est refusé ; il vérifie aussi que l'empreinte de la base (chaque table, lue au moteur) ne change après aucune fonction de `Autorisations`, pour aucune session ni aucune cible, et que le lecteur des gardes lève à toute écriture (D6 : une garde qui écrirait, comme la mutation `mut2` du second contrôle, fait échouer les deux) ; `tests/gestes-montres.js` vérifie en navigateur que chaque écran montre exactement les gestes proposés (« Créer un établissement », « Créer un administrateur », l'adresse tapée d'un établissement en diffusion partielle compris), puis force l'appel d'un geste caché et attend le refus du serveur.

### 1.9 La fonction serveur et son compteur

`base/gestes.js` est le catalogue fermé des gestes qui écrivent. Chaque geste se déclare une fois :

```js
GESTES.declarer('facture.emettre', {
  espace: 'etablissement',               // espace exigé de la session
  autorisation: 'facture.emettre',       // clé d'un référentiel, ou fonction (session, donnees, tx) => clé manquante ou null
  jeton: 'etablissement',                // 'etablissement' (actions_traitees), 'societe' (actions_traitees_de_la_societe) ou null
  avant: null,                           // (donnees, session, enLectureSeule) => lecture asynchrone d'un service simulé, faite avant la transaction, après les contrôles de PILIQI passés par enLectureSeule (facultatif)
  cible(tx, donnees, session, outils) { … },   // geste à jeton : la cible dans la portée et tout contrôle de l'auteur
  action(tx, donnees, session, outils) { … return { type: 'factures', id }; },  // l'état des données, puis les écritures
  rejouer(trace, donnees, session, outils) { … },  // geste à jeton : l'état enregistré du résultat, sans la transaction
  reponse: { numero: 'valeur', client_nom: { colonne: 'client_nom' }, client: { reference: 'clients' } },  // geste à jeton : la forme de son résultat
  resultat: 'factures',                  // geste à jeton dont la forme lit une colonne : la table de la ligne du résultat
  confirmation(reponse) { … },           // le message, sur la réponse mise en forme (facultatif ; sans jeton : (resultat, donnees))
});
```

**Ce que contrôle la cible, ce que reçoit le rejeu.**
- Tout contrôle qui porte sur l'auteur se fait dans `cible` : sa portée, ses autorisations et les cases qu'il peut donner (`au_dela_des_siennes` compris). `cible` tourne pour la demande neuve comme pour le rejeu ; `action` ne contrôle que l'état des données (statut, valeurs saisies, unicité) avant d'écrire. La demande répétée d'un auteur qui a perdu une portée, un droit ou une case reçoit donc exactement la réponse d'une demande neuve (`paiements-et-avoirs.md`, « Demandes répétées »). Chaque geste à jeton de chaque module suit cette règle, et `tests/base/jetons.test.js` a, pour chacun, ses scénarios d'auteur retiré, suspendu, hors de sa portée ou privé d'un droit : chaque droit qu'exige sa cible (lu dans son texte et dans celui des fonctions qu'elle appelle) a le scénario qui le retire, et un geste à jeton ou un droit sans scénario fait échouer le test (troisième contrôle, E1).
- L'action d'un geste à jeton ne contrôle jamais son auteur : C9 (1.16) refuse dans son texte, et dans celui des fonctions du fichier qu'elle appelle, un `RefusAutorisation`, une lecture des droits ou du rôle de l'auteur ou la session des écrans ; à l'exécution, le serveur lui donne une transaction et des lectures qui lèvent quand elles rendent un droit de son auteur (son affectation, une case de son affectation, une autorisation de société). Un geste sans jeton, qui n'a pas de rejeu, contrôle son auteur dans son action.
- Les contrôles du serveur, la cible et le rejeu tournent dans la transaction en lecture seule (`tx.enLectureSeule`, 1.4), comme une transaction `READ ONLY` de PostgreSQL : une écriture, un numéro, un tirage ou un verrou y lève avant d'agir, sans qu'aucun compteur n'avance, même par une transaction que la cible aurait laissée au rejeu. La cible ne rend que des données (ni fonction, ni transaction, ni lecteur, ni objet qui n'est pas simple), vérifiées par le serveur (troisième contrôle, E3).
- `reponse` déclare la forme du résultat d'un geste à jeton, champ par champ, hors de `type`, `id` et `session` :
  - `'valeur'` : des données, que rendent l'action et le rejeu ;
  - `{ reference: '<table>' }` : l'uuid d'une ligne de cette table, ou `null`, que rendent l'action et le rejeu ;
  - `{ colonne: '<colonne>' }` : une colonne de la ligne même du résultat, que le serveur lit lui-même, et que ni l'action ni le rejeu ne rendent. Le geste déclare alors la table de cette ligne (`resultat`), et seulement alors. Le serveur relit la ligne `{ type, id }` du résultat dans la portée de la session et la projette comme `Lire` la montre aux écrans : une colonne « vue de la société » ou « vue de l'équipe » sort `null` au lecteur qu'elle ne nomme pas, jamais lue telle quelle dans la transaction, et une ligne que l'auteur ne voit pas rend `Introuvable`, dès la demande neuve. Au rejeu, la colonne se lit sur la ligne telle qu'elle est alors : un nom changé entre-temps sort changé. La colonne est une valeur de cette ligne que `Lire` montre (`__base.lectures.valeurDeLaLigne`) : jamais `id`, `uuid`, une colonne `*_id` ou une autre colonne de type uuid, une référence vers une autre ligne (comme `cree_par`, qui passe par `{ reference }`), un json qui déclare des références, une colonne secrète, une colonne d'une autre table ni une table sans politique de lecture ; le catalogue refuse la déclaration, et le serveur refuse un résultat d'une autre table que `resultat`.

  Le serveur la tient à la demande neuve comme au rejeu : seuls ses champs sortent, dans l'ordre de la forme ; un autre champ, ou un champ `{ colonne }` que rendent l'action ou le rejeu, est une erreur du code (`refus.base.structure`, rien d'écrit) ; chaque référence se relit dans la portée de la session, `Introuvable` sinon. Un geste à jeton sans forme, ou un geste sans jeton qui en déclare une, ne se déclare pas (troisième contrôle, E2). Un champ `'valeur'` ne porte jamais un uuid, ni dans un texte ni dans une clé, à aucune profondeur, en minuscules comme en majuscules : une ligne se désigne par `{ reference }`, relue dans la portée ; un résultat ne porte jamais une clé symbole, que la forme ne lirait pas ; l'un et l'autre sont une erreur du code (contrôle du correctif).
- Convention : un texte libre tapé par un utilisateur (un nom, un libellé, une note) ne sort jamais dans un champ `'valeur'`, car il peut porter n'importe quoi, un uuid compris, et une saisie que rien n'interdit doit réussir. Il sort par `{ colonne }`, une colonne de la ligne du résultat lue par le serveur comme `Lire` la montre, ou l'écran le relit par `{ reference }` (nom de compte de `compte.creer` et de `administrateur.creer`, décision du 08/12/2026 après `81432ab8`). Le serveur ne peut pas reconnaître un texte tapé : la convention se vérifie à la revue de chaque forme.
- La confirmation d'un geste à jeton se construit sur la réponse mise en forme, `confirmation(reponse)` : exactement ce qui sort (`type` public, `uuid`, champs de la forme, références en uuid, colonnes lues comme `Lire` les montre), jamais sur le résultat brut de l'action ou du rejeu, ni sur les données de la demande. Celle d'un geste sans jeton, qui n'a pas de forme, reçoit toujours le résultat publié et les données, `confirmation(resultat, donnees)`.
- `rejouer(trace, donnees, session, outils)` ne reçoit jamais la transaction (le catalogue refuse un `rejouer` de plus de quatre paramètres), et ne lit jamais le moteur par un autre chemin : aucun fichier des gestes ne nomme `moteur`, même par `__base.moteur()` (C7, 1.16). Il reçoit :
  - `outils.lire`, `outils.moi` et `outils.cible` ;
  - `outils.resultat` : la ligne de la trace, relue par le serveur dans la portée de la session ;
  - `outils.ecritsParLaDemande(table)` : les lignes de la table que cette demande a créées (même `jeton_de_creation` et même `empreinte_de_creation` que la trace, dans la portée du jeton), seulement pour une table qui garde ces deux colonnes (sinon `ErreurTechnique`, motif `jeton`). Les trois filtres comptent : une autre demande peut avoir pris le même jeton dans une autre portée, et le jeton vient du client et l'empreinte ne dépend que du geste et des données, si bien que la même demande faite dans une autre société a le même jeton et la même empreinte ; seule la portée l'écarte (`jetons.test.js`).
- La demande répétée de la création d'un compte rend son identifiant à qui pourrait encore le voir par cette création, sans rien écrire. Le propriétaire et le responsable (pour un vendeur ou un observateur de son établissement) le relisent par `outils.lire`. L'administrateur qui l'a créé, qui ne lit jamais l'identifiant d'un autre compte (`comptes-et-equipe.md`), le relit par `outils.ecritsParLaDemande('identifiants')`, tant que le compte créé reste dans sa portée (`outils.resultat`).

Un geste désigne chaque ligne par son uuid, dans ses données comme dans son résultat : le serveur publie `{ type (nom polymorphe), uuid, … }`, jamais l'`id`, et refuse toute réponse qui porterait une clé `id`, `*_id`, une colonne secrète (1.6) ou une clé symbole, qu'aucune vérification ne verrait.

La liste des gestes qui portent un jeton est celle de `paiements-et-avoirs.md` :
- émission ;
- vente à la caisse ;
- émission de devis ;
- paiement ;
- contre-passation ;
- avoir ;
- envoi ;
- fermeture de caisse ;
- clôture du jour ;
- validation d'achat ;
- dépôt de garantie reçu, rendu ou gardé (module 8).

S'y ajoutent les gestes du prorata de déduction (module 10), que `charges-et-tva.md` soumet aussi au jeton.

`verifier.py` refuse un geste de ces familles sans jeton.

`serveur(geste, donnees, { jeton })` (`base/serveur.js`) rend une promesse. Dans un onglet, les appels passent un par un, dans une file d'attente : un appel ne commence qu'après la fin du précédent. Chaque appel fait, dans cet ordre :
1. s'inscrit au compteur de l'onglet, `{ geste, origine }`, gardé dans `base/serveur.js` : `origine` vaut `geste` pour un clic, `systeme` pour le planificateur, `onglet` pour un rattrapage ; `serveur.appels()` en rend une copie gelée ;
2. contrôle la session (espace exigé, compte actif et non suspendu, double authentification faite quand la règle l'exige) ; sinon `Introuvable` ou `RefusAutorisation` ;
3. contrôle l'autorisation (`Autorisations`) ;
4. appelle `avant` s'il existe (service simulé, asynchrone), avec `enLectureSeule(controle)` : `controle(tx, { lire, moi })` fait, dans une transaction du moteur en lecture seule aussitôt jetée, les contrôles de PILIQI qui ne dépendent pas du service (autorisation, forme et SIREN du SIRET, SIRET pris ou réservé, société, mot de passe) et ne rend que des données ; refusé à ce stade, le geste rend son refus sans lire le service ; le résultat d'`avant` va à l'action dans `outils.service`, jamais dans les données (une donnée du nom d'un champ du service, `repertoire`, est une saisie forgée : `refus.base.structure`), et l'empreinte du jeton reste celle de la demande ; l'action refait les mêmes contrôles dans sa transaction ;
5. ouvre une transaction IndexedDB d'écriture sur `meta`, `lignes` et `journal` (1.13) ; dans son premier rappel, lit `meta.n` et rattrape les changements des autres onglets si `meta.n` est plus grand que le sien ;
6. dans le même rappel, sans aucune attente : `moteur.preparer(tx => …)` (la transaction du moteur, préparée mais pas encore validée), qui, en lecture seule, relit la session et l'autorisation sur les tables à jour, puis appelle `cible` (la cible dans la portée de la session et tout contrôle de l'auteur : un refus ou un introuvable y rend exactement la réponse d'une demande neuve), puis contrôle le jeton (`actions_traitees` ou `actions_traitees_de_la_societe`) :
   - même jeton, même empreinte, même compte et même geste : en lecture seule, le serveur relit lui-même la ligne de la trace (`resultat_type`, `resultat_id`) par `outils.lire` et lève `Introuvable`, comme pour une donnée absente, quand la session ne la lit plus, avant tout appel de `rejouer` ; `rejouer` rend l'état enregistré du résultat, sans rien écrire, et la ligne qu'il rend se relit encore dans la portée (introuvable sinon), comme chaque référence de la forme de la réponse. Un identifiant de connexion que la session ne lit plus, celui d'un vendeur nommé responsable depuis pour le responsable qui l'avait créé, rend la demande répétée introuvable ;
   - même jeton avec une autre empreinte, un autre compte ou un autre geste : `refus.jeton.autre_demande` ;
   - jeton neuf : appelle l'action et inscrit le jeton.

   Toujours dans la transaction préparée, le serveur publie le résultat (`{ type, uuid, … }`, et pour un geste à jeton les seuls champs de sa forme, dans son ordre, chaque colonne `{ colonne }` lue sur la ligne du résultat comme `Lire` la montre), calcule la confirmation sur la réponse mise en forme (sur le résultat publié et les données pour un geste sans jeton) et vérifie la réponse entière (aucune clé `id`, `*_id`, colonne secrète ni clé symbole) : un échec y lève, la transaction se jette et rien n'est écrit. Pour un geste qui change la session, la plume écrit ensuite la nouvelle session dans `sessionStorage`, encore avant la validation : un stockage qui refuse d'écrire jette la transaction, et le refus (`refus.base.structure`, « Rien n'a été modifié ») dit vrai. Jusqu'à la validation, l'onglet lit encore la session d'avant (`Session.courante()`, la portée, les lectures) : aucune lecture ne se fait sous une session qui n'est pas validée (troisième contrôle, N2).

   Un geste à jeton déclare `cible` et `rejouer`, un geste sans jeton ni l'un ni l'autre : le catalogue refuse toute autre déclaration. Un geste à jeton ne change jamais la session : `session: true` avec un jeton ne se déclare pas, car son rejeu n'écrit rien, la session non plus (contrôle du correctif). Un rejeu ne rend donc jamais rien qu'une demande neuve ne rendrait pas à cet instant, à ce compte (F1 de la revue du module 1 et du second contrôle) ;
7. écrit les changements et `meta.n + 1` dans la même transaction IndexedDB, puis valide la transaction du moteur et rend lisible la session écrite ; en cas d'erreur (quota, abandon), jette la transaction du moteur, et la plume remet la session de l'onglet telle qu'elle était avant le geste, l'efface quand le stockage refuse de la remettre, ou, quand il refuse aussi de l'effacer, l'annule en mémoire : l'onglet ne lit alors aucune session jusqu'à la prochaine écriture réussie. Aucune session d'un geste annulé ne reste ouverte ;
8. annonce `n` aux autres onglets ; une annonce qui lève va à la console, jamais à la réponse ;
9. rend la réponse vérifiée à l'étape 6 : `{ ok: true, resultat, rejoue, confirmation }`, ou `{ ok: false, refus: { cle_message, parametres, regle } }`.

Après la validation, aucune étape ne change un succès en refus : tout ce qui peut échouer (confirmation, vérification de la réponse, écriture de la session) se fait avant elle. `tests/base/serveur.test.js` le prouve, section « Rien après la validation ne change un succès en refus » : « une confirmation qui porterait un id, ou qui lève : refus.base.structure, et rien n'est écrit (la réponse se vérifie avant la validation) » ; « une clé symbole ne sort jamais, même d'un geste sans jeton : au premier niveau du résultat, plus bas, dans une liste, non énumérable, ou dans la confirmation ; refus.base.structure, rien d'écrit (contrôle du correctif) » ; « la session s'écrit avant la validation : un stockage qui refuse d'écrire annule toute la connexion, et le refus dit vrai » ; « une validation qui échoue après l'écriture de la session remet la session d'avant » ; « sur IndexedDB plein, la connexion est refusée (refus.base.quota), rien n'est écrit et la session d'avant revient » ; « une annonce aux autres onglets qui lève ne change pas la réponse : ok, écrit, la console le dit ».

L'empreinte de la demande est `Empreinte.sha256(Empreinte.json({ geste, donnees }))` : JSON canonique, clés triées, sans le jeton.

**Le distributeur.** Les écouteurs délégués de `app-ui.js` (clic, envoi, saisie, changement) restent, marqués `aiguillage`. Chacune des fonctions des registres `A`, `F`, `I`, `CH` se marque, au module 1 et en une seule passe (565 fonctions dans les registres de la page, 262 `affichage` et 303 `ecrit`, comptées par `tests/marques.js` ; C9 en contrôle les 603 définitions, une fonction qu'une enveloppe redéfinit comptant à chacune : 601 de premier niveau, 322 `ecrit`, 278 `affichage` et un alias, et 2 définies dans une fonction, `affichage`), et chacun des 23 écouteurs d'événement passe par `ecouter(cible, evenement, gestionnaire marqué)` (10 `affichage`, 10 `aiguillage`, 1 `ecrit`, 2 par un nom marqué) :
- `affichage(fn)` : ne change que l'affichage de données déjà présentes ; n'appelle jamais `serveur` ;
- `ecrit('nom.du.geste', preparer)` : `preparer(evenement)` rend les données ; le distributeur appelle `serveur`, puis affiche le refus ou la confirmation, puis rend la page ;
- `aiguillage(fn)` : seulement pour un écouteur délégué ; il cherche l'élément visé et appelle le gestionnaire marqué du registre qui lui correspond (par exemple, au dépôt d'une ligne glissée, `A.pvglisse`, marqué `ecrit`), sans rien écrire lui-même dans `S` ;
- `ecouter(cible, evenement, gestionnaire, options)` (`app-ui.js`) : le seul branchement d'un écouteur d'événement ; il lève `ErreurTechnique` si le gestionnaire n'a pas l'une des marques ci-dessus (ou `reprendreLaMarque`) ; aucune propriété `on…` ne se pose.

Une fonction non marquée fait échouer la construction (C9), comme un `addEventListener` hors de `ecouter`, une propriété `on…` ou un aiguillage qui écrit dans `S`. Un handler `affichage` qui appelle `serveur` lève `ErreurTechnique` en mode test.

**Gestes de préférence.** Le type d'un graphique, les colonnes d'une liste et le mois choisi sont dans `sessionStorage` par défaut, sans appel. Seules les préférences que `cahier/2` garde en base (`preferences_tableau_de_bord`) passent par `serveur`, en arrière-plan, sans rendre la page de nouveau : l'affichage change aussitôt, et un refus revient en alerte.

**Compteur.** Le compteur des appels de l'onglet est gardé dans `base/serveur.js`, hors de toute portée d'un écran : `serveur.appels()` en rend une copie gelée, et seul `__piliqi.compteur.remettre()` (mode test de la page de travail) le remet à zéro ; le `serveur` des écrans (`build.py`, `SERVEUR_DES_ECRANS`) n'a que son appel et `appels`, et C7 refuse un écran qui nomme le compteur. Chaque test d'un geste d'affichage le remet à zéro, fait le geste et attend une longueur de zéro (`CLAUDE.md`, point 8).

### 1.10 Le catalogue des messages

`maquette/demo/messages-fr.json` : un objet plat, clés en points, valeurs en français, paramètres au format de Laravel (`:nom`).

| Préfixe | Contenu | Exemple |
| --- | --- | --- |
| `refus.<table>.<regle>` | refus d'une règle de la base, un par règle qu'un geste peut atteindre | `refus.clients.clients_etablissement_id_email_unique` : « Un client de cet établissement a déjà cette adresse e-mail. » |
| `refus.autorisation` | autorisation manquante | « Votre compte n'a pas l'autorisation « :autorisation ». » |
| `refus.<domaine>.<motif>` | refus d'une action, avant l'écriture | `refus.vente.societe_non_validee` |
| `refus.jeton.autre_demande` | jeton réutilisé avec un autre contenu | « Cette demande a déjà été envoyée avec un autre contenu. Rechargez la page. » |
| `refus.base.structure` | règle qu'aucun geste ne peut atteindre ; ne s'affiche que si la maquette a un défaut | « Cette opération n'a pas pu être enregistrée. Rien n'a été modifié. » |
| `page.introuvable`, `page.pas_ouverte` | pages | « Page introuvable », « Cette page n'est pas ouverte à votre compte. » |
| `confirmation.<geste>` | confirmation d'un geste réussi | `confirmation.facture.emettre` : « Facture :numero émise. » |
| `avertissement.<motif>` | avertissement qui laisse continuer | `avertissement.stock.vendre_sans_stock` |
| `courriel.<modele>.sujet`, `courriel.<modele>.corps` | e-mails que PILIQI enverrait | `courriel.facture.envoi.sujet` |
| `service.<service>.<statut>` | statuts des services extérieurs | `service.pdp.deposee` |
| `demonstration.*` | textes du bandeau, de « Qui regarde » et du parcours, absents de PILIQI | `demonstration.memoire_seule` |

Règles :
- Chaque clé utilisée par le code existe dans le catalogue, et chaque clé du catalogue est utilisée (`verifier.py`).
- Aucun texte de refus ou de confirmation n'est écrit ailleurs.
- Une `ErreurTechnique` affiche `refus.base.structure` et inscrit le détail dans la console, jamais à l'écran.
- PILIQI copie le catalogue dans `lang/fr.json`, hors les clés `demonstration.*`, et l'affiche par `__('cle', [...])`. Un test de PILIQI compare les deux fichiers ; le tableau `cahier/6` le nomme.
- Le module qui met une table en service écrit les messages de ses règles et fait relire leurs mots dans sa revue.

### 1.11 Les services simulés

`base/services-simules.js`, dans `base/` : il se charge dans Node avec la base, et le serveur le lit pendant un geste. Aucun appel réseau. Chaque service rend ce que rendrait le vrai, avec ses vrais statuts et ses vrais délais. Les délais se montrent comme des dates calculées par `Calendrier` depuis `Horloge`, et le résultat est lisible tout de suite dans la démonstration, avec la phrase « Dans PILIQI, ce courrier arriverait le :date. ».

| Service | Appels | Ce qu'il rend | Module |
| --- | --- | --- | --- |
| INSEE (répertoire Sirene) | `Services.insee.etablissement(siret)`, `Services.insee.etablissements(siren)`, `Services.insee.unite(siren)` | l'entrée d'un SIRET (enseigne, adresse et complément, code postal, code officiel de commune et ville, code d'activité et sa nomenclature, état actif ou fermé, diffusion partielle) ; les entrées actives d'un SIREN ; dénomination, forme, NAF et siège de l'unité ; seulement pour les numéros de `numeros-fictifs.json` (clé `repertoire` de chaque SIRET) ; « inconnu » pour tout autre numéro à la clé juste | 1 (`etablissement`, `etablissements`) ; 2 (`unite`) |
| INPI (RNE) | `Services.inpi.dirigeants(siren)` | dirigeants fictifs | 2 |
| Courrier recommandé | `Services.recommande.envoyer(adresse, objet)` | numéro de suivi, date de dépôt, date de présentation (J+2 jours ouvrés du calendrier) ; le courrier, avec son code, s'affiche dans « Courriers et e-mails envoyés » | 2 |
| Annuaire de l'Ordre | `Services.ordre.rechercher(numero)` | inscrit, radié ou inconnu, pour les membres fictifs | 13 |
| Banque | `Services.banque.operations(compte, du, au)` | opérations fictives déterministes | 10 |
| SUPER PDP | `Services.pdp.deposer(facture)`, `Services.pdp.statuts(id)`, `Services.pdp.recues(societe)` | cycle de vie réel (déposée, émise, reçue, mise à disposition, prise en charge, approuvée, refusée, payée), au rythme du planificateur | 9 |
| E-reporting | `Services.pdp.ereporting(periode)` | dépôt et statut | 9 |
| VIES | `Services.vies.verifier(numero)` | valide ou invalide, avec un numéro de consultation | 4 |
| E-mails | `Services.courriel.envoyer(modele, destinataire, parametres)` | l'e-mail s'ajoute à « Courriers et e-mails envoyés » | 1 |
| Application d'authentification | `Services.authentificateur.code(compte)` | code à six chiffres, affiché dans le bandeau | 2 |

**Le répertoire Sirene au module 1** (revue du rebranchement, F2 ; correction du second contrôle). `etablissement.creer` lit le SIRET saisi au répertoire, et `etablissement.rouvrir` relit celui de l'établissement, avant leur transaction (`avant`), comme PILIQI l'interroge avant la sienne, et seulement une fois passés les contrôles de PILIQI (autorisation, forme du SIRET, SIREN de la société, SIRET déjà pris ou réservé, société, mot de passe) : un geste refusé à ce stade ne lit pas le répertoire (`Services.insee.lectures()` compte les lectures, pour les tests) :
- l'adresse, le complément, le code postal, la commune, la ville, le code d'activité et sa nomenclature viennent du répertoire, jamais de l'écran ; le territoire se lit à la commune du répertoire, à défaut à son code postal ;
- un SIRET inconnu ou fermé au répertoire est refusé, à la création comme à la réouverture (`refus.etablissements.siret_inconnu_au_repertoire`, `refus.etablissements.siret_ferme_au_repertoire`) ; la réouverture acceptée écrit l'instant de cette lecture (`etablissement_verifie_le`) ;
- en diffusion partielle, le répertoire ne diffuse ni la voie, ni le complément, ni le code postal, ni, pour un entrepreneur individuel (catégorie juridique 1000), l'enseigne ; la commune et le code d'activité restent diffusés (insee.fr, « Diffusion des données des entreprises et des établissements » : https://www.insee.fr/fr/information/7456564) ; chaque entrée porte la catégorie juridique de son unité légale ;
- en diffusion partielle, la voie, le complément et le code postal se tapent, à la création comme sur la fiche, le code postal dans le territoire de la commune du répertoire (`refus.etablissements.commune_et_code_postal`) ; la commune et la ville ne changent qu'avec le SIRET (`refus.etablissements.commune_du_repertoire`, dans le geste comme dans le déclencheur `etablissements_adresse_du_repertoire`) ; hors diffusion partielle, rien de l'adresse ne se tape (`refus.etablissements.adresse_du_repertoire`) ;
- tout autre champ que donne le répertoire, et l'entrée du répertoire elle-même (`repertoire`), envoyés par un écran, sont une saisie forgée (`refus.base.structure`, le détail à la console) ;
- une entrée mal formée arrête la page (`ErreurTechnique`, motif `services`) ; `tests/base/services.test.js` les éprouve.

Les statuts qui arrivent plus tard (SUPER PDP, recommandé) se rangent dans une réserve technique du planificateur (`taches_simulees`, une table de la maquette hors de `cahier/2`, de niveau `technique`, qui n'est pas dans `SCHEMA` et que `verifier.py` autorise par son nom seul), puis s'écrivent dans les tables de `cahier/2` par `serveur('planificateur.tourner')`, d'origine `systeme`.

« Courriers et e-mails envoyés » est un panneau du bandeau de démonstration (`demonstration.js`). Il montre chaque e-mail et chaque courrier, le plus récent en haut, avec son destinataire, son objet et son texte. `demonstration.md` veut que les e-mails qui seraient partis s'affichent, et le bandeau est la seule zone qui n'existe que pour la démonstration.

**Connexion de démonstration.**
- Tous les comptes fictifs ont le même mot de passe de démonstration, montré dans « Qui regarde ».
- « Qui regarde » appelle `serveur('connexion.demonstration', { user_id })`. Ce geste fait la même chose que la connexion de PILIQI : dernière connexion, journal d'audit, double authentification marquée faite pour la démonstration.
- La page de connexion (module 2) marche aussi avec l'identifiant et ce mot de passe. Le code de double authentification se lit dans le bandeau.

### 1.12 L'horloge, le calendrier et le planificateur

**Horloge** (`base/horloge.js`).
- `Horloge.maintenant()` rend un instant ISO en UTC : l'ancre fictive plus le temps réel écoulé depuis l'ouverture de la base.
- Ancre et écoulé sont gardés dans `meta`, et l'heure ne recule jamais, même après un rechargement.
- Le jour d'ancrage vaut `2027-12-03` pour la maquette de travail et ses tests, à 9 h 12, heure de Paris, comme `TODAY` et `clock()` aujourd'hui.
- Dans la démonstration publique (construite avec `build.py --publique`), le jour d'ancrage est le jour du visiteur, au premier chargement, puis à chaque « Réinitialiser ».
- En mode test (adresse avec `?test=1`) :
  - `?horloge=2027-12-03T08:12:00Z` fixe l'instant ;
  - `Horloge.avancer(minutes)` avance l'heure ;
  - le temps réel ne compte pas.
- `TODAY`, `clock()`, `tick()` et `S.clock` disparaissent au module 1. Leurs appels deviennent `Calendrier.jour(etablissement, Horloge.maintenant())` ou `Calendrier.libelleHeure(…)`.

**Calendrier** (`base/calendrier.js`). C'est le seul code qui connaît un fuseau (`outillage.md`). Il utilise `Intl.DateTimeFormat` avec le fuseau du territoire de l'établissement :

| Territoire | Fuseau |
| --- | --- |
| métropole | `Europe/Paris` |
| Corse | `Europe/Paris` |
| Guadeloupe | `America/Guadeloupe` |
| Martinique | `America/Martinique` |
| Guyane | `America/Cayenne` |
| La Réunion | `Indian/Reunion` |
| Mayotte | `Indian/Mayotte` |
| Saint-Martin | `America/Marigot` |
| Saint-Barthélemy | `America/St_Barthelemy` |
| Saint-Pierre-et-Miquelon | `America/Miquelon` (heure répétée de 01:00 à 01:59 le premier dimanche de novembre, `outillage.md`) |

Ses fonctions :
- `Calendrier.jour(etablissement, instant)` rend « AAAA-MM-JJ » ;
- `Calendrier.minuit(etablissement, jour)` rend l'instant UTC du minuit local ;
- `Calendrier.libelleHeure(instant, fuseau)` rend « 14 h 05 (heure d'été) » ou « (heure d'hiver) » (AM-13, module 19) ;
- `Calendrier.joursOuvres(depuis, n, territoire)` compte les jours ouvrés (fériés du territoire compris).

**Planificateur** (`base/planificateur.js`).
- Ses tâches sont celles de PILIQI :
  - ticket Z de chaque jour du calendrier à partir de la première vente, même à zéro, tant que l'établissement n'est pas fermé (`caisse-et-clotures.md`) ;
  - factures échues et relances ;
  - devis expirés ;
  - statuts SUPER PDP et recommandé arrivés ;
  - rappels.
- Il tourne :
  - à l'ouverture de la page ;
  - après chaque geste ;
  - toutes les minutes tant que l'onglet est visible ;
  - toujours par `serveur('planificateur.tourner')`, d'origine `systeme`, qui ne compte pas parmi les appels d'un geste d'affichage.
- Chaque tâche est idempotente : elle lit ce qui est fait et ne refait rien.

### 1.13 L'enregistrement dans IndexedDB

Base IndexedDB `piliqi-demonstration`, version 1, trois compartiments (*object stores*) :
- `meta` : une seule entrée, de clé `etat`, qui contient :
  - `version_schema` (`SCHEMA.version`) ;
  - `empreinte_donnees` (empreinte de `seed.json` et des générateurs `fictif/*.js`) ;
  - `jour_ancre` ;
  - `ancre_horloge` ;
  - `n` (nombre de transactions validées) ;
  - `compteurs` (dernier `id` de chaque table) ;
- `lignes` : clé `[table, id]`, valeur la ligne, ou `{ supprimee: true }` ;
- `journal` : clé `n`, valeur la liste des changements de la transaction `n`. On n'y garde que les mille dernières : un onglet en retard de plus de mille recharge depuis `lignes`.

**Surcouche.** IndexedDB ne garde que les lignes écrites depuis la dernière remise à zéro.

À l'ouverture :
1. le moteur reçoit les lignes fictives générées pour le jour d'ancrage (1.15), chargées en bloc sans passer par les déclencheurs ;
2. puis les lignes de `lignes`, appliquées par-dessus ;
3. puis les compteurs de `meta`.

La page reste petite (les données fictives ne sont pas dans le HTML, seulement leur graine) et IndexedDB reste petit.

**Remise à zéro**, avec un message du bandeau qui dit pourquoi :
- quand `version_schema` ou `empreinte_donnees` diffère, c'est-à-dire après une nouvelle construction qui change le schéma ou les données ;
- par « Réinitialiser », qui vide les trois compartiments et l'annonce aux autres onglets.

**Repli en mémoire seule.**
- Chaque accès à IndexedDB est dans un `try … catch`.
- S'il échoue (navigation privée, données du site bloquées, cadre sans origine), la maquette marche en mémoire seule et le bandeau le dit (`demonstration.memoire_seule` : « Votre navigateur ne garde pas cette démonstration : elle repart de zéro à chaque ouverture. »).
- Quota dépassé : la transaction IndexedDB s'abandonne, et le geste est refusé avec `refus.base.quota` (« Le stockage de votre navigateur est plein. « Réinitialiser » remet la démonstration à zéro. »). La table en mémoire n'est pas changée, puisque la transaction du moteur ne s'applique qu'après l'écriture.

Ordre exact, pour que mémoire et disque ne divergent jamais : le moteur calcule la surcouche **sans l'appliquer**, IndexedDB l'écrit, puis, à la fin de sa transaction (`oncomplete`), le moteur l'applique. Si IndexedDB échoue, la surcouche est jetée. En mémoire seule, elle s'applique tout de suite.

`localStorage` ne garde plus que le thème (clair ou sombre). L'état de l'interface d'un onglet est dans `sessionStorage` (clé `piliqi-interface`) :
- route ;
- filtres et choix d'affichage : `audf`, `memf`, `lpSel`, `lpFil`, `regf`, `relj`, `dbF`, `pvCols`, `chf`, `cclf`, `cpt`, `caisJour`, `cabq`, `cabCtx`, `grm`, `grmType`, `graph`, `dl` ;
- brouillons de formulaire : `cabDraft`, brouillon de `etabNew` ;
- position de défilement (`scrollTo`) ;
- avancée du parcours guidé : `tourOpen`, `tourIntro`, `seen`, `vu`.

Aucune donnée de la base n'y entre. La clé `piliqi-demo-state` de `localStorage` est effacée au premier chargement (module 1).

### 1.14 Deux onglets, deux postes

Deux onglets du même navigateur partagent IndexedDB et jouent deux postes. Chaque onglet a sa propre session (`sessionStorage`), donc son compte et son établissement.

- **Sérialisation.** Chaque geste écrit dans une transaction IndexedDB d'écriture sur `meta`, `lignes` et `journal` (1.9, étapes 5 à 7). Le navigateur exécute l'une après l'autre deux transactions d'écriture qui touchent les mêmes compartiments. Le rattrapage, l'action et l'écriture se font dans la même transaction : deux onglets ne valident jamais deux gestes en même temps, sans verrou de plus.
- **Annonce.** Après chaque transaction, `Onglets.annoncer(n)` publie `n` sur `BroadcastChannel('piliqi-demonstration')`. L'autre onglet lit les entrées du `journal` après son propre `n`, les applique à son moteur et rend sa page de nouveau, sans appel au serveur, en gardant la saisie en cours.
- **Repli.** Sans `BroadcastChannel`, chaque onglet rattrape au retour sur l'onglet (`visibilitychange`) et au début de chaque geste (étape 5).
- **Démonstration de la concurrence.** Deux postes envoient le même jeton (double clic) : le second reçoit le résultat du premier. Deux caisses ferment le même jour : la seconde clôture du jour est refusée par l'unicité de `clotures_caisse`. Deux postes émettent une facture au même instant : les numéros se suivent sans trou ni doublon.
- **Limites.** Ce que deux onglets ne prouvent pas (deux vrais postes sur deux machines, verrous de PostgreSQL, `lockForUpdate`) se renvoie aux tests du groupe `concurrence` de PILIQI, nommés dans `cahier/6`.

### 1.15 Les données fictives

**Source.** `seed.json` reste la graine (écritures, banque, pièces, comptes, taux, tables d'exemples). Chaque module écrit `fictif/<module>.js`, qui rend les lignes de ses tables, en ordre de dépendance (parent avant enfant), pour un jour d'ancrage donné : `FICTIF.ajouter('m06', (jourAncre, graine, deja, outils) => ({ factures: [...], lignes_facture: [...] }))`.

**Le secret du jeu de données.** Chaque navigateur tire, à la première ouverture, un secret de 64 chiffres hexadécimaux (`crypto.getRandomValues`), qu'IndexedDB garde dans `meta` avec la base ; en mode test, le secret fixe des tests ; en mémoire seule, un secret neuf à chaque ouverture. Les uuid des lignes fictives et ceux que le moteur tire en sont tirés (HMAC-SHA256 du secret, d'un espace, `fictif` ou `moteur`, et d'un numéro de tirage : `Empreinte.tirage`, `Empreinte.uuidDuTirage`) : deux navigateurs ont deux jeux d'uuid sans rien en commun, et rien ne se calcule depuis un `id`. L'identifiant de connexion d'un compte créé par un geste se tire de même (`tx.tirer()`), jamais des données ni du jeton de la demande : il ne dit rien de ce qui est pris ailleurs (F6 de la revue du module 1). Dans PILIQI, l'uuid vient de `Str::uuid()` et l'identifiant de connexion de `random_int(10000000, 99999999)`, sans rien prendre de la demande ; le tirage passe par un générateur injecté que les tests fixent, et un test vérifie que ce générateur ne reçoit rien de la demande et que la même demande, rejouée sur deux bases vides, tire des identifiants indépendants.

**Règles des générateurs.**
- Déterministes pour un secret donné :
  - le tirage reprend `tirage` de `genEtab` ;
  - les `id` viennent des compteurs du moteur ;
  - les `uuid` viennent de `outils.uuid()`, tirés du secret du jeu de données (espace `fictif`), jamais de l'`id` ;
  - les identifiants de connexion à huit chiffres des comptes fictifs viennent de `Empreinte.sha256` de la graine du compte (ils sont publics : « Qui regarde » les montre).
- L'empreinte des données fictives, qui décide d'une remise à zéro quand un générateur change, se calcule pour le secret de référence (`FICTIF.SECRET_DE_REFERENCE`), le même pour tous.
- Les dates se calculent depuis `jourAncre`, au calendrier de l'établissement.
- Les montants sont en centimes entiers, calculés par les mêmes fonctions de calcul que les gestes (`base/gestes/calculs.js`, module 6), jamais écrits à la main.
- Toutes les adresses e-mail sont sur `.example`.

**Numéros fictifs.**
- `fictif/numeros-fictifs.json` liste chaque SIREN, SIRET et IBAN que la maquette utilise. Pour chacun, il donne :
  - le numéro ;
  - sa nature ;
  - la date à laquelle il a été vérifié absent du répertoire public (annuaire-entreprises.data.gouv.fr pour un SIREN ou un SIRET).
- L'agent qui ajoute un numéro fait cette vérification, la note, et ne met jamais un numéro qui y figure.
- Les IBAN utilisent le code banque `99999`, qui n'appartient à aucune banque, avec une clé RIB et une clé IBAN justes.
- `Numeros.*` vérifie la clé :
  - Luhn pour le SIREN ;
  - Luhn pour le SIRET, sauf la règle de La Poste (SIREN 356000000, somme des chiffres multiple de 5), hors le SIRET de son siège (35600000000048), qui suit la clé de Luhn ;
  - modulo 97 pour l'IBAN ;
  - clé du numéro de TVA : (12 + 3 × (SIREN modulo 97)) modulo 97.
- Il le fait à l'entrée de chaque numéro, dans les générateurs comme dans les saisies.
- `verifier.py` refuse tout numéro de `fictif/` ou de `seed.json` qui n'est pas dans la liste.
- Les numéros d'aujourd'hui sont remplacés au module 1 : '123 456 789' échoue à la clé de Luhn, et '987 654 321', '345 678 912', `SIREN_CAB` '812345678' ainsi que les tirages aléatoires de `genEtab` sont remplacés.

**Chargement.** À l'ouverture, les lignes fictives se chargent en bloc, sans déclencheurs, pour la vitesse. Un test Node du module 1 (`tests/base/donnees-fictives.test.js`) les charge, lui, par le moteur complet, table par table, en ordre de dépendance, avec tous les contrôles et tous les déclencheurs. Il échoue à la première ligne refusée. Il tourne aussi avec un second jour d'ancrage (`2028-03-31`), pour que rien ne dépende du jour.

**Comptes de la démonstration.** Après le module 14, la démonstration a un compte de chaque type. Ce sont les types de compte des tests d'isolation (1.17) :

| Type | Code de test | Compte | Module qui le crée |
| --- | --- | --- | --- |
| Propriétaire d'une société | `P` | `cferrand` (0702), `nlebrun` (0633), `shaddad` (0641), `jmasson` (0655), `jmorel` (0427), `srenaud` (0512), `drak` (0388) | 1 |
| Propriétaire qui vend dans son établissement | `PV` | la boulangère micro-entrepreneuse (nouvelle société, établissement « Revente d'articles » avec articles fabriqués, « Je vends moi-même ici » coché) | 1 |
| Administrateur de tous les établissements | `AT` | `lfontaine` (0641) | 1 |
| Administrateur d'une sélection | `AS` | `lferrand` (0702, FDF) | 1 |
| Responsable | `R` | `hperrin` (MTR), `mjoseph` (LYO) | 1 |
| Vendeur | `V` | `tgirard` (VIN) | 1 |
| Observateur | `O` | nouvel observateur de LYO (0702) | 1 |
| Propriétaire du cabinet | `CP` | `claire` | 13 |
| Signataire | `CS` | `claire` (expert-comptable inscrit) | 13 |
| Chef de mission | `CM` | `paul` | 13 |
| Collaborateur comptable | `CC` | `ines` | 13 |
| Assistant | `CA` | nouvel assistant | 13 |
| Consultation | `CL` | nouveau compte de consultation | 13 |
| Gestionnaire de paie | `CG` | `sarah` | 13 |
| Juriste | `CJ` | `marc` | 13 |
| Responsable du dispositif anti-blanchiment | `CB` | nouveau membre désigné par `claire` | 13 |
| Membre d'un autre cabinet, sans lien | `CX` | propriétaire d'un second cabinet fictif | 13 |
| Expert-comptable déclaré d'une société | `EC` | compte d'expert-comptable de la société 0655, dont le cabinet n'est pas vérifié dans PILIQI | 14 |

**Établissements de la démonstration.** Les six activités ont chacune au moins un établissement :
- revente d'articles ;
- objets d'occasion ;
- restauration ;
- hébergement ;
- chantiers ;
- location.

La TA (`ETUDE-TYPES-D-ACTIVITE.md`, 7.1) ajoute aussi un établissement à `jmorel`, `srenaud` et `drak`, et l'établissement du cabinet. Le module 1 crée les établissements et coche leurs activités. Chaque activité prend ses écrans au module 8.

### 1.16 Les contrôles de chaque construction

`build.py` appelle `maquette/outils/verifier.py` avant d'écrire la page et s'arrête au premier échec, avec un message qui dit quoi corriger.

| N° | Contrôle | Échec quand |
| --- | --- | --- |
| C1 | Schéma | `generer_schema.py` relancé en mémoire ne rend pas, octet pour octet, le `base/schema.js` du dépôt (« le schéma de la maquette n'est plus celui de `cahier/2` : relancer `generer_schema.py` et relire le diff ») |
| C2 | Compte des tables | le nombre de tables générées n'est pas celui que le dernier module a noté dans `verifier.py` |
| C3 | Tables en service | une table de `tables-en-service.json` n'existe pas dans `SCHEMA` |
| C4 | Déclencheurs | un déclencheur d'une table en service n'est ni d'une famille ni dans le registre ; un nom du registre n'est dans aucune table |
| C5 | Cascades | une clé `en cascade` dans une table en service |
| C6 | Messages | une clé `refus.*`, `confirmation.*`, `avertissement.*` ou `courriel.*` utilisée sans être définie, ou définie sans être utilisée ; une règle d'une table en service qui n'a ni son message `refus.<table>.<règle>` ni sa ligne de nature « structure » dans `cahier/6` (1.19), ou qui a les deux ; une ligne « métier » sans ce message au catalogue ou dont la colonne Message en donne un autre ; une ligne « structure · précontrôle » dont la clé n'est pas au catalogue, n'est pas écrite par le code ou est `refus.base.structure` ; une ligne « structure · <raison> » dont la raison n'est pas l'une de `RAISONS_DU_MESSAGE_GENERIQUE` de `verifier.py` (désignation, référence lue, valeur du code, préparée par le geste, figée, jamais supprimée, hors du module, référentiel) ou dont le message n'est pas `refus.base.structure` ; une ligne d'une règle qu'aucune table en service n'a ; `cahier/6` absent ; une clé `refus.*` ou `page.*` du catalogue qui n'est pas classée exactement une fois dans `cahier/6` : dans la colonne Message d'une ou de plusieurs règles (un précontrôle peut en donner plusieurs, chacune au catalogue et écrite par le code), ou sur une seule ligne de « Contrôles hors de la base » ou de « Tenues par le type de leur colonne » (1.19), jamais aux deux ; une ligne de ces sections pour une clé absente du catalogue |
| C7 | Lectures directes | un `app-*.js` qui nomme `moteur`, `SCHEMA.tables`, `tx.`, `__base`, `Demonstration.comptes`, `__piliqi`, `FICTIF`, `Persistance`, `Moteur`, `DECLENCHEURS`, `GESTES.declarer`, `sessionStorage`, `indexedDB`, `Session.brancherStockage`, `globalThis[`, `window[` ou `self[`, ou ce qui contournerait cette liste (1.6 : code évalué, `eval` même pris comme une valeur, `import(`, `Reflect.`, `defaultView`, la fenêtre comme une valeur, `this` compris, `Demonstration` ou `GESTES` hors de leurs membres permis), ou le compteur du serveur ; un `app-*.js` qui ne commence pas par `'use strict'` ; `demonstration.js` qui nomme `moteur`, `SCHEMA.tables`, `tx.` ou `__base` hors de sa liste blanche (`Demonstration.comptes`, `__piliqi.lire`) ; un fichier des gestes (`base/gestes.js`, `base/gestes/*.js`) qui nomme `moteur`, même par `__base.moteur()` |
| C8 | `S` | `S.<clé>` lu ou écrit pour une clé que le module a migrée (liste dans `verifier.py`, complétée par chaque module) |
| C9 | Gestes | une fonction des registres `A`, `F`, `I`, `CH` non marquée `affichage` ou `ecrit` (celle qui suit un commentaire comprise) ; un `ecrit` vers un geste absent du catalogue ; un geste à jeton obligatoire sans jeton ; un écouteur d'événement branché ailleurs que par `ecouter(cible, evenement, gestionnaire)`, ou en propriété `on…`, ou en attribut `on…=` d'un gabarit HTML (entre guillemets ou sans, en majuscules ou en minuscules, après un `>` d'une expression `${…}` du gabarit), ou dont le gestionnaire n'est pas marqué `affichage`, `ecrit`, `reprendreLaMarque` ou `aiguillage` (un aiguillage ne fait qu'appeler le gestionnaire marqué d'un registre et n'écrit rien dans `S`) ; l'action d'un geste à jeton qui contrôle son auteur (`RefusAutorisation`, droits ou rôle de l'auteur, session des écrans), directement ou par une fonction du fichier, ou un geste dont la définition n'est pas un objet écrit sur place (1.9) |
| C10 | Lectures permises | nombre d'entrées feuilles de la règle différent de `LECTURES_PERMISES_DE_LA_REGLE` ; un numéro de la table 1.7 absent ou en double ; une lecture d'un module livré sans sa marque `/* LP-NN */`, ou une marque hors de la table ou d'un module à venir |
| C11 | Correspondance | `cahier/6` absent, ou sans l'une de ses sections « Ce que la maquette ne prouve pas », « Ce que les règles disent que la base refuse », « Contrôles hors de la base », « Tenues par le type de leur colonne » et « Démonstration seule » ; une règle d'une table en service sans ligne dans `cahier/6`, ou une ligne de `cahier/6` sans règle dans `SCHEMA`, pour une table qui n'est pas en service, en double, d'une autre sorte que dans `SCHEMA`, hors de la section de la partie de sa table, ou illisible (1.19), une ligne des deux sections des clés hors de la base comprise ; une ligne de la section des phrases qui nomme une règle absente de `SCHEMA` ; un test cité (« `fichier.test.js` · « nom » ») absent de `tests/base/` sous ce nom exact, tel que `node --test` l'écrit, lu statiquement : un titre écrit en toutes lettres dans son fichier, un nom recomposé depuis les mêmes données que le test (les cas de `regles.test.js`, les clés qu'éprouve `cles-de-la-societe.test.js`, les noms de `SCENARIOS` de `gestes.test.js`, pour lesquels le gabarit « scénario : ${nom} » ne vaut pas motif), ou un titre composé par un autre gabarit qui écrit au moins une lettre hors de ses `${…}` ; un gabarit que `verifier.py` recompose, absent de son fichier ; la ligne d'une clé qu'éprouve `cles-de-la-societe.test.js` qui ne cite pas son test. Le sens « phrase « la base refuse » des règles sans sa ligne » attend que la branche porte les règles de l'éditeur à jour : `verifier.py` le dit dans `NOTES` |
| C12 | Refus testés | une règle d'une table en service, de nature « métier », sans cas de refus dans `tests/base/cas/` |
| C13 | Numéros | un SIREN, un SIRET ou un IBAN de `fictif/` ou de `seed.json` absent de `numeros-fictifs.json`, ou dont la clé est fausse |
| C14 | Référentiels | lignes de `base/referentiels.js` différentes de la liste « - Lignes : » de la table dans `cahier/2` |
| C15 | Taille | page de plus de 8 Mo (le plafond d'un artifact est de 16 Mo ; la moitié laisse la place aux modules suivants) |
| C16 | Cahier des tests | une puce de règle de `.claude/rules/` ou de `CLAUDE.md` sans sa ligne au registre de `cahier/7` (`registre.md`), une ligne du registre mal formée ou qui renvoie à un fichier ou à un lot absent, ou un nom de test de PILIQI de `cahier/6` sans entrée dans `cahier/7` (`outils/registre_cahier7.py`) |
| C17 | Reprise du code existant | un chemin de la liste de référence figée (`cahier/8-reprise-du-code-existant/0-liste-de-reference.txt` : les 2109 chemins du code existant, triés, sous un en-tête qui dit le commit du code, `860014ae`) n'a pas sa ligne dans `cahier/8-reprise-du-code-existant/`, ou l'a deux fois ; un chemin cité en première colonne n'est pas dans la liste figée ; `cahier/8` ou la liste figée absents, vides, sans commit dans leur en-tête, mal triés ou en double ; tant que le code n'a pas commencé (`LE_CODE_A_COMMENCE` de `verifier.py`, que L01 passe à `True`), la liste figée n'est pas celle de `git ls-files` à la racine du dépôt (hors `maquette-et-cahier/`, `.claude/`, `notes/` et `CLAUDE.md`), dans un sens ou dans l'autre, ou `git ls-files` échoue (décision de l'éditeur du 08/12/2026 : PILIQI part du code existant) |
| C18 | Tests existants | un test de `tests/` (PHPUnit ou Pest) sans entrée, ou avec deux, dans `cahier/7-tests-de-piliqi/tests-existants/` au chemin miroir de son fichier ; une entrée d'un test qui n'existe pas, sans sort ou sans module ; un fichier de `tests/` sans fichier miroir ou sans « Sort du fichier » ; une entrée gardée, adaptée ou remplacée d'un module écrit dont la clé n'est pas une entrée de son fichier de `cahier/7` ; dans l'autre sens, par la ligne « Tests existants repris » des entrées : un test gardé, adapté ou remplacé d'un module écrit qu'aucune entrée ne cite ou que plusieurs citent, une citation mal formée, d'un test ou d'un fichier absent de `tests/`, d'un test retiré, une méthode citée en description ou un test Pest cité en méthode, un test cité deux fois par une entrée, une citation par une entrée que la clé du test ne nomme pas |

### 1.17 Les tests

Les tests de la maquette se lancent sur la machine (`nouveau-piliqi.md`). `maquette/run-all.sh` est réécrit au module 1 :
- `set -euo pipefail` ;
- d'abord la reconstruction de la page de travail et de la page publique (C0 à C18), puis `node --test 'tests/base/*.test.js'` ; chaque étape se lance même après l'échec d'une autre, pour que tout s'affiche ;
- puis les tests en navigateur, lancés quatre à la fois (`xargs -P 4`), chacun avec sa sortie dans `out/<test>.log` et son code de sortie dans `out/<test>.code` ; leur liste est écrite en entier dans le script (`TESTS_EN_NAVIGATEUR`), et un nouveau test en navigateur s'y ajoute dans le même envoi ;
- chaque test en navigateur sort avec le code 1 au moindre échec ; un test que la reconstruction n'a pas pu servir compte comme un échec ;
- le script finit en échec si un seul test échoue, et imprime la liste des échecs ; il ne dit « TOUT EST VERT » qu'avec le code 0.

Le module 1 l'a réécrit ainsi (revue du rebranchement, I3.12) : avant, vingt-sept tests en navigateur n'avaient aucun code de sortie ou n'étaient pas comptés.

**Tests Node** (`maquette/tests/base/`, rapides, sans navigateur) :

| Fichier | Ce qu'il prouve |
| --- | --- |
| `sql.test.js` | chaque élément de la grammaire ; chaque prédicat de `cahier/2` se compile ; logique à trois valeurs ; un mot hors grammaire est refusé |
| `moteur.test.js` | types, `NOT NULL`, longueurs ; sémantique du NULL (1.4, un test par point) ; unicités simples, composées, partielles, `md5` ; clés simples et composées, MATCH SIMPLE ; suppression refusée d'une ligne visée ; annulation complète d'une transaction ; ordre des contrôles ; compteurs `identite` qui avancent même annulés ; numéros de document sans trou après une annulation |
| `declencheurs.test.js` | chaque famille sur une table qui la porte |
| `regles.test.js` | pour chaque table en service, chaque règle : le cas permis et le cas refusé, avec la clé du message attendu, lus dans `tests/base/cas/<table>.js` |
| `isolation.test.js` | la matrice d'isolation (ci-dessous) ; les clés simples déclarées de `SCHEMA`, exactement, celles que le contrôle de nuit des clés simples de `cahier/2` excepte, et chaque mutation de `cahier/2` qui arrête la génération (1.3) |
| `cles-de-la-societe.test.js` | généré depuis `SCHEMA` et `tables-en-service.json` : chaque clé en service vers une table d'une société ou d'un établissement, pointée sur la ligne d'une autre société (ou d'un autre établissement de la société, puis d'une autre société), est refusée par la base, par cette clé, ou, pour une clé simple déclarée, par son déclencheur ; une clé qu'il ne peut pas éprouver (table visée sans ligne d'ailleurs ni fabrique) le fait échouer, sous son nom |
| `gestes.test.js` | la matrice des gestes par type de compte (ci-dessous) |
| `gestes-des-ecrans.test.js` | sur les données fictives, pour chaque compte et chaque cible, chaque geste que `Autorisations` propose est accepté par le serveur et chaque geste qu'il cache est refusé (1.8) |
| `services.test.js` | le répertoire Sirene simulé : chargement, forme et type de chaque champ, nomenclature, état, diffusion partielle, SIRET en double, `etablissement` et `etablissements`, façade des écrans (1.11) |
| `jetons.test.js` | même jeton et même contenu : un seul enregistrement, même résultat ; même jeton et autre contenu : refus ; jeton d'un autre établissement : sans effet sur celui-ci |
| `lectures-permises.test.js` | chaque LP : ce qu'elle rend pour un compte permis, champ par champ (aucun champ de plus) ; l'introuvable pour chaque compte non permis |
| `donnees-fictives.test.js` | chargement par le moteur complet, deux jours d'ancrage |
| `persistance.test.js` | rejoue un journal de changements sur un moteur neuf et retrouve les mêmes tables (sans IndexedDB : la fonction d'application est pure) |

**Fichiers de cas** (`tests/base/cas/<table>.js`). Le module qui met une table en service écrit son fichier de cas. Il donne :
- une ligne valide (`valide(contexte)`) ;
- pour chaque règle de la table, au moins une modification qui la viole et une qui la respecte de justesse, de part et d'autre de la limite (`CLAUDE.md`, point 3) ;
- le nom de la règle et la clé de message attendus.

C12 vérifie qu'aucune règle « métier » ne manque.

**Matrice d'isolation** (`isolation.test.js`). Les attentes s'écrivent dans `tests/base/attendus/isolation.json`, depuis les règles, jamais depuis le code. Pour chaque table en service, le test croise chaque type de compte (1.15) avec chaque position de la ligne :
- dans son établissement ;
- dans un autre établissement de la même société ;
- dans une autre société ;
- chez un client lié au cabinet, case cochée ;
- chez un client lié au cabinet, case non cochée ;
- dans un établissement non ouvert au lien ;
- chez un client non lié ;
- dans un autre cabinet.

Pour chaque croisement, il fait quatre essais :
- `Lire.parUuid`, `Lire.ici` et `Lire.compter` : visible ou introuvable, et projetée (ni `id`, ni `*_id`, ni colonne secrète) ;
- un geste qui écrit en visant cette ligne : permis, ou refusé avec la même réponse qu'une ligne qui n'existe pas ;
- une saisie qui vise la ligne par son uuid dans un formulaire forgé, par exemple le client d'un autre établissement : refusée, en introuvable, par la portée, avant même la clé composée ; la même saisie par l'`id` interne de la ligne, visible ou non : introuvable aussi ;
- la même saisie avec un uuid qui n'existe pas : même réponse, mot pour mot.

**Matrice des gestes** (`gestes.test.js`). `tests/base/attendus/gestes.json` dit, pour chaque geste du catalogue et chaque type de compte, « permis » ou la clé de refus attendue, d'après `.claude/rules/`. Le test fait le geste pour chaque compte, sur des données fictives, et compare.

**Tests en navigateur** (`maquette/tests/*.js`, Playwright) :
- chaque geste de chaque écran du module : un geste qui écrit montre sa confirmation ou son refus, avec le texte du catalogue, et l'effet se voit après un rechargement (IndexedDB) ;
- `affichage-zero-appel.js` : sur chaque écran de chaque module, chaque handler `affichage` atteignable est déclenché, et le compteur (`__piliqi.compteur.lire()`) reste vide ; la liste des écrans vient de la table des routes de chaque espace ;
- `deux-onglets.js` (module 1, complété aux modules 6 et 7) : deux pages du même contexte Playwright, deux comptes ; un geste dans l'une se voit dans l'autre ; jeton rejoué ; numérotation sans trou ;
- `persistance.js` (module 1) : rechargement, « Réinitialiser », version de schéma changée, mémoire seule (IndexedDB bloqué par `page.addInitScript` qui le remplace par un objet qui lève une erreur).

**Accès des tests.** Les tests ne touchent plus `S`. En mode test, `window.__piliqi` offre :
- `connecter(user_id)`, par le geste de « Qui regarde » ;
- `aller(route)`, affichage seulement ;
- `compteur` ;
- `horloge` ;
- `lire(table, filtre)`, une lecture **sans portée**, réservée aux assertions des tests, absente hors du mode test et nommée dans la liste blanche de C7.

Les nombres attendus des tests d'aujourd'hui (966 écrans, 17 personnes, 36 étapes du parcours) ne se relâchent jamais. Un module qui les change écrit le nouveau nombre, et, dans le message de son commit, la raison, par exemple « 17 personnes deviennent 24 : sept comptes de 1.15 ».

### 1.18 Le passage de `S` aux tables

Les écrans d'aujourd'hui lisent `S` partout. Chaque module passe ses clés en deux temps, sans jamais casser `run-all.sh` :

1. **Rebranchement sans changement visible.**
   - Les données de la clé deviennent des lignes des tables du module (`fictif/<module>.js`).
   - Les écrans lisent par `Lire` et `LP`, et écrivent par `serveur`.
   - La clé de `S` devient un accesseur en lecture seule, calculé depuis les tables. Toute écriture lève `ErreurTechnique('S.<clé> est remplacé par la table <table>')`.
   - `run-all.sh` reste vert, avec les mêmes nombres.
2. **Corrections.** Puis le module applique ses corrections (T1, intégrations, études), écran par écran, avec leurs tests.

Quand le module se termine :
- la clé disparaît de `S` ;
- C8 l'interdit ;
- les ponts du module sont supprimés.

**Ponts.** Ce sont des fonctions de passage, chacune nommée et rattachée au module qui la supprime :

| Pont | Rôle | Créé au module | Supprimé au module |
| --- | --- | --- | --- |
| `Pont.etablissementParCle('0702:LYO')` | clé d'aujourd'hui (dossier et code) vers l'`id` de `etablissements` | 1 | 12 |
| `Pont.societeParDossier('0702')` | dossier d'aujourd'hui vers l'`id` de `societes` | 1 | 13 |
| `Pont.compteParPersonne('cferrand')` | `S.per` vers l'`id` de `users` | 1 | 19 |
| `Pont.etabData(cle)` | `etabData()` tant que `genEtab` sert encore aux documents | 1 | 12 (il ne sert plus après les modules 4 à 12) |

**Clés de `S`**, et le module qui les remplace :

| Clés de `S` | Tables | Module |
| --- | --- | --- |
| `per` | session | 1 |
| `mem`, `etabx`, `etabst`, `etabNew`, `rights` (côté société), `aud`, `log`, `nt`, `ident` | `users`, `affectations`, `autorisations_*`, `etablissements`, `journal_audit`, `notifications`, `societes` | 1 |
| `onb`, `newd` (côté société) | `demandes_inscription`, `verifications_societe` | 2 |
| `fisc` | `societes`, `regimes_tva_societe`, `changements_fin_exercice`, `motifs_exoneration_societe` | 3 |
| `ti` (fiches), clients et services de `md` | `clients`, `fournisseurs`, `services` | 4 |
| produits de `md`, achats et inventaires de `md` | `produits`, partie 7 | 5 |
| factures, paiements, avoirs, caisses, clôtures, registre de `md` | partie 6 (module 6) | 6 |
| devis, envois, preuves de `md` | partie 6 (module 7) | 7 |
| `ctypes`, `cred`, `credD`, `tva`, banque de la société | parties 10 et 11 | 10 |
| `dlh`, `grm`, `grmType` en base | partie 12 | 11 |
| `lpx`, `regx`, `decl`, `livres`, `rachatOk`, `depv` | partie 8 | 12 |
| `cab`, `demCab`, `L`, `Lauth`, `rights` (côté cabinet), `newd` (côté cabinet) | partie 3 | 13 |
| `req`, `msg`, `rd`, `docs` | parties 4 et 14 | 15 |
| `PC`, `E`, `B` | partie 13 (écritures, pièces, banque) | 16 |
| `sign`, `adv` | partie 13 (signatures, travaux) et partie 15 (conseil) | 17 et 18 |
| `paie`, `jur` | partie 15 | 18 |
| `clock`, `nid` | horloge, compteurs du moteur | 1 |
| `demo` (drapeau de démonstration du cabinet) | supprimée | 1 |

### 1.19 Le tableau de correspondance `cahier/6`

`cahier/6-correspondance-base-maquette.md` naît au module 1. Une section par partie de `cahier/2`, puis une ligne par règle d'une table en service :

| Règle | Table | Nature | Réaction de la maquette | Message | Test de la maquette | Test de PILIQI |
| --- | --- | --- | --- | --- | --- | --- |
| `factures_etablissement_id_numero_unique` | factures | unicité · métier | deux postes émettent au même instant : le second prend le numéro suivant ; un numéro forgé en double est refusé | `refus.factures.factures_etablissement_id_numero_unique` | `regles.test.js` · « factures.factures_etablissement_id_numero_unique refuse : <cas> » ; `persistance.test.js` · « deux onglets : <geste> » | `tests/Feature/Facturation/ReglesDeLaBase/FactureTest` · `test_factures_etablissement_id_numero_unique` ; `tests/Feature/Facturation/NumerotationConcurrenceTest` · `test_<geste>` (groupe `concurrence`) |

**Colonnes.**
- **Règle** : le nom de la règle en base.
- **Nature** : unicité, clé, contrôle ou déclencheur, suivi de « métier » (un geste peut l'atteindre ; message `refus.<table>.<règle>`), de « structure · précontrôle » (le geste refuse avant elle, par la clé de la colonne Message) ou de « structure · <raison> » (aucun geste ne l'atteint ; le moteur la vérifie ; message `refus.base.structure`). Un précontrôle est classé « structure » (C6). Les raisons sont celles de `RAISONS_DU_MESSAGE_GENERIQUE` de `verifier.py`, expliquées dans « Lire ce tableau » de `cahier/6`.
- **Réaction** : le geste refusé, ou le calcul qui l'évite.
- **Message** : la clé du catalogue, ou `refus.base.structure` ; un précontrôle peut en donner plusieurs, séparées par « ; », chacune au catalogue et écrite par le code.
- **Test de la maquette** : le fichier et le nom exact du test, tel que `node --test` l'écrit (C11 le vérifie) ; une clé vers une table d'une société ou d'un établissement cite aussi son test de `cles-de-la-societe.test.js`.
- **Test de PILIQI** : le nom du test de PILIQI qui vérifiera le refus de la vraie base, `tests/Feature/<Domaine>/ReglesDeLaBase/<Modèle>Test` · `test_<règle>`, un test par règle, puis ceux des gestes, ceux du groupe `concurrence` marqués. Le nom suit l'arborescence de `cahier/5`, 2.4 et 2.8. Ce test n'existe pas encore : son nom est une commande du plan de construction.

**Sections « Contrôles hors de la base » et « Tenues par le type de leur colonne ».** Chaque clé `refus.*` et `page.*` du catalogue qu'aucune règle de la base ne tient y a sa ligne, une seule : un contrôle du geste, de la portée, de l'autorisation ou de la connexion, que PILIQI tient par ses actions, ses policies ou son authentification, avec le test de la maquette et celui de PILIQI (« Clé | Ce qui le tient | Test de la maquette | Test de PILIQI ») ; ou une longueur que tient le type d'une colonne (« Clé | Colonne et type | Test de la maquette | Test de PILIQI »). Avec la colonne Message des règles, chaque clé du catalogue est ainsi classée exactement une fois (C6).

**Section « Comportement du serveur de la maquette ».** Une ligne par règle du serveur (1.9) que PILIQI doit tenir de même : demande répétée et jeton, rejeu contrôlé comme une demande neuve (E1), lecture seule (E3), forme de la réponse (E2), aucune sortie d'`id`, session écrite avant la validation (N2), session et autorisation relues dans la transaction, refus de la base ; avec l'endroit où `cahier/5` le place, le test de la maquette et le test de PILIQI.

**Section « Ce que la maquette ne prouve pas ».** Une ligne par point, avec le test de PILIQI :
- refus de PostgreSQL lui-même (chaque règle, par son test `ReglesDeLaBase`) ;
- sécurité du serveur (CSRF, sessions, limites de débit) ;
- concurrence entre deux vrais postes (groupe `concurrence`) ;
- vraie signature de la caisse ;
- copie du catalogue des messages (`lang/fr.json`) ;
- `app:verifier-isolation` ;
- les clés de la société dans le schéma réel : un test de PILIQI lit le schéma de PostgreSQL et refuse toute clé simple entre tables d'une société ou d'un établissement hors des exceptions que `cahier/2` déclare (`tests/Feature/Tenancy/SchemaDesClesTest`), un test par clé l'éprouve comme `cles-de-la-societe.test.js` (`tests/Feature/Tenancy/ClesDeLaSocieteTest`), et la vérification de nuit `app:verifier-isolation` cherche un compte d'une autre société dans chaque clé simple déclarée.

**Section « Ce que les règles disent que la base refuse ».** Une ligne par phrase de `.claude/rules/` et de `CLAUDE.md` qui dit que la base refuse, garantit, tient ou n'accepte que quelque chose (30 à la naissance de `cahier/6` : 9 dans `achats-et-stock.md`, 4 dans `cabinets.md`, 1 dans `caisse-et-clotures.md`, 1 dans `catalogue.md`, 4 dans `charges-et-tva.md`, 3 dans `comptes-et-equipe.md`, 6 dans `societe-et-etablissements.md`, 2 dans `CLAUDE.md`, retirées le 08/12/2026 quand ses rappels sont devenus des renvois : les mêmes règles de `cahier/2` tiennent les phrases de `comptes-et-equipe.md` et de `achats-et-stock.md`). Chaque ligne donne le fichier, la phrase mot pour mot, les règles de `cahier/2` qui la tiennent (`table.règle`, ou « aucune ») et son état. Une phrase sans règle est une correction à faire dans `cahier/2`, dans le module de son thème.

**Section « Écarts à corriger ».** Chaque refus de la maquette sans règle de la base ni ligne hors de la base, chaque réaction sans test du geste, chaque phrase des règles sans règle de la base et chaque classement à préciser, avec sa correction proposée ; une correction reportée à un module suivant y garde sa ligne, sous ce module.

**Section « Démonstration seule ».**
- `Demonstration.comptes()` : lecture de tous les comptes fictifs pour « Qui regarde », absente de PILIQI.
- `connexion.demonstration`.
- `__piliqi.lire`.

C11 compare `cahier/6` à `SCHEMA` dans les deux sens, à chaque construction.

---

## 2. Les modules, dans l'ordre

Dix-neuf modules, chacun un lot autonome. Un module ne commence qu'une fois le précédent fini. Les nombres de règles viennent de `cahier/2` tel qu'il est aujourd'hui (script `outils/modules.py` du plan). Chaque module les recompte après son nettoyage, et `verifier.py` le contrôle.

### 2.0 Ce que fait chaque module, toujours

**Avant le code.**
0. Étude de complétude (décision de l'éditeur du 09/12/2026, `nouveau-piliqi.md`) : avant de brancher ses écrans, le module cherche ce qui manque à sa partie pour être complète, d'après les lois en vigueur (Légifrance, BOFiP, impots.gouv.fr, textes de la profession) et les besoins des professionnels qui s'en servent. Il écrit l'étude dans `en-cours/etude-module-NN.md` : chaque besoin, sa source, l'écran, le geste ou la table qui le porte aujourd'hui, ou « manque ». Chaque manque s'ajoute au module (tables dans `cahier/2`, gestes, écrans) ; l'image de chaque écran nouveau passe à l'éditeur avant son code. Pour la comptabilité (modules 10, 11, 16 et 17, et l'étape 5 de la société), l'étude suit la liste de `nouveau-piliqi.md`.
1. Lire en entier les fichiers de `.claude/rules/` de son thème, le module de `cahier/1` et la section de `cahier/5` qu'il cite, puis les tables de `cahier/2` qu'il met en service.
2. Nettoyer ces tables dans `cahier/2` (liste « Nettoyage » du module) :
   - colonnes, contraintes et déclencheurs à jour des décisions (études, T1) ;
   - plus de « à revoir après l'étude » ;
   - une phrase par déclencheur nommé (« - Ce que font ses déclencheurs : ») ;
   - liste « - Lignes : » pour un référentiel ;
   - état de la table à jour ;
   - compte des tables en tête du fichier.
3. Relancer `generer_schema.py` et relire le diff de `base/schema.js`.
4. Une règle légale qu'aucun fichier ne tranche reçoit une décision de Claude, écrite dans `cahier/4` avant le code (`organisation-du-travail.md`, « Règles légales et réglementaires »). Avant d'écrire, l'agent cherche l'entrée de `cahier/4` qui tient déjà le point (LP1 à LP3, S10 à S26, D1 à D15, EQ1 à EQ15, écrites le 08/12) : si elle le tranche, il la cite et ne la récrit pas ; si elle le tranche en partie, il complète cette entrée, sous son numéro, au lieu d'en créer une autre.
5. Les règles de `.claude/rules/` ont été mises d'accord le 08/12 avec les études, les deux types, les activités et les territoires (commits `e90ce6f1`, `677ae204`, `8b367527`) : la liste « Règles à réécrire » d'un module dit ce qui manque encore ; pour tout le reste, l'agent vérifie que la règle dit ce qu'il code, mot pour mot, et n'écrit que l'écart, sans rien perdre.

**Le code, dans cet ordre.**
1. Déclencheurs nommés de ses tables (`base/declencheurs/pNN.js`).
2. Fichiers de cas (`tests/base/cas/<table>.js`).
3. Messages du catalogue.
4. Générateur fictif (`fictif/mNN.js`).
5. Gestes (`base/gestes/mNN.js`) et leurs calculs.
6. Lectures permises.
7. Rebranchement des écrans sans changement visible (1.18), puis `run-all.sh` vert.
8. Corrections et intégrations, écran par écran, chacune avec ses tests.
9. Suppression des clés de `S`, des ponts et des constantes remplacées.
10. Ajout de ses tables à `tables-en-service.json`.

**Les écrits du même envoi.**
- Lignes de `cahier/6` pour chaque règle de ses tables.
- Règles réécrites (`.claude/rules/`).
- `cahier/3` et `cahier/5` (colonne du module).
- `ECRANS.md` et `COMPTES.md` quand un écran ou un compte change.
- Tableau des numéros de `CONTRADICTIONS.md` : chaque S fait est marqué « fait dans la maquette, module N ».

**Fin du module.**
- `python3 maquette/demo/build.py` passe C0 à C18.
- `bash maquette/run-all.sh` est vert.
- La revue indépendante (partie 3) est faite, et chaque point qu'elle relève est corrigé.
- L'agent principal republie la page au même lien.
- Le compte rendu dit :
  - les gestes qui appellent le serveur (ce qu'ils changent) ;
  - les gestes d'affichage (zéro appel) ;
  - les nombres de tests qui ont changé, avec leur raison ;
  - les images d'écrans nouveaux à montrer à l'éditeur (`CLAUDE.md`, point 8).

**Interdits.**
- Aucun test affaibli ni retiré.
- Aucune lecture directe d'une table hors de `base/`.
- Aucun texte de refus hors du catalogue.
- Aucun montant en virgule flottante : centimes entiers, prix unitaires HT en millionièmes d'euro (`prix-et-tva.md`), coûts du stock en dix-millièmes (S149).

---

### Module 1 · Socle : moteur, session, sociétés, établissements, comptes, autorisations

**Phase de `cahier/5`** : 3.3 « Socle et fondations » (L01 à L06, L08, L11 et L12 ; L07 et L09 sont au module 2, L10 au module 3).

**Objet.** Toute l'architecture de la partie 1, et les tables du socle. À la fin, « Qui regarde » connecte un vrai compte, et les écrans des comptes, des établissements, de l'équipe, des autorisations et du journal d'audit lisent et écrivent les tables. Les autres données restent dans `S`, en lecture seule là où le module 1 les a remplacées (1.18).

**Architecture livrée.** Tous les fichiers de 1.2, sauf ceux qu'un module suivant remplit :
- `base/declencheurs/p02.js` à `p16.js` sont créés vides ;
- `base/services-simules.js` ne contient que `Services.courriel` et, avancé du module 2 pour la création et la réouverture d'un établissement (revue du rebranchement, F2 ; correction du second contrôle), le répertoire Sirene : `Services.insee.etablissement(siret)`, `Services.insee.etablissements(siren)` et `Services.insee.lectures()` (le compteur des lectures, pour les tests) ; les écrans n'en ont que `Services.insee.etablissements()`, sans argument (1.2, 1.11).

Contenu :
- `generer_schema.py` ;
- `verifier.py`, avec C0 à C18 ;
- `run-all.sh`, réécrit (1.17) ;
- `build.py`, avec l'ordre de 1.2 et l'option `--publique` (elle retire les menus « Proposé · cahier des charges », l'encadré « Écran proposé » et l'administration de l'éditeur, `demonstration.md`) ;
- `__piliqi` en mode test ;
- marquage `affichage` ou `ecrit` des 565 fonctions de `A`, `F`, `I` et `CH` (603 définitions), et branchement des 23 écouteurs d'événement par `ecouter`, en une seule passe (1.9) : celles qui écrivent dans une clé de `S` que le module 1 ne remplace pas encore se marquent `ecrit('transition.<clé>')`, un geste du catalogue qui écrit encore dans `S` et que le module de cette clé remplace ; C9 vérifie qu'à la fin du module 18 aucun geste `transition.*` ne reste.

**Tables mises en service (19).**
- Partie 1 : `societes`, `regimes_tva_societe`, `etablissements`, `users`, `identifiants`, `sirets_etablissements`, `periodes_activite`, `affectations`, `autorisations_affectations`, `autorisations_societe`, `referentiel_autorisations_etablissement`, `referentiel_autorisations_societe`, `sequences_documents`.
- Partie 2 : `journal_audit`, `tetes_journal_audit`, `traces_audit`.
- Partie 6 : `actions_traitees`.
- Partie 12 : `actions_traitees_de_la_societe`, `notifications`.

Avant nettoyage : 36 unicités, 36 clés, 5 contrôles, 32 déclencheurs, dont 10 nommés.

**Nettoyage de `cahier/2`.**
- `societes` :
  - `type_activite` prend deux valeurs, `entreprise` et `cabinet` (TA 3.2 et 7.3) ;
  - la phrase de `societes_type_d_activite_connu_et_fixe` dit : « refuse un type hors de cette liste et tout changement du type ».
- `etablissements` :
  - ajouter les colonnes `boolean` non nulles, défaut `false` : `revente_articles`, `objets_occasion`, `restauration`, `hebergement`, `chantiers`, `location` et `proprietaire_vend` ;
  - ajouter `code_activite varchar(6)` et `nomenclature_activite varchar(10)`, nulles ;
  - ajouter le contrôle `etablissements_occasion_avec_articles` : `NOT objets_occasion OR revente_articles` ;
  - ajouter le déclencheur `etablissements_activite_gardee_par_ses_documents` : une activité ne se décoche plus quand un document de l'établissement l'utilise (TA 7.3). Sa phrase nomme les tables qu'il lit, et chaque module qui met une de ces tables en service la lui ajoute ;
  - retirer `etablissements_jamais_dans_un_cabinet` (TA 5 : le cabinet a son établissement) ;
  - `territoire` : contrôle de liste des territoires de `territoires-et-ventes-hors-de-france.md` (métropole, Corse, Guadeloupe, Martinique, La Réunion, Guyane, Mayotte, Saint-Martin, Saint-Barthélemy, Saint-Pierre-et-Miquelon ; la Corse distincte pour ses taux) ;
  - ajouter `numero_enregistrement_hebergeur char(13)` nul (meublé de tourisme ou chambre d'hôtes) ;
  - réécrire l'écart 1 de « Écarts sans décision » : tranché par l'étude des types, le cabinet facture ses honoraires dans son établissement (`honoraires_a_facturer`, module 17).
- `users` :
  - les valeurs de `role_societe` sont `proprietaire`, `administrateur`, `membre`, `membre_cabinet` (ÉQUIPE 5.3, au lieu de `collaborateur`) et `expert_comptable` ;
  - la phrase de `users_role_coherent_avec_les_droits` les nomme ;
  - ajouter `numero_des_sessions integer`, non nulle, défaut 0 : la suspension, le retrait et l'accès redonné l'augmentent de un et ferment ainsi toutes les sessions du compte, qui ne reviennent pas à la réactivation ni à la réintégration (1.6 ; décision de Claude du 08/12/2026, étape 1d) ;
  - `affectations.role` prend `responsable`, `vendeur` et `observateur` (S134), dans la phrase de `affectations_coherentes_avec_le_role`.
- `autorisations_affectations` :
  - retirer « ; en cascade » ;
  - écrire que l'action qui retire un compte d'un établissement supprime d'abord ses autorisations, puis l'affectation, dans la même transaction (écart 4).
- `autorisations_d_articles_seulement_avec_des_articles` : sa phrase dit « une autorisation de la famille articles n'existe que dans un établissement qui coche « Revente d'articles » » (TA 3.2 ; elle visait le type « Commerce ou atelier »).
- `referentiel_autorisations_etablissement` : liste « - Lignes : » (clé, libellé, famille, modèle du vendeur, modèle de l'observateur), tirée, dans cet ordre :
  1. de `app/Domain/Authorization/PermissionRegistry.php` de PILIQI (53 constantes, renommées dans le vocabulaire des établissements) ;
  2. de `AUT` (`app-auts.js`) ;
  3. des trois clés des règles : `livre_police.inscrire` (« Livre de police : inscrire un rachat », jamais précochée), `charges.notes_de_frais` (« Charges : déposer mes notes de frais », cochée dans le modèle du vendeur) et `articles_fabriques.gerer` (« Articles fabriqués : créer et modifier », famille commune).

  Un écart entre ces sources se tranche par `comptes-et-equipe.md`. La liste des écarts tranchés s'écrit dans le compte rendu du module.
- `referentiel_autorisations_societe` : liste « - Lignes : » tirée de `AutorisationsSociete.php` :
  - `societe.etablissements.gerer` ;
  - `societe.responsables.nommer` ;
  - `societe.parametres.gerer` ;
  - `societe.acces.redonner` ;
  - `societe.plateforme.suivre` ;
  - `societe.fournisseurs.gerer` ;
  - et `societe.paie` (S84).
- RG-BD-06 : écrire la liste fermée des unicités du logiciel mot pour mot comme `CLAUDE.md`, point 2 (S122).
- RG-BD-07 : ajouter « Une action qui supprime un brouillon supprime ses lignes, puis le brouillon, dans la même transaction. » (écart 4, tranché ici pour toutes les tables).
- En tête de `cahier/2` (`cahier/2-base-de-donnees/0-index.md`) :
  - la base de la maquette est ce dossier (C1) ;
  - nouveau compte des tables.

**Déclencheurs nommés à écrire (13).**
- `societes_type_d_activite_connu_et_fixe`
- `users_expert_comptable_de_sa_declaration`
- `users_role_coherent_avec_les_droits`
- `users_sessions_fermees_sans_retour` (nouveau, étape 1d : refuse toute baisse de `numero_des_sessions`, et toute suspension, tout retrait ou tout accès redonné qui ne l'augmente pas)
- `garde_identifiants`
- `garde_identifiants_vidage`
- `affectations_coherentes_avec_le_role`
- `affectations_etablissement_jamais_change` (nouveau, corrections des revues : refuse toute modification de `etablissement_id` ; un compte de membre ne quitte jamais son établissement, et un changement de portée d'un administrateur supprime puis insère ses affectations)
- `autorisations_affectations_sans_responsable`
- `autorisations_d_articles_seulement_avec_des_articles`
- `autorisations_societe_administrateur_seul`
- `etablissements_activite_gardee_par_ses_documents` (nouveau)
- `etablissements_activites_gardees_par_les_autorisations` (nouveau : refuse de décocher « Revente d'articles » ou « Objets d'occasion » tant qu'une autorisation qui en dépend reste cochée)

**Écarts de `cahier/6` corrigés (08/12/2026).** Les refus de la maquette sans règle de la base et les clés simples vers `users` relevés par `cahier/6` deviennent des règles de `cahier/2`, chacune avec ses cas dans `tests/base/cas/`, sa ligne de `cahier/6` et son test de PILIQI :
- contrôles : `etablissements_nom_non_vide`, `etablissements_code_forme`, `etablissements_siret_forme`, `etablissements_code_postal_forme`, `etablissements_code_commune_forme`, `etablissements_ville_non_vide`, `etablissements_mentions_non_vides`, `users_nom_non_vide` ; `etablissements_delai_paiement_jours_au_moins_0` devient `etablissements_delai_paiement_jours_de_0_a_60` ;
- déclencheurs nommés (dix de plus, vingt-trois en tout) : `etablissements_siret_du_siren`, `etablissements_delais_relance_forme`, `etablissements_ferme_en_lecture_seule`, `etablissements_cede_ne_se_rouvre_pas`, `etablissements_adresse_du_repertoire`, `users_administrateur_avec_une_portee` (différé, 1.4), `affectations_dans_un_etablissement_ouvert`, `affectations_portee_de_l_administrateur` (différé), `autorisations_societe_parametres_avec_tous`, `journal_audit_auteur_de_la_societe_ou_de_son_cabinet` (garde de la clé simple `journal_audit.auteur_id`) ;
- clés composées : `periodes_activite` et `actions_traitees` portent `societe_id`, celle de leur établissement, et leurs clés vers `etablissements` et `users` deviennent (societe_id, …) ; `actions_traitees_de_la_societe.user_id` devient (societe_id, user_id) ; chaque nouvelle clé a son contrôle dans `app:verifier-isolation` ;
- la règle générale des clés (1.3) arrête la génération pour toute clé simple non déclarée entre tables d'une société ou d'un établissement : `cahier/2` corrige aussi celles des tables des modules suivants, en clés composées, ou en clés simples déclarées avec le déclencheur qui les garde (`charges`, `fils_messages`, `journal_audit`, `lettres_mission`, `liens_cabinet`, `messages`, `questions_dossier`, `remboursements_credit_tva`, `signatures_electroniques`, `telechargements_documents`, et `declarations_fiscales`, déjà gardée) ; le module qui met une de ces tables en service code son déclencheur (C4 refuse un déclencheur d'une table en service qui n'est ni d'une famille ni dans le registre) ;
- `tests/base/cles-de-la-societe.test.js` (1.17) éprouve chaque clé en service vers une table d'une société ou d'un établissement ;
- les refus sans règle de la base ont leur ligne dans « Contrôles hors de la base » ou « Tenues par le type de leur colonne » (1.19) ; les réactions sans test du geste ont leurs scénarios dans `gestes.test.js` ;
- reportés au module 2 : `refus.societe.pas_active` (statuts de la société) et `sirets_etablissements_siret_reserve` (« Écarts à corriger » de `cahier/6`).

**Données fictives** (`fictif/m01.js`) :
- les sociétés des dossiers 0427, 0512, 0388, 0633, 0641, 0655 et 0702, et la société de la boulangère ;
- la société du cabinet, avec son établissement (TA 5) ;
- leurs établissements : ceux de `SEED.ETABS`, LYN pour 0633, un pour chacun de `jmorel`, `srenaud` et `drak` (TA 7.1), et au moins un par activité (1.15) ;
- les comptes de 1.15, types `P` à `O`, sans les comptes du cabinet (module 13) ni celui de l'expert-comptable déclaré (module 14) ;
- leurs affectations et autorisations, d'après les modèles du référentiel ;
- un établissement de Marigot (boutique et location de voitures), un hôtel de Gustavia et un gîte de Saint-Pierre (`LOIS-COLLECTIVITES-D-OUTRE-MER.md`, 7, « Maquette ») ;
- un régime de TVA pour chaque société validée qui a un établissement d'un territoire de la TVA ;
- les numéros SIREN, SIRET et IBAN neufs, tous dans `numeros-fictifs.json`.

**Lectures permises** : LP-01 (établissements et membres, page « Établissements » et tableau de bord des membres ; l'établissement principal, vue de la société, au propriétaire et à l'administrateur de tous les établissements seulement) et LP-16 (destinataires des notifications, désignés par leur rôle : `proprietaire`, jamais par l'uuid d'un compte).

**Gestes.**
- `connexion.demonstration`, `espace.ouvrir`, `deconnexion` ;
- `compte.creer`, `compte.modifier`, `compte.suspendre`, `compte.reactiver`, `compte.retirer`, `compte.reintegrer`, `compte.redonner_acces` ;
- `compte.afficher_identifiant` (revue du rebranchement) : un administrateur demande à voir l'identifiant d'un compte de membre de sa portée, que sa lecture ne lui rend pas ; la demande s'inscrit au journal d'audit, sans l'identifiant, et prévient le propriétaire quand le mot de passe du compte est encore son identifiant ; l'identifiant ne sort que dans la confirmation ; qui le lit déjà reçoit `refus.comptes.identifiant_deja_lu` ;
- `compte.nommer_responsable`, `compte.annuler_nomination`, `compte.garder_nomination` (le propriétaire garde la nomination faite par un administrateur, qui quitte son « À faire ») ;
- `autorisations.cocher` : une seule écriture pour toute la grille, à l'enregistrement ; chaque case est un geste d'affichage ;
- `administrateur.creer`, `administrateur.portee` ;
- `etablissement.creer`, `etablissement.modifier`, `etablissement.activites`, `etablissement.proprietaire_vend`, `etablissement.fermer`, `etablissement.rouvrir` (création et réouverture lisent le SIRET au répertoire Sirene après les contrôles de PILIQI, 1.11 ; en diffusion partielle, la voie, le complément et le code postal se tapent à la création et se modifient sur la fiche, la commune et la ville ne changeant qu'avec le SIRET) ; la suspension d'un établissement, décidée par l'éditeur (`societe-et-etablissements.md`), n'est pas un geste du module 1 : elle vient avec les gestes de l'éditeur, au module 2 ;
- `transmission.verifier`, `cession.verifier` et `changement_de_siret.verifier` (défaut 3 ; correction 6), qui n'écrivent rien : le serveur vérifie la garde du geste (propriétaire, société validée, établissement pas encore cédé pour la cession ; propriétaire, ou administrateur qui a l'accès à tous les établissements, ainsi autorisé, sur un établissement ouvert d'une société active, pour le changement de SIRET), le nom retapé de l'établissement cédé et le mot de passe redemandé ; un mot de passe faux ou absent est refusé (`refus.mot_de_passe.incorrect`) ; l'effet reste gardé dans la page (`transition.mem`, `transition.etabst`) jusqu'au geste de son module (`transmission.proposer` au module 2 ; la cession et le changement de SIRET à leur module) ;
- `notification.lue` ;
- `demonstration.reinitialiser`, qui n'est pas un geste du serveur : il vide IndexedDB (1.13).

**Écrans à rebrancher.**
- `app-real4.js` : `pgComptes` (S138 : une seule page « Comptes »), `pgMembre`, `pgEtabs`, `pgEtabNew`, `pgEtabEdit`, `pgAudit`, `pgAuditView` ; `membres()` et `nouvelIdentifiant()` disparaissent (lectures et geste `compte.creer`).
- `app-auts.js` : la grille lit le référentiel ; les cases restent des gestes d'affichage, comme aujourd'hui.
- `app-etab2.js` : `pgEquipe` (case « Je vends moi-même ici », TA 6.4), `pgPostes` (lecture seule jusqu'au module 2), `pgLaSociete` (S135 : le libellé du type est « Entreprise » ou « Cabinet d'expertise comptable »).
- `app-real3.js` : `pgSocDash` (membres, LP-01), `pgSocId`.
- `app-etab.js` : `sideEtab`, `viewEtab`, `droitsEtab()` (supprimé, remplacé par `Autorisations`).
- `app-fin.js` : `CROLE`, `scope()`, `isSoc` (supprimés).
- `app-core.js` : `PER` (remplacé par `Demonstration.comptes()`), `load()`, `save()`, `initState()` (n'ont plus que l'interface), `notify()`, `logA()` (geste qui inscrit au journal d'audit), `TODAY`, `clock()`, `tick()`.
- `app-real.js` : `render()`, `panelOf()` lisent la session ; `sidebar`, `sideSoc`, `viewSoc`.
- `app-ui.js` : distributeur (1.9) ; « Qui regarde » et bandeau passent dans `demonstration.js`.
- `app-init.js` : ouverture de la base (1.13), puis premier rendu.

**Corrections et intégrations.**
- **S105** (`suite-T1.md`) : « Page introuvable » ou « Cette page n'est pas ouverte à votre compte. », selon 1.6 (`app-etab.js:261`, `app-cabr2.js:362`).
- **S121** : `cahier/3`, section « La migration », réécrite sans migration de reprise.
- **S122** : RG-BD-06.
- **S125** : en tête de `cahier/1`, `cahier/2` et `cahier/5`, l'ordre de ce qui prime.
- **S133** : les droits viennent des cases ; aucun écran ne déduit un droit du nom du rôle.
- **S134** : l'observateur, son modèle de cases et son compte fictif.
- **S135**, **S136** (message à la création d'un compte, un par rôle, dans le catalogue : `confirmation.compte.creer.<role>`), **S137** (le journal d'audit ne s'ouvre qu'au propriétaire), **S138**.
- **S120** : `cahier/5` dit que les tests de la maquette tournent sur la machine et que ceux de PILIQI ne tournent qu'en CI.
- **TA 6.4** : « Je vends moi-même ici », pour le propriétaire.
- **TA 7.1** : écran 105 (« Établissements »), activités cochées, proposées d'après le code d'activité.
- **Territoires** (`territoires-et-ventes-hors-de-france.md`, `societe-et-etablissements.md`, décisions du 08/12/2026 ; `LOIS-COLLECTIVITES-D-OUTRE-MER.md`, 7) :
  - le territoire se lit à la commune de l'établissement (code de commune entier, à défaut code postal entier) ;
  - Saint-Martin, Saint-Barthélemy et Saint-Pierre-et-Miquelon entrent dans PILIQI : la TA, qui les refusait (D11), est dépassée par cette décision ;
  - pour un établissement de Guyane ou de Mayotte, la création dit que l'octroi de mer n'est pas calculé ;
  - un changement de territoire passe par un nouvel établissement.

**Règles à réécrire.**
- `comptes-et-equipe.md` : rien ; `demonstration.md` dit déjà que le sélecteur connecte le compte.
- `societe-et-etablissements.md` : rien ; les deux types et les six activités y sont écrits depuis le 08/12 (vérifier la concordance).
- `demonstration.md` : rien, il décrit déjà ce module.
- `CLAUDE.md` : rien ; ses rappels « Produit » et « propriétaire qui vend » sont à jour depuis le 08/12 (commit `6bee11d0`).

**Tests.**
- Node : tous les fichiers de 1.17 ; les attendus d'isolation des 19 tables pour les types `P`, `PV`, `AT`, `AS`, `R`, `V` et `O` ; les gestes ci-dessus pour ces types.
- Points précis :
  - un administrateur d'une sélection ne voit ni ne compte un établissement hors de sa sélection, ni dans « Établissements » ni dans LP-01 ;
  - un responsable ne voit que les comptes de son établissement ;
  - un vendeur forge `compte.creer` : refus `refus.autorisation` ;
  - un `user_id` d'une autre société dans `autorisations.cocher` : introuvable, même message qu'un `id` qui n'existe pas ;
  - un compte suspendu ne se connecte pas ;
  - suspendre ou retirer un compte ferme ses sessions dans tous les onglets ; le réactiver ou le réintégrer ne les rouvre pas, et une nouvelle connexion marche ; les sessions des autres comptes restent ouvertes ;
  - un administrateur autorisé à nommer et retirer les responsables retire et réintègre un responsable d'un établissement de sa portée, sauf celui que le propriétaire a retiré ; il ne le suspend ni ne le réactive jamais ;
  - l'ancien propriétaire devenu administrateur n'a pas les cases de vente ;
  - un administrateur demande l'identifiant d'un vendeur de sa portée : la confirmation le donne, le journal d'audit et les notifications ne le gardent pas, le propriétaire n'est prévenu que si le mot de passe est encore l'identifiant ; qui le lit déjà reçoit `refus.comptes.identifiant_deja_lu` ; un compte hors de sa portée, un autre administrateur ou le propriétaire : introuvable ;
  - correction du second contrôle (D1 à D8) : en diffusion partielle, `etablissement.modifier` refuse la commune et la ville (`refus.etablissements.commune_du_repertoire`, aussi par le déclencheur), accepte la voie, le complément et le code postal du territoire de la commune, des comptes que la garde permet seulement ; la création tape les trois mêmes champs ; `etablissement.creer` et `etablissement.rouvrir` refusés par un contrôle de PILIQI ne lisent pas le répertoire (`Services.insee.lectures()` à zéro) ; la réouverture d'un SIRET fermé ou inconnu au répertoire est refusée ; `repertoire` envoyé par l'écran rend `refus.base.structure` ; les gardes appelées par `Autorisations` n'écrivent jamais (empreinte de la base inchangée) ; `administrateur.creer` est au registre des gardes de la société ; tout changement de compte efface les messages du compte d'avant.
- Navigateur :
  - `comptes.js` : chaque geste de « Comptes », de la fiche d'un membre (« Afficher l'identifiant » compris) et de la grille d'autorisations ;
  - `etablissements.js` : création (dont « Saisir un NIC » avec la voie, le complément et le code postal d'un établissement en diffusion partielle, et le code postal hors du territoire de sa commune refusé), activités, fermeture, réouverture relue au répertoire ; la fiche d'un établissement en diffusion partielle, dont l'adresse tapée se modifie par qui la garde le permet, et par personne d'autre ;
  - `qui-regarde.js` : chaque compte de 1.15 s'ouvre sur son espace, avec son menu, et `#toasts` ne contient que la confirmation du changement de compte (D8), par « Qui regarde » comme par une étape du parcours guidé, « Réinitialiser » ou une connexion suivie d'un rendu (`messagesDuCompteQuiRegarde`, appelée par `render()`, `toast()` et `fiNotify()`) ; ses écrans (accueil, « Comptes », la fiche de chaque compte, l'équipe de chaque établissement de sa portée) montrent exactement les identifiants qu'il lit, calculés d'après les tables de la base, et l'état d'un mot de passe seulement à qui le lit ;
  - `gestes-montres.js` : chaque écran montre exactement les gestes qu'`Autorisations` propose (1.8), « Créer un administrateur » et l'adresse tapée d'un établissement en diffusion partielle compris ;
  - `publique.js` : les façades des écrans (`GESTES` sans `avant`, `Services.insee.etablissements()` sans argument), sur les deux pages ;
  - `isolation-des-panneaux.js` : le panneau et la barre latérale d'un établissement hors de la portée ne disent rien de lui (revue du rebranchement, F1) ;
  - `affichage-zero-appel.js`, `deux-onglets.js`, `persistance.js` ;
  - les nombres qui changent : 17 personnes deviennent le nombre de comptes de 1.15 créés à ce module, avec la raison.

**`cahier/6`.** Le fichier naît, avec ses sections (1.19) et une ligne par règle des 19 tables (77 aujourd'hui avant nettoyage, plus celles qu'il ajoute ; 158 après les corrections du 08/12/2026), et chaque clé `refus.*` et `page.*` du catalogue classée une fois.

**`cahier/3`.**
- « Le socle » : la maquette garde la même base que PILIQI.
- Nouvelle section « La maquette et PILIQI » :
  - un geste de la maquette (`base/gestes/`) devient une action de PILIQI (`app/Domain/<Domaine>/Actions`) ;
  - une lecture `Lire` devient un modèle avec son scope ;
  - une `LP.*` devient un service nommé de lecture permise (`app/Domain/Tenancy/LecturesPermises/`), un par entrée, du même numéro ;
  - `messages-fr.json` devient `lang/fr.json` ;
  - une ligne de `cahier/6` devient un test.

**`cahier/5`.**
- 1.3 : chaque lot reprend les gestes, les lectures permises, les messages et les cas de refus de la maquette, et vérifie, par un test qui lit les deux fichiers, que `lang/fr.json` est le catalogue.
- 2.8 et 2.11 : les fichiers de cas de la maquette (`tests/base/cas/`) s'ajoutent aux cas de référence que rejouent les tests de PILIQI.
- L01 à L06, L08, L11 et L12 : leurs tests nomment les lignes de `cahier/6` du module 1.

---

### Module 2 · Inscription, vérification, connexion et double authentification

**Phase de `cahier/5`** : 3.3 (L07, connexion, profil et postes reconnus ; L09, inscription et vérification de la société).

**Objet.** Les écrans hors connexion qui manquent (S139) et la vérification de la société, avec les services INSEE, INPI, recommandé et authentificateur.

**Tables mises en service (11 + 1 nouvelle).**
- `demandes_inscription`, `transmissions_propriete`, `doubles_authentifications`, `codes_de_secours`, `verifications_societe`, `codes_confirmation`, `pieces_verification`, `ecarts_sirene`, `echanges_interfaces`, `postes_reconnus`, `password_reset_tokens`.
- Nouvelle : `referentiel_naf` (niveau site), ajoutée à `cahier/2` en partie 16 (TA D14 ; `outillage.md`, « Codes d'activité »). Ses colonnes :
  - `code varchar(6)` ;
  - `nomenclature varchar(10)`, contrôle `nomenclature IN ('NAF rév. 2', 'NAF 2025')` ;
  - `libelle varchar(255)` ;
  - `version_insee varchar(30)` : la version des fichiers de l'INSEE dont la ligne vient ;
  - `valable_du date`, `valable_au date` nul ;
  - `codes_naf_2025 jsonb` nul : pour un code de la NAF rév. 2, ses codes de la NAF 2025, pris dans la table de correspondance de l'INSEE ;
  - `activites_proposees jsonb` nul et `avertissements jsonb` nul : les activités qu'un code propose à un établissement et ses avertissements (`societe-et-etablissements.md`), portés par les seuls codes de la NAF 2025 ;
  - contrôle `referentiel_naf_lignes_coherentes` : `(nomenclature = 'NAF 2025' AND codes_naf_2025 IS NULL AND activites_proposees IS NOT NULL AND avertissements IS NOT NULL AND jsonb_typeof(activites_proposees) = 'array' AND jsonb_typeof(avertissements) = 'array') OR (nomenclature = 'NAF rév. 2' AND codes_naf_2025 IS NOT NULL AND jsonb_typeof(codes_naf_2025) = 'array' AND activites_proposees IS NULL AND avertissements IS NULL)`. Chaque colonne nulle se teste par `IS NULL` ou `IS NOT NULL` dans sa branche : sans cela, `jsonb_typeof(NULL) = 'array'` vaut NULL, et un contrôle qui vaut NULL passe ; le test Node du module essaie les quatre lignes fautives (une colonne manquante de chaque côté) ;
  - clé primaire `(nomenclature, code, valable_du)` ; aucune clé étrangère n'y mène : le code d'un établissement se garde tel que le répertoire le donne.
- Ses lignes viennent des fichiers publiés par l'INSEE (structure de chaque nomenclature et table de correspondance), gardés dans `maquette/donnees/insee/` avec leur version, téléchargés une fois par l'agent du module et relus sur insee.fr à chaque relance de la campagne de tests. `outils/generer_naf.py` en écrit `base/referentiel-naf.js`, régénéré et comparé octet par octet à chaque construction, comme le schéma (C1) :
  - chaque ligne identique à celle du fichier de l'INSEE, limitée aux codes des données fictives et à leurs correspondances (D15) ;
  - `activites_proposees` d'après le tableau des cases de TA, partie 3 (45, 46, 47 et 95.31 : « Revente d'articles » ; 47.79G et 47.79H : « Objets d'occasion » ; 56 et 10.71H : « Restauration » ; 55 : « Hébergement » ; 41, 42 et 43 : « Chantiers » ; 77, 68.20G et 68.20H : « Location ») : chaque préfixe qui couvre le code ajoute sa case (47.79G propose « Revente d'articles » et « Objets d'occasion ») ;
  - `avertissements` d'après TA, parties 3 et 3.4 (activité exonérée : « Déclarez son motif dans les paramètres fiscaux. » ; limites connues) ;
  - aucun appel au réseau, ni à la construction, ni dans la page, ni dans les tests.
- Lecture : `Naf.activitesProposees(code)` lit un code de la NAF 2025 directement, un code de la NAF rév. 2 par ses codes de la NAF 2025 ; un code absent ne propose rien et n'avertit de rien.

Avant nettoyage : 12 unicités, 23 clés, 3 contrôles, 11 déclencheurs, tous de famille.

**Nettoyage de `cahier/2`.**
- `demandes_inscription` :
  - le type à deux choix ;
  - la liste des établissements cochés, avec le code et les activités de chacun ;
  - « Je vends moi-même ici » ;
  - TA 4 : la société naît avec au moins un établissement.
- `echanges_interfaces` : les services simulés écrivent leurs échanges comme le feraient les vrais (`demonstration.md`).
- Le module vérifie la phrase des familles d'effacement (`effacementApresExpiration`, `suppressionApresConservation`) et la durée de chaque table, d'après `emails-audit-fichiers.md` et S161.

**Lignes du référentiel NAF.** Les codes des sociétés fictives et ceux que l'étude cite (D14), dans les deux nomenclatures, avec les activités proposées. La liste complète des codes au 01/01/2027 n'entre pas dans la page : la maquette n'en garde que ceux qu'elle utilise, et le dit dans `cahier/2`. PILIQI charge la table entière.

**Services simulés** : `Services.insee`, `Services.inpi`, `Services.recommande`, `Services.authentificateur` (1.11).

**Lectures permises** : LP-08 (quatre fonctions), LP-09, LP-59 (sans le cas du cabinet, ajouté au module 13), LP-61.

**Gestes.**
- `inscription.demander` (refus d'un SIREN déjà pris, qui ne dit rien d'autre, `isolation-et-lectures.md`, « Unicités voulues dans tout le logiciel », détail du point 2 du protocole) ;
- `inscription.confirmer_lien` ;
- `verification.envoyer_courrier`, `verification.saisir_code`, `verification.deposer_piece` ;
- `connexion.identifiant`, `connexion.deux_facteurs`, `connexion.code_de_secours` ;
- `mot_de_passe.oublie`, `mot_de_passe.choisir`, `mot_de_passe.changer` ;
- `poste.reconnaitre`, `poste.oublier` ;
- `transmission.proposer`, `transmission.accepter`, `transmission.annuler` : à l'acceptation, « Je vends moi-même ici » se décoche dans chaque établissement (décision de Claude, `notes/nouveau-piliqi/suite-T1.md`) ; la transmission de la propriété d'un cabinet suit la même règle, par analogie (`comptes-et-equipe.md`) ; `transmission.proposer` remplace `transmission.verifier` du module 1 (qui ne vérifie que le mot de passe redonné et le compte visé, sans rien écrire) et vérifie sur le serveur ce que la maquette du module 1 ne vérifie pas : l'adresse de connexion de tout propriétaire, des autres sociétés comprises, sans rien en dire, et il attend que toutes les caisses personnelles du propriétaire soient fermées (`cahier/6`, « Démonstration seule ») ;
- `profil.modifier`, `adresse.confirmer` ;
- `etablissement.suspendre`, geste de l'éditeur, venu du module 1 : une suspension est décidée par l'éditeur, et une réouverture par la société ne la lève jamais (`societe-et-etablissements.md`).

**Écrans à créer ou à rebrancher.**
- Nouveaux, dans l'espace `public` (S139, TA 7.1, « À ajouter ») :
  - inscription ;
  - lien d'inscription ;
  - code du courrier ;
  - connexion ;
  - double authentification ;
  - mot de passe oublié ;
  - société suspendue ;
  - société close.
- Nouveaux, dans l'espace connecté : profil ; acceptation de la transmission.
- À rebrancher : `pgSocVerif` (`app-real3.js`), `pgPostes` (`app-etab2.js`), `sideNew` et `cabHome2` (`app-fin4.js`, étapes de démarrage, `S.onb`, `S.newd`).
- Images à faire accepter par l'éditeur avant le code de chaque écran nouveau (`CLAUDE.md`, point 8). Le module les produit d'abord, puis attend l'accord. Les écrans de PILIQI qui existent déjà et que la maquette n'avait pas suivent `ecrans.md`.

**Corrections** : S139 (sauf les comptes de l'expert-comptable, au module 14, et les cartes de notification, au module 19) ; S161 (durées de conservation affichées : opérations 10 ans, journal des accès 5 ans, données de vérification 5 ans après la fin de la relation).

**Règles à réécrire** : aucune ; « naît avec au moins un établissement » (`societe-et-etablissements.md`) et la table des codes NAF (`outillage.md`, « Codes d'activité ») sont écrits depuis le 08/12 (vérifier la concordance).

**Tests.**
- Node :
  - SIREN déjà pris (société active, suspendue ou pas encore validée) : le même refus, mot pour mot, qui ne dit rien de la société qui le tient ;
  - SIREN d'une société close ou révoquée : libre, l'inscription passe (`societes_siren_unique` ne porte que sur les sociétés ni closes ni révoquées) ;
  - code de courrier faux, expiré, épuisé ;
  - identifiant et adresse de connexion : le propriétaire seul se connecte par adresse ;
  - un poste reconnu d'un autre établissement ne sert pas ;
  - la transmission expire après 24 heures, et l'horloge de test l'avance.
- Navigateur : chaque geste de chaque nouvel écran ; inscription complète jusqu'au premier établissement ; connexion avec double authentification (code lu dans le bandeau).

**`cahier/6`** : une ligne par règle des 12 tables. Le refus d'un SIREN déjà pris renvoie au test de PILIQI qui compare le message à celui d'un SIREN libre au mot près.

**`cahier/5`** : L07 et L09 reprennent ces écrans et ces gestes ; `referentiel_naf` entre en L09, ses lignes écrites par sa migration de création depuis les fichiers de l'INSEE gardés dans le dépôt (`outillage.md`).

---

### Module 3 · Paramètres fiscaux, régime de TVA, taux par territoire, versions des règles

**Phase de `cahier/5`** : 3.3 (L10, paramètres fiscaux et régime de TVA) et 3.6 (L35) pour la TVA.

**Objet.** Les réglages fiscaux communs de la société, le régime de TVA (cinq régimes, le rythme de la CA3 à part), les taux de chaque territoire, la TGCA de Saint-Martin, les motifs d'exonération, la version des règles.

**Tables mises en service (3 + 4 nouvelles).**
- `changements_fin_exercice`, `versions_des_regles`, `taux_tva_territoires`.
- Nouvelles (TA 7.3), ajoutées à `cahier/2` :
  - `referentiel_motifs_exoneration` (site) : motif, article du CIBS, ancien article du CGI, hors facture électronique (booléen, vrai pour les anciens articles 261 à 261 E, module 9), ouvre droit à déduction (booléen, vrai pour l'export et la livraison intracommunautaire, faux pour les anciens articles 261 à 261 E, lu par le prorata du module 10), dates de validité ; clé primaire `motif` ;
  - `motifs_exoneration_societe` (société) : `societe_id`, `motif`, déclaré le, déclaré par ; unicités `(societe_id, motif)` et `(societe_id, id)` ; clé `motif → referentiel_motifs_exoneration (motif)`.

Avant nettoyage : 2 unicités, 1 clé, 3 déclencheurs, tous de famille.

**Nettoyage de `cahier/2`.**
- `regimes_tva_societe` (`societe-et-etablissements.md`, « Identité et réglages communs » ; TA D3) :
  - cinq régimes : `regimes_tva_societe_regime_connu` devient `regime IN ('reel_normal', 'franchise_en_base', 'simplifie_agricole', 'remboursement_forfaitaire_agricole', 'activite_exoneree')` ; le remboursement forfaitaire agricole se traite comme la franchise en base, sauf sa page TVA (module 10) ;
  - le rythme de la CA3 est un réglage à part : colonne nouvelle `rythme_ca3 varchar(12)` nul, contrôle `regimes_tva_societe_rythme_du_reel` : `(regime = 'reel_normal' AND rythme_ca3 IS NOT NULL AND rythme_ca3 IN ('mensuel', 'trimestriel')) OR (regime <> 'reel_normal' AND rythme_ca3 IS NULL)` ; il se choisit sans valeur par défaut ; chaque changement du régime, du rythme ou de l'option pour les débits ajoute une ligne datée qui recopie les deux autres ;
  - le régime simplifié d'imposition, supprimé au 01/01/2027, n'a aucune valeur : PILIQI ne calcule jamais de CA12 ;
  - `regimes_tva_societe_debits_au_reel` devient `NOT option_debits OR regime IN ('reel_normal', 'simplifie_agricole')` ;
  - l'écran dit quand les seuils de LP-20 (1 000 000 € et 1 100 000 € HT) sont franchis, comptés sur les seuls établissements des territoires de la TVA, ventes nettes des avoirs, sans débours, taxe de séjour ni dépôts de garantie ;
  - une société est mixte quand son régime est `reel_normal` ou `simplifie_agricole` et qu'elle a déclaré au moins un motif d'exonération : `Societe.estMixte(jour)` le lit, pour le module 10.
- `taux_tva_territoires` : liste « - Lignes : » de tous les taux en vigueur et à venir déjà publiés :
  - métropole ;
  - Corse ;
  - Guadeloupe, Martinique et La Réunion.

  Chaque taux avec sa date de début, cherché sur Légifrance et le BOFiP, et sa source dans la phrase. La Guyane, Mayotte, Saint-Martin, Saint-Barthélemy et Saint-Pierre-et-Miquelon n'ont aucun taux de TVA.
- Nouvelle table `taux_tgca` (site), avec :
  - `usage`, liste `defaut` (4 %) et `logements_abordables` (2 %, avec la qualification du logement) ;
  - `taux smallint` ;
  - `du date`, `au date` ;
  - clé primaire `(usage, du)`.
- Nouvelle table `reglages_tgca_societe` (société, en ajout seul, `ajoutSeul`), avec :
  - le numéro d'identification TGCA ;
  - l'exigibilité (encaissements ou débits, option effective le premier jour du mois qui suit) ;
  - le rythme de l'état de la TGCA (mensuel ou trimestriel) ;
  - la date d'effet et l'auteur au nom figé ;
  - unicité `(societe_id, id)`.
- Le régime de TVA n'est exigé que pour les opérations d'un établissement d'un territoire de la TVA : la phrase de `garde_regime_tva_*` le dit (module 6). Une société sans aucun établissement dans un territoire de la TVA n'en choisit pas : ses réglages fiscaux le disent, et `societe.regime_tva` n'y est pas proposé.

**Décisions légales** : déjà dans `cahier/4`, que le module cite sans les récrire :
- taux de la restauration et de l'hébergement dans les DOM : D4 et D5 (taux de la liste du territoire) ;
- taux d'un bien livré en Corse depuis la métropole : S13 (le territoire est la Corse).

**Gestes** :
- `societe.reglages_fiscaux` ;
- `societe.reglages_tgca` (numéro, exigibilité, rythme ; ajoute une ligne) ;
- `societe.regime_tva`, qui ajoute une ligne : la table est en ajout seul ;
- `societe.fin_exercice` ;
- `societe.motif_exoneration.declarer`, `societe.motif_exoneration.retirer`.

**Lectures** : aucune hors portée.

**Écrans à rebrancher.**
- `pgSocFisc` (`app-real3.js`, écrans 100 et 106 : cinq régimes, motifs d'exonération) ;
- `pgParamFact` et `pgParamPrix` (`app-etab2.js`, en lecture des taux) ;
- `cabVeille` (`app-fin3.js`, lecture de `versions_des_regles`).

**Corrections et intégrations.**
- **S106** : version des règles en bas du menu de l'espace du cabinet et de l'espace de la société, avec un lien vers « Veille et mises à jour », écran créé côté société.
- **AM-1**, partie régime : affichage du régime et de sa date.
- `app-real3.js` : l'info-bulle « exigibilité des services viendra avec la comptabilité » disparaît. Elle contredit S19 et S98 (`suite-T1.md`, « Corrections maquette repérées »).
- TA 7.1, « À changer » : écrans 100 et 106.

**Règles à réécrire** : aucune ; les cinq régimes, le rythme à part, les motifs d'exonération et la TGCA sont écrits depuis le 08/12 (`societe-et-etablissements.md`, `charges-et-tva.md`, `prix-et-tva.md`, `territoires-et-ventes-hors-de-france.md`) ; vérifier la concordance.

**Tests.**
- Node :
  - aucune opération commerciale avant le choix du régime : le geste `vente.*` est refusé par `garde_regime_tva_*` dès le module 6, ce module le prépare par un cas de la société sans régime ;
  - le régime se change par une nouvelle ligne, jamais par une modification ;
  - un motif hors référentiel est refusé ;
  - un motif d'une autre société n'existe pas ;
  - les cinq régimes permis, toute autre valeur refusée par `regimes_tva_societe_regime_connu` ; le réel normal sans rythme refusé, un rythme hors du réel normal refusé ; l'option pour les débits refusée en franchise, au remboursement forfaitaire agricole et en activité exonérée ;
  - une société dont tous les établissements sont à Saint-Martin ou en Guyane : aucun choix de régime, ses ventes permises ;
  - `Societe.estMixte` : au réel normal avec un motif, vrai ; sans motif, ou en franchise avec un motif, faux ;
  - un taux se lit au jour du document et au territoire de l'établissement (deux dates de part et d'autre d'un changement de taux à venir).
- Navigateur : chaque geste de 100 et 106 ; la phrase de la version des règles ; le lien.

**`cahier/6`** : les règles des 7 tables.

**`cahier/5`** : la table des motifs, son référentiel et les tables de la TGCA entrent dans le lot des réglages fiscaux (L10).

---

### Module 4 · Catalogue : clients, fournisseurs de la société, services, VIES

**Phase de `cahier/5`** : 3.4 « Catalogue, achats et stock » (L13, clients ; L14, fournisseurs de la société ; L15, services).

**Objet.** Les fiches qui ne touchent pas au stock. Les produits passent au module 5 avec le stock, parce qu'un produit suivi ne naît que d'un achat, d'un inventaire d'ouverture ou du livre de police, et qu'un rebranchement sans changement visible exige que ses mouvements existent en même temps que lui.

**Tables mises en service (4)** : `clients`, `fournisseurs`, `services`, `consultations_vies`. Avant nettoyage : 7 unicités, 10 clés, 1 contrôle, 13 déclencheurs, dont 3 nommés.

**Nettoyage de `cahier/2`.** `clients` reçoit le numéro d'identification TGCA et l'engagement « stock » daté (Saint-Martin, `territoires-et-ventes-hors-de-france.md`). `fournisseurs` est une table de la société (S123). Elle garde l'établissement de sa création et celui de sa dernière écriture, nul quand l'écriture vient de l'espace de la société (`isolation-et-lectures.md`). Le module écrit la phrase de ses trois déclencheurs.

**Déclencheurs nommés à écrire (3).**
- `fournisseurs_archives_par_la_societe`
- `fournisseurs_ecrits_hors_d_un_etablissement`
- `fournisseurs_jamais_ecrits_par_un_comptable`

**Données fictives.**
- Les clients et les services de `genEtab`, devenus lignes de leur établissement.
- Les fournisseurs de chaque société, dédoublonnés au niveau de la société, avec leur établissement de création.
- Des clients professionnels de l'Union, avec un numéro de TVA valide ou invalide pour le VIES simulé.

**Services simulés** : `Services.vies`, qui connaît des numéros fictifs valides et invalides et rend un numéro de consultation.

**Lectures permises** : LP-06, partie fiches (fournisseurs de la société, archivés compris, établissement de création et de dernière modification, nom figé de leur auteur). Les achats par établissement s'y ajoutent au module 5.

**Gestes.**
- `client.creer`, `client.modifier`, `client.archiver`, `client.restaurer`, `client.verifier_tva` (VIES) ;
- `fournisseur.creer`, `fournisseur.modifier`, `fournisseur.archiver`, `fournisseur.restaurer` (dans l'établissement et dans l'espace de la société) ;
- `service.creer`, `service.modifier`, `service.archiver`, `service.restaurer`.

Chaque geste relit la fiche avant d'écrire (`CLAUDE.md`, point 2, « Fiches ») : un client dans l'établissement actif, un fournisseur dans la société active.

**Écrans à rebrancher.**
- `app-clients.js` : `pgClients`, `pgClient`, `pgClientForm`.
- `app-etab2.js` : `pgService`, `pgServiceForm`, `pgFournisseurForm`, `pgFournisseur`.
- `app-listes.js` : `pgServices`, `pgFournisseurs`.
- Espace de la société : nouvelle page « Fournisseurs » (S124), lue par LP-06.

**Corrections et intégrations.**
- **S123** ; **S124**.
- **S159** : après chaque enregistrement, l'écran revient à la liste, pour toutes les ressources. Le module 4 le fait pour les siennes ; chaque module suivant le fait pour les siennes.

**Règles à réécrire** : aucune ; `catalogue.md` décrit déjà les fournisseurs de la société.

**Tests.**
- Node :
  - un fournisseur créé dans l'établissement A se propose dans B, et B ne voit jamais l'établissement de sa création ;
  - un client de A n'existe pas pour B : lecture, modification forgée, `client_id` forgé dans une saisie ;
  - un vendeur sans « Clients : créer » est refusé ;
  - un compte d'un cabinet n'écrit aucun fournisseur (`fournisseurs_jamais_ecrits_par_un_comptable`) ;
  - un numéro de TVA invalide au VIES est refusé avec son message ;
  - deux clients du même établissement avec la même unicité : refusés ; dans deux établissements : permis.
- Navigateur :
  - chaque geste des fiches et des listes ;
  - la page « Fournisseurs » de la société pour les comptes suivants :
    - `P` ;
    - `AT` coché « Gérer les fournisseurs de la société » ;
    - `AT` non coché, pour qui la page n'est pas ouverte ;
    - `AS`.

**`cahier/6`** : les règles des 4 tables.

**`cahier/5`** : L13 à L15 reprennent LP-06 et ses champs.

---

### Module 5 · Produits, achats et stock

**Phase de `cahier/5`** : 3.4 (L17 à L19 ; L16, calcul des ventes, est au module 6).

**Objet.** Les produits, nés d'un achat, d'un inventaire d'ouverture ou du livre de police ; les articles fabriqués ; les achats, avoirs fournisseur, pièces du fournisseur et le grand livre du stock.

**Tables mises en service (12).**
- `produits` ;
- `factures_achat`, `lignes_achat`, `avoirs_fournisseur`, `lignes_avoir_fournisseur`, `taux_factures_achat`, `taux_avoirs_fournisseur`, `pieces_fournisseur` ;
- `frais_approche_achat`, nouvelle, écrite dans `cahier/2` par la correction 7 (G6 : la facture de transport ou de douane rattachée à un achat de marchandises) ;
- `inventaires_ouverture`, `lignes_inventaire_ouverture` ;
- `mouvements_stock`.

Avant nettoyage : 21 unicités, 44 clés, 27 contrôles, 30 déclencheurs, dont 22 nommés (correction 7 comprise : sept contrôles et un déclencheur nommé de G6 dans `factures_achat`, et la table `frais_approche_achat`).

**Nettoyage de `cahier/2`.**
- `produits` (TA 7.3) :
  - ajouter `suivi_stock boolean` non nul, défaut `true` (faux pour un article fabriqué) ;
  - ajouter `taux_a_emporter smallint` nul (restauration), en centièmes de point ;
  - ajouter l'unicité `(etablissement_id, id, suivi_stock)`.
- `mouvements_stock` :
  - ajouter `suivi_stock boolean` non nul avec le contrôle `mouvements_stock_d_un_produit_suivi` : `suivi_stock` ;
  - la clé `(etablissement_id, produit_id, suivi_stock) → produits (etablissement_id, id, suivi_stock)` : la base refuse tout mouvement d'un article fabriqué.
- `lignes_achat`, `lignes_avoir_fournisseur`, `taux_factures_achat`, `taux_avoirs_fournisseur`, `lignes_inventaire_ouverture` : retirer « ; en cascade » (RG-BD-07, écrit au module 1).
- Les phrases de `produits_seulement_avec_des_articles`, `factures_achat_seulement_avec_des_articles`, `avoirs_fournisseur_seulement_avec_des_articles` et `inventaires_ouverture_seulement_avec_des_articles` disent « dans un établissement qui coche « Revente d'articles » » (TA 3.2), pour un produit suivi en stock.
- `produits_nes_sans_stock` vaut pour un produit suivi.
- `produits_reference_d_objet_reservee` reste pour le livre de police (module 12).
- Coûts du stock en dix-millièmes d'euro (S149) ; montants d'un achat tels qu'écrits sur la facture du fournisseur.
- `etablissements_activite_gardee_par_ses_documents` lit désormais `produits` et `factures_achat` (« Revente d'articles »).
- Achats hors de France (G6, `achats-et-stock.md`, « Achats hors de France » ; `prix-et-tva.md`, « Achats »), écrits dans `cahier/2` par la correction 7, que le module code et relit contre les règles :
  - `factures_achat` : `nature_achat`, `date_livraison`, `taux_change` (cent-millionièmes, huit décimales) et `source_taux_change`, la déclaration en douane (`declaration_douane_numero`, `declaration_douane_date`, `droits_douane`, `tva_importation`), `cout_provisoire`, `tva_etrangere` et sa régularisation, avec leurs sept contrôles et `factures_achat_complements_apres_validation` ;
  - `frais_approche_achat` : la facture de frais rattachée, unique par fournisseur et numéro dans l'établissement, clés composées vers `factures_achat` et `fournisseurs (societe_id, id)` ;
  - `mouvements_stock` : `mouvements_stock_justifies` accepte la déclaration en douane et la facture de frais pour la seule correction du coût de l'achat, sans quantité, et plus après un avoir fournisseur sur cet achat ; il refuse tout mouvement de l'avoir d'annulation et de la facture d'un ticket transformé en facture (G1, module 6) ;
  - nom polymorphe nouveau `frais_approche_achat` (`0-controle-verifier-isolation.md`, « Références polymorphes »).

**Déclencheurs nommés à écrire (22).**
- Produits :
  - `produits_nes_sans_stock`
  - `produits_seulement_avec_des_articles`
  - `produits_stock_par_le_grand_livre`
  - `produits_reference_d_objet_reservee`
- Factures d'achat et lignes :
  - `factures_achat_seulement_avec_des_articles`
  - `factures_achat_auteur_de_l_etablissement`
  - `factures_achat_complements_apres_validation` (G6)
  - `lignes_achat_stock_coherent`
- Frais d'approche :
  - `frais_approche_achat_auteur_de_l_etablissement` (G6)
- Avoirs fournisseur :
  - `avoirs_fournisseur_seulement_avec_des_articles`
  - `avoirs_fournisseur_auteur_de_l_etablissement`
- Pièces du fournisseur :
  - `pieces_fournisseur_effacees_d_un_brouillon_seulement`
  - `pieces_fournisseur_jamais_modifiees`
  - `pieces_fournisseur_un_seul_document`
  - `pieces_fournisseur_auteur_de_l_etablissement`
- Inventaires d'ouverture :
  - `inventaires_ouverture_seulement_avec_des_articles`
  - `inventaires_ouverture_auteur_de_l_etablissement`
- Mouvements de stock :
  - `mouvements_stock_achat_coherent`
  - `mouvements_stock_auteur_du_document`
  - `mouvements_stock_compte`
  - `mouvements_stock_justifies`
  - `mouvements_stock_auteur_de_l_etablissement`

**Données fictives.**
- Pour chaque établissement « Revente d'articles », un inventaire d'ouverture validé, qui fait naître ses produits.
- Les factures d'achat de `genEtab`, validées ou en brouillon, avec leurs pièces et leurs mouvements.
- Des avoirs fournisseur, dont un sur un lot.
- Les articles fabriqués de la boulangère.
- Des produits de restauration à deux taux.
- Les montants viennent de `calculs.js` (familles `achat` et `bareme`).

**Lectures permises.**
- LP-06, partie achats : pour chaque établissement de la portée, le nombre et le montant hors taxe des achats validés et des avoirs, par fournisseur.
- LP-04, créée ici avec les groupes du module : achats et inventaires à valider, pièces du fournisseur manquantes, stock négatif ou bas. Elle compte seulement dans un établissement où la personne voit ces documents.

**Gestes.**
- Achats :
  - `achat.creer`, `achat.modifier` (brouillon) ;
  - `achat.supprimer_brouillon` (lignes, taux et pièces d'abord, puis l'achat, dans la même transaction) ;
  - `achat.deposer_piece`, `achat.retirer_piece` (brouillon seulement) ;
  - `achat.valider`, avec jeton (« validation d'achat ») ;
  - `achat.corriger_valide` (S150, comme le dit `achats-et-stock.md`) ;
  - `avoir_fournisseur.creer`, `avoir_fournisseur.valider` (avec jeton, même famille).
- Achats hors de France (G6) :
  - `achat.valider` refuse une monnaie sans taux, une acquisition intracommunautaire sans date de livraison et, en franchise en base, une acquisition de marchandises ou une importation (message : les traiter hors de PILIQI) ; il valide une importation sans sa déclaration, à coût provisoire, qui entre dans « Dédouanement à compléter » ; il convertit une fois les montants en centimes d'euro ; au remboursement forfaitaire agricole et en activité exonérée, il ne calcule aucune TVA d'acquisition ni d'importation et montre la phrase grise ;
  - `achat.saisir_declaration_douane` : une fois, sur une importation validée à coût provisoire ; n°, date, droits et TVA recopiés ; corrige le coût du stock, sauf après un avoir fournisseur sur l'achat ;
  - `achat.rattacher_frais` : une facture de transport ou de douane d'un transporteur ou d'un transitaire, fournisseur de la société, rattachée à un achat de marchandises validé de l'établissement ; son HT va au coût du stock, réparti entre les lignes selon leur valeur, par cumul, au centime ;
  - `achat.noter_regularisation_tva_etrangere` : facture rectificative reçue, remboursement obtenu, ou autre avec un motif ; une fois ;
  - `achat.saisir_tva_a_la_main` (Q187) : une TVA autoliquidée que PILIQI ne sait pas calculer, avec un motif obligatoire, inscrite au journal d'audit ; l'autorisation « Achats : saisir la TVA à la main » entre ici au référentiel des autorisations de l'établissement, d'office au propriétaire et aux responsables, précochée pour personne d'autre, jamais à un compte d'un cabinet ni à l'expert-comptable déclaré (`prix-et-tva.md`).
- Inventaires : `inventaire.creer`, `inventaire.modifier`, `inventaire.supprimer_brouillon`, `inventaire.valider`.
- Produits et articles :
  - `produit.modifier`, `produit.archiver`, `produit.restaurer` ;
  - `article_fabrique.creer`, `article_fabrique.modifier`, `article_fabrique.archiver`, `article_fabrique.restaurer` ;
  - `bareme.regler`, `stock.alertes.regler`.

**Écrans à rebrancher.**
- `app-etab2.js` : `pgAchatForm`, `pgAchat`, `pgAvf`, `pgInventaires`, `pgInventaire`, `pgProduitForm` (devient la fiche d'un produit né d'un document, et la création d'un article fabriqué), `pgProduit`, `pgParamPrix`.
- `app-listes.js` : `pgAchats`, `pgAvfs`, `pgProduits`.
- `app-fin3.js` : `pgStock`.
- Espace de la société :
  - « Fournisseurs » (LP-06 complet) ;
  - « Achats et dépenses » (087) : pour les achats, seulement les nombres et montants de LP-06 par établissement. La liste détaillée reste dans chaque établissement. Aucune autre lecture n'est permise (`isolation-et-lectures.md`, l'étude des types n'en ajoute pas).

**Écrans à faire accepter par l'éditeur** (G6 ; protocole, point 8 : rien ne se code avant l'image acceptée) :
- `pgAchatForm` (`app-etab2.js`) : nature de l'achat (France, acquisition intracommunautaire, importation, fournisseur non établi), date de la livraison, monnaie, taux de change et sa source, TVA étrangère, TVA saisie à la main avec son motif ;
- `pgAchat` : la déclaration en douane, les frais d'approche rattachés, la régularisation de la TVA étrangère ;
- les listes « Dédouanement à compléter » et « TVA étrangère à régulariser ».

**Corrections et intégrations.**
- **S148** : un produit suivi naît d'un achat, d'un inventaire d'ouverture ou du livre de police ; « Nouveau produit » disparaît pour lui ; fiche, archivage ; formules du barème.
- **S149** ; **S150**.
- **AM-4** : contrôle du doublon d'une facture d'achat (écrans 073 et 080), comme le dit `achats-et-stock.md`.
- **AM-5** : formules d'arrondi du barème et « Essayer le barème » (écrans 026 et 064), choix retenu par `prix-et-tva.md`. « Essayer » est un geste d'affichage ; « Enregistrer le barème » appelle le serveur.
- **TA 7.1** : « Nouvel article fabriqué » à côté de « Nouveau produit » (070) et « Nouveau service » (071) ; deux taux en restauration sur 070.
- Permission « Articles fabriqués : créer et modifier » (`suite-T1.md`).

**Cas de référence.** Familles `achat` et `bareme` dans `maquette/cas-de-reference/maquette.json` (`cahier/5`, 2.11), écrites par `maquette/outils/cas_de_reference.js` à chaque construction, depuis `base/gestes/calculs.js`.

**Règles à réécrire.**
- `catalogue.md` et `achats-et-stock.md` : rien ; l'article fabriqué, les deux taux de la restauration et le produit suivi y sont écrits depuis le 08/12 (vérifier la concordance).
- `CLAUDE.md` : rien ; le rappel du produit suivi en stock est à jour.

**Tests.**
- Node :
  - le grand livre est en ajout seul ;
  - un mouvement sans document qui le justifie est refusé ;
  - un mouvement d'un article fabriqué est refusé (contrôle et clé) ;
  - un mouvement qui vise un document d'un autre établissement est refusé en introuvable ;
  - une facture d'achat validée ne change plus ;
  - ses montants sont ceux saisis, sans recalcul ;
  - le coût moyen se calcule en dix-millièmes, de part et d'autre d'un arrondi ;
  - un brouillon se supprime en entier, une facture validée jamais ;
  - deux validations avec le même jeton ne créent qu'un mouvement ;
  - LP-06 et LP-04 ne rendent que leurs champs, et rien d'un établissement hors de la portée de `AS`.
  - Achats hors de France (G6) :
    - acquisition intracommunautaire : la TVA de chaque taux est le total HT du taux × le taux, arrondi une fois, autoliquidée, due et déductible sur la même déclaration, sans effet sur le coût du stock ; exigible à la date de la facture, au plus tard le 15 du mois qui suit la livraison (livraison du 20/01 : une facture du 25/01 est exigible le 25/01, en janvier ; une facture du 10/03, le 15/02, en février) ; refusée sans date de livraison ;
    - importation : TVA et droits recopiés, jamais recalculés ; les droits dans le coût ; validée sans déclaration, à coût provisoire et dans « Dédouanement à compléter » ; la déclaration corrige le coût une fois, une seconde est refusée ; après un avoir fournisseur, elle se saisit sans corriger le coût ;
    - frais d'approche : 10,00 € sur trois lignes de même valeur donnent 3,33 €, 3,33 € et 3,34 € ; la même facture de frais rattachée deux fois est refusée ; un fournisseur d'une autre société, ou un achat d'un autre établissement, est refusé en introuvable ;
    - monnaie : taux à huit décimales, montants convertis une fois en centimes à la validation et gardés ; une monnaie sans taux est refusée ; la source `douane` pour une acquisition et `bce` pour une importation sont refusées ; la Banque centrale européenne jusqu'au 31/12/2026, l'arrêté du CIBS dès le 01/01/2027, de part et d'autre de la date ;
    - TVA étrangère : ni déductible ni dans le coût ; une régularisation « autre » sans motif, ou une seconde régularisation, est refusée ;
    - franchise en base : une acquisition de marchandises et une importation refusées avec le message ; au remboursement forfaitaire agricole et en activité exonérée, aucune TVA calculée ;
    - TVA saisie à la main : refusée sans l'autorisation ou sans motif ; inscrite au journal d'audit ; jamais permise à un compte d'un cabinet ni à l'expert-comptable déclaré ;
    - concurrence (deux onglets) : deux saisies de la même déclaration, deux rattachements de la même facture de frais, n'en gardent qu'un.
- Navigateur :
  - chaque geste des achats, avoirs, inventaires, produits et barème, et chaque geste de G6 une fois ses écrans acceptés ;
  - double clic sur « Valider » ;
  - deux onglets qui valident le même brouillon : un seul passe, l'autre reçoit le refus du statut.

**`cahier/6`** : les règles des 12 tables.

**`cahier/5`** : L17 à L19 citent les familles `achat` et `bareme` et les cas de refus du module ; L17 et L18 reçoivent les achats hors de France (G6) et le gel de la correction du coût après un avoir fournisseur.

---

### Module 6 · Ventes, paiements, avoirs, caisse sécurisée et clôtures

**Phase de `cahier/5`** : 3.4 (L16, calcul des ventes) et 3.5 « Ventes, caisse sécurisée et activités des établissements » (L20 à L24 ; L26, clôtures du mois et de l'exercice) ; le relecteur TVA et caisse relit tout le module.

**Objet.** Le cœur de l'argent :
- tickets et factures ;
- paiements et reçus ;
- avoirs et leur utilisation ;
- panier de la caisse ;
- fermeture de caisse ;
- ticket Z de chaque jour ;
- clôtures mensuelle et d'exercice ;
- archives fiscales ;
- registre fiscal chaîné ;
- journal des événements.

**Tables mises en service (19).**
- Ventes : `factures`, `lignes_facture`.
- Paiements : `paiements`, `paiement_allocations`, `recus_paiement`, `lignes_recu_paiement`.
- Avoirs : `avoirs`, `lignes_avoir`, `avoir_allocations`.
- Caisse : `paniers_caisse`, `clotures_caisse`, `clotures_caisse_personnelles`, `clotures_caisse_personnelles_factures`, `clotures_caisse_personnelles_paiements`.
- Clôtures et registre : `clotures_periodes`, `archives_fiscales`, `tetes_registre_fiscal`, `enregistrements_fiscaux`, `traces_evenements`.

Avant nettoyage : 33 unicités, 63 clés, 19 contrôles, 52 déclencheurs, dont 3 nommés (correction 7 comprise : G1 et G2 dans `factures`, `avoirs`, `avoir_allocations` et `paiements`).

**Nettoyage de `cahier/2`.**
- `lignes_facture` et `lignes_avoir` :
  - retirer « ; en cascade » ;
  - ajouter `type_ligne varchar(20)`, défaut `vente`, liste `vente`, `debours`, `taxe_sejour` (TA 7.3, D8) ;
  - ajouter `motif_exoneration varchar(40)` nul, vérifié par le déclencheur `lignes_facture_motif_declare`, qui refuse un motif que la société de l'établissement n'a pas déclaré dans `motifs_exoneration_societe`. C'est le choix de TA 7.3 : une ligne ne porte pas `societe_id`, et la société se lit par l'établissement de la ligne ;
  - ajouter `mode_consommation` nul, liste `sur_place`, `a_emporter`, exigé par le déclencheur `lignes_facture_mode_consommation_en_restauration` dans un établissement « Restauration ».
- `factures` : `chantier_id`, `numero_situation` et la mention de certification arrivent au module 8, pas ici.
- `paiements` : contrôle nouveau `paiements_mode_connu` : `mode_paiement IN ('especes', 'carte_bancaire', 'cheque', 'virement', 'prelevement', 'titre_restaurant', 'cheque_vacances', 'paiement_en_ligne')` (`paiements-et-avoirs.md`). Les titres-restaurant et les chèques-vacances sont des modes de tout établissement, sans règle de TVA propre ; l'écran de la caisse ne propose pas le prélèvement ; « Paiement en ligne » ne se saisit jamais : seul PILIQI l'enregistre (G2, décision du 09/12/2026).
- Écrits dans `cahier/2` par la correction 7, que le module code :
  - G1 (ticket transformé en facture) : `avoirs.ticket_annule_id` et `avoirs_une_annulation_par_ticket`, `factures.ticket_transforme_id`, `factures_une_par_ticket_transforme` et `factures_ticket_transforme_autre`, `avoir_allocations_annulation_sur_sa_facture`, avec leurs contrôles de la nuit ;
  - G2 (paiement en ligne) : `paiements.evenement_prestataire`, unique dans l'établissement, `paiements_en_ligne_sans_vendeur`, la ligne du contrôle de la nuit des paiements sans vendeur qui exclut ce mode, et le contrôle de la nuit de `clotures_caisse_personnelles_paiements` ;
  - G5 (faux ticket Z) : la seule exception de `clotures_caisse_ajout_seul_delete`, le retrait par la procédure de l'éditeur.
- `garde_vente_*` : la phrase dit qu'il refuse une vente ou un encaissement au nom :
  - du propriétaire qui n'a pas coché « Je vends moi-même ici » dans cet établissement ;
  - d'un compte d'un cabinet dans l'établissement d'un client ;
  - de l'expert-comptable déclaré.

  « À revoir après l'étude » disparaît. `garde_vente_paiements` laisse passer, sans auteur, le seul paiement en ligne et sa contre-passation, que PILIQI enregistre au nom de l'établissement (G2).
- `garde_regime_tva_*` : la phrase nomme les cinq régimes et l'assujetti unique.
- `etablissements_activite_gardee_par_ses_documents` lit aussi `lignes_facture` (« Restauration »).
- « Écarts sans décision », écart 3 : tranché par `prix-et-tva.md` (prix unitaire HT en `bigint`, millionièmes d'euro) ; le module le réécrit ainsi.

**Déclencheurs nommés à écrire.**
- `clotures_caisse_signee` et `clotures_periodes_signee` : la signature fictive de la démonstration est une empreinte SHA-256 du contenu, marquée « Démonstration — sans valeur » ; la vraie signature reste dans `cahier/6`, section « Ce que la maquette ne prouve pas ».
- Nouveaux, dans `cahier/2` :
  - `lignes_facture_motif_declare` ;
  - `lignes_facture_mode_consommation_en_restauration` ;
  - leurs équivalents sur `lignes_avoir`.
- Nouveau, écrit dans `cahier/2` par la correction 7 : `avoir_allocations_annulation_sur_sa_facture` (G1).
- Les familles `gardeDocumentsEmis` (factures et avoirs), `gardeVente`, `gardeRegimeTva`, `ajoutSeul` (registre, traces, clôtures) et `figee` sont toutes codées ici, sur leurs tables ; l'option de `clotures_caisse_ajout_seul_delete` laisse passer la seule fonction de l'éditeur qui retire un faux ticket Z (G5).

**Calculs** (`base/gestes/calculs.js`, codé par Opus) :
- TVA de chaque ligne depuis son TTC, au centime le plus proche, demi-centime vers le haut ;
- HT par différence ;
- TVA de chaque taux, l'écart corrigé d'un centime par ligne au plus (`prix-et-tva.md`) ;
- prix unitaire HT en millionièmes d'euro ;
- totaux en centimes entiers, additionnés depuis les montants enregistrés, jamais recalculés (S156) ;
- clôture = somme des montants enregistrés.

`totaux.js` et tous les calculs de la maquette qui recalculent la TVA d'un total sont remplacés (S156). Familles de cas de référence : `vente`, `pu_ht`, `retour`, `cloture`, `credit`.

**Décisions légales à écrire dans `cahier/4` avant le code** (points ouverts de `suite-T1.md`, règles d'argent, tranchés par l'agent Opus du module et relus par le relecteur TVA et caisse) :
- base HT d'un encaissement de services (une seule répartition, partie TTC et TVA) ;
- acomptes : acompte sur devis, devis annulé après acompte, série du reçu d'acompte ; l'écran de l'acompte se crée, avec son image ;
- grands totaux perpétuels et place des débours ;
- restauration sur place, prestation de services en droit, et article fabriqué traité comme un bien : exigibilité et e-reporting ;
- titres-restaurant : plafond journalier ;
- collectivités d'outre-mer : la règle « Copie », l'avoir de Saint-Martin, la mise en page sans taxe et le numéro TGCA exigé avant la première vente sont écrits depuis le 08/12 (`documents-de-vente.md`, `societe-et-etablissements.md`, `territoires-et-ventes-hors-de-france.md`) ; le module les code, et le refus par la base d'une vente sans numéro TGCA s'écrit comme `garde_regime_tva_*`, un déclencheur par table de vente, avec sa phrase dans `cahier/2` ; seule la mention de l'option pour les débits à Saint-Martin reste à décider, après lecture de D11.

**TGCA et collectivités** (`territoires-et-ventes-hors-de-france.md`, `LOIS-COLLECTIVITES-D-OUTRE-MER.md`, 7) :
- aucune ligne de TVA hors des territoires de la TVA, et la mention « TVA non applicable, article L. 211-7 du CIBS » sur chaque document ;
- à Saint-Martin, la TGCA de chaque ligne, calculée par `calculs.js` comme la TVA ; motifs de vente sans TGCA, avec leur mention sur la ligne ; modèle M6-b avec sa colonne « TGCA » ; original papier et PDF « Copie » ;
- la TGCA de chaque encaissement, gardée comme la TVA exigible d'un encaissement de services ;
- clôture par taux de TGCA, sans aperçu de l'e-reporting ;
- ces colonnes et ces tables s'écrivent dans `cahier/2` par le module, avant le code, d'après `LOIS-COLLECTIVITES-D-OUTRE-MER.md`, 7, « Base de données ».

**Données fictives.** Les tickets, factures, paiements, avoirs, caisses, Z et clôtures de `genEtab`, réécrits pour passer par `calculs.js` et les séquences sans trou. Chaque jour depuis la première vente de chaque établissement a son Z, même à zéro, dimanche compris (S141), jusqu'à la veille du jour d'ancrage. Les ventes de la boulangère sont faites par son propre compte (« Je vends moi-même ici »).

**Lectures permises.**
- LP-02 (factures à encaisser), LP-03 (avoirs non utilisés), LP-05 (« Les caisses »), LP-07 (caisses ouvertes ailleurs), LP-15 (première vente de la société), LP-24 (« Ventes » et « Recettes » de la société) ;
- LP-62 (cumuls de la franchise en base : dans un établissement, le seul refus de la vente qui dépasse un plafond, avec son message, sans montant ni autre établissement ; l'« À faire » et la lecture des cumuls dans l'espace de la société viennent au module 10) ;
- LP-04 complétée : brouillons de facture.

**Planificateur** : ticket Z de chaque jour ; factures échues.

**Gestes.** Chacun avec jeton quand sa famille l'exige (1.9).
- Factures :
  - `facture.creer`, `facture.modifier` (brouillon) ;
  - `facture.supprimer_brouillon` (lignes d'abord) ;
  - `facture.emettre` ;
  - `facture.emettre_et_encaisser` (S145 : plusieurs paiements, crédit imputé) ;
  - `facture.envoyer` vient au module 7.
- Caisse :
  - `caisse.vendre` ;
  - `caisse.panier.ajouter`, `caisse.panier.retirer`, qui écrivent `paniers_caisse` : le panier est gardé en base ;
  - `caisse.fermer`.
- Ticket transformé en facture (G1, `documents-de-vente.md`, « Transformer un ticket en facture ») :
  - `ticket.transformer_en_facture`, avec jeton : un ticket entièrement payé, retrouvé par son numéro ; on ne saisit que le client ; dans la même transaction signée, l'avoir d'annulation total du ticket, jamais remis au client, puis la facture aux mêmes lignes, prix, taux et totaux, payée en entier par le crédit de cet avoir ; aucun mouvement de stock ; les deux entrent dans la clôture du jour du geste ;
  - refusé, sous verrou du ticket, pour un ticket qui reste dû, déjà transformé, repris en tout ou en partie par un avoir, ou qui porte un bordereau de détaxe ; il exige les autorisations de créer un avoir et d'émettre une facture.
- Paiements :
  - `paiement.enregistrer` (refuse le mode « Paiement en ligne », que seul PILIQI enregistre, G2) ;
  - `paiement.contre_passer` ;
  - `recu.emettre`.
  - Le paiement en ligne et sa contre-passation (module 19, L82) entrent ici dans la clôture du jour, mode « Paiement en ligne », jamais dans une caisse personnelle, et dans les grands totaux.
- Avoirs :
  - `avoir.creer` : sur un ticket qui porte un bordereau de détaxe, son émission avertit d'annuler ce bordereau dans PABLO, puis d'en émettre un nouveau s'il reste des articles ; le ticket l'indique jusqu'à ce que l'annulation soit notée (`detaxe.annulation`, module 7) (G10) ;
  - `avoir.utiliser` : le crédit de l'avoir d'annulation d'un ticket transformé ne s'impute que sur la facture née de ce ticket (G1).
- Clôtures :
  - `cloture.jour`, manuelle, si la règle le permet ;
  - `cloture.mois` ;
  - `cloture.exercice` ;
  - `archive.telecharger`, qui ne fait que lire, mais s'inscrit au journal d'audit.
- Faux ticket Z (G5, `caisse-et-clotures.md`, « Ticket Z ») : un ticket Z qui n'a pas été produit par la clôture de sa journée arrête la clôture de l'établissement et prévient l'éditeur ; la procédure de l'éditeur (commande `editeur:retirer-ticket-z` du code, `cahier/5`, L26 ; dans la maquette, l'espace de l'éditeur seulement, hors de la démonstration publique) le retire sur pièces, inscrit au journal d'audit et au journal des événements de l'établissement, puis le vrai ticket Z de la journée est produit.

**Écrans à rebrancher.**
- `app-etab.js` : `pgCaisse`, `pgFactureForm`, `pgFacture`, `pgAvoirForm`, `pgAvoir`, `pgPaiementForm`, `pgPaiement`, `etatFact`, `chosesDuEtablissement`.
- `app-vente.js` : `pgVenteForm`, `pgFactureForm`.
- `app-etab2.js` : `pgReleves`, `pgCloture`, `pgRegistre`, `pgEnreg`.
- `app-listes.js` : `pgFactures`, `pgAvoirs`, `pgPaiements`, `pgClotures`.
- `app-real3.js` : `pgSocCaisses` (LP-05).
- `app-fin2.js` : `socVentesShop` (LP-24).
- `app-soc.js` : `socVentes` (LP-24).

**Écrans à faire accepter par l'éditeur** (protocole, point 8 : rien ne se code avant l'image acceptée) :
- G1 : le bouton « Transformer en facture » sur la fiche d'un ticket (`pgFacture`, `app-etab.js`), avec ses refus, et la recherche d'un ticket par son numéro à la caisse (`pgCaisse`) ;
- G2 : le mode « Paiement en ligne » dans `MODES_PAIEMENT` (`app-etab.js`), dans le tableau « Encaissé par mode » du ticket Z (`app-compta.js`), dans la clôture du jour et dans les grands totaux ;
- G10 : l'avertissement à l'émission d'un avoir sur un ticket qui porte un bordereau, et l'indication sur le ticket.

**Corrections et intégrations.**
- **S140** (calcul de la TVA, avec ses exemples comme cas de référence) ;
- **S141**, **S142**, **S143** (journal des événements : ligne retirée, prix baissé) ;
- **S145**, **S146** (nature de l'opération et mentions du PDF) ;
- **S147**, partie clôtures : liste et fiche des clôtures mensuelle et d'exercice, téléchargement de l'archive signée ;
- **S156** ;
- **AM-8** : « Fermer ma caisse » grisé avec sa bulle (écran 036), choix retenu par `caisse-et-clotures.md` ;
- **TA 7.1**, « À changer » : 067 « Créer Facture », lignes exonérées avec motif et débours ; 086 « Ventes » de la société, résumé de tous les établissements de la portée (LP-24) ;
- **TA 6** : le propriétaire qui vend, sa caisse et sa fermeture ;
- chaque PDF, ticket et export porte « Démonstration — sans valeur » (`demonstration.md`).

**Règles à réécrire.**
- Aucune : restauration, exonérations par motif, débours (`prix-et-tva.md`), sept modes de règlement (`paiements-et-avoirs.md`), caisse du propriétaire qui vend (`caisse-et-clotures.md`) et mentions d'exonération (`documents-de-vente.md`) sont écrits depuis le 08/12 ; vérifier la concordance.

**Tests.**
- Node :
  - chaque exemple chiffré de `prix-et-tva.md`, de `territoires-et-ventes-hors-de-france.md` (TGCA) et de S140 au centime ;
  - demi-centime exact ;
  - correction d'un centime par ligne au plus ;
  - une facture émise ne change plus (chaque colonne, sauf celles de `gardeDocumentsEmis`) ;
  - numéros sans trou après un refus au milieu d'une émission ;
  - Z de chaque jour, dimanche compris, même à zéro, écrit une fois ;
  - un second Z du même jour est refusé ;
  - le registre est chaîné : modifier une ligne est refusé, et la chaîne se vérifie ;
  - le propriétaire sans « Je vends moi-même ici » est refusé par `garde_vente_factures` ;
  - avec la case, il vend ;
  - une société sans régime est refusée par `garde_regime_tva_*` ;
  - une caisse ouverte dans A empêche d'encaisser dans B (LP-07) ;
  - un vendeur sans « voir toutes » ne voit pas la facture d'un collègue : introuvable ;
  - LP-02, LP-03 et LP-05 ne rendent aucun nom de client ni numéro de document ;
  - LP-62 : en franchise en base, la vente qui ferait dépasser un plafond de l'année en cours est refusée avec le message de `societe-et-etablissements.md`, celle qui l'atteint exactement permise ; le refus ne dit aucun montant ni aucun autre établissement, et aucun établissement ne lit un cumul.
  - Ticket transformé en facture (G1) : la facture a les lignes, prix, taux et totaux du ticket, payée par l'avoir ; le ticket reste tel qu'il a été signé ; aucun mouvement de stock (`mouvements_stock_justifies` refuse un mouvement de l'avoir ou de la facture) ; refusé pour un ticket dû, déjà transformé, repris par un avoir, ou qui porte un bordereau ; refusé sans l'une des deux autorisations ; un second avoir d'annulation du même ticket est refusé par l'unicité ; le crédit de l'avoir imputé sur une autre facture est refusé ; la TVA d'aucune période ne change et aucun message de retard ; un ticket d'un autre établissement est introuvable ;
  - Paiement en ligne (G2) : le mode est refusé à `paiement.enregistrer` ; un paiement en ligne sans auteur passe `garde_vente_paiements`, un paiement d'un autre mode sans auteur est refusé ; un même événement du prestataire reçu deux fois n'enregistre qu'un paiement ; il n'entre dans aucune caisse personnelle et compte dans la clôture du jour de son enregistrement, ou la suivante ;
  - Faux ticket Z (G5) : toute suppression d'un ticket Z est refusée, sauf par la fonction de l'éditeur, inscrite au journal d'audit et au journal des événements ;
  - concurrence (deux onglets) : deux transformations du même ticket n'en gardent qu'une, l'autre reçoit le refus « déjà transformé » ; une transformation et un avoir simultanés sur le même ticket n'en gardent qu'un.
- Navigateur :
  - chaque geste de la caisse, des factures, paiements, avoirs, clôtures, et de G1, G2 et G10 une fois leurs écrans acceptés ;
  - double clic sur « Émettre » et sur « Encaisser » ;
  - deux onglets qui émettent au même instant ;
  - deux onglets qui ferment la caisse du même compte : la seconde fermeture reçoit le résultat de la première, ou le refus du statut ;
  - « Voir les chiffres » et le choix d'un mois : zéro appel.

**`cahier/6`** : les règles des 19 tables. La section « Ce que la maquette ne prouve pas » reçoit la signature réelle de la caisse et la concurrence de deux vrais postes (`tests/Concurrence/*`).

**`cahier/5`** : L16, L20 à L24 et L26 citent les familles de cas de référence et les tests de concurrence ; l'acompte s'ajoute au lot des paiements (L22) ; L22 nomme les sept modes de règlement saisis, et le mode « Paiement en ligne » que seul PILIQI enregistre ; L21, L23 et L24 reçoivent la transformation d'un ticket en facture (G1), L23 l'avertissement de l'avoir sur un ticket qui porte un bordereau (G10).

---

### Module 7 · Devis, envois, preuves d'opération, ventes hors de France

**Phase de `cahier/5`** : 3.5 (L25, devis ; L27, envois et relances) et 3.7 (L45) pour le guichet unique.

**Tables mises en service (10 + 1 nouvelle).**
- `devis`, `lignes_devis`, `liens_des_devis`, `reponses_des_devis`, `envois_documents`, `preuves_operation`, `bordereaux_detaxe`, `visas_detaxe`.
- Écrites dans `cahier/2` par la correction 7, en ajout seul : `annulations_preuve_operation` (G4) et `annulations_bordereau_detaxe` (G10), chacune unique par preuve ou par bordereau, avec ses clés composées `(etablissement_id, …)`, ses contrôles et son contrôle de la nuit.
- Nouvelle : `ventes_distance_annee`, de niveau société, avec :
  - `societe_id`, `annee smallint`, `total_ht bigint` (centimes) ;
  - les unicités `(societe_id, annee)` et `(societe_id, id)`.

  La TA la laissait « vue ou compteur » : c'est un compteur. L'action de vente le lit sous verrou et le met à jour dans la même transaction, seul moyen de refuser, entre deux établissements qui vendent en même temps, la vente qui ferait dépasser 10 000 €.

Avant nettoyage : 15 unicités, 30 clés, 11 contrôles, 20 déclencheurs, dont 1 nommé, `visas_detaxe_bordereau_non_annule` (correction 7 comprise : `preuves_operation` reçoit « Établie par » obligatoire et l'unicité `(etablissement_id, id)`, `visas_detaxe` ce déclencheur, et les deux tables d'annulation).

**Nettoyage de `cahier/2`.**
- `lignes_devis` : retirer « ; en cascade » ; mêmes colonnes `type_ligne`, `motif_exoneration` et `mode_consommation` que `lignes_facture`.
- `devis` : dépannage à domicile (lieu, devis gratuit ou payant, « signé chez le client »), déjà dans ses contrôles (`devis_sans_depannage_sans_lieu`).
- Déclencheur nommé à écrire : `visas_detaxe_bordereau_non_annule` (G10), qui verrouille le bordereau et refuse le visa d'un bordereau dont l'annulation est notée.

**Décision légale** : l'année précédente des ventes à distance, que PILIQI ne voit pas (L. 232-16) : ce que l'écran demande et ce qu'il fait d'une réponse ; D10 de `cahier/4` la tient en partie : le module la complète sous ce numéro.

**Lectures permises.**
- LP-14 (devis par son jeton, page publique de réponse) ;
- LP-21 (cumul des ventes à distance de biens et des services électroniques, de télécommunication ou de radiodiffusion, sur l'année civile précédente et l'année en cours, et case datée du seuil dépassé : dans un établissement, l'avertissement à 8 000 € et le refus de la vente qui ferait dépasser 10 000 €, ou de toute vente à distance l'année qui suit un dépassement, sans montant ; le cumul ne se lit que dans l'espace de la société) ;
- LP-04 complétée : preuves d'exonération, visas de détaxe, devis.

**Planificateur** : devis expirés ; rappel de la preuve d'exonération ; orange puis rouge de la preuve de douane (30e et 31e jour, au calendrier de l'établissement) ; régularisation à 150 jours.

**Gestes.**
- Devis :
  - `devis.creer`, `devis.modifier` : refusent une date de validité, ou une date prévue de la livraison ou de la prestation, antérieure au jour de la saisie, au calendrier de l'établissement (G8, `documents-de-vente.md`, « Devis ») ; clés proposées au catalogue, ajoutées par le module avec leur code (C6 refuse une clé que rien n'emploie) : `refus.devis.validite_passee` (« La date de validité ne peut pas être passée. ») et `refus.devis.date_prevue_passee` (« La date prévue de la livraison ou de la prestation ne peut pas être passée. »), les deux phrases que la maquette montre déjà ;
  - `devis.supprimer_brouillon` (lignes d'abord) ;
  - `devis.emettre` (jeton) ;
  - `devis.envoyer` (jeton) ;
  - `devis.repondre`, depuis le lien public, espace `lien` ;
  - `devis.transformer_en_facture`.
- Envois : `facture.envoyer`, `avoir.envoyer` (jeton) ; `relance.envoyer`.
- Preuves :
  - `preuve.noter` (exonération, MRN ou CN23), « Établie par » obligatoire (G4) ; pour une livraison intracommunautaire, PILIQI vérifie que les deux « Établie par » diffèrent et ne sont ni la société ni le client, sinon la preuve reste incomplète et rappelée, sans jamais bloquer la vente ;
  - `preuve.annuler` (G4) : motif obligatoire, en ajout seul, par qui a l'autorisation de noter les preuves ; la preuve annulée ne compte plus ;
  - `detaxe.bordereau`, `detaxe.visa` ; le visa est refusé pour un bordereau dont l'annulation est notée (G10) ; il se note encore dans une société suspendue ou résiliée, avec le message qui dit de le reporter sur la déclaration déposée hors de PILIQI (Q202 ; l'entrée R18 de `cahier/4`, que cette correction n'écrit pas, la tiendra) ;
  - `detaxe.annulation` (G10) : date, auteur, n° du nouveau bordereau s'il y en a un, en ajout seul, par qui note les bordereaux, une fois par bordereau.
- `retractation.noter`.

**Écrans à rebrancher.**
- `app-vente.js` : `pgDevisForm`.
- `app-etab.js` : `pgDevisForm`, `pgDevisFiche`.
- `app-listes.js` : `pgDevisListe`.
- Fiche de la facture : preuve et détaxe.
- `app-etab.js:446` (`if (val < TODAY) return fiRefuse('La date de validité est déjà passée.');`, dans l'ancien `pgDevisForm` que `app-vente.js` remplace) : code mort, retiré quand le module rebranche `pgDevisForm` ; le refus de `F.dvenv` (devis dont la validité est dépassée, `documents-de-vente.md`) reste.

**Écran à concevoir et à faire accepter par l'éditeur** (protocole, point 8) : la maquette n'a aucun écran pour noter une preuve ; l'écran de la preuve, de son « Établie par » et de son annulation, et l'annulation du bordereau sur la fiche du ticket (G4, G10), se conçoivent ici et ne se codent qu'une fois leur image acceptée.
- Page publique de réponse à un devis.
- Page de rétractation.
- E-mails dans « Courriers et e-mails envoyés ».

**Corrections et intégrations.**
- **S147**, sauf les clôtures (module 6) : preuve d'exonération sur la fiche de la facture, son rappel et la régularisation à 150 jours ; détaxe des voyageurs (n° du bordereau, date du visa, attente dans l'« À faire », remboursement compté à part dans la clôture) ; devis de dépannage à domicile et page de rétractation.
- **TA 7.1** : 066 « Créer Devis » (débours, exonérées avec motif).
- **TA D10** : vente à distance.
- **Ventes hors de France** (`territoires-et-ventes-hors-de-france.md`) :
  - natures renommées : « export vers un territoire tiers », « prestation à un professionnel établi dans un territoire tiers » ;
  - les natures propres à la TVA ne se proposent pas dans un établissement des collectivités ;
  - à Saint-Martin, la preuve de sortie est le MRN, le CN23 ou la référence du document de transport ;
  - un service de la règle générale vendu depuis une collectivité par une société dont le siège est dans un territoire de la TVA est refusé, avec le message de la règle, mot pour mot ;
  - le cumul des ventes à distance ne compte que les ventes à distance de biens et les services électroniques, de télécommunication ou de radiodiffusion à des particuliers d'autres pays de l'Union (`territoires-et-ventes-hors-de-france.md`, « Vente à distance dans l'Union »), en HT enregistré, avoirs déduits, sans débours, taxe de séjour ni dépôts de garantie, sur tous les établissements de la société.
- Décisions légales de Claude, dans `cahier/4` : détaxe et deux taux de la restauration à Saint-Martin ; mentions d'un export ou d'une nature hors champ depuis les collectivités.

**Règles à réécrire** : aucune ; la vente à distance (`territoires-et-ventes-hors-de-france.md`, « Ventes hors de France ») et les mentions d'exonération (`documents-de-vente.md`) sont écrites depuis le 08/12 ; vérifier la concordance.

**Tests.**
- Node :
  - le lien d'un devis ne montre que ce devis, tel qu'envoyé ;
  - un jeton faux, ou d'un devis d'un autre établissement, rend la même page introuvable ;
  - un devis émis ne change plus ;
  - un envoi rejoué avec le même jeton ne part qu'une fois ;
  - le cumul des ventes à distance : 7 999,99 € sans avertissement, 8 000,00 € avec avertissement, la vente qui ferait passer 10 000,00 € refusée, celle qui l'atteint exactement permise ;
  - un service électronique, de télécommunication ou de radiodiffusion à un particulier d'un autre pays de l'Union compte dans le cumul ; la case datée du seuil dépassé, ou l'année précédente dépassée, refuse toute vente à distance jusqu'à la fin de l'année qui suit le dépassement (LP-21) ;
  - deux établissements qui vendent en même temps (deux onglets) : la somme ne dépasse jamais le seuil ;
  - aucun établissement ne lit un montant du cumul.
  - Dates du devis (G8) : la date d'hier refusée, celle du jour acceptée, pour la validité, le début et la fin de la date prévue, par une requête forgée au serveur comme à la saisie ; au calendrier de l'établissement (à 2 h UTC le 04/12, le 03/12 refusé à Lyon, accepté à Fort-de-France) ; une facture n'a pas ce refus.
  - Preuves (G4) : une preuve sans « Établie par » refusée ; une preuve annulée ne compte plus ; deux « Établie par » égaux, ou égaux à la société ou au client, laissent la preuve incomplète, sans bloquer la vente ; une annulation sans motif refusée ; une annulation ne s'efface ni ne change ; une preuve d'un autre établissement est introuvable ; concurrence : deux annulations de la même preuve n'en gardent qu'une.
  - Détaxe (G10) : un bordereau annulé ne reçoit plus de visa ; un visa manuel de la douane se note même quand PABLO montre le bordereau annulé par la douane ; après le visa, l'avoir rend le prix sans TVA et retire sa base de la ligne des exportations ; concurrence : un visa et une annulation simultanés du même bordereau n'en gardent qu'un, deux annulations n'en gardent qu'une.
  - Société suspendue ou résiliée (Q202) : le visa se note encore, et sa régularisation compte au mois où il est noté, avec le message de report.
- Navigateur : chaque geste du devis, de la réponse publique, de la preuve et de la détaxe ; deux onglets pour le seuil. `tests/devis-dates.js` (correction 7) tient déjà, dans la maquette, le refus des dates passées à la saisie et par une saisie forgée, sans appel au serveur pour le minimum affiché ; le module y ajoute le refus du serveur.

**`cahier/6`** : les règles des 11 tables (10 de `cahier/2` et `ventes_distance_annee`).

**`cahier/5`** : L25 et L27 ; L25 reçoit les tests des dates du devis (G8) ; le compteur des ventes à distance entre en L45 (3.7) pour la déclaration, et en L21 pour le refus ; les preuves et la détaxe (G4, G10) entrent dans le lot qui les tient (L23 pour l'avoir sur un ticket qui porte un bordereau).

---

### Module 8 · Activités des établissements : restauration, hébergement, chantiers, location

**Phase de `cahier/5`** : 3.5 (L30, restauration ; L31, hébergement et taxe de séjour ; L32, chantiers ; L33, location et dépôts de garantie).

**Tables nouvelles (8)**, ajoutées à `cahier/2` d'après TA 7.3 et `paiements-et-avoirs.md`, toutes de niveau établissement (RG-BD-03 : `etablissement_id` non nul, unicité `(etablissement_id, id)`, clés composées, `restrictOnDelete`, contrôle d'isolation) :
- `chantiers` : client, adresse, devis ; `(etablissement_id, client_id) → clients`, `(etablissement_id, devis_id) → devis`.
- `retenues_garantie` :
  - montant, taux (5 % au plus), `reception_travaux date`, échéance, caution ou consignation, encaissée le ;
  - `(etablissement_id, facture_id) → factures`, unique ;
  - contrôle `taux <= 500` ;
  - c'est la dernière part du dû de sa facture de situation (`paiements-et-avoirs.md`) : elle s'encaisse par `retenue.encaisser`, paiement imputé sur cette facture, qu'il solde ; son échéance est un an après la réception des travaux, sauf caution bancaire ou consignation ; avant son échéance, elle n'est ni relancée ni en retard, et le tableau de bord la compte à part ; son encaissement rend exigible la TVA de sa part de services, sauf sous l'option pour les débits (module 10).
- `tarifs_taxe_sejour` : catégorie, tarif par personne et par nuit (centimes), du, au ; périodes sans chevauchement par catégorie, par un déclencheur nommé `tarifs_taxe_sejour_sans_chevauchement`.
- `taxes_sejour` :
  - personnes, personnes exonérées et motif, nuitées, montant ;
  - `(etablissement_id, facture_id) → factures` ;
  - `(etablissement_id, etat_id) → etats_taxe_sejour`.

  Un ticket est une facture de PILIQI : l'étude cite une clé vers « tickets », et le module l'écrit vers `factures`.
- `etats_taxe_sejour` : période, total, reversé le, référence.
- `contrats_location`, la table des contrats de location à durée que L33 annonce et que TA 7.3 ne décrit pas :
  - `numero` (séquence sans trou de l'établissement, famille `contrat`), `client_id`, `objet text`, `du date`, `au date`, `loyer bigint` (TTC, centimes), `periodicite` (liste `jour`, `semaine`, `mois`), `depot_demande bigint`, toutes non nulles ;
  - `(etablissement_id, client_id) → clients` ; unicités `(etablissement_id, numero)` et `(etablissement_id, id)` ;
  - contrôles `au >= du`, `loyer >= 0`, `depot_demande >= 0` ;
  - un contrat qui a un dépôt ne change plus (déclencheur nommé `contrats_location_figes_apres_un_depot`) ; le loyer se facture par `facture.emettre` (module 6), avec le motif d'exonération d'un logement nu quand la société l'a déclaré.
- `depots_garantie`, un mouvement par ligne, en ajout seul (`paiements-et-avoirs.md`, « Dépôts de garantie ») :
  - `sens` (liste `recu`, `rendu`, `garde`), `montant bigint` (contrôle `montant > 0`), `mode_paiement` nul, `motif text` nul, `jour date` de l'établissement, `enregistre_par` et son nom figé, les autres colonnes non nulles ;
  - contrôles : `depots_garantie_mode_connu` : `(sens = 'garde' AND mode_paiement IS NULL) OR (sens <> 'garde' AND mode_paiement IS NOT NULL AND mode_paiement IN ('especes', 'carte_bancaire', 'cheque', 'virement'))`, un dépôt passant par la caisse, sans prélèvement, titre-restaurant ni chèque-vacances, et la part gardée ne bougeant pas d'argent ; `depots_garantie_motif_du_garde` : `sens <> 'garde' OR motif IS NOT NULL` ;
  - `contrepasse_id` nul, le mouvement qu'il contre-passe, `(etablissement_id, contrepasse_id) → depots_garantie`, unique : un dépôt enregistré par erreur se corrige par une contre-passation liée, comme un paiement ;
  - `(etablissement_id, contrat_id) → contrats_location`, `(etablissement_id, client_id) → clients` ;
  - déclencheur nommé `depots_garantie_jamais_plus_rendu_que_recu` : pour un contrat, les rendus et les gardés ne dépassent jamais les reçus, contre-passations déduites, sous le verrou de la ligne du contrat ;
  - `garde_vente_depots_garantie` (famille `gardeVente`) : reçu ou rendu par un compte autorisé à encaisser dans l'établissement, le propriétaire seulement là où il a coché « Je vends moi-même ici » ;
  - ni vente ni paiement d'une facture (TA 7.2) : il ne s'impute sur aucune facture, ne compte dans aucun encaissement des factures ni dans l'e-reporting, et ne paie jamais un loyer impayé (choix strict, `notes/nouveau-piliqi/suite-T1.md`) ; la part gardée pour un dommage se traite comme une indemnité (`prix-et-tva.md`).
- `clotures_caisse_personnelles_depots`, sur le modèle de `clotures_caisse_personnelles_paiements` : les dépôts reçus et rendus dans la caisse ouverte du compte, qu'elle compte à part ; un dépôt rendu en espèces sort de cette caisse.

Colonnes ajoutées à `factures` : `chantier_id`, avec `(etablissement_id, chantier_id) → chantiers`, `numero_situation smallint`, `mention_certification_client text`.

Colonnes ajoutées à `clotures_caisse` et à `clotures_caisse_personnelles` : `depots_recus`, `depots_rendus`, `depots_gardes` et `taxe_sejour` (`bigint`, centimes), montrés à part, jamais dans les ventes (`caisse-et-clotures.md`).

Collectivités (`territoires-et-ventes-hors-de-france.md`) :
- à Saint-Barthélemy et à Saint-Pierre-et-Miquelon, la ligne « Taxe de séjour (5 %) » de la facture du séjour, ses exonérations, la case « Taxe collectée par la plateforme », l'état de chaque mois et son reversement (par mois, ou par quatre mois) ;
- à Saint-Martin, la nuitée à 4 % de TGCA, sans taxe de séjour, et l'état des clients et de la taxe ;
- les documents d'hébergement : dates d'arrivée et de départ ;
- les colonnes que cela demande s'écrivent dans `cahier/2` (`LOIS-COLLECTIVITES-D-OUTRE-MER.md`, 7).

`etablissements_activite_gardee_par_ses_documents` lit aussi ces tables.

**Décisions légales à écrire dans `cahier/4`** (`suite-T1.md`, points de la société et des types) :
- fraction de centime de la taxe de séjour avec les taxes additionnelles ;
- taxe proportionnelle des hébergements non classés et état du logeur (R. 2333-51) : déjà dans D5, cités sans être récrits ;
- acomptes d'un chantier : quelle situation les déduit ;
- marque d'une ligne « travaux dans un logement » ;
- texte de la certification du client ;
- place de la taxe de séjour et des dépôts de garantie dans les grands totaux perpétuels.

**Données fictives** : un établissement de chaque activité (créé au module 1) reçoit ses données :
- tarifs et nuitées ;
- chantiers, situations et retenues ;
- contrats de location et dépôts reçus, rendus et gardés ;
- tickets « sur place » et « à emporter ».

**Gestes.**
- Chantiers : `chantier.creer`, `chantier.modifier` ; `situation.emettre` (jeton, famille émission) ; `retenue.encaisser` (jeton, famille paiement).
- Taxe de séjour : `taxe_sejour.tarif`, `taxe_sejour.etat.creer`, `taxe_sejour.etat.reverser`.
- Contrats : `contrat_location.creer`, `contrat_location.modifier` (avant le premier dépôt).
- Dépôts : `depot.recevoir`, `depot.rendre`, `depot.garder`, `depot.contre_passer`, chacun avec son jeton (famille paiement, `paiements-et-avoirs.md`), dans la caisse ouverte du compte.

**Écrans.** Ils sont nouveaux, avec leurs images à faire accepter (`CLAUDE.md`, point 8) :
- « Taxe de séjour » et la nuitée dans « Créer Facture » ;
- « Chantiers » (liste, fiche avec devis, situations, retenues à encaisser) et « Nouvelle situation » ;
- « Dépôts de garantie » et le contrat de location ;
- choix « Sur place / À emporter » sur l'écran de la caisse ;
- mentions d'assurance obligatoires en « Chantiers » sur 066 et 067.

**Règles à réécrire** : aucune sur le fond ; situations, retenue, certification, assurance et ligne de taxe de séjour (`documents-de-vente.md`), retenue et dépôts (`paiements-et-avoirs.md`), taxe de séjour et dépôts à part dans la clôture (`caisse-et-clotures.md`), état de la taxe de séjour (`emails-audit-fichiers.md`) et écrans des activités (`ecrans.md`) sont écrits depuis le 08/12. Le module ajoute seulement, dans `paiements-et-avoirs.md`, le contrat de location comme table (`contrats_location`), si la règle ne le dit pas déjà.

**Tests.**
- Node :
  - chaque contrôle de part et d'autre de sa limite (taux de retenue 5,00 % permis, 5,01 % refusé) ;
  - chevauchement de tarifs refusé, périodes contiguës permises ;
  - mode de consommation exigé en restauration, refusé ailleurs ;
  - activité décochée refusée quand un document l'utilise ;
  - dépôts : 50 000 reçus, puis 38 000 rendus et 12 000 gardés permis, 12 001 gardés refusés ; deux rendus du même contrat en même temps (deux onglets) : l'un refusé ; un dépôt rejoué avec le même jeton ne s'enregistre qu'une fois ; une contre-passation rend le montant à nouveau disponible ; un dépôt ne compte ni dans le chiffre d'affaires, ni dans les encaissements des factures, ni dans l'e-reporting ; le propriétaire sans « Je vends moi-même ici » refusé ;
  - retenue de garantie : ni relancée ni en retard la veille de son échéance, en retard le lendemain si elle reste due ;
  - isolation des huit tables pour chaque type de compte.
- Navigateur : chaque geste de chaque nouvel écran.

**`cahier/6`** : les règles des 8 tables et des colonnes ajoutées.

**`cahier/5`** : L30 à L33 citent ces tables, leurs gestes et leurs tests ; L33 nomme `contrats_location` et `clotures_caisse_personnelles_depots`.

---

### Module 9 · Facture électronique et e-reporting (SUPER PDP)

**Phase de `cahier/5`** : 3.6 « Espace de la société, comptabilité et facture électronique » (L38 à L41, lots SUPER PDP).

**Tables mises en service (4)** : `connexions_pdp`, `adresses_reception_pdp`, `transmissions_pdp`, `evenements_transmission_pdp`. Avant nettoyage : 7 unicités, 8 clés, 1 contrôle, 1 déclencheur nommé.

**Nettoyage de `cahier/2`.**
- `evenements_transmission_pdp` : retirer « ; en cascade ». Une transmission ne se supprime jamais : la clé restreinte ne coûte rien.
- Hors du dispositif (TA 7.2, `facture-electronique.md`, décision du 08/12/2026) :
  - une facture dont toutes les lignes portent un motif « hors facture électronique » (anciens articles 261 à 261 E, module 3) ne se transmet pas : elle se remet en PDF, avec un message ; une facture qui en mêle à d'autres lignes se transmet entière, ces lignes dans la catégorie de leur exonération avec leur motif ; ces lignes n'entrent dans aucun e-reporting, ni des ventes ni des paiements ;
  - un établissement de Guyane, de Mayotte, de Saint-Martin, de Saint-Barthélemy ou de Saint-Pierre-et-Miquelon ne transmet jamais ses ventes, ni en facture électronique ni en e-reporting : ses factures se remettent en PDF, avec un message ; il reçoit ses factures comme tout établissement ;
  - débours, taxe de séjour et dépôts de garantie n'entrent dans aucun montant de l'e-reporting ; sur une facture électronique, débours et taxe de séjour figurent hors base de la TVA.
- Ventes d'un établissement d'un territoire de la TVA : vers Saint-Martin, Saint-Barthélemy ou Saint-Pierre-et-Miquelon, le bien expédié en G, la prestation à un professionnel qui y est établi en O ; la sous-traitance de travaux en autoliquidation (établissement « Chantiers ») en AE, sans TVA, avec la mention « Autoliquidation », jamais dans l'e-reporting des paiements ; une ligne d'article fabriqué compte comme une livraison de biens.
- E-reporting des paiements : un paiement partiel se répartit entre les parts du document (chaque taux de service, les biens, les débours, la taxe de séjour) au prorata de leur montant restant après un avoir, en cumul dans l'ordre des taux ; seule la part des services soumis à la TVA se déclare.
- Réception (décision du 08/12/2026) : toute société qui a un établissement dans un territoire de la TVA reçoit ses factures électroniques depuis le 01/09/2026, quels que soient sa taille, son type, ses activités et son régime, même quand toutes ses opérations sont exonérées ; une société sans établissement dans un territoire de la TVA ne s'inscrit pas à l'annuaire comme destinataire obligé, et reçoit, comme toute société, les factures qui lui sont adressées. Les données fictives, datées par rapport au jour du visiteur, ont des factures reçues dans chaque société, cabinet compris.
- Factures reçues : seule une facture de marchandises attribuée à un établissement qui a coché « Revente d'articles » s'importe en brouillon de facture d'achat (module 5), l'entrée en stock restant une validation à la main ; une facture de frais ou de matières premières, ou reçue par un autre établissement, reste une facture reçue, à consulter, refuser ou contester ; celle d'un sous-traitant de travaux en autoliquidation se saisit en charge autoliquidée (module 10).

**Déclencheur nommé** : `connexions_pdp_par_le_proprietaire`.

**Services simulés** : `Services.pdp` (dépôt, statuts, factures reçues, e-reporting), au rythme du planificateur.

**Lectures permises** : LP-17 (SIRET, adresses de réception, codes de routage, adresses et références d'acheteur des établissements, pour attribuer une facture reçue).

**Gestes.**
- `pdp.connecter`, `pdp.adresse.declarer` ;
- `pdp.deposer`, fait par l'émission : PILIQI envoie la facture en données (en_invoice) à SUPER PDP, la fait convertir en Factur-X, envoie ce fichier, puis lit le rapport de validation ; il ne signe rien et ne dépose rien au PPF (G7, `facture-electronique.md`, « Émission ») ; le statut revient par le planificateur ;
- `ereporting.deposer`, par clôture journalière ayant des opérations ; journées manquées rattrapées ;
- `ereporting.international.deposer` (`b2bint_invoices`, G7) : sens « out », facture par facture, les factures à un client professionnel non établi en France (export, livraison intracommunautaire, prestation à un professionnel établi hors de France), remises en PDF sans facture électronique ; sens « in », les seules acquisitions intracommunautaires et services achetés à un fournisseur non établi en France dont la TVA est autoliquidée, en facture d'achat ou en charge ; jamais une importation ;
- `facture_recue.attribuer` ;
- `facture_recue.importer_en_achat` (établissement « Revente d'articles » seulement, sinon refus du catalogue), `facture_recue.refuser`, `facture_recue.contester`.

**Écrans à rebrancher.**
- `app-etab2.js` : `pgEreport`.
- `app-listes.js` : `pgEreports`.
- 097 côté client (facture reçue, TA 7.1).
- Espace de la société : connexion SUPER PDP.

**Corrections.** **S144** :
- état réel de chaque envoi (déposé, accusé de réception, rejeté) ; « l'étape 2 » ne s'affiche plus ;
- paiement d'un document mixte réparti au prorata, taux par taux (exemple de S144 en cas de référence `encaissement_services`) ;
- exportation à un particulier en TLB1 ;
- ligne à 0 % avec son motif.

**Règles à réécrire** : aucune sur le fond ; `facture-electronique.md` dit tout depuis le 08/12 (réception, hors du dispositif, collectivités, sous-traitance, parts d'un paiement), et depuis le 09/12 ses deux puces nouvelles, « Émission » et « E-reporting des opérations internationales entre professionnels » (G7) ; le module code ces deux puces et vérifie la concordance.

**Tests.**
- Node :
  - seul le propriétaire connecte SUPER PDP ;
  - une facture reçue s'attribue à l'établissement de son adresse, jamais à un autre ;
  - un statut d'une autre société n'existe pas ;
  - prorata au centime (exemple de S144) ;
  - un paiement partiel d'une facture qui mêle services, biens, débours et taxe de séjour : seule la part des services se déclare ;
  - une facture toute exonérée par un motif hors dispositif ne se transmet pas ; mêlée à une ligne taxée, elle se transmet entière ;
  - un établissement de Guyane ou de Saint-Martin ne transmet rien et reçoit ses factures ;
  - une facture reçue par un établissement sans « Revente d'articles » ne s'importe jamais en achat ;
  - rattrapage d'une journée manquée ;
  - émission (G7) : la facture part en données, revient convertie en Factur-X, et le rapport de validation est lu ; un rapport en erreur laisse la facture non transmise, avec son message ;
  - opérations internationales (G7) : un client professionnel non établi en France ne reçoit pas de facture électronique et entre dans le sens « out » ; une acquisition intracommunautaire et un service autoliquidé entrent dans le sens « in », en facture d'achat comme en charge ; une importation n'y entre jamais ; une vente à un particulier n'y entre pas.
- Navigateur : chaque geste ; le cycle d'un statut avec l'horloge de test avancée.

**`cahier/6`** : les règles des 4 tables.

**`cahier/5`** : L38 à L41 citent la famille `encaissement_services` ; L40 nomme l'obligation de réception du 01/09/2026 et l'import réservé à « Revente d'articles » ; L39 et L41 nomment ce qui reste hors du dispositif ; L39 dit que SUPER PDP convertit en Factur-X et que PILIQI lit le rapport de validation, L41 reçoit l'e-reporting des opérations internationales, ses deux sens et ses tests (G7).

---

### Module 10 · Charges, TVA de la société, crédit de TVA, banque de la société

**Phase de `cahier/5`** : 3.6 (L34, charges ; L35, TVA de la société) et 3.9 (L57) pour la banque de la société ; le relecteur TVA et caisse relit tout le module.

**Tables mises en service (9 + 2 nouvelles).**
- Partie 10 : `types_de_charge_de_la_societe`, `charges`, `lignes_de_charge`, `pieces_de_charge`, `credits_de_tva`, `remboursements_credit_tva`.
- Partie 11 : `connexions_bancaires`, `comptes_bancaires_societe`, `operations_bancaires`.
- Nouvelles (TA 7.3 ; `charges-et-tva.md`, « Société mixte »), de niveau société (`BelongsToSociete`, lues sur les ventes des seuls établissements de la société, filtrées par `societe_id`) :
  - `prorata_deduction`, une ligne par année civile d'une société mixte, écrite par le planificateur le premier jour de l'année suivante, au calendrier du siège :
    - `societe_id`, `annee smallint` ;
    - `ventes_avec_droit bigint` et `ventes_totales bigint`, non nuls : les deux sommes en centimes, HT enregistré (TTC moins TVA), avoirs déduits, sur les établissements des territoires de la TVA, sans débours, taxe de séjour ni dépôts de garantie ; `ventes_avec_droit` compte les lignes sans motif d'exonération ou dont le motif ouvre droit à déduction (export, livraison intracommunautaire). Le prorata se garde exact sous la forme de ces deux sommes, jamais arrondi ;
    - `ventes_avec_droit_retenues bigint`, `ventes_totales_retenues bigint`, `motif_correction text`, `confirme_par`, `confirme_par_nom`, `confirme_le`, nuls jusqu'à la confirmation ;
    - contrôles : `ventes_avec_droit >= 0 AND ventes_avec_droit <= ventes_totales` ; `ventes_avec_droit_retenues IS NULL OR (ventes_avec_droit_retenues >= 0 AND ventes_avec_droit_retenues <= ventes_totales_retenues)` ; `num_nonnulls(ventes_avec_droit_retenues, ventes_totales_retenues, confirme_par, confirme_le) IN (0, 4)` ; `motif_correction IS NOT NULL OR ventes_avec_droit_retenues IS NULL OR (ventes_avec_droit_retenues = ventes_avec_droit AND ventes_totales_retenues = ventes_totales)` ;
    - unicités `(societe_id, annee)` et `(societe_id, id)` ; déclencheur nommé `prorata_deduction_fige_une_fois_confirme`.
  - `regularisations_prorata`, en ajout seul (`ajoutSeul`), toutes ses colonnes non nulles : `societe_id`, `prorata_id`, `ligne_de_charge_id`, `tva_deduite bigint`, `tva_definitive bigint`, `montant bigint`, `mois_tva char(7)` (la déclaration en cours) ; clés `(societe_id, prorata_id) → prorata_deduction`, `(societe_id, ligne_de_charge_id) → lignes_de_charge` ; unicités `(societe_id, prorata_id, ligne_de_charge_id)` et `(societe_id, id)` ; contrôle `montant = tva_definitive - tva_deduite`.

Avant nettoyage : 21 unicités, 25 clés, 29 contrôles, 21 déclencheurs, dont 12 nommés.

**Nettoyage de `cahier/2`.**
- `remboursements_credit_tva.saisi_par` : la clé simple `saisi_par → users (id)` et son déclencheur nommé `remboursements_credit_tva_compte_de_la_societe_ou_de_son_cabinet` sont dans `cahier/2` depuis le module 1 (1.3) ; le module 10 complète sa phrase : un compte de la société, ou un compte du cabinet dont le lien avec la société est actif et accorde « Charges : voir, ajouter, saisir et valider ».
- `charges` :
  - le niveau et la phrase de S154 ;
  - charges dans toute société et tout établissement, cabinet compris ;
  - `fournisseur_hors_france` devient `autoliquidation varchar(30)` nul, liste `fournisseur_hors_france`, `sous_traitance_construction` (pièce qui porte « Autoliquidation »).
- `lignes_de_charge` :
  - unicité nouvelle `(societe_id, id)`, cible de `regularisations_prorata` ;
  - `affectation varchar(20)` nul, liste `ventes_taxees`, `ventes_exonerees`, `mixte` : exigée dans une société mixte, `mixte` proposée d'office, refusée ailleurs, par le déclencheur nommé `lignes_de_charge_affectation_d_une_societe_mixte` ;
  - `prorata_avec_droit bigint` et `prorata_total bigint`, la fraction appliquée à une ligne mixte à sa validation : celle de l'année précédente, sinon celle des ventes de l'année en cours au jour de la validation, 0 % tant qu'il n'y en a aucune ; contrôle `num_nonnulls(prorata_avec_droit, prorata_total) IN (0, 2)` ;
  - `sans_tva boolean` (défaut faux), contrôle `NOT sans_tva OR (taux = 0 AND tva = 0 AND tva_deductible = 0)`, l'unicité devenant `(charge_id, version, taux, sans_tva)` ; une charge d'un établissement hors des territoires de la TVA n'a que des lignes « sans TVA », la taxe qu'écrit sa pièce entrant dans son montant (déclencheur nommé `lignes_de_charge_sans_tva_hors_des_territoires`).
- `credits_de_tva` : la phrase cite AM-9 (crédit comme somme à recevoir).
- Avoir d'un fournisseur sur une charge validée (G9, `charges-et-tva.md`) : le module choisit, avant le code, entre une nature `avoir_fournisseur` de plus dans `charges.nature_correction` et une table à part en ajout seul, clé composée `(societe_id, charge_id) → charges (societe_id, id)` ; dans les deux cas l'avoir garde des montants positifs, son signe venant de sa nature (`charges_montants_positifs` reste), et la base refuse un avoir qui rendrait plus que ce qui reste de la charge. La note de `charges.md` (correction 7) dit les deux options ; ce choix se soumet à l'éditeur s'il change une règle.
- État de la TGCA (Saint-Martin) : la page « TVA » devient « TVA et TGCA » quand la société a un établissement de Saint-Martin ; l'état reprend les lignes 01 à 11 du formulaire 46460 depuis les montants enregistrés, avec son exception d'arrondi à l'euro ; avertissement à 2 000 € au trimestriel. La TVA de la période, la CA3, le report du crédit et les seuils de la CA3 ne comptent jamais un établissement hors des territoires de la TVA. Une taxe locale payée à un fournisseur entre dans le montant de la charge.

**Déclencheurs nommés à écrire (17).**
- Charges :
  - `charges_comptes_de_la_societe_ou_de_son_cabinet` (nommé dans `cahier/2` au module 1, garde de la clé simple déclarée `validee_par_compte` et `renvoyee_par`, codé ici)
  - `charges_coherente`
  - `charges_d_une_societe_a_etablissements`
  - `charges_validee_jamais_effacee`
  - `charges_correction_d_une_charge_validee`
  - `charges_coherente_lignes`
  - `charges_coherente_pieces`
- Lignes et pièces de charge :
  - `lignes_de_charge_d_une_charge_validee`
  - `lignes_de_charge_affectation_d_une_societe_mixte` (nouveau)
  - `lignes_de_charge_sans_tva_hors_des_territoires` (nouveau)
  - `pieces_de_charge_effacees_avant_la_validation`
  - `pieces_de_charge_jamais_modifiees`
- Crédit de TVA :
  - `credits_de_tva_d_une_societe_au_reel`
  - `remboursements_credit_tva_d_une_societe_au_reel`
  - `remboursements_credit_tva_compte_de_la_societe_ou_de_son_cabinet` (nommé dans `cahier/2` au module 1, garde de la clé simple déclarée `saisi_par`, codé ici)
- Prorata :
  - `prorata_deduction_fige_une_fois_confirme` (nouveau)
- Banque :
  - `connexions_bancaires_par_le_proprietaire`

**Décisions légales à écrire dans `cahier/4` avant le code** (`suite-T1.md`, règles d'argent, tranchées par l'agent Opus et relues par le relecteur TVA et caisse) :
- déjà dans `cahier/4`, cités sans être récrits : arrondi de la CA3 à l'euro (S16) ; exercice décalé, crédit de départ et début de la chaîne (S15) ; nature de la charge par ligne (S18) ; régimes, activité exonérée et prorata, L. 223-11 et L. 223-12 (D3) ; remboursement forfaitaire et régime simplifié agricoles (D3, D15) ; Guyane, Mayotte et collectivités (D11) ;
- à écrire, ou à compléter sous le numéro de l'entrée qui les tient en partie :
  - activité exonérée sans TVA affichée (S96) ;
  - Guyane et Mayotte dans la TVA de la période d'une société qui a d'autres établissements (D11) ;
  - débours et ventes à distance dans la CA3 ;
  - déclarations faites hors de PILIQI par une société sans cabinet lié (S94, S98) ;
  - prorata de déduction (D3) : CIBS L. 223-11 et suivants relus sur Légifrance ; délai de la régularisation ; option L. 223-15, secteurs distincts L. 223-16, exclusions L. 223-13 et L. 223-14 ; le prorata gardé exact et les 0 % de la première année sans vente sont déjà des règles (`charges-et-tva.md`) ;
  - CA3 propre d'un cabinet sans cabinet lié ;
  - formulaire et calendrier de la déclaration annuelle du régime simplifié agricole, et mention du remboursement forfaitaire agricole (D3, D15) ;
  - autoliquidation du bâtiment : ligne de la CA3 et code (D6) ;
- les rappels de `CLAUDE.md` ne sont plus que des renvois depuis le 08/12/2026 ; le régime des seuls établissements d'un territoire de la TVA, la TGCA et l'arrondi de la CA3 et de l'état de la TGCA sont dans leurs thèmes, à jour : rien à proposer.

**Services simulés** : `Services.banque`.

**Lectures permises** : LP-19, LP-20, LP-22, LP-23, LP-32, LP-33, LP-63 (encaissements du remboursement forfaitaire agricole), LP-64 (CA3 notées) ; LP-62 complétée : l'« À faire » du plafond de l'année précédente et la lecture des cumuls dans l'espace de la société.

**Gestes.**
- Charges :
  - `charge.creer`, `charge.modifier`, `charge.deposer_piece`, `charge.retirer_piece` ;
  - `charge.valider` ;
  - `charge.supprimer` : brouillon seulement ; le propriétaire ne supprime pas la charge d'un autre (S154) ;
  - `charge.corriger_validee` ;
  - `note_de_frais.deposer` (case « Charges : déposer mes notes de frais ») ;
  - `charge.payer` (AM-3) ;
  - `charge.avoir_fournisseur.deposer`, `charge.avoir_fournisseur.valider` (G9) : rattaché à une charge validée, sans jamais la modifier ; il garde les montants de sa note d'avoir ; PILIQI propose pour chaque taux la TVA du HT cumulé des avoirs de la charge, moins ce que ses avoirs précédents ont déjà rendu, avec les tolérances des charges ; une note « nette de taxe » n'a pas de TVA ; sa TVA déductible se réduit dans la même proportion que celle de la charge ; il compte en moins au mois de la date de sa note, ou au mois en cours quand celui-ci est déjà déclaré ; il ne rend jamais plus que ce qui reste de la charge.
- Société suspendue, résiliée, révoquée ou close (Q202, décision du 09/12/2026, `charges-et-tva.md`) : aucune charge ne s'y dépose, ne s'y valide ni ne s'y corrige ; aucune CA3 ne s'y prépare, ne s'y accepte, ne s'y télétransmet ni ne s'y note, même pour une période antérieure ; la page TVA, en lecture seule, dit de déclarer la TVA hors de PILIQI ; une charge peut désigner un établissement fermé ou cédé, depuis l'espace de la société ; à la levée d'une suspension, PILIQI reprend au mois en cours.
- CA3 et achats (G6, L35) : les lignes « TVA autoliquidée (achats dans l'Union, importations) » et « Importations » se tirent des achats validés de l'établissement (acquisitions intracommunautaires et importations, `factures_achat.nature_achat`), et non plus des données fictives de `app-fin3.js` (`V.auto`, `f.aic`, `f.imp`, `c.A4`, `c.imp`) ; la tuile « TVA collectée » de la page des charges (`app-real2.js`) compte l'autoliquidation des achats de marchandises ; le message du seuil (`app-fin3.js`, « chiffre d'affaires, acquisitions taxables comprises ») dit qu'il ne voit que les acquisitions entrées par les achats.
- Types de charge : `type_charge.creer`, `type_charge.archiver` (propriétaire ; jamais le comptable, S154).
- Crédit de TVA :
  - `credit_tva.declarer` ;
  - `remboursement_credit_tva.demander`, `remboursement_credit_tva.noter_recu` ;
  - `prorata.confirmer` et `prorata.corriger` (avec un motif), chacun avec son jeton et inscrit au journal d'audit de la société, catégorie « opérations » : par qui valide les charges ; la confirmation crée une ligne de `regularisations_prorata` par ligne mixte de l'année, sa TVA déductible au prorata définitif arrondie une fois, moins celle déjà déduite, jamais une TVA recalculée sur un total.
- Qui saisit et valide : le propriétaire et le comptable qui a « Charges : voir, ajouter, saisir et valider » ; dans le dossier d'un client lié, selon le rôle du membre de l'équipe du dossier (`charges-et-tva.md`) : le collaborateur comptable saisit et valide, l'assistant saisit sans valider (sa charge naît « à valider »), le chef de mission et le signataire valident, la consultation voit ; sans signataire valable, aucune charge du dossier ne se valide. Une charge qu'ajoute, avec ses chiffres et sa pièce, qui peut la valider naît validée.
- Lecture : le prorata, l'affectation et la TVA déductible d'une ligne mixte ne se lisent que par qui voit la TVA de la société ; pour tout autre compte, la fonction de lecture des lignes de charge rend la TVA sans part déductible et la mention « TVA déductible fixée par la société ».
- Banque : `banque.connecter`, `banque.synchroniser` (avec `avant` : `Services.banque.operations`), `banque.rapprocher`.

**Écrans à rebrancher.**
- `app-real2.js` : `pgCharges`, `listeDuMoisCh`, `formCh`.
- `app-fin3.js` : `pgCharges`, `pgTva`.
- `app-fin2.js` : `mcBank`, `pgTreso`, `pgImpots`, compteur du menu TVA (supprimé, `suite-T1.md`).
- `app-soc.js` : `socBanque`, `socAchats`.
- Écrans à faire accepter par l'éditeur (protocole, point 8) : l'avoir d'un fournisseur rattaché à une charge, en moins au mois de sa note (`pgCharges` de `app-fin3.js` et `app-real2.js`), et la page TVA en lecture seule d'une société suspendue ou résiliée (Q202).
- Pages nouvelles :
  - « À payer » ;
  - « Mes notes de frais » ;
  - table mensuelle du crédit de TVA (082) ;
  - « Charges de l'établissement » pour un responsable ;
  - page TVA selon le régime : au régime simplifié agricole, la TVA de chaque mois, la déclaration annuelle et les acomptes trimestriels quand la TVA de l'année précédente dépasse 1 000 € ; au remboursement forfaitaire agricole, la seule liste des encaissements de l'année civile, restitutions déduites, de ses livraisons de biens à des clients assujettis (LP-63), en PDF et en Excel ; en franchise et en activité exonérée, aucune TVA.

**Corrections et intégrations.**
- **S154** ; **S155** (la phrase sur la TVA pour un responsable).
- **AM-1** : remboursement du crédit de TVA, coefficient de déduction, arrondi de la CA3 (écrans 081, 118 et 106).
- **AM-3** : paiement des charges et des achats, « À payer », « Mes notes de frais » (écrans 080, 002 et 041, 087).
- **AM-9** : le crédit de TVA comme somme à recevoir, et sa table mensuelle (écran 082).
- **TA 7.1** : 100 et 106, prorata de déduction.

**Cas de référence** : familles `charge`, `tva_periode` et `credit`, complétées ; famille nouvelle `prorata` (6 000 000 de ventes taxées et 4 000 000 d'exonérées : une électricité mixte de 24 000 TTC à 20 % porte 4 000 de TVA, dont 2 400 déductibles ; la régularisation de l'année) ; `tva_periode` reçoit l'exigibilité d'un encaissement partiel d'une facture avec débours (main-d'œuvre de 12 000 TTC à 20 %, débours de 2 976, encaissement de 10 000 : 2 000 × 10 000 ÷ 14 976 = 1 335,47, soit 1 335 exigibles) et celle de l'encaissement d'une retenue de garantie.

**Règles à réécrire** : aucune sur le fond ; `charges-et-tva.md` dit depuis le 08/12 les cinq régimes, le prorata, les lignes mixtes, les charges dans toute société et le rôle de l'équipe du dossier ; le module y ajoute seulement les noms `prorata_deduction` et `regularisations_prorata` si la règle ne nomme pas ses données.

**Tests.**
- Node :
  - une charge validée ne s'efface jamais et se corrige par une charge de correction ;
  - le prorata se calcule depuis les ventes HT des établissements des territoires de la TVA, en centimes, sans débours, taxe de séjour ni dépôts, et se garde exact ; la TVA déductible d'une ligne mixte s'arrondit une fois, de part et d'autre d'un demi-centime ; la première année sans vente, 0 % ;
  - un responsable lit une ligne mixte sans sa part déductible ; une affectation dans une société qui n'est pas mixte est refusée ; un prorata confirmé ne change plus ;
  - l'assistant d'un dossier saisit une charge « à valider » et ne la valide pas ; sans signataire valable, la validation est refusée ;
  - une charge d'un établissement de Saint-Martin à 20 % refusée, « sans TVA » permise ; une charge en franchise n'a aucune TVA déductible ;
  - LP-22 ne se lit que dans l'espace de la société ;
  - LP-23 ne réunit que les établissements de Saint-Martin, ne se lit que sur la page « TVA et TGCA » de l'espace de la société, par qui y voit la TVA, jamais dans un établissement ;
  - LP-20 ne rend que le fait du dépassement et son mois, à 999 999,99 € et 1 000 000,00 €, puis à 1 099 999,99 € et 1 100 000,00 € ;
  - LP-33 ne rend qu'un booléen ;
  - LP-62 ne rend dans l'« À faire » que le fait du plafond de l'année précédente atteint, sans montant, au propriétaire et à l'administrateur qui peut modifier les réglages fiscaux ; les cumuls ne se lisent que dans l'espace de la société, par qui y voit la TVA ;
  - LP-63 ne liste que les encaissements de livraisons de biens à des clients assujettis de l'année civile, restitutions déduites, avec leurs seuls champs, et seulement au remboursement forfaitaire agricole ;
  - LP-64 ne rend que les CA3 notées de la société, par qui y voit sa TVA ;
  - LP-32 ne rend que des noms de fournisseurs non archivés ;
  - un vendeur sans la case des notes de frais est refusé ; avec, il ne voit que les siennes ;
  - un administrateur d'une sélection n'ouvre ni les finances ni la TVA de la société ;
  - avoir d'un fournisseur sur une charge (G9) : la charge ne change pas ; la TVA proposée est celle du HT cumulé des avoirs moins ce que les précédents ont rendu ; un avoir qui rendrait plus que ce qui reste de la charge est refusé ; il compte au mois de sa note, ou au mois en cours quand celui-ci est déclaré ; sa TVA déductible se réduit dans la proportion de la charge ; une note « nette de taxe » n'a pas de TVA ; concurrence : deux avoirs simultanés ne rendent jamais plus que ce qui reste ;
  - société suspendue, résiliée, révoquée ou close (Q202) : chaque refus (déposer, valider, corriger une charge ; préparer, accepter, télétransmettre, noter une CA3, même antérieure) ; la page TVA en lecture seule ; une charge d'un établissement fermé ou cédé, depuis l'espace de la société ; la reprise au mois en cours après la levée d'une suspension ;
  - CA3 (G6) : les lignes de l'autoliquidation et des importations viennent des achats validés, au centime, et ne comptent jamais un achat en brouillon ni un achat d'une autre société.
- Navigateur :
  - chaque geste des charges, de la TVA, du crédit, de la banque ;
  - « Voir les chiffres » et le choix d'un mois : zéro appel.

**`cahier/6`** : les règles des 11 tables.

**`cahier/5`** : L34 et L35 citent les familles, `prorata_deduction` et `regularisations_prorata` ; L34 reçoit l'avoir d'un fournisseur sur une charge (G9) et les refus d'une société suspendue (Q202), L35 les lignes de la CA3 tirées des achats (G6) et l'arrêt de la CA3 d'une société suspendue (Q202) ; L57 reprend la banque de la société.

---

### Module 11 · Tableaux de bord, graphiques, téléchargements par période

**Phase de `cahier/5`** : 3.5 (L28, téléchargement des documents par période ; L29, tableau de bord de l'établissement) et 3.6 (L36, accueil de la société ; L37 pour l'export comptable, LP-18).

**Tables mises en service (2)** : `preferences_tableau_de_bord`, `telechargements_documents`. Avant nettoyage : 2 unicités, 5 clés, 4 contrôles, 1 déclencheur nommé (`telechargements_documents_par_la_case_du_lien`, codé ici et testé au module 14 avec les comptes du cabinet). S'y ajoute `telechargements_documents_demandeur_de_la_societe_ou_de_son_cabinet` (nommé dans `cahier/2` au module 1, garde de la clé simple déclarée `demande_par`, codé ici).

**Lectures permises.**
- LP-18 : export comptable de la société, à l'étape 5.
- LP-26 : téléchargement par période, espace de la société.
- LP-29 : chiffres clés et graphiques, dont la carte « Écart des prix d'achat », limitée aux colonnes nommées.
- LP-65 : la puce « jamais » de la règle, garde de `LP.graphiquesSociete()` marquée à part : pour un compte d'un cabinet et pour l'expert-comptable déclaré, elle lève `Introuvable` partout, avant toute lecture.

**Gestes.**
- `preference.tableau_de_bord`, en arrière-plan (1.9).
- `telechargement.demander`, qui inscrit le téléchargement et le journal d'audit.
- Choisir un mois, un graphique ou une période est un geste d'affichage.

**Écrans à rebrancher.**
- `app-dash.js` : `pgEtabDash`, qui garde quatre chiffres et dix-neuf graphiques (S153 ; `suite-T1.md` : il n'en montre aujourd'hui qu'un).
- `app-real3.js` : `pgSocDash`, ses graphiques.
- `app-fin2.js` : `socDash`.
- `app-real4.js` : `pgTelecharger`.
- `app-zip.js` : ZIP du mois.
- `app-cabr2.js` : la grille des graphiques du cabinet est retirée (Q3, `suite-T1.md`) ; `pgGraphiquesClient` disparaît.

**Corrections et intégrations.**
- **S153**.
- **S162** : mécanisme commun `Fichiers.csv(lignes)`, qui fait précéder d'une apostrophe un texte qui commence comme une formule (`=`, `+`, `-`, `@`, tabulation, retour chariot), et inscription de chaque export au journal d'audit. Son usage par le cabinet vient au module 16.
- **AM-2** : graphiques par période (écrans 001, 040 et 075).
- **AM-12** : barres empilées par établissement (écran 075).
- **Q3**.
- **TA 7.1** : livre des recettes et registre des achats du micro-entrepreneur dans les téléchargements (D12).
- Le téléchargement de l'état de la TGCA et des états de la taxe de séjour s'inscrit au journal d'audit (`LOIS-COLLECTIVITES-D-OUTRE-MER.md`, 7).
- `tableau-de-bord.md` : le chiffre d'affaires est net des avoirs, sans débours, taxe de séjour ni dépôts de garantie ; « Aujourd'hui » montre les dépôts reçus et rendus à part ; la retenue de garantie pas encore échue se compte à part, jamais en retard ; les achats HT et la carte « Écart des prix d'achat » n'existent que si le tableau compte un établissement qui a coché « Revente d'articles » ; la TVA à payer ne se montre jamais pour une vue qui ne compte que des établissements hors des territoires de la TVA.

**Règles à réécrire** : aucune ; le livre des recettes et le registre des achats (`emails-audit-fichiers.md`) et le propriétaire qui vend (`tableau-de-bord.md`) sont écrits depuis le 08/12 ; vérifier la concordance.

**Tests.**
- Node :
  - un graphique ne compte un établissement que si la personne y voit tous les documents qu'il compte ;
  - `AS` ne voit rien hors de sa sélection ;
  - un responsable sans la case des graphiques est refusé ;
  - un vendeur et un observateur ne reçoivent jamais la case (la base le refuse, module 1) ;
  - LP-65 : LP-29 lève `Introuvable` pour tous les comptes de cabinet et pour `EC` ;
  - un CSV désamorce `=SOMME(A1:A9)` en `'=SOMME(A1:A9)` ;
  - un dépôt de garantie et une taxe de séjour ne changent pas le chiffre d'affaires ; un tableau sans établissement « Revente d'articles » n'a ni achats ni « Écart des prix d'achat » ; un établissement de Guyane seul : aucune TVA à payer, pas même zéro.
- Navigateur :
  - chaque graphique, chaque période ;
  - téléchargement ZIP et CSV ;
  - zéro appel pour chaque choix d'affichage ;
  - un appel pour l'enregistrement d'une préférence.

**`cahier/6`** : les règles des 2 tables.

**`cahier/5`** : L28, L29, L36 et L37.

---

### Module 12 · Livre de police et objets d'occasion

**Phase de `cahier/5`** : 3.7 « Occasion (étape 14) et guichet unique OSS » (L42 à L44 ; L45, l'OSS, est au module 7 pour son compteur) ; le relecteur TVA et caisse relit la marge et les espèces.

**Tables mises en service (9).**
- `declarations_prealables`, `pieces_declaration_prealable` ;
- `livres_police`, `rachats`, `objets_rachetes`, `mentions_rachat`, `pieces_rachat`, `presentations_livre` ;
- `clotures_caisse_personnelles_rachats`.

Avant nettoyage : 13 unicités, 35 clés, 16 contrôles, 41 déclencheurs, dont 19 nommés.

**Nettoyage de `cahier/2`.**
- `controles_livre_cabinet` passe en partie 18, « supprimée » (S130 ; `suite-T1.md`). Le compte des tables générées baisse d'une.
- `livres_police_d_une_societe_commerce` devient `livres_police_d_un_etablissement_d_occasion`, renommé partout où il est cité. Sa phrase dit « dans un établissement qui coche « Objets d'occasion » » (TA 3.2).
- Prix des rachats en centimes entiers (S151).
- IMEI unique parmi les objets en stock de l'établissement (S152).
- Aucune copie de la pièce d'identité (S21).

**Déclencheurs nommés à écrire (19).**
- Déclarations préalables :
  - `declarations_prealables_seule_la_remplacante`
  - `pieces_declaration_prealable_jamais_modifiees`
- Livres de police :
  - `livres_police_papier_avant_l_ouverture`
  - `livres_police_d_un_etablissement_d_occasion`
  - `livres_police_auteur_de_l_etablissement`
- Rachats :
  - `rachats_lot_dans_son_total`
  - `rachats_especes_d_un_lot`
  - `rachats_livre_ouvert`
  - `rachats_vendeur_autorise`
  - `rachats_auteur_de_l_etablissement`
- Objets rachetés :
  - `objets_rachetes_parts_egales_au_prix`
  - `objets_rachetes_imei_unique_en_stock`
  - `objets_rachetes_vingt_au_plus`
- Mentions et pièces :
  - `mentions_rachat_auteur_de_l_etablissement`
  - `pieces_rachat_jamais_modifiees`
  - `pieces_rachat_effacement_apres_dix_ans`
  - `pieces_rachat_complement_par_une_mention`
- Présentations et caisse :
  - `presentations_livre_auteur_de_l_etablissement`
  - `clotures_caisse_personnelles_rachats_en_especes`

**Décisions légales à écrire dans `cahier/4`** : codes e-reporting de la marge (TMA1, `suite-T1.md`).

**Image à faire accepter** : modèle M6-b, ligne sur la marge dans les colonnes « PU HT » et « Total HT » (`suite-T1.md`).

**Décision légale de Claude, dans `cahier/4`** : TVA sur la marge et « Objets d'occasion » à Saint-Martin et dans les établissements sans taxe.

**Page « Stock et occasions » de la société** (`notes/nouveau-piliqi/suite-T1.md`, « attendent leur lot ») : créée ici. Elle ne montre que ce que permettent les lectures de l'espace d'administration (LP-04 pour le stock bas ou négatif) ; elle n'ajoute aucune lecture.

**Données fictives** : les livres, rachats, objets, mentions et déclarations de `S.lpx`, `S.regx`, `S.decl`, `S.livres`, `S.rachatOk` et `S.depv`, réécrits en centimes.

**Gestes.**
- Livre : `livre.ouvrir`, `livre.papier_noter`.
- Rachats :
  - `rachat.inscrire` (autorisation « Livre de police : inscrire un rachat ») ;
  - `rachat.mention` ;
  - `rachat.piece.deposer` ;
  - `rachat.payer_especes`.
- `objet.vendre` : par la vente du module 6, avec la marge.
- `declaration_prealable.deposer`, `declaration_prealable.remplacer`.
- `presentation.noter`.
- `depot_vente.*` : les gestes de `S.depv`, nommés un par un d'après `app-occasion.js`.

**Écrans à rebrancher.**
- `app-livre.js` : `pgLivreSeul`, `ficheRachat` ; la copie de la pièce d'identité, ligne 270, disparaît (S21).
- `app-occasion.js` : les objets d'occasion.

**Ponts supprimés** : `Pont.etablissementParCle` et `Pont.etabData`. Tout ce qu'un établissement montre vient désormais des tables. `genEtab`, `etabData` et `MD_CACHE` disparaissent, et C8 interdit `S.md`.

**Corrections** : **S130**, partie établissement (la table disparaît ; les rachats seront des pièces sous « Factures d'achat » au module 14, et l'état « Traitée » au module 15) ; **S151** ; **S152** ; **S21**.

**Cas de référence** : familles `marge`, `rachat_partage` et `especes_rachat`.

**Règles à réécrire** : `achats-et-stock.md` (produits nés du livre de police, rien de nouveau si déjà écrit).

**Tests.**
- Node :
  - un rachat sans l'autorisation est refusé ; un responsable ne la coche pas ;
  - un IMEI en double parmi les objets en stock est refusé, et permis quand l'autre est vendu ;
  - vingt objets dans un lot passent, vingt et un sont refusés ;
  - les parts égales au prix au centime ;
  - le paiement en espèces d'un lot au-delà de la limite est refusé, la limite exacte permise ;
  - une pièce ne se modifie jamais ;
  - aucune copie d'identité n'est gardée.
- Navigateur : chaque geste du livre, des rachats, des déclarations et des objets.

**`cahier/6`** : les règles des 9 tables ; une ligne « supprimée » pour `controles_livre_cabinet`.

**`cahier/5`** : L42 à L44.

---

### Module 13 · Cabinets, équipe du cabinet et lien avec le client

**Phase de `cahier/5`** : 3.8 « Cabinets et lien avec le client » (L46 à L48, et L51 pour les journaux d'audit du cabinet et des dossiers) ; le relecteur sécurité de l'isolation relit tout le module.

**Objet.**
- Le cabinet :
  - ses membres, leur qualité et sa vérification à l'Ordre ;
  - son responsable du dispositif anti-blanchiment ;
  - ses dossiers et l'équipe de chacun ;
  - ses invitations et demandes de rattachement.
- Le lien avec le client : ses cases et les établissements qu'il ouvre ; « Mon cabinet » du client, identité et équipe.

**Tables mises en service (8 + 1 nouvelle).**
- `cabinets`, `dossiers_cabinet`, `equipes_dossier`, `invitations_cabinet`, `liens_cabinet`, `autorisations_cabinet`, `referentiel_autorisations_cabinet`, `etablissements_cabinet`.
- Nouvelle (ÉQUIPE 5.3) : `qualites_membres`.

Avant nettoyage : 18 unicités, 24 clés, 7 contrôles, 15 déclencheurs, dont 9 nommés.

**Nettoyage de `cahier/2`** (ÉQUIPE 5.3, sous les noms de `cahier/2`).
- On garde `dossiers_cabinet` et `equipes_dossier`, qui sont la base de référence. L'étude, écrite depuis le code d'aujourd'hui, les appelait `dossiers` et `roles_dossier`. Une table par notion.
- `equipes_dossier` :
  - le contrôle `equipes_dossier_role_connu` prend `signataire`, `chef_de_mission`, `collaborateur`, `assistant`, `consultation`, `paie`, `juriste` ;
  - ajouter `donne_par`, `donne_par_nom`, `donne_le`, `retire_le`, `retire_par`, `retire_par_nom`, au lieu de `confie_par`, `confie_par_nom` ;
  - nouveaux déclencheurs :
    - `equipes_dossier_signataire_inscrit_et_verifie` (une ligne `signataire` en cours exige une qualité en cours, `expert_comptable` ou `salarie_autorise_agc`, vérifiée et non retirée) ;
    - `equipes_dossier_donne_par_le_proprietaire`.
- `qualites_membres` (cabinet), avec :
  - `societe_id`, `user_id` ;
  - `qualite`, liste `expert_comptable`, `salarie_autorise_agc`, `acces_partiel`, `stagiaire` ;
  - `numero_ordre`, `conseil_regional` ;
  - `declaree_par`, `declaree_le` ;
  - `verifiee_le`, `voie` (`annuaire`, `editeur`) ;
  - `refusee_le`, `retiree_le` ;
  - les clés `(societe_id, user_id)` et `(societe_id, declaree_par) → users (societe_id, id)` ;
  - le déclencheur `qualites_membres_d_un_membre_du_cabinet`.

  Au retrait d'une qualité, l'action met fin, dans la même transaction, à chaque ligne `signataire` du membre. Le déclencheur `equipes_dossier_signataire_inscrit_et_verifie` refuse l'état contraire.
- `cabinets` :
  - ajouter `responsable_lcbft_id` nul, avec la clé `(societe_id, responsable_lcbft_id) → users (societe_id, id)` ;
  - déclencheur `cabinets_responsable_lcbft_membre_actif`.
- `invitations_cabinet` : `type_activite` devient la liste des établissements et des activités que le cabinet choisit (`suite-T1.md`).
- `referentiel_autorisations_cabinet` : liste « - Lignes : » des huit cases (`cabinets.md`), toutes cochées par défaut sauf les téléchargements.
- RG-BD-05 : texte de `suite-T1.md`.
- « Écarts sans décision », écart 2 : décision légale de Claude, écrite dans `cahier/4`. La paie (salariés, bulletins, DSN), les registres légaux (décisions, mouvements de titres, registre unique du personnel) et les bénéficiaires effectifs se remettent à la société au fil de l'eau, comme `documents_remis`, parce que la loi veut que la société tienne ses registres et garde les doubles des bulletins. Le reste de la production reste au cabinet (S40).
- Les quatre écarts sont alors tranchés :
  - écarts 1 et 4 au module 1 ;
  - écart 3 au module 6, qui cite `prix-et-tva.md` pour les millionièmes d'euro ;
  - écart 2 ici.

  La section « Écarts sans décision » se retire de `cahier/2`.

**Déclencheurs nommés à écrire (14).**
- Les 9 de `cahier/2` :
  - `cabinets_de_type_cabinet`
  - `dossiers_cabinet_d_un_cabinet`
  - `equipes_dossier_d_un_compte_du_cabinet`
  - `invitations_d_un_cabinet`
  - `liens_cabinet_declaration_sans_compte_ouvert`
  - `liens_cabinet_tous_les_etablissements_ou_une_selection_liens`
  - `liens_entre_un_cabinet_et_un_client`
  - `liens_cabinet_tous_les_etablissements_ou_une_selection_etablissements`
  - `etablissements_cabinet_d_un_lien_actif`
- Les 4 nouveaux :
  - `equipes_dossier_signataire_inscrit_et_verifie`
  - `equipes_dossier_donne_par_le_proprietaire`
  - `cabinets_responsable_lcbft_membre_actif`
  - `qualites_membres_d_un_membre_du_cabinet`
- Nommé dans `cahier/2` au module 1 : `liens_cabinet_comptes_des_deux_societes` (nommé dans `cahier/2` au module 1, garde de la clé simple déclarée `demande_par`, `repondu_par` et `termine_par`, codé ici)

**Données fictives.**
- Le cabinet de `claire`, sa vérification et ses membres (`CP` à `CB` de 1.15) ;
- leurs qualités ;
- les dossiers liés et non liés, avec leur équipe ;
- un second cabinet (`CX`) ;
- des invitations et des demandes de rattachement ;
- les liens actifs avec leurs cases et leurs établissements (dont un lien sur une sélection d'établissements et un lien dont une case est décochée).

**Services simulés** : `Services.ordre`.

**Lectures permises** : LP-11, LP-12, LP-36, LP-37, LP-42 à LP-46, LP-48, LP-53 à LP-57, LP-59 (cas du cabinet qui invite), LP-60.

**Gestes.**
- Membres et qualités :
  - `cabinet.membre.creer`, `cabinet.membre.retirer`, `cabinet.membre.reintegrer` ;
  - `qualite.declarer`, `qualite.verifier` (avec `avant` : `Services.ordre`), `qualite.retirer` ;
  - `lcbft.designer`.
- Dossiers et équipes :
  - `dossier.creer` (S126 : ne lit aucune société inscrite) ;
  - `dossier.archiver` ;
  - `equipe.donner_role`, `equipe.retirer_role`.
- Invitations :
  - `invitation.envoyer` (refus « Ce SIREN ne peut pas être invité par votre cabinet. » pour le SIREN d'un cabinet inscrit) ;
  - `invitation.annuler`, `invitation.activer` (espace `lien`) ;
  - `rattachement.repondre`.
- Lien :
  - `lien.demander` (propriétaire de la société) ;
  - `lien.accepter` (propriétaire seul, S129) ;
  - `lien.cases`, `lien.etablissements` ;
  - `lien.terminer` (de chaque côté, propriétaire seul).

**Écrans à rebrancher.** Tous les changements de ÉQUIPE 5.1, fichier par fichier :
- `app-core.js` : `RIGHTS` et `can()` disparaissent ; libellés de `PER` ; `myNotifs()`.
- `app-cab.js` : `ROLE`, `RK` ; `cabTeam` devient « Membres et équipes », qui fusionne 210 et 219 ; `cabParams`, `cabDos`, `cabHome`.
- `app-cab2.js` : contrôles de la matrice 2.5 ; messages « réservée au signataire du dossier » ; bannière « Ce dossier n'a pas de signataire ».
- `app-cabcli.js` : `pgClientsCab`, `equipeDuDossier`, `A.cabconfier`, `F.cabconfier`, `dosVisible`.
- `app-cabr.js` : `COLLABS0`, `sideCab`, `etapesCab`, `liensOuverts`, `libelleDuRoleCab`, `viewCabReel`, `pgDashCab` (partie liens), `pgVerifCab`, `pgIdentiteCab` (212, code 69.20Y, TA 7.1).
- `app-cabr2.js` : `pgCollaborateurs`, `pgCollaborateur`, `A.colcree`, `A.colconf`, `actionsClient`, `pgFicheClient`, `A.colretire`, `A.colreint`, `A.coltransm`, `pgInvitations`.
- `app-real4.js` : `pgSocCabinet` (écran 103, l'équipe du dossier seule, S128).
- `app-soc.js` : `mcView`, `mcNotLinked`, `mcLiaison`.
- `app-fin2.js` : `sideCab`, puce « 1 invitation » (S158).

Images à faire accepter avant le code (ÉQUIPE 5.1) :
- « Membres et équipes » ;
- la fiche d'un membre ;
- la fenêtre « Équipe du dossier » ;
- le bloc de signature ;
- la bannière sans signataire.

**Corrections.**
- **S126** ; **S127** (pas de « Mon cabinet » avant un lien ; le bouton devient « Désigner un cabinet ») ; **S128** ; **S129** ;
- **S132** (les invitations sous « Clients ») ; **S158** ;
- **ÉQUIPE 5.1 et 5.3** ; **ÉQUIPE 5.4** (lignes de `cahier/4`) ;
- **TA 7.1** (212) ;
- `COMPTES.md` (tableau des rôles de 2.5) ; `ECRANS.md` (210 et 219 fusionnent) ;
- `cahier/1`, section 2 (ÉQUIPE 5.1, « Cahier »).

**Lecteur externe** (`notes/nouveau-piliqi/suite-T1.md`, « attendent leur lot ») : il n'existe pas. ÉQUIPE 6 le tranche par la loi (secret professionnel, art. 21) et par l'isolation (un compte, une société) ; aucun écran ni aucun compte ne le crée.

**Membres du cabinet dans l'établissement du cabinet** (`notes/nouveau-piliqi/suite-T1.md`) : autorisations d'établissement que le propriétaire coche, jamais précochées ; graphiques réservés à un administrateur ou à un responsable ; « Charges : ajouter », téléchargement et portée par établissement comme pour toute société.

**Règles à réécrire** : `cabinets.md` (établissement et honoraires du cabinet, 69.20Y, type d'un client invité, autorisations d'achats et de stock par établissement, TA 7.2 ; règle de l'équipe, ÉQUIPE 5.2, si elle n'y est pas encore mot pour mot).

**Tests.**
- Node, matrice d'isolation et des gestes, complète pour `CP` à `CX` :
  - un membre ne lit que les dossiers où il a un rôle, et dans chacun que ce que son rôle ouvre ;
  - le propriétaire lit tous les dossiers, hors les données personnelles des salariés ;
  - `CB` lit la vigilance de tous les dossiers, rien d'autre ;
  - `CX` ne voit rien du premier cabinet ni de ses clients ;
  - créer un dossier d'un SIREN inscrit ne dit rien (même résultat qu'un SIREN libre) ;
  - inviter le SIREN d'un cabinet inscrit rend le seul refus prévu ;
  - inviter un SIREN inscrit d'entreprise crée la demande de rattachement, sans rien montrer de la société au cabinet ;
  - un signataire sans qualité vérifiée est refusé ;
  - retirer la qualité met fin aux signatures dans la même transaction ;
  - seul le propriétaire de la société accepte, règle et termine le lien ;
  - `AT` le lit ;
  - `AS`, `R`, `V` et `O` ne le voient pas : page introuvable pour « Mon cabinet ».
- Navigateur : chaque geste de « Membres et équipes », des dossiers, des invitations, du lien, des deux côtés.

**`cahier/6`** : les règles des 9 tables.

**`cahier/5`** : L46 à L48 et L51 reprennent `qualites_membres` et les rôles de 2.5 ; `clients_confies` n'existe plus.

---

### Module 14 · Ce que le lien ouvre : lectures du cabinet et de l'expert-comptable déclaré

**Phase de `cahier/5`** : 3.8 (L49, autorisations du lien et pièces du client ; L50, expert-comptable déclaré) ; le relecteur sécurité de l'isolation relit tout le module.

**Objet.** Toutes les lectures d'un client par son cabinet lié et par son expert-comptable déclaré, et les partages du dossier.

**Tables mises en service (3)** : `partages_dossier`, `referentiel_partages_dossier`, `comptes_expert_comptable`. 4 unicités, 6 clés, 4 déclencheurs, dont 2 nommés.

**Nettoyage de `cahier/2`.** `referentiel_partages_dossier` : liste « - Lignes : » des cinq partages (`cabinets.md`).

**Déclencheurs nommés à écrire (2)** : `partages_dossier_d_un_lien_actif`, `comptes_expert_comptable_coherents`.

**Données fictives.**
- Les partages des liens du module 13 ;
- la déclaration de l'expert-comptable de la société 0655, avec son compte (`EC`) et ses autorisations ;
- une déclaration en attente d'un SIREN de cabinet pas encore vérifié, pour LP-52.

**Lectures permises** :
- LP-10, LP-13 ;
- LP-25, LP-27, LP-28 ;
- LP-30, LP-31, LP-34, LP-35 ;
- LP-38, LP-39 ;
- LP-47, LP-52.

Chacune applique, dans cet ordre :
1. lien actif et cabinet vérifié et actif ;
2. case accordée ;
3. établissement ouvert au lien ;
4. rôle du membre dans le dossier ;
5. colonnes nommées.

**Gestes.**
- Partages : `partage.accorder`, `partage.retirer` (propriétaire).
- Déclaration : `expert_comptable.declarer`, `expert_comptable.personne_ajouter`.
- Comptes de l'expert-comptable :
  - `expert_comptable.compte.suspendre`, `expert_comptable.compte.reactiver`, `expert_comptable.compte.retirer`, `expert_comptable.compte.reintegrer`, `expert_comptable.compte.redonner_acces` ;
  - `expert_comptable.mot_de_passe.choisir` (espace `lien`).
- `rattachement.automatique` : planificateur, à la vérification d'un cabinet, LP-52.

**Écrans à rebrancher.**
- `app-compta.js` : `tVentesAchats` (LP-39 ; les rachats y sont des pièces sous « Factures d'achat », S130).
- `app-cab.js` : `tPieces`, `tRecDep` (partie lecture).
- `app-cabr2.js` : `pgChargesClient` (LP-30), `pgTvaClient` (LP-34), `pgTelechargerCab` (LP-28).
- `app-cabr.js` : `pgDashCab` (LP-38, LP-34).
- `app-zip.js` : ZIP du cabinet.
- `app-real4.js` : `pgSocCabinet`, partie expert-comptable déclaré.
- Écrans nouveaux des comptes de l'expert-comptable déclaré (S139), avec leurs images.

**Corrections** :
- **S130**, partie cabinet (rachats sous « Factures d'achat ») ;
- **S131** (case des charges du cabinet et texte de RG-M18-07, dans `cahier/1`) ;
- **S139**, comptes de l'expert-comptable déclaré.

**Règles à réécrire** : aucune, si `cabinets.md` et `isolation-et-lectures.md` disent déjà tout ; sinon la phrase manquante, sans rien perdre.

**Tests.**
- Node, pour chaque LP du module et chaque type de compte de cabinet, avec chacune des huit cases décochée tour à tour :
  - la case décochée : introuvable ;
  - l'établissement non ouvert : ses pièces absentes, ses totaux non comptés ;
  - le lien terminé : tout introuvable, et les téléchargements refusés (`telechargements_documents_par_la_case_du_lien`) ;
  - le cabinet non vérifié : tout introuvable, sauf LP-44 ;
  - `EC` ne lit que les établissements de sa déclaration ;
  - `EC` n'ouvre jamais un établissement : « Page introuvable » ;
  - le gestionnaire de paie ne lit pas les pièces ; l'assistant et la consultation les lisent ;
  - charges du dossier (module 10) : `CC` saisit et valide, `CA` saisit une charge « à valider » et sa validation est refusée, `CM` et `CS` valident, `CL` voit seulement ; un dossier sans signataire valable : validation refusée pour tous ; `EC` saisit et valide tant que le client ne lui a pas retiré « Charges : voir, ajouter, saisir et valider » ;
  - aucun compte d'un cabinet ni `EC` n'ouvre un établissement du client, ni sa caisse, ni ses ventes : « Page introuvable » ;
  - LP-29 reste introuvable pour tous (LP-65).
- Navigateur : chaque écran du cabinet sur un client lié, une case décochée, un lien terminé ; les écrans de `EC`.

**`cahier/6`** : les règles des 3 tables ; la section « Ce que la maquette ne prouve pas » reçoit `AccesDesCabinets` de PILIQI et ses tests d'isolation SQL.

**`cahier/5`** : L49 et L50.

---

### Module 15 · Échanges entre le cabinet et le client lié (M18) et « Mon cabinet »

**Phase de `cahier/5`** : 3.8 (L52, messagerie et « Mon cabinet ») et 3.9 (L70, vue miroir et fin de liaison, M18).

**Tables mises en service (8).**
- Partie 4 : `suivis_pieces_cabinet`, `questions_pieces`.
- Partie 14 : `pieces_deposees`, `documents_remis`, `questions_dossier`, `demandes_documents`, `fils_messages`, `messages`.

Avant nettoyage : 12 unicités, 53 clés, 9 contrôles, 11 déclencheurs, dont 5 nommés.

**Nettoyage de `cahier/2`.**
- `suivis_pieces_cabinet` : l'état « Traitée » (S130).
- `documents_remis` : la remise au fil de l'eau de l'écart 2 (module 13), avec la liste des natures remises (livrables, doubles des bulletins, registres légaux, bénéficiaires effectifs).
- `fils_messages` et `messages` : qui voit un fil (S163).

**Déclencheurs nommés à écrire (8).**
- `fils_messages_ouvert_par_le_cabinet_ou_le_client_lie` (nommé dans `cahier/2` au module 1, garde de la clé simple déclarée `ouvert_par`, codé ici)
- `messages_auteur_du_cabinet_ou_du_client_lie` (nommé dans `cahier/2` au module 1, garde de la clé simple déclarée `auteur_id`, codé ici)
- `questions_dossier_reponse_du_client_lie` (nommé dans `cahier/2` au module 1, garde de la clé simple déclarée `repondue_par`, codé ici)
- `suivis_pieces_cabinet_lien_actif_et_case_cochee`
- `questions_pieces_reponse_d_un_compte_qui_voit_la_piece`
- `pieces_deposees_jamais_modifiees`
- `pieces_deposees_gardee_une_fois_comptabilisee`
- `documents_remis_seule_la_lecture`

**Données fictives** : les demandes, messages, dépôts et documents de `S.req`, `S.msg`, `S.rd` et `S.docs`.

**Lectures permises** : LP-40 (partages : banque, justificatifs, factures reçues, paie, juridique, selon le rôle) ; LP-51 (fils de messages dans « Mon cabinet »).

**Gestes.**
- Pièces :
  - `piece.deposer` : le propriétaire et l'administrateur de tous les établissements (`suite-T1.md`) ;
  - `piece.question.poser`, `piece.question.repondre` ;
  - `suivi.traiter`.
- Demandes de documents : `demande_document.creer`, `demande_document.repondre`.
- Messages : `fil.creer`, `message.envoyer`.
- `document.remettre`.

**Écrans à rebrancher.**
- `app-cab.js` : `cabQueue`, `cabMsgs`, `tPieces` (questions), `tRecDep` (dépôts).
- `app-soc.js` : `mcMsg`, `mcDocs`, `mcTodo`, `mcOver`.

**Corrections** : **S130** (état « Traitée ») ; **S163** (messagerie : qui voit les fils d'un dossier).

**Z de caisse envoyé au cabinet chaque soir** (`notes/nouveau-piliqi/suite-T1.md`, « attendent leur lot ») : le planificateur, après le ticket Z du jour, crée son suivi dans `suivis_pieces_cabinet` pour chaque lien actif qui accorde la case des clôtures de caisse et ouvre l'établissement. Aucune autre lecture.

**Tests.**
- Node :
  - un dépôt par `AS` ou `R` est refusé ;
  - une réponse d'un compte qui ne voit pas la pièce est refusée ;
  - un fil ne se lit que par les comptes que S163 nomme ;
  - un document remis se lit, ne se modifie pas ;
  - à la fin du lien, les documents remis restent à la société, le reste devient introuvable ;
  - `CX` ne voit rien.
- Navigateur : chaque geste, des deux côtés ; deux onglets (cabinet et client) qui échangent un message, chacun le voyant arriver sans recharger.

**`cahier/6`** : les règles des 8 tables.

**`cahier/5`** : L52 et L70.

---

### Module 16 · Production comptable du cabinet, première partie (M01 à M07)

**Phase de `cahier/5`** : 3.9 (L53 à L59) ; un agent Opus code les écritures, le relecteur TVA et caisse relit les écritures de TVA.

**Tables mises en service (24).**
- Dossier : `exercices_dossier`, `parametres_fiscaux_dossier`, `lettres_mission`, `missions_dossier`.
- Vigilance : `vigilances_lcbft`, `beneficiaires_effectifs`.
- Plan, tiers et journaux : `comptes_bancaires_dossier`, `comptes_dossier`, `tiers_dossier`, `journaux_dossier`, `periodes_comptables`.
- Écritures : `ecritures`, `lignes_ecriture`, `lettrages`, `lignes_lettrage`.
- Pièces et affectation : `pieces_dossier`, `propositions_ecriture`, `regles_affectation`, `modeles_ecriture`, `imports_ecritures`.
- Banque : `releves_bancaires`, `operations_bancaires_dossier`, `rapprochements_bancaires`.
- Référentiel : `pcg_comptes`.

34 unicités, 99 clés, 21 contrôles, 16 déclencheurs, dont 7 nommés.

**Nettoyage de `cahier/2`.**
- `vigilances_lcbft` : ÉQUIPE 5.3 (décidée par le signataire au moment de la décision, aucune colonne de déclaration de soupçon).
- `lettres_mission` : signée par le signataire du dossier et, côté client, par le propriétaire avec la double authentification (`suite-T1.md`).
- `pcg_comptes` : liste « - Lignes : » limitée, dans la maquette, aux comptes qu'elle utilise ; PILIQI charge le plan entier (même règle que la NAF, module 2).

**Déclencheurs nommés à écrire (8).**
- `lettres_mission_signataire_du_client_lie` (nommé dans `cahier/2` au module 1, garde de la clé simple déclarée `signee_client_par`, codé ici)
- `exercices_dossier_jamais_rouverts`
- `comptes_dossier_comptes_supprimes_refuses`
- `ecritures_numerotation_sans_trou`
- `ecritures_periode_ouverte`
- `ecritures_equilibree_a_la_validation`
- `lignes_ecriture_d_une_ecriture_en_brouillard`
- `pieces_dossier_jamais_effacee_une_fois_comptabilisee`

**Données fictives** : les pièces, écritures et opérations bancaires de `SEED.PC`, `SEED.E` et `SEED.B` (`S.PC`, `S.E`, `S.B`), en centimes, rattachées aux dossiers et aux exercices.

**Lectures permises** : LP-49, partie exercices, écritures (brouillards marqués « en cours »), banque et lettrage, pour « Mon cabinet ».

**Gestes.**
- Dossier : `exercice.ouvrir`, `parametres_fiscaux_dossier.regler`, `lettre_mission.signer`, `mission.ajouter`.
- Vigilance : `vigilance.decider`, `beneficiaire.noter`.
- Plan et tiers : `compte.ajouter`, `tiers.ajouter`.
- Écritures :
  - `ecriture.saisir`, `ecriture.valider` ;
  - `ecriture.extourner` : une erreur se corrige par une extourne, RG-BD-07 ;
  - `lettrage.faire`, `lettrage.defaire`.
- Pièces : `piece.affecter`, `proposition.accepter`, `regle.creer`, `modele.creer`, `import.ecritures`.
- Banque : `releve.importer`, `rapprochement.faire`.
- `journal.exporter_csv` : S162, inscrit au journal d'audit du client au nom du compte du cabinet.

Les fonctions comptables de `app-core.js` deviennent des actions ou des lectures : `balances`, `addEntry`, `bookPieceBase`, `applyBankBase`, `controlsBase`, `echeancesBase`, `tasksBase`.

**Écrans à rebrancher.**
- `app-cab.js` : `tSyn`, `tPieces` (affectation), `tBanque`, `tRecDep`, `cabDos`.
- `app-cab2.js` : `tEcr`, `tComptes`, `tMission`.
- `app-soc.js` : `mcCompta` (vue miroir).

**Corrections** : **S162**, partie cabinet ; matrice de ÉQUIPE 2.5 sur chaque geste.

**Tests.**
- Node :
  - une écriture déséquilibrée est refusée à la validation ;
  - numérotation sans trou par journal ;
  - période close refusée ;
  - exercice jamais rouvert ;
  - un rôle sans « production » est refusé ;
  - un membre sans rôle sur le dossier ne lit rien du dossier ;
  - « Mon cabinet » ne montre ni la vigilance, ni la rentabilité, ni les notes internes ;
  - le CSV est désamorcé et inscrit au journal d'audit du client.
- Navigateur : chaque geste de la saisie, du lettrage, de la banque, des pièces ; la vue miroir côté client.

**`cahier/6`** : les règles des 24 tables.

**`cahier/5`** : L53 à L59.

---

### Module 17 · Production comptable du cabinet, seconde partie (déclarations, révision, clôture, livrables, honoraires)

**Phase de `cahier/5`** : 3.9 (L60, TVA du dossier et déclarations ; L61 à L69) ; le relecteur TVA et caisse relit les déclarations de TVA et la liasse.

**Tables mises en service (25 + 1 nouvelle).**
- Déclarations : `declarations_fiscales`, `valeurs_declaration`, `transmissions_edi`, `echeances_dossier`.
- Immobilisations et inventaire : `immobilisations`, `annuites_amortissement`, `travaux_inventaire`.
- Révision : `cycles_revision`, `revisions_cycle`, `controles_revision`, `visas_revision`, `feuilles_travail`, `points_en_suspens`.
- Clôture et livrables : `clotures_exercice_dossier`, `fec_generes`, `correspondances_liasse_cabinet`, `plaquettes`, `attestations`.
- Organisation : `temps_passes`, `honoraires_dossier`, `taches_dossier`, `signatures_electroniques`.
- Référentiels : `formulaires_fiscaux`, `cases_formulaires`, `correspondances_liasse`.
- Nouvelle (TA 7.3, avec M17 de `cahier/1`) : `honoraires_a_facturer`, de niveau lien, avec :
  - la mission, la période, le montant et la facture émise ;
  - les clés `(societe_id, lien_id)` et `(cabinet_id, lien_id) → liens_cabinet`, `(cabinet_id, etablissement_id) → etablissements` du cabinet, `(etablissement_id, facture_id) → factures` de cet établissement ;
  - aucune clé vers un établissement du client.

32 unicités, 88 clés, 7 contrôles, 16 déclencheurs, dont 2 nommés.

**Nettoyage de `cahier/2`.** `signatures_electroniques` (ÉQUIPE 5.3) : nom, qualité, n° d'inscription et conseil régional du signataire figés, n° d'inscription du cabinet figé, empreinte du PDF.

**Déclencheurs nommés à écrire (3)** : `declarations_fiscales_accord_du_proprietaire` (garde de la clé simple déclarée `accord_par`), `valeurs_declaration_d_une_declaration_en_preparation`, `signatures_electroniques_signataire_du_cabinet_ou_du_client_lie` (nommé dans `cahier/2` au module 1, garde de la clé simple déclarée `signataire_id`, codé ici).

**Lectures permises.**
- LP-41 : identité légale d'un client lié, pour créer sa fiche client dans l'établissement du cabinet, depuis la lettre de mission.
- LP-49, partie déclarations en préparation et leur accord, révision, clôture, temps passé, livrables en cours.

**Gestes.**
- Déclarations :
  - `declaration.preparer`, `declaration.valeur` ;
  - `declaration.accord` : le propriétaire de la société, dans « Mon cabinet », avec la double authentification, ou une question à la place ; après une transmission de la propriété, le nouveau propriétaire ;
  - le circuit de `charges-et-tva.md` : à préparer, préparée (collaborateur comptable ou chef de mission), validée et envoyée au client (chef de mission), accord, télétransmise (chef de mission, au titre du mandat du signataire), accusé de réception de la DGFiP, visible dans les deux espaces ; rien ne part sans signataire valable ; la déclaration annuelle du régime simplifié agricole suit le même circuit sur l'année ; aucune déclaration pour une société sans établissement d'un territoire de la TVA, ni en franchise, au remboursement forfaitaire agricole ou en activité exonérée ;
  - `declaration.transmettre` (EDI simulé).
- Immobilisations : `immobilisation.ajouter`, `amortissement.calculer`.
- Révision : `revision.controle`, `revision.viser`, `point_en_suspens.noter`.
- Clôture : `cloture_exercice.etape` (six étapes, AM-7), `fec.generer`, `plaquette.produire`, `attestation.produire`.
- Signature : `livrable.signer` (le signataire, avec le bloc de signature).
- Organisation : `temps.saisir`, `honoraires.convenir`, `tache.creer`.
- Honoraires : `honoraires.a_facturer`, puis `facture.emettre` dans l'établissement du cabinet (module 6).

**Écrans à rebrancher.**
- `app-cab2.js` : `tTva`, `tCtrl`, `tEch`, `tMission` (temps et honoraires), `tBnc`.
- `app-cab.js` : `cabEch`.
- Écran nouveau « Honoraires à facturer » (TA 7.1).

**Corrections et intégrations.**
- **AM-7** : clôture de l'exercice en six étapes (écrans 119 et 120).
- Échéancier du cabinet (`notes/nouveau-piliqi/suite-T1.md`, « attendent leur lot ») : `echeances_dossier` de tous les dossiers où le membre a un rôle, le propriétaire voyant tout.
- **TA 7.1** : établissement du cabinet et « Honoraires à facturer ».
- ÉQUIPE : le signataire seul signe (RG-M12-02) ; l'alerte d'échéance va au chef de mission, sinon au signataire (RG-M17-02).

**Tests.**
- Node :
  - une déclaration ne se transmet pas sans l'accord du propriétaire ;
  - une valeur ne change plus après la préparation ;
  - seul le signataire signe ;
  - le bloc de signature fige ses champs ;
  - une facture d'honoraires naît dans l'établissement du cabinet, jamais dans celui du client ;
  - LP-41 ne copie que dénomination, SIREN, n° de TVA et adresse du siège ;
  - le FEC se génère depuis les écritures validées seules.
- Navigateur : chaque geste ; les six étapes de la clôture ; la facture d'honoraires de bout en bout.

**`cahier/6`** : les règles des 26 tables.

**`cahier/5`** : L60 à L69 ; `honoraires_a_facturer` dans le lot de M17 (L69).

---

### Module 18 · Autres missions du cabinet (M19 à M25) : paie, juridique, conseil, patrimoine

**Phase de `cahier/5`** : 3.10 (L71 à L77) ; un agent Opus code les calculs de paie, le relecteur TVA et caisse les relit.

**Tables mises en service (22).**
- Paie : `salaries`, `contrats_travail`, `variables_paie`, `bulletins_paie`, `lignes_bulletin`, `declarations_sociales`.
- Juridique : `associes`, `operations_juridiques`, `registres_juridiques`, `mouvements_titres`, `formalites`.
- Conseil et patrimoine : `travaux_conseil`, `foyers_fiscaux`, `membres_foyer`, `revenus_foyer`, `chronologies_controle`, `biens_immobiliers`, `quotes_parts`, `fonds_dedies`, `perimetres_consolidation`.
- Référentiels : `parametres_paie`, `conventions_collectives`.

25 unicités, 71 clés, 2 contrôles, 12 déclencheurs, dont 2 nommés.

**Nettoyage de `cahier/2`.**
- `parametres_paie` : liste « - Lignes : » des taux et plafonds en vigueur et à venir déjà publiés, chacun avec sa source officielle (Légifrance, URSSAF) et sa date.
- Remise à la société au fil de l'eau (écart 2, module 13) des doubles des bulletins, des registres légaux et des bénéficiaires effectifs, par `documents_remis`.

**Déclencheurs nommés à écrire (2)** : `variables_paie_d_un_lien_actif`, `foyers_fiscaux_d_un_dossier_foyer`.

**Données fictives** : `S.paie`, `S.jur` et `S.adv`, en centimes ; salariés fictifs ; bulletins calculés par les fonctions de paie du module, jamais écrits à la main.

**Lectures permises** :
- LP-50 : paie et foyer fiscal du dirigeant, dans « Mon cabinet », pour les seuls comptes que désigne `comptes-et-equipe.md` (le propriétaire ; l'administrateur de tous les établissements avec « Paie ») ;
- LP-49 complétée : missions.

**Gestes** :
- Paie :
  - `salarie.ajouter`, `contrat.ajouter` ;
  - `variables_paie.deposer` (côté client, lien actif) ;
  - `bulletin.calculer`, `bulletin.valider` ;
  - `dsn.deposer`.
- Juridique :
  - `operation_juridique.creer` ;
  - `registre.inscrire`, `mouvement_titres.inscrire` ;
  - `formalite.deposer`.
- Conseil et patrimoine :
  - `conseil.travail` ;
  - `foyer.creer`, `foyer.revenu` ;
  - `bien.ajouter`.

**Écrans à rebrancher.**
- `app-cab2.js` : `tPaie`, `tJurD`, `tConseil`.
- `app-cab.js` : `cabJur`.
- `app-fin2.js` : `pgRemu`, `pgAssoc`, `mcDecl`.
- `app-soc.js` : `mcPaie`, `mcJur`, `mcMission`, `mcDecl`.

**Corrections et intégrations** : **AM-11** (dividendes par associé, 2777, IFU ; dirigeant non salarié, écrans 085 et 084).

**Cas de référence** : les familles que `cahier/5`, 2.11, attribue aux lots de la paie et des dividendes, et, à défaut, une famille `paie` et une famille `dividendes`, que le module ajoute à 2.11.

**Tests.**
- Node :
  - le gestionnaire de paie et le signataire lisent la paie, le juriste non ;
  - le propriétaire du cabinet la lit hors les données personnelles des salariés ;
  - `AT` sans « Paie » ne lit ni la paie ni le foyer ;
  - un bulletin validé ne change plus ;
  - des variables après la fin du lien sont refusées ;
  - un calcul de bulletin au centime sur les cas de référence.
- Navigateur : chaque geste de la paie, du juridique, du conseil, des deux côtés.

**`cahier/6`** : les règles des 22 tables.

**`cahier/5`** : L71 à L77.

---

### Module 19 · Écrans communs et finition

**Phase de `cahier/5`** : 3.11 (étapes 7 à 13, L78 à L84) et 3.12 (L86, écrans de chaque rôle ; L88, mise en ligne et démonstration publique), pour ce qui touche la démonstration.

**Objet.** Ce qui vaut partout, puis le contrôle final : plus aucune trace de `S`, toutes les tables en service, `cahier/6` complet, page sans aucune requête.

**Corrections et intégrations.**
- **S102** : les listes de l'établissement en cartes sur téléphone ; images téléphone refaites.
- **S57** : listes chargées par période ; une autre période, ou la recherche dans toutes les périodes, ouvre une nouvelle page. Ce sont des gestes d'affichage : les données sont en mémoire.
- **S157** : la police Inter est dans la page (`build.py` l'intègre en `@font-face` `data:` ; le lien vers Google Fonts disparaît).
- **S160** : l'application Piliqi est le site sur téléphone ; une photo se prend par le champ de fichier du navigateur (texte de `cahier/1`).
- **S139**, cartes de notification du modèle A dans les trois espaces, avec **AM-6** (carte de huit secondes, choix retenu par `ecrans.md`).
- **AM-10** : noms longs tronqués avec une bulle.
- **AM-13** : « (heure d'été) » et « (heure d'hiver) » au journal d'audit (écran 102), par `Calendrier.libelleHeure`.
- Parcours guidé : ses étapes suivent les écrans réécrits ; leur nombre peut changer, écrit avec la raison (1.17).
- Paiement en ligne (G2, `paiements-et-avoirs.md`, décision du 09/12/2026 ; `cahier/5`, L82) : l'écran du lien de paiement d'une facture émise, à concevoir et à faire accepter par l'éditeur (protocole, point 8) ; le lien ne propose que le restant dû et cesse quand la facture est soldée ; un devis ne se paie jamais en ligne ; le paiement s'enregistre au nom de l'établissement, sans vendeur, en mode « Paiement en ligne », avec l'événement du prestataire pour jeton ; la contestation devient une contre-passation faite par PILIQI. Rien ne se code avant l'image acceptée.

**Contrôle final.**
- `tables-en-service.json` est la liste de toutes les tables générées.
- `verifier.py` le contrôle désormais à chaque construction (C3 devient « égalité »).
- `S`, `load()` et `save()` d'état, `Pont.compteParPersonne` et la clé `piliqi-demo-state` ont disparu.
- C8 vérifie qu'aucun `S.` ne reste dans `app-*.js`.
- Aucun geste `transition.*` ne reste (C9).
- LP-58 a sa fonction et son test ; l'écran de l'éditeur n'est pas dans la démonstration publique.
- `cahier/6` a une ligne par règle de `SCHEMA`, et C11 passe dans les deux sens.
- Politique de contenu dans la page, par une balise `meta` :
  - `default-src 'none'` ;
  - `script-src 'unsafe-inline'` ;
  - `style-src 'unsafe-inline'` ;
  - `font-src data:` ;
  - `img-src data: blob:` ;
  - `connect-src 'none'` ;
  - `form-action 'none'`.

  La démonstration publique la reçoit aussi de son serveur (`demonstration.md`).
- Test `aucune-requete.js` : Playwright ouvre la page, fait le parcours guidé entier et chaque geste du module 1 à 19 de `deux-onglets.js`, et attend zéro requête réseau après le chargement (`page.on('request')`).
- Chaque PDF, ticket, export, ZIP et Factur-X porte « Démonstration — sans valeur », vérifié par `pdftotext` sur un exemplaire de chaque.
- `build.py --publique` construit la démonstration publique ; un test vérifie qu'elle n'a ni annotations de travail ni administration de l'éditeur.

**`cahier/3`** : la section « La maquette et PILIQI » (module 1) est relue ; elle dit comment chaque objet de la maquette devient du code.

**`cahier/5`** : la version de la maquette que réalise le code mis en production se note (`demonstration.md`) ; la section 4.3 (écrans de la maquette) est mise à jour.

---

## 3. Les modèles des agents

Règle du point 9 du protocole de rigueur, détaillée dans `organisation-du-travail.md` :
- le développement se fait en Sonnet 5.5, effort `high` ;
- tout ce qui touche l'argent, la TVA, la caisse sécurisée ou l'isolation, codé ou corrigé, se fait en Opus 5.5, effort `xhigh` ;
- la revue indépendante de chaque module se fait en Opus 5.5, effort `xhigh` ;
- les relecteurs spécialisés (TVA et caisse ; sécurité de l'isolation) se font en Opus 5.5, effort `xhigh`, comme le second contrôle après la correction d'une faille.

Dans un module, l'agent Opus code d'abord sa part. L'agent Sonnet rebranche ensuite les écrans sur ce que l'agent Opus a livré. Ils ne travaillent jamais sur le même fichier en même temps.

| Module | Opus 5.5 · `xhigh` (code) | Sonnet 5.5 · `high` (code) | Revue indépendante · Opus 5.5 · `xhigh` | Relecteurs spécialisés · Opus 5.5 · `xhigh` |
| --- | --- | --- | --- | --- |
| 1 | `generer_schema.py`, `sql.js`, `moteur.js`, `declencheurs.js` et `p01.js`, `session.js`, `lire.js`, `autorisations.js`, `serveur.js`, `persistance.js`, `onglets.js`, LP-01, LP-16, tests Node de 1.17 | `verifier.py`, `build.py`, `run-all.sh`, marquage des 565 fonctions et des 23 écouteurs, `fictif/m01.js`, `demonstration.js`, écrans du module, tests en navigateur | oui | isolation |
| 2 | LP-08, LP-09, LP-59, LP-61, gestes de connexion, double authentification, codes du courrier | écrans hors connexion, `services-simules.js` (INSEE, INPI, recommandé, authentificateur), `generer_naf.py`, tests en navigateur | oui | isolation |
| 3 | tout le module (TVA, TGCA, taux) | — | oui | TVA et caisse |
| 4 | LP-06, déclencheurs des fournisseurs | fiches, listes, VIES simulé | oui | isolation |
| 5 | `calculs.js` (achat, coût moyen, barème), déclencheurs du stock, LP-04, LP-06 (achats), gestes de validation | écrans, données fictives | oui | TVA et caisse |
| 6 | `calculs.js` (vente, TVA, TGCA, clôtures), gestes de vente, de caisse et de clôture, registre chaîné, LP-02, LP-03, LP-05, LP-07, LP-15, LP-24, LP-62 | écrans, PDF, données fictives (par `calculs.js`) | oui | TVA et caisse ; isolation |
| 7 | compteur des ventes à distance, preuves, détaxe, LP-14, LP-21 | écrans du devis et des preuves, page publique | oui | TVA et caisse ; isolation (LP-14) |
| 8 | calculs de la taxe de séjour, de la retenue, des situations, des dépôts ; gestes des dépôts et `depots_garantie_jamais_plus_rendu_que_recu` | écrans des activités, contrat de location | oui | TVA et caisse ; isolation |
| 9 | contenu de l'e-reporting, prorata des encaissements, ce qui reste hors du dispositif, LP-17 | écrans, SUPER PDP simulé, factures reçues | oui | TVA et caisse |
| 10 | tout le calcul (charges, TVA de la période, crédit, prorata, état de la TGCA), LP-19, LP-20, LP-22, LP-23, LP-32, LP-33, LP-62 (complétée), LP-63, LP-64 | écrans, banque simulée | oui | TVA et caisse ; isolation |
| 11 | LP-18, LP-26, LP-29, LP-65, `Fichiers.csv` | graphiques, téléchargements | oui | isolation |
| 12 | marge, espèces, parts du lot, déclencheurs du livre | écrans du livre et de l'occasion | oui | TVA et caisse |
| 13 | LP du module, gestes du lien et de l'équipe, déclencheurs | écrans de ÉQUIPE 5.1 | oui | isolation |
| 14 | toutes les LP du module | écrans du cabinet sur un client, écrans de l'expert-comptable déclaré | oui | isolation |
| 15 | LP-40, LP-51, déclencheurs | écrans des échanges | oui | isolation |
| 16 | écritures, lettrage, rapprochement, écritures de TVA, LP-49 | écrans de la production | oui | TVA et caisse ; isolation (portée par dossier) |
| 17 | déclarations, liasse, FEC, honoraires, LP-41 | écrans | oui | TVA et caisse |
| 18 | calculs de la paie et des dividendes, LP-50 | écrans des missions | oui | TVA et caisse ; isolation |
| 19 | politique de contenu, contrôle final de `verifier.py` | écrans communs, police, cartes, test sans requête | oui | isolation (contrôle final) |

**Corrections après la revue.**
- Une correction simple se fait en Sonnet 5.5, `high`.
- Une correction qui touche l'argent, la TVA, la caisse ou l'isolation se fait en Opus 5.5, `xhigh`.
- Après la correction d'une faille d'isolation, un second contrôle se fait en Opus 5.5, `xhigh`.

**Planification.** La planification d'un module qui découvre un point que ce plan ne règle pas se fait en Opus 5.5, `xhigh`, et s'écrit dans ce fichier avant le code.

---

## 4. Les risques et leurs parades

| Risque | Parade |
| --- | --- |
| **Taille de la page.** 2,22 Mo aujourd'hui ; police Inter intégrée (module 19) ; schéma, référentiels, catalogue des messages. | Les données fictives ne sont pas dans la page : seule leur graine (`seed.json`) y est, et les lignes se génèrent à l'ouverture. Les référentiels NAF et PCG ne gardent que les codes utilisés. C15 arrête la construction au-delà de 8 Mo, la moitié du plafond d'un artifact. |
| **Temps d'ouverture.** `genEtab` prend 3 à 14 ms par établissement ; 765 à 2 289 documents par établissement ; index du moteur. | Chargement en bloc, sans déclencheurs (1.15). Index par `etablissement_id`, par `societe_id` et par clé étrangère, construits une fois. `tests/ouverture.js` (module 1) mesure la page prête en moins de 3 secondes sur la machine de test. Au-delà, la génération d'une société se fait à la première lecture de sa portée, ce qui ne change pas le résultat, toujours déterministe. |
| **Temps des tests.** `run-all.sh` prend 5 min 30 s aujourd'hui, et chaque module ajoute ses tests. | Les matrices (isolation, gestes, règles) sont des tests Node, rapides, sans navigateur. Le navigateur ne teste que les gestes. Les tests en navigateur tournent quatre à la fois. Budget : 15 minutes. Au-delà, `run-module.sh N` lance les tests du module en cours, et `run-all.sh` reste obligatoire avant la fin du module. |
| **L'ancien `S` pendant le passage.** | Accesseurs en lecture seule qui lèvent une erreur à l'écriture (1.18) ; ponts nommés, avec leur module de suppression ; C8 interdit une clé migrée. Un module ne finit pas tant qu'une de ses clés reste lue. |
| **Écrans qui lisent `S` partout.** 565 fonctions dans `A`, `F`, `I` et `CH` et 23 écouteurs d'événement ; environ 30 fichiers. | Marquage de toutes les fonctions au module 1 (C9) ; gestes `transition.*` pour ce qui écrit encore dans `S`, qui disparaissent module par module ; rebranchement sans changement visible avant toute correction, `run-all.sh` vert entre les deux. |
| **IndexedDB ou BroadcastChannel indisponibles** dans le cadre de claude.ai (origine opaque) ou en navigation privée. | Repli en mémoire seule, avec un message du bandeau (1.13). Sans `BroadcastChannel`, rattrapage au retour sur l'onglet. Après la première publication du module 1, l'agent principal ouvre la page publiée et lit le bandeau ; le compte rendu dit ce qui marche. Sous file://, Playwright a déjà montré IndexedDB, `BroadcastChannel` entre deux pages et un quota d'environ 10,7 Go. |
| **Le moteur diverge de PostgreSQL** (NULL, ordre des déclencheurs, types). | Sémantique du NULL écrite et testée point par point (1.4). Grammaire SQL fermée. `cahier/6` nomme, pour chaque règle, le test de PILIQI qui vérifiera le refus de la vraie base (`tests/AuditIntegriteSql`). |
| **Un déclencheur mal transcrit.** `cahier/2` ne donne que son nom. | Une phrase par déclencheur dans `cahier/2`, écrite avant le code ; un fichier de cas avec le refus et le permis de part et d'autre ; la revue compare les déclencheurs nom par nom (chaque module les liste). |
| **`cahier/2` change pendant un module.** | C1 échoue. L'agent relance `generer_schema.py`, relit le diff et adapte. Le script refuse toute ligne qu'il ne sait pas classer, et cite le fichier du dossier et la ligne (`etablissements.md, ligne 14 : …`). |
| **Déterminisme.** Hasard, date réelle. | `Horloge` en mode test, `Empreinte.uuid`, tirage de `genEtab` ; `donnees-fictives.test.js` avec deux jours d'ancrage. Aucun test ne dépend de l'heure réelle. |
| **Tests à deux onglets instables.** | La sérialisation vient de la transaction IndexedDB, pas du temps. Le test attend l'annonce de l'autre onglet (événement), avec un délai maximal de 5 secondes, jamais une pause fixe. |
| **Lectures lentes sur de grosses tables.** | `Lire.ici` passe par l'index de la portée. `tests/ouverture.js` mesure aussi la liste des factures d'un établissement de 2 289 documents : moins de 100 ms. |
| **Une contradiction entre la maquette et le cahier, ou un point qu'aucun des deux ne tranche**, découverte en cours de module. | Le module la soumet à l'éditeur (`CLAUDE.md`), arrête ce point seul et fait le reste. La question s'écrit dans le compte rendu et dans la note de reprise. |
| **Une image d'écran pas encore acceptée** (`CLAUDE.md`, point 8). | Le module produit les images au début. En attendant l'accord, il fait le moteur, les gestes et les tests Node. L'écran se code seulement après l'accord, et comme l'image. |
| **Données personnelles dans les données fictives.** | Noms, adresses et numéros entièrement fictifs ; e-mails en `.example` ; SIREN, SIRET et IBAN de la liste vérifiée (C13) ; IBAN avec le code banque 99999. |

---

## 5. Les questions à l'éditeur

**Aucune.** Chaque point se tranche par une règle, une étude acceptée, une décision technique ou une décision légale de Claude (`organisation-du-travail.md`, « Règles légales et réglementaires »). Les décisions que ce plan prend, avec leur raison :

| N° | Décision | Raison |
| --- | --- | --- |
| D1 | Le schéma de la maquette est généré depuis `cahier/2` et gardé dans le dépôt ; la construction le régénère et le compare octet pour octet. | Les règles se déclarent une seule fois (`demonstration.md`) : `cahier/2` est cette déclaration. Une copie à la main de 1 334 règles ferait des erreurs ; la comparaison rend tout écart visible dans le diff de git. |
| D2 | Les contrôles et les unicités partielles s'exécutent par un interprète SQL à grammaire fermée. | Le même texte que la migration de PILIQI s'exécute dans la maquette ; un mot nouveau arrête la construction au lieu de passer en silence. |
| D3 | Aucune clé « en cascade » ; l'action qui supprime un brouillon supprime ses lignes d'abord (écart 4). | RG-BD-07 veut toutes les clés restreintes ; `documents-de-vente.md` veut qu'un brouillon se supprime en entier ; les deux tiennent ainsi. |
| D4 | La transaction IndexedDB sert de verrou entre onglets, sans `navigator.locks`. | Le navigateur exécute l'une après l'autre deux transactions d'écriture sur les mêmes compartiments ; une interface de moins, qui marche partout où IndexedDB marche. |
| D5 | IndexedDB ne garde que les lignes écrites depuis la remise à zéro, par-dessus des données fictives régénérées. | Le stockage du navigateur reste petit, et le quota qui fait perdre `md` aujourd'hui ne se reproduit pas. |
| D6 | « Page introuvable » pour toute donnée hors de la portée ; « Cette page n'est pas ouverte à votre compte. » pour un écran de l'espace courant. | `ecrans.md` et `CLAUDE.md` (« Produit ») ; S105. |
| D7 | Les e-mails et les courriers se lisent dans un panneau du bandeau. | `demonstration.md` veut les montrer ; le bandeau est la seule zone propre à la démonstration. |
| D8 | Un mot de passe de démonstration commun, et le code de double authentification lu dans le bandeau. | Le visiteur n'a ni compte ni téléphone ; les règles de PILIQI ne changent pas. |
| D9 | Les produits passent au module 5, avec le stock. | Un produit suivi ne naît que d'un document qui fait un mouvement de stock ; le rebranchement sans changement visible exige les deux en même temps. |
| D10 | `ventes_distance_annee` est un compteur en table, mis à jour sous verrou dans la transaction de la vente. | Seul moyen de refuser la vente qui ferait passer 10 000 € quand deux établissements vendent en même temps ; la TA laissait le choix. |
| D11 | Le motif d'exonération d'une ligne se vérifie par un déclencheur. | Choix de TA 7.3 ; une ligne ne porte pas `societe_id`. |
| D12 | Les tables de l'équipe du cabinet gardent les noms de `cahier/2` (`dossiers_cabinet`, `equipes_dossier`) avec le contenu de l'étude. | `cahier/2` est la base de référence ; une table par notion. |
| D13 | Écart 2 : paie, registres légaux et bénéficiaires effectifs sont remis à la société au fil de l'eau. | La loi veut que la société tienne ses registres et garde les doubles des bulletins ; décision légale de Claude, écrite dans `cahier/4` pour vérification par un professionnel. |
| D14 | Écart 1 tranché par l'étude des types (le cabinet a son établissement) ; écart 3 par `prix-et-tva.md` (millionièmes d'euro). | Décisions déjà prises. |
| D15 | Les référentiels NAF et PCG de la maquette ne gardent que les codes qu'elle utilise, chaque ligne identique à celle de sa source (fichiers de l'INSEE, plan comptable) ; PILIQI charge les tables entières. | Taille de la page ; les règles des tables sont les mêmes. |
| D16 | Les statuts différés des services simulés se rangent dans une réserve technique hors de `cahier/2` (`taches_simulees`). | Il simule le délai d'un service extérieur ; PILIQI a ses tables `jobs` (partie 17). |
| D17 | La maquette de travail et ses tests fixent le jour au 2027-12-03 ; la démonstration publique prend le jour du visiteur. | `demonstration.md` (« les tests de la maquette fixent le jour » ; « les données se datent par rapport au jour du visiteur »). |
| D18 | Les collectivités d'outre-mer entrent dans la maquette (Marigot, Gustavia, Saint-Pierre). | Décision de l'éditeur du 08/12/2026 (`territoires-et-ventes-hors-de-france.md`), postérieure à la TA qui les refusait. |
| D19 | La page « Stock et occasions » de la société n'ajoute aucune lecture hors portée. | `isolation-et-lectures.md` n'en prévoit pas ; elle montre ce que LP-04 permet. |

**Ce qui attend l'éditeur sans être une question de ce plan.**
- Les images des écrans nouveaux, une par écran, dans le compte rendu du module qui les produit (`CLAUDE.md`, point 8) :
  - écrans hors connexion ;
  - activités ;
  - « Membres et équipes » ;
  - comptes de l'expert-comptable déclaré ;
  - « Honoraires à facturer » ;
  - modèle M6-b ;
  - TGCA.
- Plus aucun texte de rappel de `CLAUDE.md` : ses rappels sont à jour depuis le 08/12 (commits `6bee11d0` et `8b367527`).

---

## 6. Couverture

Les nombres de cette partie sont calculés par script, sur ce fichier et sur `cahier/2` tel qu'il est aujourd'hui. Chaque module les recompte après son nettoyage.

### 6.1 Tables et règles par module

| Module | Tables de `cahier/2` | Unicités | Clés | Contrôles | Déclencheurs (dont nommés) | Tables nouvelles |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 19 | 36 | 36 | 5 | 32 (10) | — |
| 2 | 11 | 12 | 23 | 3 | 11 (0) | `referentiel_naf` |
| 3 | 3 | 2 | 1 | 0 | 3 (0) | `referentiel_motifs_exoneration`, `motifs_exoneration_societe`, `taux_tgca`, `reglages_tgca_societe` |
| 4 | 4 | 7 | 10 | 1 | 13 (3) | — |
| 5 | 12 | 21 | 44 | 27 | 30 (22) | — |
| 6 | 19 | 33 | 63 | 19 | 52 (3) | — |
| 7 | 10 | 15 | 30 | 11 | 20 (1) | `ventes_distance_annee` |
| 8 | 0 | 0 | 0 | 0 | 0 (0) | `chantiers`, `retenues_garantie`, `tarifs_taxe_sejour`, `taxes_sejour`, `etats_taxe_sejour`, `contrats_location`, `depots_garantie`, `clotures_caisse_personnelles_depots` |
| 9 | 4 | 7 | 8 | 1 | 1 (1) | — |
| 10 | 9 | 21 | 25 | 29 | 21 (12) | `prorata_deduction`, `regularisations_prorata` |
| 11 | 2 | 2 | 5 | 4 | 1 (1) | — |
| 12 | 9 | 13 | 35 | 16 | 41 (19) | — |
| 13 | 8 | 18 | 24 | 7 | 15 (9) | `qualites_membres` |
| 14 | 3 | 4 | 6 | 0 | 4 (2) | — |
| 15 | 8 | 12 | 53 | 9 | 11 (5) | — |
| 16 | 24 | 34 | 99 | 21 | 16 (7) | — |
| 17 | 25 | 32 | 88 | 7 | 16 (2) | `honoraires_a_facturer` |
| 18 | 22 | 25 | 71 | 2 | 12 (2) | — |
| 19 | 0 | 0 | 0 | 0 | 0 (0) | — |
| **Total** | **192** | **294** | **621** | **162** | **299 (99)** | **18** |

192 tables de `cahier/2` sur 193 générées : `controles_livre_cabinet` passe en partie 18 au module 12. Les 1 376 règles de ces tables (294 unicités, 621 clés, 162 contrôles, 299 déclencheurs) ont chacune leur module, et chacune une ligne de `cahier/6`, plus celles des tables nouvelles et des déclencheurs nouveaux.

### 6.2 Corrections T1 (`CONTRADICTIONS.md`, partie 4)

44 numéros, de S120 à S163. Tous ont un module ; certains en ont deux, quand la correction touche deux espaces.

| Numéro | Module(s) |
| --- | --- |
| S120 | 1 |
| S121 | 1 |
| S122 | 1 |
| S123 | 4 |
| S124 | 4 |
| S125 | 1 |
| S126 | 13 |
| S127 | 13 |
| S128 | 13 |
| S129 | 13 |
| S130 | 12, 14, 15 |
| S131 | 14 |
| S132 | 13 |
| S133 | 1 |
| S134 | 1 |
| S135 | 1 |
| S136 | 1 |
| S137 | 1 |
| S138 | 1 |
| S139 | 2, 14, 19 |
| S140 | 6 |
| S141 | 6 |
| S142 | 6 |
| S143 | 6 |
| S144 | 9 |
| S145 | 6 |
| S146 | 6 |
| S147 | 6, 7 |
| S148 | 5 |
| S149 | 5 |
| S150 | 5 |
| S151 | 12 |
| S152 | 12 |
| S153 | 11 |
| S154 | 10 |
| S155 | 10 |
| S156 | 6 |
| S157 | 19 |
| S158 | 13 |
| S159 | 4 |
| S160 | 19 |
| S161 | 2 |
| S162 | 11, 16 |
| S163 | 15 |

### 6.3 Relevés de `suite-T1.md` (copie de travail et `notes/nouveau-piliqi/suite-T1.md`)

22 points relevés, tous placés. Les points ouverts des règles d'argent, des cabinets et des collectivités sont tranchés par l'agent Opus du module nommé, dans `cahier/4`, avant le code.

| Point | Module(s) |
| --- | --- |
| S105 | 1 |
| S21 | 12 |
| S106 | 3 |
| S102 | 19 |
| S57 | 19 |
| Q3 | 11 |
| Info-bulle de l'exigibilité des services (`app-real3.js`) | 3 |
| Compteur du menu TVA (`app-fin2.js`) | 10 |
| Tableau de bord de l'établissement : dix-neuf graphiques | 11 |
| Autorisation « Articles fabriqués : créer et modifier » | 1, 5 |
| Qui signe la lettre de mission | 16 |
| Qui dépose les pièces | 15 |
| RG-BD-05 « d'un client » | 13 |
| `invitations_cabinet.type_activite` | 13 |
| `controles_livre_cabinet` disparaît | 12 |
| « Je vends moi-même ici » décochée à la transmission | 2 |
| Page « Stock et occasions » de la société | 12 |
| Échéancier du cabinet | 17 |
| Lecteur externe | 13 |
| Z de caisse envoyé au cabinet chaque soir | 15 |
| Membres du cabinet dans l'établissement du cabinet | 13 |
| Collectivités d'outre-mer (points non tranchés) | 6, 7, 9, 12 |

### 6.4 Intégrations des anciennes maquettes (`ANCIENNES-MAQUETTES.md`)

13 intégrations, AM-1 à AM-13, toutes placées. AM-5, AM-6 et AM-8 sont les trois choix déjà retenus (`prix-et-tva.md`, `ecrans.md`, `caisse-et-clotures.md`) : ils se codent, ils ne se redemandent pas.

| Intégration | Module(s) |
| --- | --- |
| AM-1 | 3, 10 |
| AM-2 | 11 |
| AM-3 | 10 |
| AM-4 | 5 |
| AM-5 | 5 |
| AM-6 | 19 |
| AM-7 | 17 |
| AM-8 | 6 |
| AM-9 | 10 |
| AM-10 | 19 |
| AM-11 | 18 |
| AM-12 | 11 |
| AM-13 | 19 |

### 6.5 Lectures permises

65 lectures, LP-01 à LP-65, chacune avec sa fonction et son module (table de 1.7), comptée au module qui la crée :

| Module | Nombre | Lectures |
| --- | --- | --- |
| 1 | 2 | LP-01, LP-16 |
| 2 | 4 | LP-08, LP-09, LP-59, LP-61 |
| 4 | 1 | LP-06 |
| 5 | 1 | LP-04 |
| 6 | 7 | LP-02, LP-03, LP-05, LP-07, LP-15, LP-24, LP-62 |
| 7 | 2 | LP-14, LP-21 |
| 9 | 1 | LP-17 |
| 10 | 8 | LP-19, LP-20, LP-22, LP-23, LP-32, LP-33, LP-63, LP-64 |
| 11 | 4 | LP-18, LP-26, LP-29, LP-65 |
| 13 | 16 | LP-11, LP-12, LP-36, LP-37, LP-42, LP-43, LP-44, LP-45, LP-46, LP-48, LP-53, LP-54, LP-55, LP-56, LP-57, LP-60 |
| 14 | 13 | LP-10, LP-13, LP-25, LP-27, LP-28, LP-30, LP-31, LP-34, LP-35, LP-38, LP-39, LP-47, LP-52 |
| 15 | 2 | LP-40, LP-51 |
| 16 | 1 | LP-49 |
| 17 | 1 | LP-41 |
| 18 | 1 | LP-50 |
| 19 | 1 | LP-58 |

### 6.6 Études et décisions

| Source | Ce qui est repris | Module(s) |
| --- | --- | --- |
| `ETUDE-TYPES-D-ACTIVITE.md`, 7.1, « À ajouter » | inscription et lien d'inscription | 2 |
|  | Hébergement, Chantiers, Location, Restauration | 8 |
|  | « Nouvel article fabriqué » | 5 |
|  | livre des recettes et registre des achats | 11 |
|  | établissement du cabinet, « Honoraires à facturer » | 1, 17 |
|  | compte de la personne seule qui vend | 1 |
| `ETUDE-TYPES-D-ACTIVITE.md`, 7.1, « À changer » | 067 et 066 | 6, 7, 8 |
|  | 070 (deux taux) | 5 |
|  | 100 et 106 | 3, 10 |
|  | 105 « Établissements » | 1 |
|  | 086 et 087 | 6, 5, 10 |
|  | « Je vends moi-même ici » | 1, 6 |
|  | comptes `jmorel`, `srenaud`, `drak` | 1 |
|  | 212 et 097 | 13, 9 |
| `ETUDE-TYPES-D-ACTIVITE.md`, 7.2 | règles à réécrire : écrites le 08/12 (`e90ce6f1`, `677ae204`, `8b367527`) ; chaque module en vérifie la concordance et n'écrit que l'écart (2.0, étape 5) | 1, 2, 3, 5, 6, 7, 8, 9, 10, 11, 13 |
| `ETUDE-TYPES-D-ACTIVITE.md`, 7.3 | `societes`, `etablissements` | 1 |
|  | `motifs_exoneration_societe`, `referentiel_motifs_exoneration` | 3 |
|  | `prorata_deduction`, `regularisations_prorata`, colonnes de `lignes_de_charge` | 10 |
|  | `produits` | 5 |
|  | lignes de ticket et de facture | 6, 7 |
|  | `chantiers`, `retenues_garantie`, `tarifs_taxe_sejour`, `taxes_sejour`, `etats_taxe_sejour`, `contrats_location`, `depots_garantie`, `clotures_caisse_personnelles_depots`, colonnes de `factures` et des clôtures | 8 |
|  | `honoraires_a_facturer` | 17 |
|  | `ventes_distance_annee` | 7 |
| `ETUDE-EQUIPE-CABINET.md`, 5.1 | écrans, fichier par fichier, et `cahier/1` | 13 |
| `ETUDE-EQUIPE-CABINET.md`, 5.3 | `users`, `qualites_membres`, `cabinets`, `dossiers_cabinet`, `equipes_dossier` | 1, 13 |
|  | vigilance et signatures | 16, 17 |
| `ETUDE-EQUIPE-CABINET.md`, 5.4 | lignes de `cahier/4` | 13 |
| `LOIS-COLLECTIVITES-D-OUTRE-MER.md`, 7 | territoires, fuseaux, établissements fictifs | 1 |
|  | réglages et taux de la TGCA | 3 |
|  | clients (numéro TGCA) | 4 |
|  | ventes, mentions, M6-b, clôtures | 6 |
|  | natures et preuves | 7 |
|  | hébergement et taxe de séjour | 8 |
|  | facture électronique | 9 |
|  | état de la TGCA, TVA de la période | 10 |
|  | téléchargements | 11 |
| « Écarts sans décision » de `cahier/2` | écarts 1 et 4 ; 3 ; 2 | 1 ; 6 ; 13 |
