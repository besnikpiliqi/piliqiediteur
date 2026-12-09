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
2. Les modules, dans l'ordre (26 modules)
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
| `base/lectures-permises.js` | Une fonction par lecture permise hors portée (LP-01 à LP-68). | `LP.<nom>()` |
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
- Seuls sortent les noms de `NOMS_PUBLICS` (`build.py`) : `ErreurTechnique`, `RefusBase`, `RefusMetier`, `RefusAutorisation`, `Introuvable`, `GESTES`, `serveur`, `Lire`, `LP`, `Autorisations`, `Session`, `Messages`, `Demonstration`, `Horloge` et `Services`.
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
  - le script connaît exactement un autre suffixe, « ; clé simple : <raison> ; gardée par `<déclencheur>` », qui déclare une clé simple vers `users (id)` pour un compte de l'autre côté d'un lien entre un cabinet et son client, qu'une clé composée vers `users (societe_id, id)` refuserait, puisqu'il est d'une autre société : la clé se garde dans `SCHEMA` avec son `exception` (raison et déclencheur), et ses contrôles sont ceux de « Contrôles de structure faits par le script » ci-dessous. `journal_audit.auteur_id` se déclare ainsi depuis les corrections de `cahier/6` du module 1 (08/12/2026), gardée par `journal_audit_auteur_de_la_societe_ou_de_son_cabinet` ; `remboursements_credit_tva.saisi_par`, déclarée ainsi au même moment, est devenue une clé composée à la correction 4d du plan comptable. Tout autre suffixe arrête le script.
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
- une clé d'une de ces tables vers une table d'une société porte la société de la ligne : une paire de ses colonnes va de `societe_id`, `cabinet_id` ou `client_societe_id` à la colonne de la société de la cible (clé composée (societe_id, …) vers une unicité (societe_id, id)). Seule passe la clé simple vers `users (id)` que `cahier/2` déclare par le suffixe « ; clé simple : <raison> ; gardée par `<déclencheur>` » : le déclencheur est un déclencheur nommé de la table, jamais d'une famille, et sa phrase refuse tout compte d'une autre société (13 clés aujourd'hui, chacune pour le compte de l'autre côté d'un lien entre un cabinet et son client, listées par `isolation.test.js`). Une déclaration sur une autre clé, sans raison, sans déclencheur, avec un déclencheur absent ou d'une famille, ou sur une clé qui n'a pas à porter de société, arrête le script, comme une clé simple non déclarée (`isolation.test.js`, mutations de `cahier/2`) ;
- aucune clé d'une table du cabinet ne vise une table d'un établissement (RG-BD-05) ;
- l'en-tête de chaque fichier de table dit ce que dit l'index, et la description le même niveau et le même ancien nom ; chaque fichier de partie liste les mêmes tables que l'index ; chaque table de l'index a son fichier, et chaque fichier de table est dans l'index.

Un échec cite le fichier du dossier et sa ligne : `periodes_activite.md, ligne 1 : …`.

Compte attendu aujourd'hui : 212 tables lues, 196 hors partie 18 (celles de « Tables connues »), 189 générées (196 moins six tables techniques de la partie 17 et la table supprimée `controles_livre_cabinet`). Le script imprime ce compte. Chaque module qui ajoute ou retire une table dans `cahier/2` donne le nouveau compte attendu, et `verifier.py` le compare.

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

Numérotation : une ligne par entrée feuille de la règle (les puces de deuxième niveau, et les puces de premier niveau sans sous-puce), dans l'ordre de `isolation-et-lectures.md`. Le numéro d'une entrée ne change pas quand la règle en ajoute une : la nouvelle prend le numéro qui suit le plus grand. LP-62 à LP-65 sont ainsi les trois entrées de « Société » ajoutées le 08/12/2026 (franchise en base, remboursement forfaitaire agricole, CA3 notées) et la puce « jamais » des graphiques, séparée de LP-29 ; LP-66 est l'entrée de « Liens entre cabinets et sociétés » ajoutée le 09/12/2026 (copie du travail de l'expert-comptable déclaré au rattachement), rangée à sa place dans la règle, entre LP-55 et LP-56 ; LP-67 est l'entrée ajoutée le même jour juste après elle (copie, dans la société cliente, de la CA3 que le cabinet lié a télétransmise, à son accusé), rangée entre LP-66 et LP-56 ; LP-68 est l'entrée de l'espace du cabinet ajoutée le 09/12/2026 juste après l'identité légale et les réglages fiscaux (lecture du cabinet pour préparer la CA3 d'un client lié ; correction 4c du plan comptable), rangée entre LP-37 et LP-38.

| N° | Fonction | Objet (lecteurs, ce qui est lu, filtre, champs rendus) | Module |
| --- | --- | --- | --- |
| LP-01 | `LP.adminEtablissementsEtMembres()` | Espace d'administration (espace `societe`), pour le propriétaire et, dans sa portée, un administrateur : la liste et le tableau de bord des établissements et des membres. Lit `etablissements`, `periodes_activite`, `affectations` et `users`, filtrés par la société de la session et la portée d'administration du compte. Rend, pour chaque établissement de la portée : uuid, code, nom, ville, territoire, statut, motif de fermeture, « Je vends moi-même ici », les six activités, une période d'activité ouverte ou non, le nombre de ses responsables, vendeurs et observateurs actifs, et `est_etablissement_principal` (vue de la société, 1.6) au propriétaire et à l'administrateur de tous les établissements seulement, `null` pour les autres. Rend, pour chaque compte géré (pour le propriétaire : les administrateurs et les membres ; pour un administrateur : les membres de sa portée ; jamais le propriétaire lui-même ni l'expert-comptable de la société) : uuid, nom, rôle dans la société, rôle et établissement (uuid) d'un membre, établissements (uuid) d'un administrateur d'une sélection, statut, dernière connexion, et `mot_de_passe_est_l_identifiant` (vue de l'équipe) au propriétaire seulement, `null` pour un administrateur. Hors de l'espace de la société : `Introuvable` ; un autre compte de cet espace : `RefusAutorisation`. | 1 |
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
| LP-64 | `LP.ca3Notees()` | Espace de la société, par qui y voit la TVA de la société : les CA3 de la société, celles qu'elle a notées et celles que le cabinet lié a télétransmises pour elle, copiées à l'accusé de la DGFiP (`ca3_societe` : CA3, CA12A, dernière CA12 ou CA12E, chaque ligne et ses corrections, avec sa source ; les copies arrivent au module 17, par LP-67), données de la société, filtrées par elle (période, ligne 26 ou remboursement demandé, ligne 27 ou crédit à reporter, TVA nette due, acomptes imputés, date de dépôt, accusé de la DGFiP en pièce jointe, motif d'une correction ; pour une copie, « déposée par le cabinet lié » et l'instant de l'accusé, jamais le nom d'un compte du cabinet). | 10 |
| LP-23 | `LP.etatTgcaSociete()` | Société qui a des établissements à Saint-Martin, page « TVA et TGCA » de l'espace de la société, par qui y voit la TVA de la société : l'état de la TGCA, qui réunit les montants enregistrés de ses seuls établissements de Saint-Martin, filtrés par la société et ce territoire ; jamais dans un établissement. | 10 |
| LP-24 | `LP.ventesEtRecettesSociete()` | Espace de la société, écrans « Ventes » et « Recettes » : pour chaque établissement de la portée où la personne voit ces documents, le résumé de chaque document (numéro, date, établissement, client tel qu'il est écrit sur le document, montants, état), chaque ligne menant au document dans son établissement par son uuid ; dans « Recettes », aussi les recettes arrivées par la banque sans document de PILIQI. | 6 |
| LP-25 | `LP.ventesEtAchatsExpertComptable()` | Page « Ventes et achats » de l'espace de la société, pour l'expert-comptable déclaré, en lecture seule : les pièces des établissements de sa déclaration en cours, sous les cases qu'elle accorde, filtrées par la société, la déclaration en cours, la case et ses établissements, avec les mêmes champs, le même stock, les mêmes chiffres et les mêmes exclusions que LP-39 (décision de l'éditeur du 09/12/2026). | 14 |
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
| LP-37 | `LP.identiteClientLie()` | Même espace, mêmes lecteurs : l'identité légale, le type d'activité et les réglages fiscaux communs de chaque client lié, et les autorisations qu'il accorde au cabinet, dont les dates et la tenue de chaque exercice qu'il lui confie, filtrés par le lien actif. | 13 |
| LP-68 | `LP.preparationCa3PourCabinet()` | Même espace, pour préparer la CA3 d'un client lié, pour les seuls membres de l'équipe du dossier qui la préparent (collaborateur comptable et chef de mission) : l'état de suspension ou de résiliation de la société (`societes.statut` : active, suspendue ou résiliée), le seul fait qu'elle a noté une CA3 pour une période (un booléen par période, lu dans `ca3_societe`, `source` notee, sans aucun de ses montants, ni sa date de dépôt, ni son accusé, ni son auteur), et chaque remboursement demandé par une CA3 de la société, télétransmise par ce cabinet (une copie, `source` deposee_par_le_cabinet, d'un lien de ce cabinet avec la société) ou notée (`source` notee), avec la décision notée sur lui (`remboursements_credit_tva` non annulee : la période et le montant de la demande, la date de la décision, l'instant de sa note, ses quatre parts et la période de son report ; jamais `demandee_le`, le compte de la dette ni l'auteur), lus dans la société par le lien actif, filtrés par lui ; correction 4c du plan comptable, élargie à la correction 4d. | 17 |
| LP-38 | `LP.facturesAEncaisserClient()` | Tableau de bord du cabinet, pour le propriétaire et les membres dont le rôle lit les pièces : de chacun des établissements que le client lui ouvre avec « Factures : voir toutes celles de l'établissement », le nombre, le restant dû et le retard des factures à encaisser, en centimes, filtrés par le lien actif, sa case et ces établissements ; aucun nom de client ni numéro de document. | 14 |
| LP-39 | `LP.ventesEtAchatsCabinet()` | « Ventes et achats » du dossier d'un client lié, pour le propriétaire et les membres de l'équipe dont le rôle lit les pièces (signataire, chef de mission, collaborateur comptable, assistant, consultation) : les pièces des établissements que le lien ouvre, sous chaque case accordée (factures et tickets, paiements, avoirs, clôtures de caisse, factures d'achat, rachats du livre de police compris avec leur bon signé, et avoirs fournisseur), avec le PDF émis ou le fichier reçu du fournisseur, et, sans case, le stock de chacun de ces établissements (quantités et valeur à toute date) et les chiffres du client par mois et par année (ventes, achats, charges, TVA, stock), le compte ne comptant ni ne changeant jamais le stock (décision de l'éditeur du 09/12/2026) ; filtrées dans la requête comme dans la politique par le lien actif, la case et les établissements ouverts (tous, ou la sélection du lien), limitées aux champs de la pièce, un nom de client ou de fournisseur seulement tel qu'il est écrit sur elle, et, pour le stock, aux colonnes nommées de l'article (désignation, référence, quantité, valeur) ; jamais une fiche, un devis, le registre ni le journal des événements de la caisse, le livre de police, le registre des objets ni la pièce d'identité d'un vendeur. | 14 |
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
| LP-66 | `LP.travailExpertComptableACopier()` | Au rattachement d'une déclaration à son cabinet, dans la transaction du geste qui le fait (`rattachement.automatique`, `rattachement.repondre`, ou `lien.accepter` qui suit la désignation de ce cabinet par le propriétaire de la société) : depuis le contexte de la société, le travail de son expert-comptable déclaré, lu dans le seul périmètre de ce qu'il pouvait y lire : la comptabilité générale de chaque exercice tenu dans PILIQI, limitée, en attente de la réponse de l'éditeur à Q1 (QE17), aux établissements de la déclaration et à la société sans établissement : écritures validées, générées comprises, des seuls établissements de la déclaration et de la société, une écriture de la société qui cite un client, une facture, un auxiliaire ou une pièce d'un établissement hors de la déclaration n'étant pas lue ; lettrages dont toutes les lignes sont lues ; immobilisations sans établissement ou d'un établissement de la déclaration ; clôtures ; comptes annuels, liasse et FEC archivés seulement quand la déclaration couvre tous les établissements de la société (un FEC archivé dont la colonne `CodeEtbt` cite un autre établissement n'est jamais lu) ; les charges de « Toute la société » et des établissements de la déclaration, avec leurs pièces (filtre de LP-31) ; et les déclarations de TVA de la société : les CA3 notées par la société (LP-64, `source` notee ; jamais une copie de la CA3 qu'un cabinet lié a télétransmise, qui n'est pas le travail de l'expert-comptable déclaré), les crédits de départ (LP-35) et les remboursements de crédit ; copié dans le dossier de ce client (module 16) et inscrit au journal d'audit des deux sociétés ; jamais un document, une fiche, un brouillard, une donnée d'un établissement hors de la déclaration, ni rien d'une autre société. | 16 (complétée au module 17) |
| LP-67 | `LP.ca3DuCabinetACopier()` | À l'accusé de la DGFiP d'une CA3 que le cabinet lié a télétransmise pour un client, par la tâche `declaration.accuse_recu` (origine systeme, lot L60), jamais par un geste du cabinet : la transmission (`transmissions_edi`), sa déclaration (`declarations_fiscales`) et ses cases (`valeurs_declaration` : période, ligne 26 (Q1 du quatrième contrôle), ligne 27, TVA nette due, acomptes imputés, date de dépôt, accusé), lues dans le cabinet, filtrées par lui et par la transmission, et copiées dans la société cliente du lien (`ca3_societe`, `source` deposee_par_le_cabinet), depuis son contexte. | 17 |
| LP-56 | `LP.dossierDuLienTermine()` | À la fin d'un lien décidée du côté du client : le dossier du cabinet qu'il relie (identifiant seulement), marqué « lien terminé » depuis le contexte du cabinet. | 13 |
| LP-57 | `LP.liensDuCabinetRevoque()` | À la révocation d'un cabinet par l'éditeur ou au constat de sa radiation de l'Ordre : ses liens actifs et, à sa révocation, ses demandes de lien en cours (identifiant, client, état, origine), pour y mettre fin. | 13 |
| LP-58 | `LP.examenExceptionnelSiren()` | Éditeur : l'examen exceptionnel d'un SIREN. | 25 (fonction et test ; l'écran de l'éditeur reste hors de la démonstration publique) |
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
| INSEE (répertoire Sirene) | `Services.insee.etablissement(siret)`, `Services.insee.etablissements(siren)`, `Services.insee.unite(siren)` | l'entrée d'un SIRET (enseigne, adresse et complément, code postal, code officiel de commune et ville, code d'activité et sa nomenclature, état actif ou fermé, diffusion partielle) ; les entrées actives d'un SIREN ; dénomination, forme, NAF, siège et date de création de l'unité (`dateCreationUniteLegale`, nulle quand le répertoire n'en donne pas ; correction 4b du plan comptable) ; seulement pour les numéros de `numeros-fictifs.json` (clé `repertoire` de chaque SIRET) ; « inconnu » pour tout autre numéro à la clé juste | 1 (`etablissement`, `etablissements`) ; 2 (`unite`) |
| INPI (RNE) | `Services.inpi.dirigeants(siren)` | dirigeants fictifs | 2 |
| Courrier recommandé | `Services.recommande.envoyer(adresse, objet)` | numéro de suivi, date de dépôt, date de présentation (J+2 jours ouvrés du calendrier) ; le courrier, avec son code, s'affiche dans « Courriers et e-mails envoyés » | 2 |
| Annuaire de l'Ordre | `Services.ordre.rechercher(numero)` | inscrit, radié ou inconnu, pour les membres fictifs | 13 |
| Banque | `Services.banque.operations(compte, du, au)` | opérations fictives déterministes | 10 |
| SUPER PDP | `Services.pdp.deposer(facture)`, `Services.pdp.statuts(id)`, `Services.pdp.recues(societe)` | cycle de vie réel (déposée, émise, reçue, mise à disposition, prise en charge, approuvée, refusée, payée), au rythme du planificateur | 9 |
| E-reporting | `Services.pdp.ereporting(periode)` | dépôt et statut | 9 |
| VIES | `Services.vies.verifier(numero)` | valide ou invalide, avec un numéro de consultation | 4 |
| E-mails | `Services.courriel.envoyer(modele, destinataire, parametres)` | l'e-mail s'ajoute à « Courriers et e-mails envoyés » | 1 |
| Application d'authentification | `Services.authentificateur.code(compte)` | code à six chiffres, affiché dans le bandeau | 2 |
| Antivirus | `Services.antivirus.examiner(fichier)` | « sain », ou « infecté » pour la chaîne d'essai EICAR | 19 (sert aux modules 20 et 21) |
| Webhooks | `Services.webhooks.recevoir(url, corps, signature)` | 200 pour une adresse `https://outil.example/…`, 500 pour `https://panne.example/…` ; chaque envoi dans le panneau « Webhooks envoyés » du bandeau ; nouvelles tentatives par le planificateur | 22 |
| Paiement en ligne | `Services.paiement.ouvrirCompte(etablissement)`, `Services.paiement.payer(lien, carte)`, `Services.paiement.contester(reference)` | compte actif à J+1 ; carte `4242 4242 4242 4242` acceptée, `4000 0000 0000 0002` refusée ; notification signée remise par le planificateur ; contestation notifiée de même | 23 |
| Outil comptable | `Services.outilComptable.recevoir(evenement)` | reçoit les événements d'une adresse de webhooks et lit par un jeton de l'API | 23 |
| Encaissement de l'éditeur | `Services.encaissementEditeur.prelever(mandat, montant)` | prélèvement réussi, ou rejeté pour une société fictive marquée « impayé », notifié à J+3 | 24 |
| SUPER PDP, pour l'éditeur | `Services.pdp.deposer(facture)` | la facture de l'éditeur déposée sur sa plateforme agréée, avec son cycle de vie | 24 |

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
- `Calendrier.libelleHeure(instant, fuseau)` rend « 14 h 05 (heure d'été) » ou « (heure d'hiver) » (AM-13, module 26) ;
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
| C9 | Gestes | une fonction des registres `A`, `F`, `I`, `CH` non marquée `affichage` ou `ecrit` (celle qui suit un commentaire comprise) ; un `ecrit` vers un geste absent du catalogue ; un geste à jeton obligatoire sans jeton ; un écouteur d'événement branché ailleurs que par `ecouter(cible, evenement, gestionnaire)`, ou en propriété `on…`, ou dont le gestionnaire n'est pas marqué `affichage`, `ecrit`, `reprendreLaMarque` ou `aiguillage` (un aiguillage ne fait qu'appeler le gestionnaire marqué d'un registre et n'écrit rien dans `S`) ; l'action d'un geste à jeton qui contrôle son auteur (`RefusAutorisation`, droits ou rôle de l'auteur, session des écrans), directement ou par une fonction du fichier, ou un geste dont la définition n'est pas un objet écrit sur place (1.9) |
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
| `Pont.compteParPersonne('cferrand')` | `S.per` vers l'`id` de `users` | 1 | 26 |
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

Vingt-six modules, chacun un lot autonome. Un module ne commence qu'une fois le précédent fini. Les nombres de règles viennent de `cahier/2` tel qu'il est aujourd'hui (script `outils/modules.py` du plan). Chaque module les recompte après son nettoyage, et `verifier.py` le contrôle.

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
4. Une règle légale qu'aucun fichier ne tranche reçoit une décision de Claude, écrite dans `cahier/4` avant le code (`organisation-du-travail.md`, « Règles légales et réglementaires »). Avant d'écrire, l'agent cherche l'entrée de `cahier/4` qui tient déjà le point (LP1 à LP3, S10 à S26, D1 à D15, EQ1 à EQ15, R1 à R4, écrites le 08/12 ; R5, ST1, DP1 à DP3, PE1, AB1, AD1, CS1, écrites le 09/12) : si elle le tranche, il la cite et ne la récrit pas ; si elle le tranche en partie, il complète cette entrée, sous son numéro, au lieu d'en créer une autre.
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

Avant nettoyage : 39 unicités, 36 clés, 25 contrôles, 45 déclencheurs, dont 23 nommés.

**Nettoyage de `cahier/2`.**
- `societes` :
  - `type_activite` prend deux valeurs, `entreprise` et `cabinet` (TA 3.2 et 7.3) ;
  - la phrase de `societes_type_d_activite_connu_et_fixe` dit : « refuse un type hors de cette liste et tout changement du type » ;
  - `date_creation date` nulle (correction 4b du plan comptable ; `inscription-et-verification.md`) : la date de création de l'entreprise lue au répertoire Sirene (`dateCreationUniteLegale`), dans `cahier/2` dès ce module, sans règle ; aucun geste du module 1 ne l'écrit ; l'inscription et chaque revérification de la société au répertoire l'écrivent au module 2, par `Services.insee.unite(siren)`, dont le factice des tests donne la date de chaque SIREN de `numeros-fictifs.json` (clé `date_creation`, absente pour un SIREN au moins, qui éprouve la date nulle) ; elle borne la dernière CA12 (module 10).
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

**Déclencheurs nommés à écrire (23).**
- Société et comptes :
  - `societes_type_d_activite_connu_et_fixe`
  - `users_expert_comptable_de_sa_declaration`
  - `users_role_coherent_avec_les_droits`
  - `users_sessions_fermees_sans_retour` (étape 1d : refuse toute baisse de `numero_des_sessions`, et toute suspension, tout retrait ou tout accès redonné qui ne l'augmente pas)
  - `users_administrateur_avec_une_portee` (déjà dans `cahier/2` ; ajouté à cette liste par la correction 4b du plan comptable)
  - `garde_identifiants`
  - `garde_identifiants_vidage`
- Affectations et autorisations :
  - `affectations_coherentes_avec_le_role`
  - `affectations_etablissement_jamais_change` (corrections des revues : refuse toute modification de `etablissement_id` ; un compte de membre ne quitte jamais son établissement, et un changement de portée d'un administrateur supprime puis insère ses affectations)
  - `affectations_dans_un_etablissement_ouvert` (déjà dans `cahier/2` ; ajouté à cette liste par la correction 4b du plan comptable)
  - `affectations_portee_de_l_administrateur` (déjà dans `cahier/2` ; ajouté à cette liste par la correction 4b du plan comptable)
  - `autorisations_affectations_sans_responsable`
  - `autorisations_d_articles_seulement_avec_des_articles`
  - `autorisations_societe_administrateur_seul`
  - `autorisations_societe_parametres_avec_tous` (déjà dans `cahier/2` ; ajouté à cette liste par la correction 4b du plan comptable)
- Établissements :
  - `etablissements_activite_gardee_par_ses_documents`
  - `etablissements_activites_gardees_par_les_autorisations` (refuse de décocher « Revente d'articles » ou « Objets d'occasion » tant qu'une autorisation qui en dépend reste cochée)
  - `etablissements_siret_du_siren` (déjà dans `cahier/2` ; ajouté à cette liste par la correction 4b du plan comptable)
  - `etablissements_delais_relance_forme` (déjà dans `cahier/2` ; ajouté à cette liste par la correction 4b du plan comptable)
  - `etablissements_ferme_en_lecture_seule` (déjà dans `cahier/2` ; ajouté à cette liste par la correction 4b du plan comptable)
  - `etablissements_cede_ne_se_rouvre_pas` (déjà dans `cahier/2` ; ajouté à cette liste par la correction 4b du plan comptable)
  - `etablissements_adresse_du_repertoire` (déjà dans `cahier/2` ; ajouté à cette liste par la correction 4b du plan comptable)
- Journal d'audit :
  - `journal_audit_auteur_de_la_societe_ou_de_son_cabinet` (déjà dans `cahier/2` ; ajouté à cette liste par la correction 4b du plan comptable)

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

Avant nettoyage : 12 unicités, 22 clés, 3 contrôles, 11 déclencheurs, tous de famille.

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
- date de création (`societes.date_creation` ; `inscription-et-verification.md` ; correction 4b du plan comptable) : la création de la société, à l'inscription, l'écrit depuis `Services.insee.unite(siren)` (`dateCreationUniteLegale`), nulle quand le répertoire n'en donne pas ; chaque revérification de la société au répertoire Sirene (une ligne de `verifications_societe`) la relit et la réécrit, sans rien changer d'enregistré (ni une CA12 notée ou copiée, ni une écriture, ni un document) ; aucun autre geste ne l'écrit ;
- `connexion.identifiant`, `connexion.deux_facteurs`, `connexion.code_de_secours` ;
- `mot_de_passe.oublie`, `mot_de_passe.choisir`, `mot_de_passe.changer` ;
- `poste.reconnaitre`, `poste.oublier` ;
- `transmission.proposer`, `transmission.accepter`, `transmission.annuler` : à l'acceptation, « Je vends moi-même ici » se décoche dans chaque établissement (décision de Claude, `notes/nouveau-piliqi/suite-T1.md`) ; la transmission de la propriété d'un cabinet suit la même règle, par analogie (`comptes-et-equipe.md`) ;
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

**Corrections** : S139 (sauf les comptes de l'expert-comptable, au module 14, l'espace de l'éditeur, au module 25, et les cartes de notification, au module 26) ; S161 (durées de conservation affichées : opérations 10 ans, journal des accès 5 ans, données de vérification 5 ans après la fin de la relation).

**Règles à réécrire** : aucune ; « naît avec au moins un établissement » (`societe-et-etablissements.md`) et la table des codes NAF (`outillage.md`, « Codes d'activité ») sont écrits depuis le 08/12 (vérifier la concordance).

**Tests.**
- Node :
  - SIREN déjà pris (société active, suspendue ou pas encore validée) : le même refus, mot pour mot, qui ne dit rien de la société qui le tient ;
  - SIREN d'une société close ou révoquée : libre, l'inscription passe (`societes_siren_unique` ne porte que sur les sociétés ni closes ni révoquées) ;
  - date de création (correction 4b du plan comptable) : écrite à l'inscription depuis le factice du répertoire (une société créée le 15/03/2026), nulle pour le SIREN que le factice donne sans date ; une revérification qui lit une autre date la réécrit, sans changer la CA12 déjà notée ni son écriture ; aucun autre geste ne la change (`profil.modifier`, les réglages communs, `transmission.accepter`, chacun essayé) ; la date d'une autre société jamais lue ni écrite ;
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

**Tables mises en service (11).**
- `produits` ;
- `factures_achat`, `lignes_achat`, `avoirs_fournisseur`, `lignes_avoir_fournisseur`, `taux_factures_achat`, `taux_avoirs_fournisseur`, `pieces_fournisseur` ;
- `inventaires_ouverture`, `lignes_inventaire_ouverture` ;
- `mouvements_stock`.

Avant nettoyage : 19 unicités, 40 clés, 24 contrôles, 26 déclencheurs, dont 21 nommés.

**Nettoyage de `cahier/2`.**
- `produits` (TA 7.3) :
  - ajouter `suivi_stock boolean` non nul, défaut `true` (faux pour un article fabriqué) ;
  - ajouter `taux_a_emporter smallint` nul (restauration), en centièmes de point ;
  - ajouter l'unicité `(etablissement_id, id, suivi_stock)`.
- `mouvements_stock` :
  - ajouter `suivi_stock boolean` non nul avec le contrôle `mouvements_stock_d_un_produit_suivi` : `suivi_stock` ;
  - la clé `(etablissement_id, produit_id, suivi_stock) → produits (etablissement_id, id, suivi_stock)` : la base refuse tout mouvement d'un article fabriqué.
- `lignes_achat`, `lignes_avoir_fournisseur`, `taux_factures_achat`, `taux_avoirs_fournisseur`, `lignes_inventaire_ouverture` : retirer « ; en cascade » (RG-BD-07, écrit au module 1).
- `factures_achat` et `taux_factures_achat` (règles G du 09/12/2026, `achats-et-stock.md`, « Achats hors de France » ; écrites dans `cahier/2` au troisième contrôle du plan comptable) : `nature_achat` (france, acquisition_intracommunautaire, importation, frais_d_approche) et `rattachee_a_id` ; `taux_change` (× 10^8), `taux_change_source`, `total_ttc_devise` ; la déclaration en douane (`douane_numero`, `douane_date`, `douane_droits`, `douane_tva`) ; `tva_etrangere` et sa régularisation notée ; `taux_factures_achat.tva_autoliquidee` ; quatre contrôles, deux clés composées et le déclencheur nommé `factures_achat_achat_hors_de_france` ; les écritures qu'ils donnent sont au module 11, seconde partie (cas 44 à 46) ; tests : une acquisition et une importation d'une société en franchise refusées ; une facture en devise sans taux, ou avec une source qui n'est pas celle de sa date ou de sa nature, refusée à la validation ; la déclaration en douane saisie après la validation corrige le coût, refusée après un avoir fournisseur sur cet achat ; une facture de frais d'approche rattachée à une facture d'un autre établissement refusée (clé composée), à une facture validée de son établissement permise, son HT réparti entre les lignes selon leur valeur, par cumul, au centime ; une TVA étrangère sur un achat français refusée.
- Les phrases de `produits_seulement_avec_des_articles`, `factures_achat_seulement_avec_des_articles`, `avoirs_fournisseur_seulement_avec_des_articles` et `inventaires_ouverture_seulement_avec_des_articles` disent « dans un établissement qui coche « Revente d'articles » » (TA 3.2), pour un produit suivi en stock.
- `produits_nes_sans_stock` vaut pour un produit suivi.
- `produits_reference_d_objet_reservee` reste pour le livre de police (module 12).
- Coûts du stock en dix-millièmes d'euro (S149) ; montants d'un achat tels qu'écrits sur la facture du fournisseur.
- `etablissements_activite_gardee_par_ses_documents` lit désormais `produits` et `factures_achat` (« Revente d'articles »).

**Déclencheurs nommés à écrire (21).**
- Produits :
  - `produits_nes_sans_stock`
  - `produits_seulement_avec_des_articles`
  - `produits_stock_par_le_grand_livre`
  - `produits_reference_d_objet_reservee`
- Factures d'achat et lignes :
  - `factures_achat_seulement_avec_des_articles`
  - `factures_achat_auteur_de_l_etablissement`
  - `factures_achat_achat_hors_de_france` (règles G du 09/12/2026, « Achats hors de France ») (déjà dans `cahier/2` ; ajouté à cette liste par la correction 4b du plan comptable)
  - `lignes_achat_stock_coherent`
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
- Navigateur :
  - chaque geste des achats, avoirs, inventaires, produits et barème ;
  - double clic sur « Valider » ;
  - deux onglets qui valident le même brouillon : un seul passe, l'autre reçoit le refus du statut.

**`cahier/6`** : les règles des 11 tables.

**`cahier/5`** : L17 à L19 citent les familles `achat` et `bareme` et les cas de refus du module.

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

Avant nettoyage : 30 unicités, 61 clés, 18 contrôles, 51 déclencheurs, dont 2 nommés.

**Nettoyage de `cahier/2`.**
- `lignes_facture` et `lignes_avoir` :
  - retirer « ; en cascade » ;
  - ajouter `type_ligne varchar(20)`, défaut `vente`, liste `vente`, `debours`, `taxe_sejour` (TA 7.3, D8) ;
  - ajouter `motif_exoneration varchar(40)` nul, vérifié par le déclencheur `lignes_facture_motif_declare` (sur `lignes_avoir`, `lignes_avoir_motif_declare` ; correction 4c du plan comptable), qui refuse un motif que la société de l'établissement n'a pas déclaré dans `motifs_exoneration_societe`. C'est le choix de TA 7.3 : une ligne ne porte pas `societe_id`, et la société se lit par l'établissement de la ligne ;
  - ajouter `mode_consommation` nul, liste `sur_place`, `a_emporter`, exigé par le déclencheur `lignes_facture_mode_consommation_en_restauration` (sur `lignes_avoir`, `lignes_avoir_mode_consommation_en_restauration` ; correction 4c du plan comptable) dans un établissement « Restauration ».
- `factures` : `chantier_id`, `numero_situation` et la mention de certification arrivent au module 8, pas ici.
- `paiements` : contrôle nouveau `paiements_mode_connu` : `mode_paiement IN ('especes', 'carte_bancaire', 'cheque', 'virement', 'prelevement', 'titre_restaurant', 'cheque_vacances')` (`paiements-et-avoirs.md`). Les titres-restaurant et les chèques-vacances sont des modes de tout établissement, sans règle de TVA propre ; l'écran de la caisse ne propose pas le prélèvement.
- `garde_vente_*` : la phrase dit qu'il refuse une vente ou un encaissement au nom :
  - du propriétaire qui n'a pas coché « Je vends moi-même ici » dans cet établissement ;
  - d'un compte d'un cabinet dans l'établissement d'un client ;
  - de l'expert-comptable déclaré.

  « À revoir après l'étude » disparaît.
- `garde_regime_tva_*` : la phrase nomme les cinq régimes et l'assujetti unique.
- `etablissements_activite_gardee_par_ses_documents` lit aussi `lignes_facture` (« Restauration »).
- « Écarts sans décision », écart 3 : tranché par `prix-et-tva.md` (prix unitaire HT en `bigint`, millionièmes d'euro) ; le module le réécrit ainsi.

**Déclencheurs nommés à écrire (2 de `cahier/2`, et 4 que ce module y ajoute).**
- `clotures_caisse_signee` et `clotures_periodes_signee` : la signature fictive de la démonstration est une empreinte SHA-256 du contenu, marquée « Démonstration — sans valeur » ; la vraie signature reste dans `cahier/6`, section « Ce que la maquette ne prouve pas ».
- Absents de `cahier/2`, que ce module y ajoute :
  - `lignes_facture_motif_declare` ;
  - `lignes_facture_mode_consommation_en_restauration` ;
  - `lignes_avoir_motif_declare` (nom donné par analogie, correction 4c du plan comptable) ;
  - `lignes_avoir_mode_consommation_en_restauration` (nom donné par analogie, correction 4c du plan comptable).
- Les familles `gardeDocumentsEmis` (factures et avoirs), `gardeVente`, `gardeRegimeTva`, `ajoutSeul` (registre, traces, clôtures) et `figee` sont toutes codées ici, sur leurs tables.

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
- Paiements :
  - `paiement.enregistrer` ;
  - `paiement.contre_passer` ;
  - `recu.emettre`.
- Avoirs :
  - `avoir.creer` ;
  - `avoir.utiliser`.
- Clôtures :
  - `cloture.jour`, manuelle, si la règle le permet ;
  - `cloture.mois` ;
  - `cloture.exercice` ;
  - `archive.telecharger`, qui ne fait que lire, mais s'inscrit au journal d'audit.

**Écrans à rebrancher.**
- `app-etab.js` : `pgCaisse`, `pgFactureForm`, `pgFacture`, `pgAvoirForm`, `pgAvoir`, `pgPaiementForm`, `pgPaiement`, `etatFact`, `chosesDuEtablissement`.
- `app-vente.js` : `pgVenteForm`, `pgFactureForm`.
- `app-etab2.js` : `pgReleves`, `pgCloture`, `pgRegistre`, `pgEnreg`.
- `app-listes.js` : `pgFactures`, `pgAvoirs`, `pgPaiements`, `pgClotures`.
- `app-real3.js` : `pgSocCaisses` (LP-05).
- `app-fin2.js` : `socVentesShop` (LP-24).
- `app-soc.js` : `socVentes` (LP-24).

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
- Navigateur :
  - chaque geste de la caisse, des factures, paiements, avoirs, clôtures ;
  - double clic sur « Émettre » et sur « Encaisser » ;
  - deux onglets qui émettent au même instant ;
  - deux onglets qui ferment la caisse du même compte : la seconde fermeture reçoit le résultat de la première, ou le refus du statut ;
  - « Voir les chiffres » et le choix d'un mois : zéro appel.

**`cahier/6`** : les règles des 19 tables. La section « Ce que la maquette ne prouve pas » reçoit la signature réelle de la caisse et la concurrence de deux vrais postes (`tests/Concurrence/*`).

**`cahier/5`** : L16, L20 à L24 et L26 citent les familles de cas de référence et les tests de concurrence ; l'acompte s'ajoute au lot des paiements (L22) ; L22 nomme les sept modes de règlement.

---

### Module 7 · Devis, envois, preuves d'opération, ventes hors de France

**Phase de `cahier/5`** : 3.5 (L25, devis ; L27, envois et relances) et 3.7 (L45) pour le guichet unique.

**Tables mises en service (8 + 1 nouvelle).**
- `devis`, `lignes_devis`, `liens_des_devis`, `reponses_des_devis`, `envois_documents`, `preuves_operation`, `bordereaux_detaxe`, `visas_detaxe`.
- Nouvelle : `ventes_distance_annee`, de niveau société, avec :
  - `societe_id`, `annee smallint`, `total_ht bigint` (centimes) ;
  - les unicités `(societe_id, annee)` et `(societe_id, id)`.

  La TA la laissait « vue ou compteur » : c'est un compteur. L'action de vente le lit sous verrou et le met à jour dans la même transaction, seul moyen de refuser, entre deux établissements qui vendent en même temps, la vente qui ferait dépasser 10 000 €.

Avant nettoyage : 12 unicités, 24 clés, 8 contrôles, 13 déclencheurs, tous de famille.

**Nettoyage de `cahier/2`.**
- `lignes_devis` : retirer « ; en cascade » ; mêmes colonnes `type_ligne`, `motif_exoneration` et `mode_consommation` que `lignes_facture`.
- `devis` : dépannage à domicile (lieu, devis gratuit ou payant, « signé chez le client »), déjà dans ses contrôles (`devis_sans_depannage_sans_lieu`).

**Décision légale** : l'année précédente des ventes à distance, que PILIQI ne voit pas (L. 232-16) : ce que l'écran demande et ce qu'il fait d'une réponse ; D10 de `cahier/4` la tient en partie : le module la complète sous ce numéro.

**Lectures permises.**
- LP-14 (devis par son jeton, page publique de réponse) ;
- LP-21 (cumul des ventes à distance de biens et des services électroniques, de télécommunication ou de radiodiffusion, sur l'année civile précédente et l'année en cours, et case datée du seuil dépassé : dans un établissement, l'avertissement à 8 000 € et le refus de la vente qui ferait dépasser 10 000 €, ou de toute vente à distance l'année qui suit un dépassement, sans montant ; le cumul ne se lit que dans l'espace de la société) ;
- LP-04 complétée : preuves d'exonération, visas de détaxe, devis.

**Planificateur** : devis expirés ; rappel de la preuve d'exonération ; orange puis rouge de la preuve de douane (30e et 31e jour, au calendrier de l'établissement) ; régularisation à 150 jours.

**Gestes.**
- Devis :
  - `devis.creer`, `devis.modifier` ;
  - `devis.supprimer_brouillon` (lignes d'abord) ;
  - `devis.emettre` (jeton) ;
  - `devis.envoyer` (jeton) ;
  - `devis.repondre`, depuis le lien public, espace `lien` ;
  - `devis.transformer_en_facture`.
- Envois : `facture.envoyer`, `avoir.envoyer` (jeton) ; `relance.envoyer`.
- Preuves :
  - `preuve.noter` (exonération, MRN ou CN23) ;
  - `detaxe.bordereau`, `detaxe.visa`.
- `retractation.noter`.

**Écrans à rebrancher.**
- `app-vente.js` : `pgDevisForm`.
- `app-etab.js` : `pgDevisForm`, `pgDevisFiche`.
- `app-listes.js` : `pgDevisListe`.
- Fiche de la facture : preuve et détaxe.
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
- Navigateur : chaque geste du devis, de la réponse publique, de la preuve et de la détaxe ; deux onglets pour le seuil.

**`cahier/6`** : les règles des 9 tables.

**`cahier/5`** : L25 et L27 ; le compteur des ventes à distance entre en L45 (3.7) pour la déclaration, et en L21 pour le refus.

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

**Tables mises en service (4)** : `connexions_pdp`, `adresses_reception_pdp`, `transmissions_pdp`, `evenements_transmission_pdp`. Avant nettoyage : 7 unicités, 7 clés, 1 contrôle, 1 déclencheur nommé.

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

**Déclencheurs nommés à écrire (1)** : `connexions_pdp_par_le_proprietaire`.

**Services simulés** : `Services.pdp` (dépôt, statuts, factures reçues, e-reporting), au rythme du planificateur.

**Lectures permises** : LP-17 (SIRET, adresses de réception, codes de routage, adresses et références d'acheteur des établissements, pour attribuer une facture reçue).

**Gestes.**
- `pdp.connecter`, `pdp.adresse.declarer` ;
- `pdp.deposer`, fait par l'émission ; le statut revient par le planificateur ;
- `ereporting.deposer`, par clôture journalière ayant des opérations ; journées manquées rattrapées ;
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

**Règles à réécrire** : aucune ; `facture-electronique.md` dit tout depuis le 08/12 (réception, hors du dispositif, collectivités, sous-traitance, parts d'un paiement) ; vérifier la concordance.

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
  - rattrapage d'une journée manquée.
- Navigateur : chaque geste ; le cycle d'un statut avec l'horloge de test avancée.

**`cahier/6`** : les règles des 4 tables.

**`cahier/5`** : L38 à L41 citent la famille `encaissement_services` ; L40 nomme l'obligation de réception du 01/09/2026 et l'import réservé à « Revente d'articles » ; L39 et L41 nomment ce qui reste hors du dispositif.

---

### Module 10 · Charges, TVA de la société, crédit de TVA, banque de la société

**Phase de `cahier/5`** : 3.6 (L34, charges ; L35, TVA de la société) et 3.9 (L57) pour la banque de la société ; le relecteur TVA et caisse relit tout le module.

**Tables mises en service (10 + 2 nouvelles).**
- Partie 10 : `types_de_charge_de_la_societe`, `charges`, `lignes_de_charge`, `pieces_de_charge`, `credits_de_tva`, `remboursements_credit_tva`, `ca3_societe` (écrite dans `cahier/2` au troisième contrôle du plan comptable, B1).
- Partie 11 : `connexions_bancaires`, `comptes_bancaires_societe`, `operations_bancaires`.
- Nouvelles (TA 7.3 ; `charges-et-tva.md`, « Société mixte »), de niveau société (`BelongsToSociete`, lues sur les ventes des seuls établissements de la société, filtrées par `societe_id`) :
  - `prorata_deduction`, une ligne par année civile d'une société mixte, écrite par le planificateur le premier jour de l'année suivante, au calendrier du siège :
    - `societe_id`, `annee smallint` ;
    - `ventes_avec_droit bigint` et `ventes_totales bigint`, non nuls : les deux sommes en centimes, HT enregistré (TTC moins TVA), avoirs déduits, sur les établissements des territoires de la TVA, sans débours, taxe de séjour ni dépôts de garantie ; `ventes_avec_droit` compte les lignes sans motif d'exonération ou dont le motif ouvre droit à déduction (export, livraison intracommunautaire). Le prorata se garde exact sous la forme de ces deux sommes, jamais arrondi ;
    - `ventes_avec_droit_retenues bigint`, `ventes_totales_retenues bigint`, `motif_correction text`, `confirme_par`, `confirme_par_nom`, `confirme_le`, nuls jusqu'à la confirmation ;
    - contrôles : `ventes_avec_droit >= 0 AND ventes_avec_droit <= ventes_totales` ; `ventes_avec_droit_retenues IS NULL OR (ventes_avec_droit_retenues >= 0 AND ventes_avec_droit_retenues <= ventes_totales_retenues)` ; `num_nonnulls(ventes_avec_droit_retenues, ventes_totales_retenues, confirme_par, confirme_le) IN (0, 4)` ; `motif_correction IS NOT NULL OR ventes_avec_droit_retenues IS NULL OR (ventes_avec_droit_retenues = ventes_avec_droit AND ventes_totales_retenues = ventes_totales)` ;
    - unicités `(societe_id, annee)` et `(societe_id, id)` ; déclencheur nommé `prorata_deduction_fige_une_fois_confirme`.
  - `regularisations_prorata`, en ajout seul (`ajoutSeul`), toutes ses colonnes non nulles : `societe_id`, `prorata_id`, `ligne_de_charge_id`, `tva_deduite bigint`, `tva_definitive bigint`, `montant bigint`, `mois_tva char(7)` (la déclaration en cours) ; clés `(societe_id, prorata_id) → prorata_deduction`, `(societe_id, ligne_de_charge_id) → lignes_de_charge` ; unicités `(societe_id, prorata_id, ligne_de_charge_id)` et `(societe_id, id)` ; contrôle `montant = tva_definitive - tva_deduite`.

Avant nettoyage : 22 unicités, 27 clés, 36 contrôles, 25 déclencheurs, dont 17 nommés (`charges_societe_active` compris, écrit dans `cahier/2` au troisième contrôle, la décision sur un remboursement, écrite à la correction 4b du plan comptable, la demande née de la ligne 26 de sa déclaration, écrite à la correction 4c, et la période du report de la décision, écrite à la correction 4d, qui retire aussi le déclencheur de garde de la demande) ; plus `ca3_societe`, déjà écrite : 5 unicités, 4 clés, 9 contrôles, 8 déclencheurs, dont 5 nommés (la copie de la CA3 du cabinet lié et la note après la levée d'une suspension comprises, écrites après les réponses à QE18 et à QE25, et la demande de remboursement de chaque ligne 26, écrite à la correction 4c).

**Nettoyage de `cahier/2`.**
- `ca3_societe` (troisième contrôle, B1) : les CA3 notées, en ajout seul (`ajoutSeul`), la note que nulle autre ne remplace valant ; formulaires ca3, ca12a, ca12 et ca12e ; ligne 26 (remboursement demandé, colonne ajoutée au quatrième contrôle, D3 et Q1), ligne 27, TVA nette due et acomptes imputés en euros entiers ; accusé de la DGFiP joint ; clés composées vers la société, la ligne remplacée et le compte qui note ; la copie de la CA3 que le cabinet lié télétransmet (QE18 tranchée le 09/12/2026 ; colonnes `source`, `lien_id`, `transmission_source_id`, `accuse_le`, contrôle `ca3_societe_source_et_auteur`, unicité `ca3_societe_une_copie_par_transmission`, clé composée vers `liens_cabinet`), mise en service au module 17 ; la note après la levée d'une suspension (QE25 tranchée le 09/12/2026 ; branche de `ca3_societe_compte_qui_note` qui lit `suspensions_societe`), mise en service au module 24 ; `credits_de_tva` ne garde que les crédits de départ (phrase ajoutée) ; `charges.nature_correction` admet avoir_fournisseur, et le déclencheur nommé `charges_societe_active` refuse tout ajout et tout changement d'une charge d'une société suspendue, résiliée, révoquée ou close (`charges-et-tva.md`, règles G du 09/12/2026).
- `remboursements_credit_tva` (correction 4b du plan comptable ; `charges-et-tva.md`, « Report du crédit de TVA ») : la décision du service des impôts, notée une fois : `decidee_le`, `montant_verse`, `montant_impute` et `compte_dette_imputee` (`444`, `44551` ou `447`), `montant_refuse_forme`, `montant_refuse_fond`, `decision_par` (clé composée vers `users (societe_id, id)`), `decision_par_nom`, `decision_comme` (proprietaire ou expert_comptable) ; `etat` demandee, accordee, accordee_en_partie ou refusee, selon les montants ; contrôles `remboursements_credit_tva_decision_complete` (rien avant la décision, tout à la décision), `remboursements_credit_tva_decision_egale_a_la_demande` (chaque part positive ou nulle, leur somme égale au montant demandé), `remboursements_credit_tva_etat_de_sa_decision`, `remboursements_credit_tva_dette_imputee`, `remboursements_credit_tva_decision_par_connu` ; déclencheur nommé `remboursements_credit_tva_decision_une_seule_fois` (la demande ne change que pour suivre sa déclaration ; la décision se note une fois, datée entre la demande et le jour de la note, jamais dans une société suspendue, résiliée, révoquée ou close, ni sur une demande annulee) ; correction 4c du plan comptable : la demande naît de la ligne 26 positive de sa déclaration (`ca3_societe_id`, clé composée vers `ca3_societe (societe_id, id)`, unicité `(societe_id, ca3_societe_id)` ; `cadence` annuelle pour une déclaration annuelle ; `saisi_par`, `saisi_par_nom` et `saisi_comme`, l'auteur de la note, vides pour une copie, contrôle `remboursements_credit_tva_auteur_de_sa_declaration` ; déclencheurs nommés `remboursements_credit_tva_de_sa_declaration` et, sur `ca3_societe`, `ca3_societe_sa_demande_de_remboursement`, différé à la fin de la transaction), et `decision_notee_le`, l'instant de la note de la décision, que LP-68 rend au cabinet lié (compté dans `remboursements_credit_tva_decision_complete`) ; correction 4d du plan comptable : une déclaration de la même ligne 26 qui remplace la sienne fait suivre la demande, sa décision gardée ; une autre ligne 26, une ligne 26 à 0 comprise, l'annule (`etat` annulee, définitif), avec sa décision si elle en a une, gardées en historique, et une nouvelle demande, sans décision, naît de la nouvelle ligne 26 positive ; `montant` ne change plus ; l'unicité `(societe_id, cadence, periode)` devient `remboursements_credit_tva_une_demande_par_periode`, où `etat <> 'annulee'` ; les contrôles `remboursements_credit_tva_decision_datee`, `remboursements_credit_tva_decision_complete` et `remboursements_credit_tva_decision_egale_a_la_demande` admettent une demande annulee qui garde sa décision ; `report_periode`, la période dont la CA3 reprend la part refusée en la forme, que dit la décision notée (contrôle `remboursements_credit_tva_periode_du_report` ; la période vérifiée par `remboursements_credit_tva_decision_une_seule_fois`).
- `remboursements_credit_tva.saisi_par` (correction 4d du plan comptable) : la clé simple `saisi_par → users (id)`, déclarée dans `cahier/2` au module 1 (1.3) pour le compte du cabinet lié qui saisissait la demande, et son déclencheur nommé `remboursements_credit_tva_compte_de_la_societe_ou_de_son_cabinet` sont retirés : la demande garde l'auteur de sa note, un compte de la société, vide pour une copie (`remboursements_credit_tva_de_sa_declaration`), et `saisi_par` devient la clé composée `(societe_id, saisi_par) → users (societe_id, id)` ; treize clés simples déclarées restent (`0-controle-verifier-isolation.md` ; l'inventaire attendu de `isolation.test.js` suit le schéma).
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
- État de la TGCA (Saint-Martin) : la page « TVA » devient « TVA et TGCA » quand la société a un établissement de Saint-Martin ; l'état reprend les lignes 01 à 11 du formulaire 46460 depuis les montants enregistrés, avec son exception d'arrondi à l'euro ; avertissement à 2 000 € au trimestriel. La TVA de la période, la CA3, le report du crédit et les seuils de la CA3 ne comptent jamais un établissement hors des territoires de la TVA. Une taxe locale payée à un fournisseur entre dans le montant de la charge.

**Déclencheurs nommés à écrire (22 de `cahier/2`, et 3 que ce module y ajoute).**
- Charges :
  - `charges_comptes_de_la_societe_ou_de_son_cabinet` (nommé dans `cahier/2` au module 1, garde de la clé simple déclarée `validee_par_compte` et `renvoyee_par`, codé ici)
  - `charges_coherente`
  - `charges_d_une_societe_a_etablissements`
  - `charges_validee_jamais_effacee`
  - `charges_correction_d_une_charge_validee`
  - `charges_coherente_lignes`
  - `charges_coherente_pieces`
  - `charges_societe_active` (société suspendue, résiliée, révoquée ou close, règles G)
- Lignes et pièces de charge :
  - `lignes_de_charge_d_une_charge_validee`
  - `lignes_de_charge_affectation_d_une_societe_mixte` (absent de `cahier/2` : ce module l'y ajoute)
  - `lignes_de_charge_sans_tva_hors_des_territoires` (absent de `cahier/2` : ce module l'y ajoute)
  - `pieces_de_charge_effacees_avant_la_validation`
  - `pieces_de_charge_jamais_modifiees`
- Crédit de TVA :
  - `credits_de_tva_d_une_societe_au_reel`
  - `credits_de_tva_figee` (déjà dans `cahier/2` ; ajouté à cette liste par la correction 4b du plan comptable)
  - `remboursements_credit_tva_d_une_societe_au_reel`
  - `remboursements_credit_tva_decision_une_seule_fois` (correction 4b du plan comptable ; la période du report, correction 4d)
  - `remboursements_credit_tva_de_sa_declaration` (correction 4c du plan comptable)
- Prorata :
  - `prorata_deduction_fige_une_fois_confirme` (absent de `cahier/2` : ce module l'y ajoute)
- Banque :
  - `connexions_bancaires_par_le_proprietaire`
- CA3 notées :
  - `ca3_societe_declaration_de_son_regime`
  - `ca3_societe_note_valable`
  - `ca3_societe_societe_active`
  - `ca3_societe_compte_qui_note`
  - `ca3_societe_sa_demande_de_remboursement` (correction 4c du plan comptable)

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
  - `charge.payer` (AM-3).
- Types de charge : `type_charge.creer`, `type_charge.archiver` (propriétaire ; jamais le comptable, S154).
- Crédit de TVA :
  - `credit_tva.declarer` (le crédit de départ seul) ;
  - `ca3.noter` et `ca3.corriger` (une nouvelle note de la même période, avec un motif, la note remplacée restant) : `ca3_societe` (sa période, sa ligne 26, sa ligne 27, sa TVA nette due, les acomptes imputés d'une déclaration annuelle, sa date de dépôt et l'accusé ; la ligne 26 se note comme la ligne 27, Q1 du quatrième contrôle, tranchée par le coordinateur), avec la double authentification et un jeton, au journal d'audit de la société, catégorie « opérations » ; par le propriétaire, ou l'expert-comptable déclaré qui voit la TVA de la société, d'une société sans cabinet lié ; refusés dans une société suspendue, résiliée, révoquée ou close, même pour une période antérieure (`charges-et-tva.md`) ; après la levée d'une suspension (`suspensions_societe`, module 24 ; règle réécrite le 09/12/2026, correction 4b du plan comptable), chaque période qui n'a dans PILIQI ni CA3 déposée, ni note, ni copie se prépare de nouveau comme avant la suspension (par le cabinet lié, module 17, ou, sans cabinet lié, par la note), et la société note, comme une CA3 notée et même avec un cabinet lié, chaque période finie avant la levée qu'elle a déjà déclarée hors de PILIQI (Q5 du quatrième contrôle) : avec un cabinet lié, seulement une période qui finit au plus tard la veille du jour de la dernière levée, au calendrier du siège, quelle que soit la date de son dépôt, et jamais une période qui a déjà une copie du cabinet (`ca3_societe_compte_qui_note`) ; une transmission rejetée ne compte pas comme une CA3 déposée ; une télétransmission du cabinet encore sans accusé n'est pas visible de la société, et sa copie, à l'accusé, remplace la note ; la chaîne ne se calcule jamais à travers une période non déclarée d'une suspension (règle réécrite, correction 4c du plan comptable) : tant qu'une période finie avant la levée n'est ni déclarée dans PILIQI ni notée, les périodes qui la suivent, jusqu'à la première déclarée dans PILIQI ou notée, sont des estimations sans crédit reporté, et la ligne 27 de cette première période déclarée ou notée ancre de nouveau la chaîne pour les périodes d'après (« Report du crédit de TVA ») ; la page TVA dit les périodes finies avant la levée encore à déclarer dans PILIQI ou à noter, et l'exercice qui couvre une période finie avant la levée ne se clôture pas tant qu'elle n'a pas de CA3 déposée, notée ou copiée (module 11) ; la branche de la levée s'écrit au module 24, qui crée `suspensions_societe` ; la copie de la CA3 que le cabinet lié télétransmet, faite par PILIQI à l'accusé, s'écrit au module 17 ; une note ou une correction dont la ligne 26 est positive écrit, dans sa transaction, sa demande de remboursement (`remboursements_credit_tva`, au montant de la ligne 26, demandée à la date de dépôt, au nom de l'auteur de la note ; correction 4c du plan comptable) ; une correction de la même ligne 26 fait suivre à sa ligne la demande de la ligne qu'elle remplace, sa décision gardée ; une correction d'une autre ligne 26, une ligne 26 à 0 comprise, annule cette demande, avec sa décision si elle en a une, gardées en historique, et écrit, quand sa ligne 26 est positive, sa nouvelle demande, sans décision (correction 4d du plan comptable) ; aucune correction n'est refusée parce que la demande de la ligne qu'elle remplace a une décision notée (`ca3_societe_sa_demande_de_remboursement`) ; aucun geste ne crée une demande à part (le geste `remboursement_credit_tva.demander` est retiré) ;
  - `remboursement_credit_tva.noter_decision` (correction 4b du plan comptable ; il remplace `remboursement_credit_tva.noter_recu`, le virement reçu passant par l'opération bancaire affectée, module 11) : par le propriétaire, ou l'expert-comptable déclaré qui voit la TVA de la société, avec la double authentification et un jeton, au journal d'audit de la société, catégorie « opérations » ; la date de la décision et ses quatre parts (versée ; imputée sur une dette fiscale, avec le compte de la dette réglée ; refusée en la forme, seuil non atteint compris ; refusée au fond), dont la somme est le montant demandé ; lu et écrit dans la société seule, filtré par elle ; refusé dans une société suspendue, résiliée, révoquée ou close ; la note pose `decision_notee_le`, son instant, que LP-68 rend au cabinet lié ; refusée sur une demande annulee ; la décision dit la période dont la CA3 reprend la part refusée en la forme (`report_periode` ; `charges-et-tva.md`, « Report du crédit de TVA », règle écrite le 09/12/2026 ; correction 4d du plan comptable), exigée dès que cette part est positive, refusée quand elle est nulle ; l'écran propose d'office la première période qui suit celle de la demande et qui n'est pas encore déclarée ; permises : une période déjà notée, dont la ligne 27 la comprend, sa note gardant les montants que la société a tapés, ou une période pas encore déclarée, dont la CA3 que PILIQI prépare la reprend sur sa ligne 22 (sans cabinet lié, la TVA de la période, `TvaDeLaPeriode` ; avec un cabinet lié, la CA3 que le cabinet prépare, la décision lue par LP-68, une préparation pas encore télétransmise revenant à reprendre, l'accord donné tombant, par la tâche `declaration.reprendre_apres_decision`, module 17) ; refusées (`remboursements_credit_tva_decision_une_seule_fois`) : une période copiée, une période qui ne commence pas après celle de la demande, une période qui n'est pas celle d'une déclaration que le régime de la société prévoit, et, depuis le module 11, une période notée dont l'écriture de liquidation est déjà générée ; la chaîne de la société ajoute la part à la ligne 22 de cette seule période, une seule fois, et l'instant de la note ne choisit aucune CA3 ; une CA3 déjà déposée, notée ou copiée ne change jamais ; l'écriture de la décision reste datée de la décision et ne dépend d'aucune CA3 ; la part refusée au fond ne revient jamais ; la part imputée est accordée sans être versée ; une demande annulee garde sa décision en historique : sa part refusée en la forme ne revient plus sur aucune ligne 22, et l'écriture déjà générée de sa décision reste ;
  - `prorata.confirmer` et `prorata.corriger` (avec un motif), chacun avec son jeton et inscrit au journal d'audit de la société, catégorie « opérations » : par qui valide les charges ; la confirmation crée une ligne de `regularisations_prorata` par ligne mixte de l'année, sa TVA déductible au prorata définitif arrondie une fois, moins celle déjà déduite, jamais une TVA recalculée sur un total.
- Qui saisit et valide : le propriétaire et le comptable qui a « Charges : voir, ajouter, saisir et valider » ; dans le dossier d'un client lié, selon le rôle du membre de l'équipe du dossier (`charges-et-tva.md`) : le collaborateur comptable saisit et valide, l'assistant saisit sans valider (sa charge naît « à valider »), le chef de mission et le signataire valident, la consultation voit ; sans signataire valable, aucune charge du dossier ne se valide. Une charge qu'ajoute, avec ses chiffres et sa pièce, qui peut la valider naît validée.
- Lecture : le prorata, l'affectation et la TVA déductible d'une ligne mixte ne se lisent que par qui voit la TVA de la société ; pour tout autre compte, la fonction de lecture des lignes de charge rend la TVA sans part déductible et la mention « TVA déductible fixée par la société ».
- Banque : `banque.connecter`, `banque.synchroniser` (avec `avant` : `Services.banque.operations`). Le rapprochement (chaque opération affectée à un document ou à un compte, d'où naissent le journal de banque et le lettrage des fournisseurs) n'est pas ici : il est au module 11, seconde partie (`operation_bancaire.affecter`, L57), après les écritures de L37.

**Écrans à rebrancher.**
- `app-real2.js` : `pgCharges`, `listeDuMoisCh`, `formCh`.
- `app-fin3.js` : `pgCharges`, `pgTva`.
- `app-fin2.js` : `mcBank`, `pgTreso`, `pgImpots`, compteur du menu TVA (supprimé, `suite-T1.md`).
- `app-soc.js` : `socBanque`, `socAchats`.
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
  - LP-64 ne rend que les CA3 notées de la société (`ca3_societe`), par qui y voit sa TVA ; une note d'une autre société n'y paraît jamais ;
  - `ca3_societe` (B1) : une note par formulaire et par période, puis des corrections, chacune avec un motif, la dernière valant ; refusés en base : une modification, un effacement, une deuxième première note de la même période, deux corrections de la même note, une correction d'un autre formulaire ou d'une autre période, une ligne 27 et une TVA nette due toutes deux non nulles, une ligne 26 et une TVA nette due toutes deux non nulles, une ligne 26 négative, un montant qui n'est pas en euros entiers (limite : 100 centimes, permis ; 150, refusé ; pour la ligne 26 comme pour la ligne 27), un acompte imputé sur une CA3, une date de dépôt avant la fin de la période ou après le jour de la note, un accusé sans empreinte ou de taille nulle, une CA3 mensuelle sur un trimestre, une CA12 hors de 2026, une CA12E qui ne finit pas entre janvier et novembre 2027 ; bornes de la dernière CA12 et de la dernière CA12E (D6 du quatrième contrôle ; correction 4b du plan comptable, `tva-exigible-et-regimes.md`, « Fin du régime simplifié ») : une CA12E du 01/01/2026 au 31/03/2027 (premier exercice ouvert le 01/01/2026) permise, une du 31/12/2025 au 31/03/2027 refusée ; une société ancienne (créée le 04/06/2011 au répertoire) dont le premier exercice dans PILIQI s'ouvre le 15/03/2026 : sa CA12 du 01/01/2026 au 31/12/2026 permise, du 15/03/2026 refusée ; une société créée le 15/03/2026 (date du répertoire) : sa CA12 du 15/03/2026 permise, du 14/03/2026 et du 16/03/2026 refusées ; une société sans date de création au répertoire : sa CA12 du 01/01/2026 permise, du 02/01/2026 refusée ; un passage à un autre régime daté du 01/10/2026 : sa CA12 jusqu'au 30/09/2026 permise, jusqu'au 01/10/2026 ou jusqu'au 31/12/2026 refusée ; une CA12 qui finit en 2027, refusée en base (`ca3_societe_derniere_ca12`) ; sa CA12E sur les dates de son exercice ouvert en 2026 permise, décalée d'un jour refusée ; un formulaire que le régime de la société ne prévoit pas, une note d'une société suspendue (même pour une période antérieure), une note par un administrateur, un comptable, un compte d'un cabinet ou dans une société qui a un cabinet lié ; permis : le propriétaire et l'expert-comptable déclaré qui voit la TVA ; une ligne 26 non nulle avec une ligne 27 non nulle (le cas 17 quinquies : 1 000 € demandés, 2 000 € reportés) ; la chaîne du crédit part de la ligne 27 de la dernière note, jamais de la ligne 26 ; concurrence : deux corrections de la même note lancées ensemble, une seule passe ;
  - CA3 notées après la levée d'une suspension (QE25 tranchée ; règle élargie le 09/12/2026, Q5 du quatrième contrôle ; tests écrits au module 24, qui crée `suspensions_societe`), société au mensuel avec un cabinet lié, suspendue le 15/03 et réactivée le 20/05 : pendant la suspension, toute note refusée, même pour janvier ; après la levée, par la période seule, quelle que soit la date de dépôt : la CA3 de février déposée le 14/03, le 15/03, le 20/05 ou le 25/05, permise ; la CA3 de janvier, finie avant la suspension, sans copie, déposée le 25/05, permise ; une CA3 d'avril (finie le 30/04) déposée le 25/05 permise, une CA3 de mai (finie le 31/05, après la levée) refusée ; bornes : réactivée le 01/05, une CA3 d'avril (finie la veille) permise, réactivée le 30/04, refusée (avril, qui finit le jour de la levée, se prépare dans PILIQI par le cabinet lié, module 17) ; une société suspendue le 05/03, réactivée le 20/05, qui dépose février hors de PILIQI le 25/05 : note permise (le cas de Q5) ; une période qui a une copie du cabinet, même d'un accusé reçu pendant la suspension : note refusée ; une note de mars, puis la copie de mars à l'accusé d'une télétransmission faite avant la suspension : la copie remplace la note, avec le motif de PILIQI ; deux suspensions levées, le 10/02 puis le 20/05 : une période finie le 30/04 permise, la dernière levée comptant ; une société sans cabinet lié note toute période ; reprise (correction 4b du plan comptable) : une période finie avant la levée dont la télétransmission du cabinet a été rejetée, note permise (une transmission rejetée ne compte pas comme une CA3 déposée) ; chaîne après la levée (tests remis dans le sens de la règle réécrite, correction 4c du plan comptable) : mars ni déclaré dans PILIQI ni noté, avril ni déclaré ni noté : la TVA d'avril et de mai est une estimation sans crédit reporté ; avril copié à l'accusé d'une télétransmission du cabinet faite après la levée, avec 800 € de ligne 27, mars toujours ni déclaré ni noté : la TVA d'avril est le montant de sa CA3 copiée, et mai reporte les 800 € de la ligne 27 d'avril, qui ancre de nouveau la chaîne ; avril déclaré hors de PILIQI et noté, avec 1 200 € de ligne 27, mars pas encore noté : mai reporte les 1 200 € de la ligne 27 d'avril ; mars noté ensuite : avril garde sa note, et mai reporte toujours la ligne 27 d'avril ; l'exercice qui couvre mars : clôture refusée tant que mars n'est pas noté, même quand avril et mai sont déclarés, permise après sa note (module 11) ; une société suspendue puis résiliée : aucune note ; isolation : la suspension levée d'une autre société n'ouvre aucune note ; chaîne (correction 4c du plan comptable) : février noté avec 500 € de crédit à reporter, mars et avril ni déclarés ni notés : la TVA d'avril et de mai est une estimation sans crédit reporté, jamais les 500 € de février ; avril noté avec une ligne 27 à 0, mars toujours ni déclaré ni noté : mai part de 0, et non des 500 € de février ; concurrence : deux notes de la même période de la suspension lancées ensemble, une seule passe ;
  - demande de remboursement née de la ligne 26 (correction 4c du plan comptable ; `ca3_societe_sa_demande_de_remboursement`, `remboursements_credit_tva_de_sa_declaration`) : la CA3 de janvier notée le 12/02 avec une ligne 26 de 1 000 € écrit sa demande dans la même transaction, de 1 000,00 €, demandée le 12/02, au nom de l'auteur de la note ; sans ligne 26, aucune demande ; refusés en base : une note de ligne 26 positive sans demande (à la fin de la transaction), une demande d'une déclaration dont la ligne 26 est à 0, d'un autre montant (999,99 € ou 1 000,01 € pour une ligne 26 de 1 000 €), d'une autre période, d'une autre cadence, d'une autre date de dépôt ou d'un autre auteur, une seconde demande de la même déclaration, une seconde demande non annulee de la même période, une demande qui cite une déclaration remplacée, une demande qui cite la déclaration d'une autre société (clé composée), une demande qui change de déclaration pour une autre que celle qui remplace la sienne ; une correction de la note de janvier avec la même ligne 26 de 1 000 € : la demande la suit, demandée à la date de dépôt de la correction ; règle réécrite (correction 4d du plan comptable ; les tests de la correction 4c, où la demande suivait chaque montant et redevenait demandee, remplacés) : une correction avec une ligne 26 de 800 € : la demande de 1 000,00 € devient annulee, garde son montant et sa déclaration, et une nouvelle demande de 800,00 € naît, demandée à la date de dépôt de la correction ; puis une correction à 0 : la demande de 800,00 € devient annulee, sans nouvelle demande, et une décision sur elle est refusée ; puis une correction à 1 000 € : une troisième demande, de 1 000,00 €, naît, les deux autres restant annulees ; après une décision notée (400,00 versés, 300,00 refusés en la forme avec la période du report mars, 300,00 au fond) : une correction de même ligne 26 permise, la demande la suit sans changer de date ni de décision ; une correction dont la ligne 26 diffère (999 € ou 1 001 € pour 1 000 €), permise (le refus de la correction 4c retiré) : l'ancienne demande et sa décision restent lisibles, annulees, la nouvelle, de 999,00 € ou de 1 001,00 €, n'a pas de décision, la part refusée en la forme de la décision annulee ne revient plus sur la ligne 22 de mars, et l'écriture déjà générée de sa décision reste ; refusés en base : une demande annulee changée (son état, sa décision ou sa déclaration), le montant d'une demande changé, une seconde demande non annulee de la même période ; une déclaration annuelle (CA12A) qui demande 600 € : sa demande, cadence annuelle ; isolation : la demande d'une autre société jamais lue ni suivie ; concurrence (groupe `concurrence`) : deux corrections de la même note lancées ensemble, une seule passe, avec une seule demande ; une note et une copie de la même période, au module 17 ;
  - décision d'un remboursement (correction 4b du plan comptable ; `charges-et-tva.md`, « Report du crédit de TVA ») : une demande de 1 000,00 €, portée par la CA3 de janvier (période 2026-01), née de sa ligne 26 à sa note du 12/02 ; chaque décision notée, permise : 1 000,00 versés (accordee) ; 400,00 versés, 200,00 imputés sur `44551`, 300,00 refusés en la forme et 100,00 au fond (accordee_en_partie) ; 1 000,00 refusés en la forme (refusee) ; 1 000,00 refusés au fond (refusee) ; les montants de part et d'autre de l'égalité : une somme de 999,99 € ou de 1 000,01 €, refusée, de 1 000,00 €, permise ; une part négative, refusée ; un état qui ne suit pas ses montants (accordee avec une part refusée, refusee avec une part versée, accordee_en_partie sans part refusée ou sans part accordée), refusé ; une part imputée sans compte de dette, un compte de dette sans part imputée, un compte hors de `444`, `44551` et `447`, refusés ; une décision sans l'une de ses parts ou sans son auteur, refusée ; une décision datée la veille de la demande, refusée, du jour de la demande, permise ; datée du lendemain du jour de la note, refusée, du jour de la note, permise ; une décision changée ou notée deux fois, refusée ; la demande changée (période, cadence ou montant), refusée ; une `decision_notee_le` autre que l'instant de la note, ou nulle avec une décision, refusée ; une décision dans une société suspendue, résiliée, révoquée ou close, refusée ; par un administrateur, un comptable ou un compte d'un cabinet, refusée ; par le propriétaire ou l'expert-comptable déclaré qui voit la TVA, permise ; isolation : la décision d'une demande d'une autre société, introuvable, et un `decision_par` d'une autre société, refusé en base (clé composée) ; période du report (règle écrite le 09/12/2026, correction 4d du plan comptable ; les tests de la correction 4c, qui suivaient l'instant de la note de la décision, ses limites à 9 h 59 min 59 s et à 10 h 00 min 01 s comprises, remplacés), société au mensuel sans cabinet lié, février noté le 15/03 avec 1 000 € de ligne 27, 300,00 € refusés en la forme par une décision datée du 15/03 sur la demande de janvier : la période du report exigée avec une part refusée en la forme positive, refusée avec une part nulle ; une période qui ne commence pas après celle de la demande (2026-01), refusée, la suivante (2026-02), permise ; pour une société au trimestriel, 2026-05, qui n'ouvre pas un trimestre, refusée, 2026-04 permise ; une période déjà copiée, refusée ; mars noté le 18/04 avec sa ligne 27 tapée avec les 300 € (1 300 €), la décision notée le 20/04 avec la période mars : jusqu'au 20/04, la liquidation de mars attend (« À faire » : une décision de remboursement à noter ; ni écriture ni alerte d'écart) ; la décision notée, la ligne 22 de mars porte les 300 € (1 000 € + 300 €), sans écart, et son écriture se génère, une seule fois ; avril ne les porte pas, sa ligne 22 étant la ligne 27 de mars (1 300 €) ; la même décision notée le 16/03 avec la période mars, pas encore déclarée : la TVA de mars porte les 300 € sur sa ligne 22, et la note de mars du 18/04, sa ligne 27 tapée avec eux, se liquide sans écart ; mars noté le 18/04 sans les 300 € et liquidé, puis la décision : mars refusée (module 11), avril permise, qui les porte ; l'écran propose d'office la première période pas encore déclarée après la demande (avril quand février et mars sont notés) ; mai ne les porte jamais : une seule fois ; l'écriture de la décision, datée du 15/03 (`44567` débit 300,00, `44583` crédit), la même quelle que soit la période choisie ; une demande de 500 € sous le seuil de 760 €, refusée en entier en la forme : ses 500 € reviennent de même sur la période choisie ; la part refusée au fond (100,00 €) ne revient sur aucune ligne 22 ; isolation : une copie de mars dans une autre société ne refuse pas mars, une note de mars dans une autre société ne fait pas de mars une période notée, et la décision d'une demande d'une autre société est introuvable ; avec un cabinet lié, la ligne 22 de la CA3 que prépare le cabinet et la préparation qui revient à reprendre, au module 17 ; concurrence : deux décisions de la même demande lancées ensemble, une seule passe ;
  - avoir d'un fournisseur sur une charge validée (règles G) : il se dépose et se valide comme une charge, rattaché à elle, sans la modifier ; sa TVA déductible se réduit dans la proportion de la charge ; refusé sur une charge non validée ou au-delà de ce qui reste de la charge ; il compte au mois de sa note, ou au mois en cours s'il est déclaré ;
  - société suspendue (règles G) : aucune charge ne se dépose, ne se valide ni ne se corrige, et aucune CA3 ne se note ; refusés en base par `charges_societe_active`, pour une société suspendue, résiliée, révoquée et close tour à tour : l'ajout d'une charge, la validation et le renvoi d'une charge déposée avant la suspension, une correction et un avoir d'un fournisseur, par le propriétaire, l'expert-comptable déclaré et un compte du cabinet lié ; après la levée de la suspension, permis ; un établissement fermé ou cédé d'une société active reçoit encore ses charges ;
  - LP-32 ne rend que des noms de fournisseurs non archivés ;
  - un vendeur sans la case des notes de frais est refusé ; avec, il ne voit que les siennes ;
  - un administrateur d'une sélection n'ouvre ni les finances ni la TVA de la société.
- Navigateur :
  - chaque geste des charges, de la TVA, du crédit, de la banque ;
  - noter une décision sur un remboursement (correction 4d du plan comptable) : la période du report proposée d'office, la première pas encore déclarée, son choix et son refus ; l'« À faire » d'une liquidation qui attend, avec ce qui lui manque ;
  - « Voir les chiffres » et le choix d'un mois : zéro appel.

**`cahier/6`** : les règles des 12 tables.

**`cahier/5`** : L34 et L35 citent les familles, `prorata_deduction` et `regularisations_prorata` ; L57 reprend la banque de la société.

---

### Module 11 · Tableaux de bord, graphiques, téléchargements par période, comptabilité de la société

**Phase de `cahier/5`** : 3.5 (L28, téléchargement des documents par période ; L29, tableau de bord de l'établissement) et 3.6 (L36, accueil de la société et rapports exportables ; L37, comptabilité de la société et son export comptable, LP-18) ; le relecteur TVA et caisse relit les écritures de la société.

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

**`cahier/5`** : L28 et L29 ; L36 et L37 avec la seconde partie.

#### Module 11, seconde partie · Comptabilité de la société (étape 5) et rapports exportables (étape 6)

Ajoutée le 09/12/2026 et corrigée le même jour après la revue et les réponses de l'éditeur. C'est le module de l'étape 5 de la feuille de route : les journaux, les écritures générées depuis chaque document, le plan de comptes, la banque rapprochée, la comptabilité générale de la société, son FEC, ses comptes annuels et sa liasse, le signalement T28.2 et les rapports exportables.

**Décision de l'éditeur du 09/12/2026 (réponse à CO4, « Toute la comptabilité »)** : PILIQI tient toute la comptabilité générale de chaque société, y compris d'une société sans cabinet lié : écritures saisies, à-nouveaux, immobilisations et amortissements, charges et produits constatés d'avance, provisions, stocks de clôture, rapprochement bancaire, clôture et réouverture de l'exercice, comptes annuels, liasse fiscale, FEC conforme et son contrôle. Cette partie conçoit la comptabilité de la société ; elle reprend, sans les récrire, les gestes, les calculs et les écrans que les modules 16 et 17 conçoivent pour la production d'un cabinet, sur des tables de la société (partie 11 de `cahier/2`), parce que les tables de la partie 13 appartiennent à la société du cabinet.

Elle garde le numéro 11 : l'étape 0 de 2.0 range déjà l'étape 5 de la société avec les modules 10, 11, 16 et 17 ; L36 et L37 sont déjà les lots de ce module (`cahier/5`, `registre_cahier7.py`) ; un numéro à part renumérote les modules 12 à 26, leurs fichiers de `cahier/7` et l'état des lieux des tests existants, sans rien ajouter à la couverture. Elle se fait après la première partie, avec son propre agent (Opus 5.5, `xhigh` : argent et TVA, partie 3), sa propre étude et ses propres tests.

**Phase de `cahier/5`** :
- 3.6 : L36 (rapports exportables) ; L37 (écritures générées des documents des établissements et des charges, journaux, grand livre et balance calculés, export au format du FEC, LP-18) ;
- 3.9, chaque lot du cabinet codant aussi sa part de la société, sur le même code : L53 (`exercices_comptables`), L55 (`ecritures_societe`, `lignes_ecriture_societe` : écritures saisies, période figée), L57 (`affectations_operations_bancaires` : rapprochement, journal de banque, lettrage des fournisseurs, remises, recettes sans document), L58 (`lettrages_societe`, `lignes_lettrage_societe`), L59 (éditions), L60 (écriture de liquidation de la CA3), L61 (`immobilisations_societe`), L62 (`travaux_inventaire_societe` : travaux et écritures d'inventaire), L64 (clôture en six étapes, réouverture, à-nouveaux), L65 (`fec_societe`, FEC de la société), L66 et L67 (`etats_annuels_societe` : liasse fiscale, comptes annuels) ;
- le relecteur TVA et caisse relit tout.

**Étape 0 · Étude de complétude** (`nouveau-piliqi.md`, décision du 09/12/2026 et sa liste pour la comptabilité ; 2.0, point 0). L'agent écrit `en-cours/etude-module-11.md` avant le code, sur la liste de `nouveau-piliqi.md`, d'après les lois en vigueur (Légifrance, BOFiP, normes de l'ANC) et les besoins d'une entreprise et de son expert-comptable. Ce plan en donne le départ ; un manque que l'étude trouve en plus s'ajoute de même, et l'image de chaque écran nouveau passe à l'éditeur.

| Besoin | Ce qui le porte aujourd'hui | Ce que cette partie ajoute |
| --- | --- | --- |
| Plan de comptes | Rien côté société ; `pcg_comptes` (partie 16, L54). | La correspondance fixe de PILIQI (ci-dessous), les subdivisions propres à PILIQI, chacune avec son compte parent du PCG et son intitulé, un compte auxiliaire par tiers ; les écritures saisies prennent un compte de `pcg_comptes` ou une de ces subdivisions ; la personnalisation attend QE8. |
| Journaux | Rien. | Par établissement : ventes, achats, caisse par mode ; pour la société : charges, banque par compte, liquidation de la TVA, opérations diverses, inventaire, à-nouveaux. |
| Écritures générées de chaque document | Rien. | Une écriture par document et par événement, calculée depuis les montants enregistrés (D20), pour chaque sorte de l'inventaire ci-dessous, avec son cas de référence ; les modules 12, 19 et 23 y ajoutent les leurs, écrits chez eux. |
| Écritures saisies | Le module 16 les conçoit pour le dossier d'un cabinet (`ecritures`, `ecriture.saisir`, `ecriture.valider`, `ecriture.extourner`). | Les mêmes gestes sur `ecritures_societe` et `lignes_ecriture_societe` : brouillard, validation qui numérote, extourne, jamais de modification d'une écriture validée (PCG, art. 1031-3). |
| Pièces justificatives | Les documents et leurs PDF (modules 6 et 7), les pièces des fournisseurs (`pieces_fournisseur`) et des charges ; le module 20 ajoute les pièces jointes. | Chaque écriture porte la référence et la date de sa pièce (`PieceRef`, `PieceDate`, PCG art. 1032-1) et s'ouvre sur son document ; une écriture saisie porte sa pièce déposée. |
| Lettrage | Les allocations des paiements et des avoirs (module 6). | Lettrage calculé des clients par facture ; lettrage des fournisseurs par l'affectation des opérations bancaires (L57) ; lettrage manuel des écritures saisies (`lettrages_societe`, L58), comme le module 16. |
| Rapprochement bancaire | `operations_bancaires` (partie 11), sans aucun lien avec les documents. | `affectations_operations_bancaires` (L57) : chaque opération, en une ou plusieurs parts, va à un document ou à un compte ; le journal de banque en naît ; une opération non affectée se montre à part, hors du FEC, et bloque la clôture. |
| Grand livre, balance | Rien ; le module 16 conçoit les éditions du dossier. | « Grand livre » et « Balance », calculés, dans « Journaux et écritures » (L37), complétés des écritures saisies (L59). |
| Immobilisations et amortissements | Les charges de nature immobilisation (module 10) ; le module 17 conçoit `immobilisation.ajouter` et `amortissement.calculer` pour le dossier. | `immobilisations_societe` (L61), née d'une ligne de charge d'immobilisation ou saisie ; plan d'amortissement calculé ; la dotation, écriture d'inventaire enregistrée à la clôture. |
| Charges et produits constatés d'avance, factures non parvenues et à établir, charges à payer et produits à recevoir, provisions et dépréciations, impôt | Les charges validées (module 10) ; les factures émises et leur reste dû ; les fiches fournisseurs et clients. Aucune table ne les tenait. | `travaux_inventaire_societe` (L62) : un travail par objet, avec sa pièce, ses comptes, son montant, sa suite d'un exercice à l'autre pour une provision ou une dépréciation ; sa validation écrit son écriture au journal `IN` ; « à extourner » pour les constatées d'avance, à payer, à recevoir, non parvenues, à établir et les reclassements. |
| Stocks de clôture | Le grand livre du stock et le coût moyen pondéré (module 5) ; les fiches de comptage (module 19). Aucune table ne gardait la valeur de clôture. | `travaux_inventaire_societe` (L62), type `stock` : la valeur de « Stock à une date » (S112) de chaque établissement au jour de clôture, figée à la validation, et l'écriture de variation des stocks de l'exercice ; la dépréciation d'un stock invendable, type `depreciation_stock`. |
| TVA | Module 10 (CA3, crédit, prorata) ; la TVA exigible de chaque événement de la répartition des encaissements, calculée une fois et gardée. | Un compte par territoire et par taux ; la TVA d'une prestation dont l'exigibilité suit l'encaissement attend en `44585` ; l'écriture de liquidation de chaque CA3 déposée ou notée (L60) ; aucune TVA recalculée. |
| Clôture et réouverture de l'exercice | La clôture de caisse de l'exercice (`clotures_periodes`) ; le module 17 conçoit la clôture du dossier en six étapes (AM-7). | `exercices_comptables` : la même clôture en six étapes (L64), puis les à-nouveaux de l'exercice suivant, générés et validés ; périodes mensuelles figées d'elles-mêmes (PCG art. 1031-4). |
| Comptes annuels et liasse fiscale | Le module 17 conçoit la liasse, la plaquette et le dépôt pour un client lié ; `formulaires_fiscaux`, `cases_formulaires`, `correspondances_liasse` (partie 16). | `etats_annuels_societe` (L66, L67) : bilan, compte de résultat et annexe ; liasse fiscale remplie depuis la balance par `correspondances_liasse`, figée, transmise par le canal EDI-TDFC du module 17. |
| FEC conforme et son contrôle | Le format, `cahier/1` § 17. | `base/calculs/fec.js` (L37), le FEC de la société avec son nom légal quand PILIQI tient sa comptabilité (L65), son descriptif, son contrôle, son archive à la clôture (`fec_societe`). |
| Piste d'audit fiable | Les factures figées, la caisse sécurisée chaînée, le journal d'audit. | Le chemin dans les deux sens : de l'écriture au document, du document à ses encaissements et à l'opération bancaire affectée ; chaque validation, chaque affectation, chaque clôture et chaque export au journal d'audit. |
| Conservation | 10 ans, sans purge (`caisse-et-clotures.md`). | Les écritures générées se recalculent depuis des documents gardés 10 ans (C. com. L. 123-22) ; les écritures saisies, les FEC archivés et les états annuels se gardent 10 ans, jamais effacés. |

**Qui tient la comptabilité, qui produit le FEC** (décisions de l'éditeur du 09/12/2026, `comptabilite.md`) : chaque exercice de la société a une tenue, une seule, gardée sur sa ligne de `exercices_comptables`, que le propriétaire seul choisit, depuis l'espace de sa société (page « Tenue de la comptabilité ») ; chaque exercice n'a qu'un FEC (BOI-CF-IOR-60-40-20, § 40 : « un seul et unique livre-journal informatisé par exercice »).
- « Tenue dans PILIQI » (`piliqi`, par défaut) : la comptabilité générale est celle de la société dans PILIQI ; le propriétaire et l'expert-comptable déclaré saisissent, valident, clôturent et produisent le FEC, avec son nom légal ; aucun autre compte.
- « Tenue par mon cabinet » (`cabinet_lie`) :
  - accès exigés : le lien actif de la société avec un cabinet vérifié et actif ouvre tous les établissements, présents et futurs (`liens_cabinet.tous_les_etablissements` ; une sélection de tous les établissements d'aujourd'hui ne suffit pas), les sept cases des factures, des paiements, des avoirs, des clôtures de caisse, des factures d'achat, des avoirs fournisseur et des charges (`autorisations_cabinet`), et le partage « banque en lecture seule » (`partages_dossier`) ; sinon le choix est refusé, dans le geste `exercice_comptable.tenue`, avant toute écriture, par le message « La tenue par votre cabinet demande que votre lien lui ouvre tous vos établissements, présents et futurs, les factures, les paiements, les avoirs, les clôtures de caisse, les factures d'achat, les avoirs fournisseur et les charges, et votre banque en lecture seule. », et en base par le déclencheur `exercices_comptables_cabinet_lie_avec_les_acces_exiges` ; le contrôle lit, en plus des tables du lien (données de la société cliente), le seul état de vérification et d'activité du cabinet lié, celui que la société voit dans « Mon cabinet » (LP-48), et aucune autre donnée d'une autre société (troisième contrôle, M2) ;
  - le dossier du cabinet (modules 16 et 17) bâtit ses écritures à partir des seules pièces que le lien lui ouvre : les pièces de « Ventes et achats » (LP-39), les charges (LP-30) et la banque partagée (LP-40), par la même correspondance de comptes (`base/calculs/ecritures.js`, module 16, `ecritures.reprendre_documents`) ; il ne lit jamais les écritures de la société (ni `ecritures_societe`, ni les écritures générées que la société calcule), et aucun geste du cabinet n'écrit dans une table de la comptabilité de la société (partie 11 de `cahier/2`) ; le cabinet saisit et valide toujours les charges de la société sous leur case (module 14) ;
  - le cabinet apprend quels exercices le client lui confie (leurs dates et leur tenue, rien d'autre de `exercices_comptables`) comme une autorisation que le client lui accorde, par LP-37 (phrase de la règle complétée par le coordinateur le 09/12/2026, « dont les dates et la tenue de chaque exercice qu'il lui confie », sans entrée nouvelle) ;
  - la société ne saisit ni ne clôture rien de cet exercice ; son export ne rend que les écritures de gestion, sans le nom légal ;
  - FEC : celui du dossier (module 17) ; le cabinet le remet au client dans la transaction de la sixième étape de la clôture de son dossier, où il se copie dans la société (`documents_remis`, nature `fec`, `periode` aux dates de l'exercice, un seul par exercice) ; le propriétaire ou l'expert-comptable déclaré le télécharge depuis l'export de la société, et chaque téléchargement s'inscrit au journal d'audit de la société ; la société n'en produit aucun pour cet exercice, et l'exercice compte comme clos pour l'ordre des clôtures (`exercices_comptables_cloture_dans_l_ordre`) ;
  - stock et chiffres (décision de l'éditeur du 09/12/2026, `cabinets.md`) : le dossier lit, sans case, le stock de chaque établissement que le lien ouvre, quantités et valeur à toute date, et les chiffres du client par mois et par année (ventes, achats, charges, TVA, stock), par LP-39 ; il en tire la variation des stocks de clôture (« Stock à une date » au jour de clôture, au coût moyen pondéré, comme la société) et la TVA à reverser des fiches de stock (chiffres de la TVA du mois) ; le cabinet ne compte ni ne change jamais le stock ; aucun état à déposer par le propriétaire ;
  - opérations sans pièce propre : l'étude du module 16 vérifie, ligne par ligne de l'inventaire ci-dessous, quelle pièce, quel champ de pièce ou quel chiffre porte chaque écriture (le visa d'une détaxe sur son ticket, la somme due au déposant sur la ligne de la vente en dépôt, les dépôts de garantie reçus, rendus et gardés et le remboursement au voyageur dans la clôture de caisse) ; une ligne qu'aucune case, aucun champ ni aucun chiffre ne porte s'écrit dans le compte rendu du module comme question à l'éditeur (`nouveau-piliqi.md`), sans lecture nouvelle ;
  - reprise par la société : si le lien prend fin avant la remise du FEC de l'exercice, ou si le propriétaire retire l'un des accès exigés, la société reprend tout l'exercice dans PILIQI (« Reprise d'un exercice tenu par le cabinet », ci-dessous).
- « Tenue hors de PILIQI par mon expert-comptable » (`hors_piliqi`) : un expert-comptable tient la comptabilité dans son propre logiciel ; PILIQI ne produit aucun FEC de cet exercice, ne saisit ni ne clôture rien, et exporte ses écritures de gestion au format du FEC, sans le nom légal, pour cet expert-comptable.
- Choix et passages (`exercice_comptable.tenue`, propriétaire seul, son nom figé ; `tenue_choisie_par` est toujours le propriétaire, ce que garantissent la clé `(societe_id, tenue_choisie_par) → users (societe_id, id)` et le déclencheur `exercices_comptables_compte_qui_tient_la_comptabilite`) :
  - de `piliqi` vers une autre tenue : tant que l'exercice n'a aucune écriture enregistrée validée autre que ses à-nouveaux et leurs extournes (« Ouverture d'un exercice »), ni aucune étape de clôture (`exercices_comptables_tenue_avant_la_premiere_saisie`) ; seule exception, vers `cabinet_lie`, l'exercice en cours copié au rattachement de ce lien (LP-66, module 16), tant qu'aucune écriture enregistrée n'y a été validée après le rattachement : le dossier le continue depuis la copie ; les à-nouveaux ne comptent pas, sans quoi aucun exercice qui suit un exercice tenu dans PILIQI ne passerait au cabinet ; le dossier reçoit alors ses à-nouveaux du FEC de l'exercice précédent, que le propriétaire dépose (`pieces_deposees`) et que le cabinet importe (`import.ecritures`, module 16), ou de la copie au rattachement (ci-dessous) ;
  - de `hors_piliqi` vers `piliqi` ou `cabinet_lie` : tant que l'exercice est ouvert ; en `piliqi`, ses à-nouveaux et leurs extournes s'écrivent comme le dit « Ouverture d'un exercice » (ci-dessous) ;
  - de `cabinet_lie` : seulement par la reprise, jamais une fois le FEC remis ;
  - un exercice clos, ou en `cabinet_lie` avec son FEC remis, ne change plus de tenue.
- Reprise d'un exercice tenu par le cabinet (décision du 09/12/2026) ; elle remplace les à-nouveaux de reprise et le second fichier de la première version :
  - quand : le lien prend fin avant la remise du FEC de l'exercice, ou le propriétaire retire un accès exigé, après la confirmation « Cet exercice est tenu par votre cabinet : retirer cet accès vous fait reprendre tout l'exercice dans PILIQI, où vous saisirez vous-même ce que le cabinet y avait fait. » ; tous les exercices de ce lien sans FEC remis sont repris ensemble ;
  - qui l'écrit : toujours un geste de la société, jamais du cabinet : `lien.terminer` du propriétaire de la société, et `lien.cases`, `lien.etablissements`, `partage.retirer` quand ils retirent un accès exigé, font la reprise d'abord, puis le retrait, dans la même transaction (les déclencheurs `autorisations_cabinet_case_d_un_exercice_tenu_par_le_cabinet`, `liens_cabinet_tous_les_etablissements_d_un_exercice_tenu_par_le_cabinet` et `partages_dossier_banque_d_un_exercice_tenu_par_le_cabinet` refusent l'ordre contraire) ; quand le lien prend fin du côté du cabinet (son `lien.terminer`, sa révocation ou sa radiation, LP-57), l'exercice devient « à reprendre », état calculé depuis `liens_cabinet.termine_le`, ligne de la société : la saisie reste fermée, l'« À faire » du propriétaire et « Tenue de la comptabilité » le disent, et le propriétaire fait la reprise (`exercice_comptable.reprendre`) ;
  - ce qu'elle écrit : `tenue` = `piliqi`, `lien_id` gardé, `reprise_le`, `reprise_motif` (`lien_termine` ou `acces_retire`), `tenue_choisie_par` = le propriétaire ; au journal d'audit de la société ;
  - écritures générées : celles de tout l'exercice, calculées depuis les documents de la société (D20), comme pour un exercice toujours tenu dans PILIQI ; la reprise n'en écrit aucune ;
  - numéros et figement : les mois se figent d'eux-mêmes à la fin du mois suivant, comme toujours ; les écritures générées d'un mois déjà figé ont leurs numéros définitifs, les mêmes que si l'exercice avait toujours été tenu dans PILIQI ; ce que la société saisit pour un mois figé (opération diverse, affectation d'une opération bancaire) s'inscrit au premier jour de la première période non figée, avec « survenu le … » (règle de la période figée ci-dessous) ; aucune exception du déclencheur `ecritures_societe_periode_non_figee` propre à la reprise : les écritures d'inventaire du dernier jour, les à-nouveaux du premier jour et les extournes du premier jour, celles de la clôture précédente comme l'extourne d'ouverture (« Ouverture d'un exercice », ci-dessous), y passent déjà ;
  - à-nouveaux de l'exercice repris : exercice précédent clos dans PILIQI, ses à-nouveaux générés ; tenu par le cabinet et clos, son FEC remis, dont PILIQI lit les soldes des comptes de bilan (classes 1 à 5, résultat en `120` ou `129`) et que le propriétaire valide en à-nouveaux (`AN`, datés du premier jour) ; tenu hors de PILIQI, saisis par le propriétaire depuis la balance de son expert-comptable ; avec, dans chaque cas, leurs extournes (« Ouverture d'un exercice », ci-dessous) ;
  - déclarations de TVA : les CA3 que le cabinet a télétransmises pendant la tenue sont celles de la société : PILIQI les a copiées dans `ca3_societe` à chaque accusé de la DGFiP (`source` deposee_par_le_cabinet, module 17, LP-67), et leur écriture de liquidation se génère avec les écritures de l'exercice repris (inventaire ci-dessous) ; la copie reste à la société après la fin du lien ; après le retrait d'un accès exigé, le lien continuant, le cabinet lié télétransmet toujours la CA3, copiée de même à l'accusé, et la société ne la note pas (`ca3_societe_compte_qui_note`) ; une période sans CA3 déposée ou notée reste dans l'« À faire » et bloque la clôture ;
  - ce que la société saisit elle-même : l'affectation de ses opérations bancaires de l'exercice (L57), les opérations diverses, ses immobilisations et leurs dotations, les écritures d'inventaire, la clôture ; rien du dossier du cabinet ne se copie dans la société, aucune règle ne le permettant (le cabinet peut lui remettre ses travaux en livrables tant que le lien est actif) ;
  - ce que garde le cabinet : son dossier de l'exercice, en lecture, comme sa production (`cabinets.md` : à la fin du lien, il garde en lecture son dossier de révision et ses livrables) ; après la fin du lien, plus aucun accès aux pièces ni aux partages du client ; après un retrait d'accès, le lien continuant, il ne remet plus de FEC pour cet exercice (refus de `documents_remis` de nature `fec` pour un exercice repris).
- « Comptabilité déjà dans Piliqi » (EF-M01-15, redéfinie le 09/12/2026) : au rattachement d'une déclaration à son cabinet, la copie du travail de l'expert-comptable déclaré (LP-66, module 16) ; sinon, le dossier part des pièces que le lien ouvre (`ecritures.reprendre_documents`), avec les à-nouveaux du FEC de l'exercice précédent déposé par le propriétaire.

**Décision légale (`cahier/4`, CS1)** : PILIQI est le logiciel de gestion et de comptabilité de la société. Quand il tient sa comptabilité, son export de l'exercice est le FEC de la société (LPF, art. L. 47 A, I, et A. 47 A-1) : à-nouveaux en tête, écritures générées, saisies et d'inventaire, sans écriture de centralisation ni écriture de solde des comptes de gestion. Sinon, l'export est celui des écritures de gestion de PILIQI, au même format, sans le nom légal.

**Décision technique (D20, partie 5)** : les écritures générées ne s'enregistrent dans aucune table ; elles se calculent à chaque lecture et à chaque export depuis les montants enregistrés des documents, qui ne changent jamais (`prix-et-tva.md`, « Sommes enregistrées »). Les écritures saisies, d'inventaire et d'à-nouveaux s'enregistrent dans `ecritures_societe`, en ajout seul une fois validées.

**Journaux** (codes du FEC ; le code d'un journal d'établissement finit par le code de l'établissement, `VT-LYO`) :
- par établissement : ventes `VT` (factures, tickets, avoirs, factures d'acompte, imputation d'un bon d'avoir) ; achats `AC` (factures d'achat, avoirs fournisseur, factures nées du livre de police, sommes dues aux déposants, TVA à reverser des fiches de stock) ; caisse `CA`, un sous-journal par mode (`CA-ESP`, `CA-CB`, `CA-CHQ`, `CA-VIR`, `CA-TR`, `CA-DG` pour le mode « Dépôt de garantie », `CA-EL` pour le paiement en ligne) : encaissements, contre-passations, dépôts de garantie reçus, rendus et gardés, rachats payés, part en espèces des remises en banque ;
- pour la société : charges `CH` ; banque `BQ01`, `BQ02`… un par compte de `comptes_bancaires_societe` ; liquidation de la TVA `TV` ; opérations diverses `OD` ; inventaire `IN` ; à-nouveaux `AN`.

**Dates, ordre et numéros** (C1 de la revue ; `cahier/4`, CS1) :
- `EcritureDate` est la date de l'événement comptable (BOI-CF-IOR-60-40-20, § 120) : émission d'un document de vente, date de réception d'un encaissement (`recu_le`), confirmation ou contestation d'un paiement en ligne, date de la facture d'achat ou de la pièce d'une charge, date d'émission d'un avoir fournisseur, validation d'une fiche de stock, date de l'opération bancaire pour son affectation, dépôt d'une CA3 ; au calendrier de l'établissement, ou du siège pour la société ;
- `ValidDate` est le jour où l'écriture devient définitive : l'inscription du document, de l'événement ou de l'affectation, ou la validation d'une écriture saisie (§ 250) ;
- période figée : chaque mois comptable se fige de lui-même à la fin du mois suivant, au calendrier du siège, et l'exercice à sa clôture (PCG, art. 1031-4) ; un événement dont la date tombe dans une période figée s'inscrit au premier jour de la première période non figée, avec sa date de survenance dans `EcritureLib` (« survenu le 28/12/2026 ») et dans `PieceDate` (même article) ; une écriture saisie ne se date jamais dans une période figée ; les écritures d'inventaire (journal `IN`) se datent du dernier jour de l'exercice tant qu'il n'est pas clos : la période figée ne vise que les opérations de la période ;
- numéros (§ 40 : « numérotées chronologiquement de manière croissante, sans rupture ni inversion », l'exemple rangeant les numéros dans l'ordre des dates ; § 100 : numérotation propre à chaque journal, dite dans le descriptif) : dans chaque journal et chaque exercice, dans l'ordre de `EcritureDate`, puis de `ValidDate`, puis de l'`id` du document, de l'événement ou de l'écriture ; les écritures générées d'un mois reçoivent leurs numéros définitifs quand ce mois se fige, et aucun ne change ensuite, puisqu'aucune écriture n'entre plus dans un mois figé ; avant, leurs numéros sont provisoires, et l'export le dit ; une écriture enregistrée (`ecritures_societe` : `OD`, `IN`, `AN`) prend le numéro suivant de son journal à sa validation, qui refuse une date antérieure à celle de la dernière écriture validée de son journal ; une écriture enregistrée par un geste (sortie d'une immobilisation) qui tomberait avant prend cette dernière date, avec « survenu le … » ; les écritures d'inventaire sont datées du dernier jour de l'exercice, les à-nouveaux du premier ;
- conséquence : l'export d'un exercice dont toutes les périodes sont figées est identique octet pour octet à chaque fois ; tant qu'une période est ouverte, un événement en retard qui y tombe prend sa place dans l'ordre des dates, les numéros provisoires qui le suivent se décalent, et l'écran dit qu'un export déjà fait de cet exercice doit se refaire.

**Plan de comptes de la société** : plan comptable général du règlement ANC n° 2014-03, version consolidée au 1er janvier 2026 publiée par l'ANC ; une subdivision propre à PILIQI n'existe que si le PCG ne prévoit pas de compte qui convienne (PCG, art. 1131-1 : « Chaque compte à deux chiffres et plus peut être subdivisé en tant que de besoin ») ; aucune ne finit par 8 dans la classe 4 ni par 9 (art. 1131-3, II, et 1131-4, II). La correspondance s'écrit une fois dans `base/calculs/ecritures.js`, avec la liste de ses subdivisions (numéro, parent, intitulé), reprise dans le descriptif du FEC.
- Tiers :
  - `411` clients, un compte auxiliaire par fiche client, `C` et son uuid court, client comptoir compris ; `4117` retenues de garantie ; `4191` avances et acomptes reçus ;
  - `401` fournisseurs, un auxiliaire par fiche fournisseur (`F` et son uuid court) ; pour une charge, dont le fournisseur n'est qu'un nom, `FC` et les huit premiers chiffres hexadécimaux du SHA-256 de `fournisseur_cle`, `FC-DIVERS` sans fournisseur ; `404` pour une charge dont toutes les lignes sont des immobilisations ; un vendeur particulier du livre de police, `VP` et l'uuid court du rachat (un rachat, un vendeur, un paiement) ; un déposant, `DV` et l'uuid court de l'objet déposé (aucune table de contrat de dépôt : L44) ;
  - `4216` « Notes de frais à rembourser » (subdivision de `421`), un auxiliaire par compte qui dépose (`N` et son uuid court) ;
  - `165` dépôts et cautionnements reçus ; `4671` « Débours payés pour le compte des clients » (subdivision de `467`) ; `4471` « Taxe de séjour collectée pour la commune » (subdivision de `447`) ; `4711` « Opérations bancaires à classer » (subdivision de `471`) ;
  - `CompAuxLib` est le nom figé sur le document (client, fournisseur, vendeur, compte) : une anonymisation ou un changement de fiche ne change jamais l'export d'un exercice passé.
- Ventes : `707` marchandises ; `701` produits fabriqués ou préparés par l'entreprise ; `706` prestations de services, dont la ligne « Sur place » d'un établissement « Restauration » et l'hébergement ; une ligne sur la marge, en `707` pour son HT entier (prix de vente moins la TVA de la marge).
- TVA collectée, un compte par territoire et par taux, dans `44571` : `445711` métropole continentale (`4457111` 20 %, `4457112` 10 %, `4457113` 5,5 %, `4457114` 2,1 %), `445712` Corse (`4457121` 20 %, `4457122` 13 %, `4457123` 10 %, `4457124` 5,5 %, `4457125` 2,1 %, `4457126` 0,9 %), `445713` Guadeloupe, Martinique et La Réunion (`4457131` 8,5 %, `4457132` 2,1 %, `4457133` 1,75 %, `4457134` 1,05 %) ; un taux nouveau, à sa date d'effet, prend le rang suivant de son territoire.
- TVA d'une prestation en attente de son encaissement : `44585` « TVA collectée en attente d'encaissement » (subdivision de `4458`), avec les mêmes territoires et taux (`4458511`…) ; la facture et l'avoir y portent leur TVA, chaque événement de la répartition des encaissements en vire vers `44571…`, ou en ramène, exactement la variation de TVA exigible qu'il a gardée (`tva-exigible-et-regimes.md`, « Répartition des encaissements »). Le compte `44588`, que la première version proposait, finissait par 8, terminaison que l'article 1131-3, II, réserve dans la classe 4 aux charges à payer et produits à recevoir.
- TGCA de Saint-Martin : `44572` « TGCA collectée » (subdivision de `4457`) et `44582` « TGCA en attente d'encaissement » (subdivision de `4458`), la TGCA de toutes les parts étant exigible à l'encaissement.
- Autres comptes de TVA : `4452` TVA due intracommunautaire (ligne de charge autoliquidée que la CA3 porte en acquisition ou service intracommunautaire) ; `44573` « TVA due autoliquidée, hors intracommunautaire » (subdivision de `4457`) ; `44574` « TVA antérieurement déduite à reverser » (subdivision de `4457`, ligne de la CA3 de même nom) ; `44562` et `44566` TVA déductible ; `44551` TVA à décaisser ; `44567` crédit de TVA à reporter ; `44583` remboursement demandé ; `444` (impôts sur les bénéfices) et `447` (autres impôts, taxes et versements assimilés), avec `44551`, débités de la part d'un remboursement que le service des impôts impute sur leur dette ; `6352` « Taxe sur le chiffre d'affaires non récupérables » (PCG 2026, page 144), débité de la part d'un remboursement refusée au fond (correction 4b du plan comptable) ; `658` et `758`, comptes d'écart de la liquidation (`charges-et-tva.md` : « un compte d'écart paramétrable »), par défaut.
- Trésorerie : `530` caisse (art. 1131-2 : compte de même intitulé suivi d'un zéro), la caisse de chaque établissement se lisant par son code ; `5112` chèques à encaisser ; `5115` « Cartes bancaires à encaisser », `5116` « Virements et prélèvements à rapprocher », `5117` « Titres-restaurant et chèques-vacances à encaisser », `5118` « Paiements en ligne à encaisser » (subdivisions de `511`) ; `5121` et le rang du compte bancaire sur deux chiffres (`512101`), un compte par compte bancaire (art. 1215-51) ; `58` virements internes (art. 1215-58).
- Achats et stock : `607` achats de marchandises (et la TVA à reverser, qui rejoint leur coût ; les droits de douane d'une importation : PCG 2026, page 21, « droits de douane et autres taxes non récupérables » dans le coût d'acquisition) ; `608` frais accessoires incorporés aux achats (facture d'un transporteur ou d'un transitaire rattachée à une facture de marchandises, `factures_achat.nature_achat` frais_d_approche) ; `6097` rabais, remises et ristournes obtenus sur achats de marchandises ; `447` droits de douane dus ; `4673` « TVA étrangère à régulariser » (subdivision de `467`) ; `656` et `756` pertes et gains de change sur dettes commerciales ; les comptes de stock et leur variation, à la clôture : `31` et `6031` (matières premières), `32` et `6032` (autres approvisionnements), `33` et `7133` (en-cours de production de biens), `34` et `7134` (en-cours de production de services), `35` et `7135` (produits), `37` et `6037` (marchandises).
- Charges : le compte du type de la charge (`charges.type`, ou la nature du type de la société) : loyer `6132`, électricité, gaz, eau et carburant `6061`, téléphone et internet `626`, assurances `616`, honoraires `6226`, entretien et réparations `615`, fournitures `6064`, véhicule de tourisme et location de matériel `6135`, hébergement et repas en déplacement `6256` (« Missions » : le repas d'un salarié ou du dirigeant en mission, la note de frais du cas 16), réceptions `6257`, cadeaux `6234`, transport de personnes `6251`, frais bancaires `6278`, publicité `623`, transport de marchandises `6241`, sous-traitance `611`, formation `6228`, abonnements de logiciels `651`, autres `628` ; une ligne d'immobilisation, le compte de classe 2 de sa fiche d'immobilisation (`2183` matériel de bureau et informatique proposé) ; la TVA non déductible reste dans le compte de la charge.
- Écritures d'inventaire et de clôture : `6811` et `28…` (amortissements, même ventilation que la classe 2) ; `408` et `44586` (factures non parvenues), `418` et `44587` (factures à établir) ; `4098` et `44586` (avoirs à recevoir d'un fournisseur), `4198` et `44587` (avoirs à établir pour un client), avec `609…` ou le compte de la charge, et `709…` ; `486` et `487` (charges et produits constatés d'avance) ; `4282`, `4284` (avec `691` seulement), `4286`, `4382`, `4386`, `44811`, `44812`, `4681` « Charges à payer diverses » (subdivision de `468`) et `1688` (charges à payer), `2768`, `439`, `4482` et `4672` « Produits à recevoir divers » (subdivision de `467`) (produits à recevoir) ; `15…` avec `6815`/`7815`, `6865`/`7865` ou `6875`/`7875` (provisions), `39…` et `491…` avec `6817`/`7817` (dépréciations des stocks et des créances) ; `416` et `462` (reclassement d'une créance douteuse ou de cession) ; `31`/`6031`, `32`/`6032`, `33`/`7133`, `34`/`7134`, `35`/`7135` et `37`/`6037` (stocks et leur variation) ; `444` et `695` (impôt sur les bénéfices) ; `120` ou `129` (résultat) : ceux du PCG 2026, sauf `4672` et `4681`, subdivisions de PILIQI écrites avec leur parent ; la liste fermée de `travaux_inventaire_societe_comptes_de_son_type`, les mêmes dans le dossier du cabinet (`travaux_inventaire`) ; aucun de `4287`, `4387`, `4486`, `4487` et `4687`, absents du PCG 2026 (troisième contrôle, A1).

**Inventaire des écritures générées** (B2 de la revue) : chaque document et chaque événement que PILIQI enregistre, avec son écriture. Montants : ceux que le document ou l'événement a enregistrés, jamais recalculés ; « TVA exigible gardée » est la variation de TVA exigible que l'événement a gardée dans la répartition des encaissements.

| Document ou événement | Journal | Écriture | Cas de référence |
| --- | --- | --- | --- |
| Facture ou ticket, biens et lignes sur la marge | VT | `411` débit TTC (`4117` pour la retenue de garantie) ; `707`/`701` crédit HT ; une ligne marquée « Cession d'un bien d'investissement de la société » (`lignes_facture.cession_immobilisation`) en `757` crédit pour son HT (PCG, art. 1214-46) ; `44571…` crédit TVA de chaque taux | 1, 28 |
| Facture ou ticket, prestations (TVA à l'encaissement) | VT | `411` débit TTC ; `706` crédit HT ; `44585…` crédit TVA ; sous l'option pour les débits, `44571…` | 3 |
| Débours, taxe de séjour au réel, TGCA | VT | `4671`, `4471` crédit, hors chiffre d'affaires ; `44582` crédit pour la TGCA | 7, 8, 9 |
| Facture d'acompte ou reçu d'acompte (série « RAC ») | VT | `411` débit TTC ; `4191` crédit HT ; `44585…` crédit TVA | 6, 30 |
| Facture finale qui déduit un acompte | VT | son écriture ; puis `4191` débit HT de l'acompte, sa TVA débit au compte où la facture finale a mis sa TVA (`44585…` pour une prestation dont la TVA suit l'encaissement, `44571…` pour des biens ou sous l'option pour les débits), `411` crédit son TTC | 6, 6 bis |
| Avoir client (et bon d'avoir) | VT | l'inverse de la facture, pour ses montants ; aucune TVA exigible déplacée par l'avoir lui-même hors de ce que la répartition garde | 4, 5, 11 |
| Visa de détaxe noté (`territoires-et-ventes-hors-de-france.md`, « Détaxe ») | VT | à la date où le visa est noté : `44571…` débit de la TVA du ticket, au compte de son territoire et de son taux ; `411` du client du ticket (client comptoir) crédit, la TVA devenant une dette envers le voyageur (CS1) ; la base HT reste en `707`, la vente devenant une exportation exonérée que la CA3 de la période du visa porte à sa ligne | 29 |
| Remboursement de la TVA au voyageur (opération de caisse à part, `paiements-et-avoirs.md`) | CA-… | `411` du client débit ; compte du mode crédit (`530`, `5115`, `5116`…) | 29 |
| Imputation du crédit d'un client sur un autre document du même client | — | aucune écriture (même compte auxiliaire) ; lettrage | 5 |
| Bon d'avoir du client comptoir imputé sur la vente d'un autre client | VT | `411` comptoir débit ; `411` du client crédit | 11 |
| Encaissement d'un mode | CA-… | compte du mode débit (`530`, `5115`, `5112`, `5116`, `5117`, `5118`) ; `411` crédit (`4117` pour une retenue, `411` pour un acompte avant facture) ; `44585…` débit et `44571…` crédit de la TVA exigible gardée | 1, 3, 6, 10 |
| Contre-passation d'un encaissement | CA-… | l'inverse, TVA exigible gardée comprise | 12 |
| Ticket transformé en facture (`documents-de-vente.md`, « Transformer un ticket en facture ») | VT | l'avoir d'annulation : l'inverse du ticket, au `411` du client comptoir ; la facture : son écriture, au `411` de son client, les mêmes comptes de produit et de TVA ; l'imputation du crédit de l'avoir sur la facture : `411` comptoir débit, `411` du client crédit, jamais un encaissement ; la TVA exigible : les biens à la date du ticket, la part de services le jour du geste, par la répartition des encaissements, l'avoir et la facture s'annulant dans la même période ; aucun mouvement de stock | 43 |
| Utilisation d'un crédit resté au client | VT | `44571…` débit et `44585…` crédit pour le document d'origine ; l'inverse pour le document réglé, chacun pour sa TVA exigible gardée | 5 |
| Dépôt de garantie reçu, rendu | CA-… | mode débit, `165` crédit ; l'inverse | 13 |
| Part gardée qui règle une facture (mode « Dépôt de garantie ») | CA-DG | `165` débit ; `411` crédit ; TVA exigible gardée | 13 |
| Indemnité gardée (reçu d'indemnité) | CA-DG | `165` débit ; `758` crédit, hors du champ de la TVA | 13 |
| Paiement en ligne confirmé, contesté | CA-EL | `5118` débit, `411` crédit, pour la somme entière payée par le client ; l'inverse à la contestation ; TVA exigible gardée (module 23) ; les frais que retient le prestataire, une charge de la société, jamais déduits du paiement (`paiements-et-avoirs.md`), s'écrivent une seule fois : à l'affectation du versement du prestataire (`6278` débit), ou, quand sa facture de frais est saisie en charge (`6278` débit, `44566` débit, `401` crédit), à l'affectation par le lettrage de `401` de cette charge, jamais les deux (L57) | 14 |
| Facture d'achat | AC | `607` débit HT (`608` pour une facture de frais d'approche) ; `44566` débit TVA ; `401` crédit TTC ; acquisition intracommunautaire (`factures_achat.nature_achat`) : `607` débit HT, `401` crédit HT, et, datés du jour où la TVA devient exigible, `44566` débit et `4452` crédit de la TVA autoliquidée de chaque taux (`taux_factures_achat.tva_autoliquidee`), sans effet sur le coût ; sa TVA d'un autre État membre (`factures_achat.tva_etrangere`) : `4673` débit, `401` crédit ; importation : `607` débit HT, `401` crédit, puis, datés de la déclaration en douane, `607` débit et `447` crédit des droits, `44566` débit et `44573` crédit de la TVA d'importation ; au remboursement forfaitaire agricole et en activité exonérée, aucune TVA autoliquidée (`achats-et-stock.md`) ; en devise : les montants en euros convertis une fois à la validation, `Montantdevise` et `Idevise` sur la ligne `401` du FEC | 15, 44, 45, 46 |
| Avoir fournisseur | AC | `401` débit TTC ; `607` crédit HT de ses lignes de retour, `6097` des autres ; `44566` crédit TVA | 15 |
| Régularisation de la TVA étrangère notée (`factures_achat.tva_etrangere_regularisation`) | AC | facture rectificative reçue : `401` débit, `4673` crédit ; remboursement obtenu : aucune à la note, l'opération bancaire affectée créditant `4673` ; autre, avec son motif : `658` débit, `4673` crédit (proposition, CS1) | 44 |
| Rachat du livre de police ; son paiement ; vente d'un objet en dépôt et somme due au déposant ; son règlement | AC, CA-… | `607` débit, `401` crédit (auxiliaire `VP` du vendeur, `DV` du déposant) ; paiement : `401` débit, compte du mode crédit ; la vente suit la ligne « Facture ou ticket », TVA sur la marge (écrit au module 12) | 22, 23, 24 |
| Relevé de la marge globale d'une période (globalisation ; `tva-exigible-et-regimes.md` ; L44) | VT | `707` débit, `44571…` crédit de la TVA du relevé enregistré, les ventes sous globalisation portant leur prix entier en `707` ; aucune quand le relevé n'en porte pas (écrit au module 12, avec L44, qui conçoit le relevé) | 34 |
| Fiche de stock validée (TVA à reverser) | AC | `607` débit ; `44574` crédit, de la TVA réellement déduite (ST1) ; aucune pour une démarque inconnue, une destruction prouvée, un vol prouvé par une plainte (écrit au module 19) | 25 |
| Charge validée, sa correction | CH | compte de chaque ligne débit (HT et TVA non déductible) ; `44566` ou `44562` débit TVA déductible ; `401`/`404`/`4216` crédit TTC ; ligne autoliquidée : TVA due en `4452` ou `44573` crédit ; extourne : l'inverse ; avoir d'un fournisseur sur la charge (`charges.nature_correction` avoir_fournisseur, `charges-et-tva.md`) : `401` (ou le compte du fournisseur de la charge) débit TTC de la note, compte de chaque ligne crédit (HT et TVA non déductible), `44566` ou `44562` crédit de la TVA déductible, réduite dans la même proportion que celle de la charge (nature, prorata), au mois de la date de la note ou au mois en cours s'il est déjà déclaré | 16, 47 |
| CA3 déposée ou notée | TV | source : la ligne de `ca3_societe` que nulle autre ne remplace, la note de la société (module 10) ou la copie, à l'accusé de la DGFiP, de la CA3 que le cabinet lié a télétransmise (module 17, LP-67), datée de son dépôt (`depose_le`), validée à sa note ou à sa copie (`created_at`) ; dans un exercice que tient la société (tenue piliqi, exercice repris compris), jamais dans un exercice en tenue cabinet_lie non repris, dont le FEC remis par le cabinet porte la liquidation ; une ligne corrigée garde son écriture, et la correction génère à sa propre date (premier jour de la première période non figée, « survenu le … ») l'extourne de l'écriture de la ligne remplacée, puis la sienne, si bien qu'un mois figé ne change jamais, et une ligne qui en remplace une dont l'écriture attend encore n'a rien à extourner ; montants lus de `TvaDeLaPeriode` de la CA3, jamais des soldes des comptes : chaque `44571…` débit de la TVA collectée qu'elle déclare pour ce compte, retards compris (un encaissement daté d'une période déjà déclarée compte sur la CA3 qui le déclare) ; `44574` débit de la TVA à reverser ; `4452` et `44573` débit de la TVA autoliquidée ; `44562` et `44566` crédit de la TVA déductible ; `44567` crédit du crédit reporté (ligne 22) ; `44551` crédit de la TVA nette à payer, ou `44567` débit du crédit de la période (ligne 25, soit la ligne 26 plus la ligne 27 notées ou copiées), puis, quand un remboursement est demandé, `44583` débit et `44567` crédit de la ligne 26 (`ca3_societe.ligne_26` ; « Remboursement de taxes sur le chiffre d'affaires demandé », PCG 2026 ; Q1 du quatrième contrôle, tranchée par le coordinateur), si bien que `44567` garde la ligne 27 ; écart d'arrondi en `658` (débit) ou `758` (crédit), borné à 0,50 € par ligne arrondie de la CA3 plus l'excédent, sur la TVA enregistrée, de la taxe portée à la base × le taux (`charges-et-tva.md`) ; l'écriture se génère une seule fois, quand chaque période d'avant est déclarée ou notée et que sa ligne 22 s'accorde à la chaîne, décisions de remboursement comprises (une période d'avant ni déclarée ni notée fait attendre chaque période qui la suit, même quand une période déclarée après elle ancre de nouveau la chaîne du crédit) (correction 4d du plan comptable) : d'ici là, ni écriture ni alerte d'écart, seulement l'« À faire » du propriétaire qui dit ce qui manque (« La CA3 de mars 2026 est à noter : la liquidation d'avril l'attend. » ; « Une décision sur le remboursement demandé pour janvier 2026 est à noter : la liquidation de mars l'attend. »), et la clôture de l'exercice bloquée ; la ligne 22 ne se notant pas, l'écart de la liquidation la vérifie : un écart au-delà de la borne attend tant qu'une demande d'une période d'avant, non annulee, n'a pas de décision notée ; une fois générée, l'écriture ne se recalcule jamais, même quand une période d'avant est corrigée ensuite ; générée après le figement du mois de son dépôt, elle s'inscrit au premier jour de la première période non figée (« survenu le … ») ; une CA3 notée ou copiée dont l'écart dépasse la borne quand rien ne lui manque ne génère aucune écriture : alerte dans l'« À faire » du propriétaire, clôture de l'exercice bloquée (CS1) | 17, 17 bis, 17 ter, 17 quater, 17 quinquies |
| Remboursement de crédit de TVA demandé (ligne 26 d'une CA3, ou part de l'excédent d'une déclaration annuelle dont le remboursement est demandé) | TV | aucune écriture à part : l'écriture de liquidation de sa déclaration (lignes ci-dessus et ci-dessous) débite `44583` et crédite `44567` de sa ligne 26 notée ou copiée (Q1 du quatrième contrôle) ; le remboursement reçu solde `44583` par l'opération bancaire affectée (`512…` débit, `44583` crédit) ; sa décision a son écriture (ligne suivante) | 17 quinquies |
| Décision sur un remboursement de crédit de TVA demandé (correction 4b du plan comptable ; `charges-et-tva.md`, « Report du crédit de TVA ») | TV | source : `remboursements_credit_tva`, à la décision notée, datée de `decidee_le` ; part imputée sur une dette fiscale : le compte de la dette réglée (`compte_dette_imputee` : `444`, `44551` ou `447`) débit, `44583` crédit ; part refusée en la forme : `44567` débit, `44583` crédit, le montant revenant sur la ligne 22 de la période que dit la décision (`report_periode` ; correction 4d du plan comptable), que sa liquidation crédite à `44567`, l'écriture de la décision ne dépendant d'aucune CA3 ; part refusée au fond : `6352` « Taxe sur le chiffre d'affaires non récupérables » débit (PCG 2026, page 144), `44583` crédit ; part versée : aucune écriture à la décision, le virement reçu soldant `44583` par l'opération bancaire affectée (`512…` débit, `44583` crédit) ; une décision sans part imputée ni refusée n'a pas d'écriture ; une demande annulee garde l'écriture déjà générée de sa décision, rien d'enregistré ne se recalculant (correction 4d du plan comptable) | 17 sexies |
| Déclaration annuelle du régime simplifié agricole (CA12A), notée | TV | sa note de `ca3_societe` (formulaire ca12a, `acomptes_imputes`) ; comme la CA3, sur l'année, depuis `TvaDeLaPeriode` de chaque mois : `44571…`, `44574`, `4452`, `44573` débit ; `44562`, `44566` crédit ; `44581` crédit des acomptes imputés ; `44551` crédit du solde à payer, ou `44567` débit de l'excédent, puis `44583` débit et `44567` crédit de la part dont le remboursement est demandé (`ligne_26`) ; écart borné de même | 31 |
| Dernière CA12 (2026) ou dernière CA12E, notée (`tva-exigible-et-regimes.md`, « Fin du régime simplifié ») | TV | la même écriture, générée depuis sa note de `ca3_societe` (formulaire ca12 ou ca12e), sur l'année ou l'exercice qu'elle déclare, datée de son dépôt, au journal `TV` de l'exercice où elle est déposée ; les soldes de l'exercice précédent y viennent par les à-nouveaux ; aucune exception d'un déclencheur (CS1) | 32 |
| Régularisation du prorata définitif (`regularisations_prorata`, module 10) | CH | pour chaque ligne mixte, l'écart de TVA déductible : `44566` (`44562` pour une immobilisation) débit et le compte de la ligne crédit, ou l'inverse | 26 |
| TVA collectée sur un cadeau dont le cumul dépasse le seuil (`charges-et-tva.md`, « Cadeaux ») | CH | compte de la charge du cadeau (`6234`) débit ; `44571…` crédit, au taux du bien | 27 |
| Opération bancaire affectée (L57) | BQ… | `512…` débit (crédit pour une sortie) ; contrepartie selon l'affectation : remise d'un mode `511…`, remise d'espèces `58` (et `58` débit, `530` crédit dans `CA-ESP` de l'établissement), charge `401`/`404`/`4216`, facture d'achat ou avoir fournisseur `401`, CA3 ou déclaration annuelle `44551`, acompte du régime simplifié agricole `44581`, remboursement reçu `44583`, état de la TGCA `44572` pour sa TGCA enregistrée, l'écart d'arrondi à l'euro du paiement en `658` ou `758` (au plus 0,50 €), taxe de séjour `4471`, débours `4671`, frais et commissions `6278`, virement interne `58`, opération sans document `4711` ; le règlement d'une facture d'achat en devise qui la solde : `401` débit de son montant en euros, l'écart avec le montant de l'opération en `656` (perte, débit) ou `756` (gain, crédit) ; le remboursement d'une TVA étrangère obtenu `4673` | 18, 31, 33, 46 |
| Mouvement de stock (entrée, sortie, comptage, casse, cession) | — | aucun (inventaire intermittent du PCG) : le stock entre en comptabilité par l'écriture de variation des stocks de l'inventaire (`travaux_inventaire_societe`, type `stock`, L62) | 19 |
| Inventaire d'ouverture d'un établissement | — | aucune : le stock d'ouverture entre par les à-nouveaux (`37`) du premier exercice tenu dans PILIQI, générés, validés depuis le FEC remis de l'exercice précédent tenu par le cabinet, ou saisis depuis la balance d'un exercice tenu hors de PILIQI | 21 |
| Clôture de caisse (ticket Z), clôture d'une période | — | aucune : elle totalise des encaissements déjà écrits | — |
| Sortie d'une immobilisation (`immobilisation_societe.sortir`) | OD | écrite par le geste dans `ecritures_societe`, validée dans sa transaction : `6811` débit et `28…` crédit de la dotation jusqu'à la date de sortie ; `28…` débit des amortissements cumulés, `657` débit de la valeur nette comptable, `2…` crédit de la valeur brute ; le prix d'une cession se facture dans PILIQI, sur une ligne de facture marquée « Cession d'un bien d'investissement de la société » (`lignes_facture.cession_immobilisation`), que la sortie désigne (`immobilisations_societe.cession_ligne_facture_id`), le prix de cession étant le HT de cette ligne ; son écriture générée met le HT en `757` et la TVA en `44571…` ; la créance reste en `411` (CS1), où se lettrent ses encaissements, et celle encore due à la clôture se reclasse en `462` « Créances sur cessions d'immobilisations » par une écriture d'inventaire (PCG, art. 1214-46) | 28 |
| Travail d'inventaire validé (`inventaire_societe.valider`, `inventaire_societe.valider_stock`) | IN | écrite par le geste dans `ecritures_societe`, validée dans sa transaction, datée du dernier jour de l'exercice : l'écriture de son type (« Inventaire (L62) », ci-dessous) ; son extourne, à la dernière étape de la clôture, au premier jour de l'exercice suivant, sauf pour une écriture déjà extournée ; son annulation avant la clôture, une extourne du même jour ; l'annulation d'une ligne de stock annule toutes les lignes de stock de l'exercice et extourne leur écriture de variation (proposition de Q7, QE23, en attente de l'éditeur) | 20, 20 bis, 21, 35 à 41, 48 à 51 |
| Facture de l'éditeur | CH | une charge que la société saisit (type « abonnements de logiciels ») | 16 |

Cas de référence (famille `ecritures`, `cahier/5`, L37 et L57), en euros, chaque écriture équilibrée au centime, calculés en centimes entiers :
1. un ticket de 9,99 € à 20 % (marchandises), dont la TVA enregistrée est 1,67 € et le HT 8,32 € : `411` débit 9,99, `707` crédit 8,32, `4457111` crédit 1,67 ; son encaissement en espèces : `530` débit 9,99, `411` crédit 9,99 ;
2. sa remise en banque : `BQ01`, `512101` débit 9,99, `58` crédit 9,99 ; `CA-ESP`, `58` débit 9,99, `530` crédit 9,99 ;
3. une prestation de 1 200,00 € TTC à 20 % : `411` débit 1 200,00, `706` crédit 1 000,00, `4458511` crédit 200,00 ; un encaissement de 600,00 € par carte : `5115` débit 600,00, `411` crédit 600,00, `4458511` débit 100,00, `4457111` crédit 100,00 ; ou, à la place, trois encaissements de 100,01, 100,01 et 999,98 € en chèque font passer 16,67, 16,67 et 166,66 € de `4458511` à `4457111` : `4458511` soldé pour elle dans l'une et l'autre suite ;
4. un avoir de toute cette prestation encore impayée : `706` débit 1 000,00, `4458511` débit 200,00, `411` crédit 1 200,00 ; aucune TVA exigible ; `4458511` soldé pour elle ;
5. la même prestation payée 600,00 € (100,00 € passés en `4457111`), puis un avoir de 1 200,00 € : 600,00 € s'imputent sur ce qui restait dû et 600,00 € restent au client ; la TVA du crédit, 200,00 × 600 ÷ 1 200 = 100,00 €, reste exigible et l'avoir ne déplace rien ; `4458511` reste au débit de 100,00 € pour cette facture, la TVA du crédit resté au client ; ce crédit règle ensuite une prestation de 600,00 € (TVA 100,00 €) du même client : `4457111` débit 100,00 et `4458511` crédit 100,00 pour la première, `4458511` débit 100,00 et `4457111` crédit 100,00 pour la seconde ; `4458511` soldé pour les deux, `411` soldé, aucune écriture pour l'imputation ;
6. un devis de 1 000,00 € TTC à 20 % (biens) et un acompte de 300,00 € : facture d'acompte `411` débit 300,00, `4191` crédit 250,00, `4458511` crédit 50,00 ; son encaissement par virement `5116` débit 300,00, `411` crédit 300,00, `4458511` débit 50,00, `4457111` crédit 50,00 ; facture finale `411` débit 1 000,00, `707` crédit 833,33, `4457111` crédit 166,67, puis `4191` débit 250,00, `4457111` débit 50,00, `411` crédit 300,00 : reste dû 700,00 €, TVA exigible à la livraison 116,67 € ;
6 bis. le même devis pour une prestation (TVA à l'encaissement), acompte de 300,00 € : facture d'acompte `411` débit 300,00, `4191` crédit 250,00, `4458511` crédit 50,00 ; son encaissement par virement `5116` débit 300,00, `411` crédit 300,00, `4458511` débit 50,00, `4457111` crédit 50,00 ; facture finale `411` débit 1 000,00, `706` crédit 833,33, `4458511` crédit 166,67, puis `4191` débit 250,00, `4458511` débit 50,00, `411` crédit 300,00 ; les 700,00 € restants reçus par virement : `5116` débit 700,00, `411` crédit 700,00, `4458511` débit 116,67, `4457111` crédit 116,67 (166,67 − 50,00, la TVA de la facture moins sa part d'acompte) ; soldes : `4457111` créditeur de 166,67, `4458511`, `4191` et `411` à zéro ;
7. main-d'œuvre de 120,00 € TTC à 20 % et débours de 29,76 € : `411` débit 149,76, `706` crédit 100,00, `4458511` crédit 20,00, `4671` crédit 29,76 ; 100,00 € reçus en chèque : `5112` débit 100,00, `411` crédit 100,00, `4458511` débit 13,35, `4457111` crédit 13,35 ;
8. une nuitée de 100,00 € TTC à 10 % et 2,00 € de taxe de séjour au réel : `411` débit 102,00, `706` crédit 90,91, `4458512` crédit 9,09, `4471` crédit 2,00 ; payée par carte : `5115` débit 102,00, `411` crédit 102,00, `4458512` débit 9,09, `4457112` crédit 9,09 ;
9. Saint-Martin, 1 040,00 € à 4 % de TGCA : `411` débit 1 040,00, `706` crédit 1 000,00, `44582` crédit 40,00 ; 300,00 € reçus : `44582` débit 11,54, `44572` crédit 11,54 ; aucun compte de TVA ;
10. une retenue de garantie : travaux de 11 000,00 € TTC à 10 %, retenue 550,00 € : `411` débit 10 450,00, `4117` débit 550,00, `706` crédit 10 000,00, `4458512` crédit 1 000,00 ; 10 450,00 € reçus : `4458512` débit 950,00, `4457112` crédit 950,00 ; la retenue reçue : `5116` débit 550,00, `4117` crédit 550,00, `4458512` débit 50,00, `4457112` crédit 50,00 ;
11. un bon d'avoir de 30,00 € à 20 % au client comptoir : `707` débit 25,00, `4457111` débit 5,00, `411` comptoir crédit 30,00 ; imputé sur la vente d'un autre client : `411` comptoir débit 30,00, `411` du client crédit 30,00 ;
12. la contre-passation de l'encaissement par carte du cas 3 : `411` débit 600,00, `5115` crédit 600,00, `4457111` débit 100,00, `4458511` crédit 100,00 ;
13. un dépôt de garantie de 500,00 € reçu en chèque : `5112` débit, `165` crédit ; 120,00 € gardés pour un loyer de 120,00 € TTC à 20 % : `165` débit 120,00, `411` crédit 120,00, `4458511` débit 20,00, `4457111` crédit 20,00 ; 80,00 € gardés en indemnité : `165` débit 80,00, `758` crédit 80,00 ; 300,00 € rendus par virement : `165` débit 300,00, `5116` crédit 300,00 ;
14. un paiement en ligne de 240,00 € d'une prestation à 20 % : `5118` débit 240,00, `411` crédit 240,00, `4458511` débit 40,00, `4457111` crédit 40,00 ; sa contestation, l'inverse ; le versement du prestataire de 236,40 € : `512101` débit 236,40, `6278` débit 3,60, `5118` crédit 240,00 ;
15. une facture d'achat de 10 articles à 2,50 € HT à 20 % : `607` débit 25,00, `44566` débit 5,00, `401` crédit 30,00 ; un avoir pour 2 articles rendus : `401` débit 6,00, `607` crédit 5,00, `44566` crédit 1,00 ; un avoir de remise de 3,00 € HT : `401` débit 3,60, `6097` crédit 3,00, `44566` crédit 0,60 ; le même achat à un fournisseur en franchise : `607` débit 25,00, `401` crédit 25,00 ;
16. une électricité de 120,00 € TTC à 20 % : `6061` débit 100,00, `44566` débit 20,00, `401` crédit 120,00 ; mixte au prorata de 60 % : `6061` débit 108,00, `44566` débit 12,00 ; un ordinateur de 1 200,00 € TTC : `2183` débit 1 000,00, `44562` débit 200,00, `404` crédit 1 200,00 ; un service de 1 000,00 € HT d'un fournisseur de l'Union, autoliquidé : `6226` débit 1 000,00, `44566` débit 200,00, `4452` crédit 200,00, `401` crédit 1 000,00 ; une note de frais de repas de 24,20 € à 10 % : `6256` débit 22,00, `44566` débit 2,20, `4216` crédit 24,20 ;
17. une CA3 : `4457111` débit 1 234,56, `44574` débit 1,00, `44566` crédit 345,67, `44562` crédit 200,00, `44551` crédit 690,00 (TVA nette déclarée en euros), `658` débit 0,11 (arrondi, sous la borne de 2,00 € de ses quatre lignes arrondies) ;
17 bis. autoliquidation : TVA collectée 1 000,00, TVA déductible 300,00 dont 200,00 autoliquidés (le service du cas 16 : `4452` crédit 200,00) ; la CA3 déclare 1 200,00 de TVA due et 900,00 de TVA nette : `4457111` débit 1 000,00, `4452` débit 200,00, `44566` crédit 300,00, `44551` crédit 900,00, sans écart ; `4457111`, `4452` et `44566` soldés ;
17 ter. crédit reporté : la CA3 de M−1 (TVA collectée 200,00, déductible 500,00) finit sur un crédit de 300 € : `4457111` débit 200,00, `44567` débit 300,00, `44566` crédit 500,00 ; en M, TVA collectée 1 000,00, déductible 400,00, ligne 22 = 300 : `4457111` débit 1 000,00, `44566` crédit 400,00, `44567` crédit 300,00, `44551` crédit 300,00 ; `44567` soldé ;
17 quater. encaissement en retard : TVA collectée de février 1 000,00, CA3 de février déposée le 15/03 : `4457111` débit 1 000,00, `44551` crédit 1 000,00 ; un virement de 600,00 € reçu le 28/02 pour une prestation (TVA 100,00 €), saisi le 20/03 : `5116` débit 600,00, `411` crédit 600,00, `4458511` débit 100,00, `4457111` crédit 100,00, `EcritureDate` 28/02 (février n'est figé qu'au 31/03), `ValidDate` 20/03 ; en mars, TVA collectée 500,00 et ces 100,00, que la CA3 de mars déclare (`tva-exigible-et-regimes.md`) : `4457111` débit 600,00, `44551` crédit 600,00 ; `4457111` créditeur de 100,00 entre les deux CA3, soldé après celle de mars ; une CA3 notée de 900 € pour une TVA nette calculée de 1 000,00 € (écart de 100,00 €, au-delà de la borne) ne génère aucune écriture : alerte, clôture bloquée ;
17 quinquies. remboursement demandé (Q1 du quatrième contrôle) : TVA collectée 2 000,00, déductible 5 000,00, crédit de la période 3 000,00 (ligne 25), dont 1 000,00 € de remboursement demandé (ligne 26, au-dessus du minimum de 760 € d'une demande faite sur une CA3) et 2 000,00 € à reporter (ligne 27), notés : `4457111` débit 2 000,00, `44567` débit 3 000,00, `44566` crédit 5 000,00, `44583` débit 1 000,00, `44567` crédit 1 000,00, sans écart ; `44567` débiteur de 2 000,00, que la CA3 suivante reporte (ligne 22 = 2 000) et solde ; le remboursement reçu par virement : `512101` débit 1 000,00, `44583` crédit 1 000,00 ; `44583` soldé ; la même CA3 notée sans sa ligne 26 (ligne 27 de 2 000 €, ligne 26 à 0) : écart de 1 000,00 €, au-delà de la borne, aucune écriture, alerte, clôture bloquée ;
17 sexies. décision sur le remboursement du cas 17 quinquies (correction 4b du plan comptable) : 1 000,00 € demandés le 12/02 par la ligne 26 de la CA3 de janvier (période 2026-01), qui écrit la demande (correction 4c) ; décision notée, datée du 15/03 : 400,00 versés, 200,00 imputés sur la TVA à décaisser (`44551`), 300,00 refusés en la forme, 100,00 refusés au fond ; écriture du 15/03 : `44551` débit 200,00, `44567` débit 300,00, `6352` débit 100,00, `44583` crédit 600,00 ; le virement reçu le 22/03 : `512101` débit 400,00, `44583` crédit 400,00 ; `44583` soldé ; la décision, notée le 16/03, dit la période de son report, mars, pas encore déclarée (`report_periode` ; correction 4d du plan comptable) : la CA3 de février, notée le 15/03, ne porte pas les 300,00 ; mars les porte sur sa ligne 22 (la ligne 27 de février plus 300 €), et la liquidation de sa note du 18/04, sa ligne 27 tapée avec eux, crédite `44567` de toute sa ligne 22 ; la même décision notée le 20/04 avec la période mars, déjà notée le 18/04 avec sa ligne 27 tapée avec eux : jusqu'au 20/04, la liquidation de mars attend la décision, sans écriture ni alerte, puis se génère, la même ; avril ne les porte pas ; l'écriture du 15/03 est la même dans les deux cas ; les 100,00 refusés au fond ne reviennent jamais ;
18. une remise de cartes de 600,00 € créditée de 592,80 € : `512101` débit 592,80, `6278` débit 7,20, `5115` crédit 600,00 ; un virement de l'Assurance maladie de 1 234,56 € sans document : `512101` débit, `4711` crédit, que la société classe par une écriture saisie ;
19. une casse, un comptage ou une cession ne donnent aucune écriture ; le stock entre par l'écriture de clôture (cas 21) ;
20 et 21 : sous « Comptabilité générale de la société » ci-dessous ; 26. une électricité de 120,00 € TTC (TVA 20,00 €) déduite au prorata provisoire de 60 % (12,00 €), prorata définitif de 70 % (14,00 €) : `44566` débit 2,00, `6061` crédit 2,00 ; 27. un cadeau de 50,00 € HT à 20 % (60,00 € TTC, TVA déduite), puis un second de 24,00 € TTC au même bénéficiaire, qui porte le cumul à 84,00 € au-delà du seuil de 73,00 € : le premier reçoit une TVA collectée de 10,00 € : `6234` débit 10,00, `4457111` crédit 10,00 ; 28. l'ordinateur du cas 20 mis au rebut le 30/06 de la troisième année : dotation de l'année 166,67 €, cumul 666,67 €, valeur nette 333,33 € : `6811` débit 166,67, `28183` crédit 166,67, `28183` débit 666,67, `657` débit 333,33, `2183` crédit 1 000,00 ; le même ordinateur cédé le 30/06 au lieu d'être mis au rebut, 400,00 € HT à 20 % : la même écriture de sortie, et la facture `411` débit 480,00, `757` crédit 400,00, `4457111` crédit 80,00 ; 22 à 24 : écrits au module 12 (rachat, vente sur la marge, dépôt-vente) ; 25 : écrit au module 19 (TVA à reverser d'un manquant) ; le cas 14 est repris au module 23 avec le paiement en ligne ; 29. détaxe : un ticket de 1 200,00 € TTC à 20 % du 10/03 au client comptoir, payé par carte : `411` débit 1 200,00, `707` crédit 1 000,00, `4457111` crédit 200,00 ; `5115` débit 1 200,00, `411` crédit 1 200,00 ; la CA3 de mars le compte ; le visa noté le 20/04 : `4457111` débit 200,00, `411` crédit 200,00 ; en avril, 500,00 € de TVA d'autres ventes moins ces 200,00 € : la CA3 d'avril déclare 300,00 € et sa liquidation débite `4457111` de 300,00, qui revient à zéro ; le remboursement au voyageur en espèces : `411` débit 200,00, `530` crédit 200,00 ; `411` soldé pour ce ticket ; 30. un reçu d'acompte (série « RAC ») de 120,00 € TTC à 20 % remis à un particulier : `411` débit 120,00, `4191` crédit 100,00, `4458511` crédit 20,00 ; son encaissement en espèces : `530` débit 120,00, `411` crédit 120,00, `4458511` débit 20,00, `4457111` crédit 20,00 ; la facture finale le déduit comme au cas 6 ; 31. régime simplifié agricole : quatre acomptes de 1 200,00 € payés par virement, chacun affecté à `44581` : `44581` débit 1 200,00, `512101` crédit 1 200,00 ; la déclaration annuelle (CA12A) notée, TVA collectée de l'année 10 000,00, déductible 4 000,00, acomptes imputés 4 800,00 : `4457111` débit 10 000,00, `44566` crédit 4 000,00, `44581` crédit 4 800,00, `44551` crédit 1 200,00 ; `44581` soldé ; 32. la dernière CA12, celle de 2026, déposée le 04/05/2027 et notée : TVA collectée de 2026 6 000,00, déductible 2 500,00, acomptes de juillet et de décembre 2026 2 000,00 (`44581`, affectés comme au cas 31) : `4457111` débit 6 000,00, `44566` crédit 2 500,00, `44581` crédit 2 000,00, `44551` crédit 1 500,00, au journal `TV` de 2027 ; 33. l'état de la TGCA de la période du cas 9, 11,54 € enregistrés, payé 12 € : `44572` débit 11,54, `658` débit 0,46, `512101` crédit 12,00 ; `44572` soldé ; 34 : écrit au module 12 (relevé de la marge globale, L44) ; 43. ticket transformé en facture : le ticket du cas 1 (9,99 € à 20 %, TVA 1,67 €, HT 8,32 €, payé en espèces), transformé le lendemain pour un client : avoir d'annulation `707` débit 8,32, `4457111` débit 1,67, `411` comptoir crédit 9,99 ; facture `411` du client débit 9,99, `707` crédit 8,32, `4457111` crédit 1,67 ; imputation `411` comptoir débit 9,99, `411` du client crédit 9,99 ; `411` comptoir et `411` du client soldés, la TVA de la période inchangée (1,67 €), aucun mouvement de stock ; 44. acquisition intracommunautaire : 1 000,00 € HT de marchandises d'un fournisseur allemand, à 20 % : `607` débit 1 000,00, `401` crédit 1 000,00 ; `44566` débit 200,00, `4452` crédit 200,00 ; la CA3 du mois : `4452` débit 200,00, `44566` crédit 200,00 ; la même facture qui porte 190,00 € de TVA allemande : `607` débit 1 000,00, `4673` débit 190,00, `401` crédit 1 190,00 ; sa facture rectificative notée : `401` débit 190,00, `4673` crédit 190,00 ; 45. importation : 2 000,00 € HT de marchandises, droits de douane 100,00 €, TVA d'importation 420,00 € (20 % de 2 100,00) recopiés de la déclaration : `607` débit 2 000,00, `401` crédit 2 000,00 ; à la date de la déclaration, `607` débit 100,00, `447` crédit 100,00, `44566` débit 420,00, `44573` crédit 420,00 ; la CA3 de ce mois : `44573` débit 420,00, `44566` crédit 420,00 ; 46. une facture de 1 100,00 USD au taux de 0,90000000 € : 990,00 € (`607` débit 990,00, `401` crédit 990,00, `Montantdevise` 1100,00, `Idevise` USD) ; réglée par une sortie de banque de 1 000,00 € : `401` débit 990,00, `656` débit 10,00, `512101` crédit 1 000,00 ; réglée pour 985,00 € : `401` débit 990,00, `756` crédit 5,00, `512101` crédit 985,00 ; 47. avoir d'un fournisseur de 60,00 € TTC (50,00 € HT, 10,00 € de TVA) sur l'électricité du cas 16 déduite au prorata de 60 % (`6061` débit 108,00, `44566` débit 12,00, `401` crédit 120,00) : `401` débit 60,00, `6061` crédit 54,00, `44566` crédit 6,00 ; un second avoir de 70,00 € TTC sur la même charge est refusé (il rendrait plus que les 60,00 € qui restent).

**Comptabilité générale de la société** (tenue « PILIQI ») : les gestes, les calculs et les écrans des modules 16 et 17, sur les tables de la société ; seuls le propriétaire et l'expert-comptable déclaré les font, et la base refuse tout autre compte.
- Exercices (`exercices_comptables`, L53) : un par exercice de la société, ses dates tirées de la date de clôture de la société (`changements_fin_exercice`) ; sa tenue ; son étape de clôture.
- Écritures saisies (L55) : aucune écriture saisie ou d'inventaire ne mouvemente un compte de TVA de `4452` à `4458`, sauf `44586` et `44587` dans une écriture d'inventaire du journal `IN` (la TVA des factures non parvenues et à établir, extournée à l'ouverture, que la CA3 ne lit pas ; PCG, liste des comptes) (la TVA déclarée ne naît que des documents, des charges et des déclarations de TVA, dont les écritures sont générées ; seuls les à-nouveaux portent les soldes de ces comptes) ; `ecriture_societe.saisir` (brouillard), `ecriture_societe.valider` (équilibre au centime, comptes connus, période non figée, date au moins égale à celle de la dernière écriture validée de son journal, numéro suivant de son journal), `ecriture_societe.extourner` ; journaux `OD`, `IN` et `AN` ; aucune écriture validée ne change ni ne s'efface (PCG, art. 1031-3) ; un brouillard ne compte dans aucun état et n'entre pas dans le FEC.
- Lettrage (L58) : `lettrage_societe.faire` et `lettrage_societe.defaire` sur les lignes d'un même compte et d'un même auxiliaire, écritures générées comprises (désignées par leur document), à somme nulle.
- Immobilisations (L61) : `immobilisation_societe.ajouter` depuis une ligne de charge d'immobilisation, ou saisie avec sa pièce ; plan d'amortissement linéaire ou dégressif calculé par `amortissement.calculer` du module 17 ; `immobilisation_societe.sortir` (cession ou mise au rebut, avec sa date) ; une cession désigne la ligne de facture émise, marquée « Cession d'un bien d'investissement de la société » (`lignes_facture.cession_immobilisation`), qui facture son prix : son HT devient le prix de cession, la facture est du jour de la sortie, l'établissement de la facture devient celui du bien qui n'en avait pas, une ligne ne sert qu'à une sortie (`immobilisations_societe_cession_de_sa_ligne`) ; la ligne se marque sur le brouillon de la facture, sans produit ni service, en quantité 1, au régime normal de TVA (`lignes_facture_cession_d_une_immobilisation`) ; qui la marque : QE14 (partie 5 ; proposition : tout compte qui prépare la facture dans l'établissement) ; un avoir de cette ligne débite `757` ; la clôture est refusée tant qu'une ligne de cession émise dans l'exercice n'est désignée par aucune sortie.
- Inventaire (L62) : les dotations aux amortissements s'écrivent depuis le plan calculé de chaque immobilisation (L61) ; tout autre travail d'inventaire est une ligne de `travaux_inventaire_societe` (EF-M10-01 à EF-M10-09 et RG-M10-01 à RG-M10-03 appliqués à la société), dont la validation écrit et valide son écriture au journal `IN`, datée du dernier jour de l'exercice :
  - gestes, chacun avec son jeton : `inventaire_societe.saisir` (proposé, avec sa pièce ; il s'efface tant qu'il n'est pas validé) ; `inventaire_societe.valider` (l'écriture, dans la même transaction, avec le numéro suivant du journal `IN`) ; `inventaire_societe.valider_stock` (toutes les lignes de stock de l'exercice, sous verrou de l'exercice, une seule écriture de variation) ; `inventaire_societe.ecarter` (un travail que PILIQI propose) ; `inventaire_societe.annuler` (avant la clôture : son écriture extournée le même jour au journal `IN` ; pour une ligne de stock, toutes les lignes de stock validées de l'exercice s'annulent ensemble, leur écriture de variation extournée une fois, et PILIQI repropose les lignes : proposition de Q7, QE23, en attente de l'éditeur ; `travaux_inventaire_societe_valide_ni_change_ni_efface` refuse l'annulation d'une seule) ;
  - ce que PILIQI propose à l'étape d'inventaire de la clôture : une ligne de stock `37` pour chaque établissement qui a suivi un stock pendant l'exercice, fermé ou cédé compris, à la valeur de « Stock à une date » (S112) au dernier jour de l'exercice (zéro pour un établissement fermé ou cédé sans stock) ; les lignes `31` à `35` (matières, approvisionnements, en-cours, produits) ne se proposent pas : le compte qui tient la comptabilité les saisit avec leur état d'inventaire (proposition de Q5, QE21, en attente de l'éditeur) ; une société dont le compte `37` a un solde (venu d'à-nouveaux) sans qu'aucun de ses établissements ait suivi un stock pendant l'exercice n'a aucune ligne `37` proposée : le compte qui tient la comptabilité la saisit par `inventaire_societe.saisir`, sur l'établissement de la société qu'il choisit (clé composée vers `etablissements (societe_id, id)`), avec l'état du stock en pièce, à la valeur de cet état, zéro compris, puis la valide avec l'étape « stock » (D7 du quatrième contrôle) ; la suite de chaque provision et de chaque dépréciation validée de l'exercice précédent, au même montant, sauf celle dont le `montant` validé est zéro, qui n'a plus de suite (proposition de Q6, QE22, en attente de l'éditeur) ; le reclassement en `462` de chaque créance de cession d'immobilisation encore due ; il montre, pour une créance, le reste dû TTC de la facture à la date de clôture et sa base hors taxe (reste dû × hors-taxe ÷ TTC de la facture, arrondi une fois au centime) ;
  - l'écriture de chaque type, calculée par `base/calculs/inventaire.js`, la même fonction pour le dossier d'un cabinet (module 17) : facture non parvenue, compte de charge débit de `montant` (le hors-taxe plus la TVA non déductible : toute la TVA en franchise en base, au remboursement forfaitaire agricole ou en activité exonérée, la part hors du prorata de déduction sinon), `44586` débit de la TVA déductible (`montant_tva`), `408` crédit du TTC (auxiliaire du fournisseur, `F`, `FC` ou `FC-DIVERS` comme une charge) ; facture à établir, `418` débit du TTC (auxiliaire du client), compte de produit crédit du hors-taxe, `44587` crédit de la TVA (zéro en franchise en base, au remboursement forfaitaire agricole ou en activité exonérée) ; le régime est celui de la société en vigueur au dernier jour de l'exercice (`regimes_tva_societe`), et la base refuse un `montant_tva` non nul sous ces trois régimes, pour `44586` comme pour `44587` (`travaux_inventaire_societe_pieces_de_son_travail` ; D2 et Q3 du quatrième contrôle) ; avoir à recevoir d'un fournisseur, `4098` débit du TTC (auxiliaire du fournisseur), `609…` ou le compte de la charge crédit de `montant`, `44586` crédit de la TVA déductible ; avoir à établir pour un client, `709…` débit du hors-taxe, `44587` débit de la TVA, `4198` crédit du TTC (auxiliaire du client) ; charge constatée d'avance, `486` débit, compte de charge crédit, de la part de `montant` (hors taxe plus TVA non déductible) ; produit constaté d'avance, compte de produit débit, `487` crédit ; charge à payer, compte de charge débit, dette crédit ; produit à recevoir, créance débit, compte de produit crédit ; reclassement d'une créance, `416` ou `462` débit, `411` crédit du reste dû TTC (auxiliaire du client) ; provision ou dépréciation, `variation` positive : compte de dotation débit, compte de bilan crédit ; négative : compte de bilan débit, reprise `78…` de même suffixe crédit ; nulle : aucune écriture ; stock, une écriture pour l'exercice, pour chaque compte de stock (`31`, `32`, `33`, `34`, `35`, `37`) qui a un solde ou une ligne : son compte de variation (`6031`, `6032`, `7133`, `7134`, `7135`, `6037`) débit et le compte de stock crédit du solde avant elle, puis le compte de stock débit et son compte de variation crédit de la somme de ses lignes (proposition de Q5, QE21, en attente de l'éditeur) ; impôt sur les bénéfices, `695` débit, `444` crédit ;
  - part constatée d'avance : `base_prorata` × jours (ou mois entiers) de la période situés après le dernier jour de l'exercice ÷ jours (ou mois) de la période, arrondi une fois au centime (EF-M10-02) ; le choix des jours ou des mois : QE16 (partie 5 ; proposition : un choix de chaque travail, les mois par défaut quand la période commence un premier jour et finit un dernier jour de mois, les jours sinon) ;
  - « à extourner » : les factures non parvenues et à établir, les avoirs à recevoir et à établir, les charges et produits constatés d'avance, les charges à payer, les produits à recevoir et les reclassements (les encaissements générés créditant toujours `411`) ; jamais une provision, une dépréciation, un stock ni l'impôt, qui se reprennent ou varient par leur suite (RG-M10-02) ; les écritures « à extourner » validées qui n'ont pas encore d'extourne s'extournent d'elles-mêmes à la dernière étape de la clôture, après les à-nouveaux, au journal `IN` de l'exercice suivant, datées de son premier jour, même si ce mois est déjà figé ; celle d'un travail annulé, déjà extournée, ne l'est pas une seconde fois (`ecritures_societe_une_extourne`) ; un exercice suivant tenu par le cabinet ou hors de PILIQI ne reçoit dans la société ni ses à-nouveaux ni ces extournes (`ecritures_societe_de_la_tenue_piliqi`) ;
  - qui saisit, valide, écarte et annule : le propriétaire et l'expert-comptable déclaré (`travaux_inventaire_societe_compte_qui_tient_la_comptabilite`), proposition de QE15 (partie 5) ; aucun travail dans un exercice tenu par le cabinet ou hors de PILIQI : le dossier du cabinet a les siens (`travaux_inventaire`, module 17), son stock lu par LP-39 ;
  - une autre écriture d'inventaire (le reclassement d'un compte d'attente, une correction) se saisit au journal `IN` par `ecriture_societe.saisir`.
- Clôture (L64) : les six étapes de AM-7, comme au module 17 ; contrôles bloquants d'EF-M12-02 : aucun brouillard, toutes les périodes figées, journaux équilibrés, numéros sans trou, `4711` soldé (un reclassement de l'exercice après le figement de son mois passe par une écriture d'inventaire datée du dernier jour), toutes les opérations bancaires affectées, FEC contrôlé ; des à-nouveaux validés, sauf quand l'exercice précédent a été clos dans PILIQI ou que le propriétaire a déclaré le premier exercice d'une société sans comptabilité antérieure (`exercices_comptables.sans_comptabilite_anterieure`, troisième contrôle, A6) ; une ligne de stock validée pour chaque compte de stock qui a un solde (pour un `37` sans établissement qui a suivi un stock, la ligne saisie sur l'établissement choisi, ci-dessus), et une ligne `37` pour chaque établissement qui a suivi un stock pendant l'exercice, fermé ou cédé compris (A3) ; tous deux tenus aussi en base par `exercices_comptables_cloture_dans_l_ordre` ; pour une société qui déclare sa TVA, chaque période de TVA de l'exercice a sa CA3 déposée ou notée (`ca3_societe`, note ou copie), et chaque déclaration son écriture de liquidation, une liquidation qui attend ce dont elle dépend bloquant la clôture (correction 4d du plan comptable), celles d'une suspension levée comprises : chaque période finie avant la levée se déclare de nouveau dans PILIQI ou se note après la levée, une transmission rejetée ne comptant pas, si bien que l'exercice qui la couvre ne se clôture pas avant, même quand une période déclarée après elle ancre de nouveau la chaîne (correction 4c ; `charges-et-tva.md` ; correction 4b du plan comptable) ; aucune étape dans une société suspendue, résiliée, révoquée ou close, qui ne clôture plus d'exercice dans PILIQI, ce que la base refuse aussi (`exercices_comptables_cloture_dans_l_ordre`) ; puis l'exercice est clos, jamais rouvert, et les à-nouveaux du suivant (comptes de bilan, classes 1 à 5, résultat en `120` ou `129`) s'écrivent dans `AN`, premiers numéros de l'exercice (§ 100) ; le journal `IN` d'un exercice ne reçoit aucune écriture tant que l'exercice précédent, tenu dans PILIQI, n'est pas clos, si bien que les extournes de cette clôture y prennent les premiers numéros (`ecritures_societe_periode_non_figee`) ; l'affectation du résultat est une écriture saisie après la décision des associés.
- Ouverture d'un exercice (L64) : tout exercice tenu dans PILIQI s'ouvre par ses à-nouveaux et l'extourne des soldes de rattachement de l'exercice précédent, quel que soit le chemin qui l'y amène ; comptes de rattachement : `408`, `44586`, `418`, `44587`, `4098`, `4198`, `486`, `487`, `4282`, `4284`, `4286`, `4382`, `4386`, `44811`, `44812`, `4681`, `1688`, `2768`, `439`, `4482`, `4672`, `416` et `462`, ceux des travaux « à extourner » :
  - exercice précédent clos dans PILIQI : à-nouveaux générés et extournes de ses écritures « à extourner », à la dernière étape de sa clôture quand l'exercice est alors tenu dans PILIQI ; sinon dans la transaction du geste qui l'y fait entrer (`exercice_comptable.reprendre`, ou `exercice_comptable.tenue` de `hors_piliqi` vers `piliqi`), datés de son premier jour ;
  - à-nouveaux venus d'ailleurs (FEC remis de l'exercice précédent tenu par le cabinet, balance de l'expert-comptable d'un exercice tenu hors de PILIQI, ou premier exercice d'une société qui tenait déjà une comptabilité) : `a_nouveaux_societe.valider`, avec son jeton, valide ensemble l'écriture `AN` et l'« extourne d'ouverture » (origine `extourne_ouverture`, journal `IN`, datée du premier jour, une par exercice) ; depuis un FEC remis (chemin écrit par L67, qui crée `documents_remis` : troisième contrôle, A8), PILIQI propose l'inverse de chacune de ses écritures datées du dernier jour de l'exercice précédent qui mouvemente un compte de rattachement ; depuis une balance, le compte qui valide en saisit les lignes, avec leur compte de charge ou de produit, et PILIQI propose lui-même le solde de chaque compte que ses écritures générées mouvementent, à la maille où elles le mouvementent, calculé au premier jour depuis ses documents, ses déclarations de TVA notées ou copiées (`ca3_societe`), ses décisions sur un remboursement de crédit de TVA (`remboursements_credit_tva`, correction 4b du plan comptable) et ses affectations bancaires, comme si ces écritures avaient été tenues depuis l'arrivée de la société (D1 du quatrième contrôle, tranchée par le coordinateur) : en tiers, chaque client non soldé à son auxiliaire (`411`, `4117`), les acomptes non imputés (`4191`), les factures d'achat et les charges non payées à l'auxiliaire du fournisseur ou du compte (`401`, `404`, `4216`), les dépôts de garantie gardés (`165`), les débours et la taxe de séjour non reversés (`4671`, `4471`), la TVA étrangère à régulariser (`4673`) ; en TVA, la TVA collectée et la TVA en attente d'encaissement par territoire et par taux (`44571…`, `44585…`), la TGCA collectée et en attente (`44572`, `44582`), la TVA des périodes dont la déclaration n'est pas encore déposée (`4452`, `44573`, `44574`, `44562`, `44566`, lues de `TvaDeLaPeriode`), le crédit à reporter (`44567` : la ligne 27 de la dernière déclaration déposée avant le premier jour, ou le crédit de départ), la TVA nette déclarée et non payée (`44551`), les acomptes du régime simplifié agricole non imputés (`44581`), le remboursement demandé et pas encore soldé par sa décision ou par le virement reçu (`44583`) ; en trésorerie, la caisse (`530`), les chèques (`5112`), les cartes (`5115`), les virements et prélèvements (`5116`), les titres-restaurant et chèques-vacances (`5117`) et les paiements en ligne (`5118`) à encaisser, chacun par établissement, et les virements internes en cours (`58`) ; ne se rapprochent pas `512…`, dont le solde se rapproche du relevé de la banque (celui d'avant l'arrivée de la société n'est dans aucun document de PILIQI), `4711`, que la société classe par des écritures saisies et qui est soldé à la clôture, `447`, que PILIQI crédite à l'importation et que la société solde par une écriture saisie, `444`, que PILIQI débite de la part d'un remboursement imputée sur l'impôt sur les bénéfices et que les écritures de l'impôt, saisies ou d'inventaire, mouvementent (ajouté par la correction 4b du plan comptable), ni les comptes d'immobilisations (`2…`), que PILIQI débite à la validation d'une charge d'immobilisation et que seules des écritures enregistrées (sortie, dotation) mouvementent ensuite ; la validation est refusée tant qu'un de ces comptes diffère, au centime, du solde proposé ; une différence avec la balance se porte en `471` avec son motif, `4711` devant être soldé à la clôture (proposition du troisième contrôle, A7 ; pour les auxiliaires d'un dossier : Q8, QE24, en attente de l'éditeur) ; la validation est refusée tant qu'un compte de rattachement, à-nouveaux et extourne d'ouverture ensemble, ne revient pas à zéro (`ecritures_societe_equilibree_a_la_validation`) ;
  - ordre : le journal `IN` d'un exercice ne reçoit aucune autre écriture avant ses extournes d'ouverture ; des à-nouveaux sont refusés dans un exercice dont le journal `IN` a déjà une autre écriture validée (`ecritures_societe_periode_non_figee`) ;
  - provision ou dépréciation venue d'à-nouveaux extérieurs : son premier travail n'a pas de suite et porte son solde d'ouverture (`travaux_inventaire_societe.montant_ouverture`), sa `variation` étant `montant` moins ce solde ; la somme des soldes d'ouverture d'un compte ne dépasse pas son solde des à-nouveaux (`travaux_inventaire_societe_suite_de_l_exercice_precedent`) ; ensuite, la suite habituelle ;
  - cas 42 (ci-dessus).
- FEC (L65) : `fec_societe.produire` ; à la clôture, le FEC définitif s'archive (`fec_societe`, empreinte SHA-256).
- Comptes annuels et liasse (L66, L67) : `etats_annuels_societe.produire` : bilan, compte de résultat et annexe aux modèles du PCG ; liasse du régime de la société (`formulaires_fiscaux`) remplie depuis la balance par `correspondances_liasse`, figée avec ses valeurs, transmise par le canal EDI-TDFC du module 17 (`declaration.transmettre`, simulé dans la maquette), avec l'accord du propriétaire et la double authentification.
- Cas de référence : 20. une dotation : ordinateur de 1 000,00 € HT mis en service le 01/07, amorti en linéaire sur 3 ans, exercice clos le 31/12 : 1 000,00 ÷ 3 × 180 ÷ 360 = 166,67 €, `6811` débit, `28183` crédit ; une assurance de 1 200,00 € payée le 01/10 pour douze mois : charge constatée d'avance de 900,00 €, `486` débit, `616` crédit, extournée le 01/01 ; 21. stock d'ouverture 2 500,00 €, de clôture 3 100,00 € : `6037` débit 2 500,00, `37` crédit 2 500,00, puis `37` débit 3 100,00, `6037` crédit 3 100,00 ; au prorata des jours, la charge constatée d'avance du cas 20 serait 1 200,00 × 273 ÷ 365 = 897,53 € (QE16) ; 35. facture non parvenue : l'électricité de décembre 2026, 250,00 € HT et 50,00 € de TVA, facturée le 15/01/2027 par un fournisseur sans fiche : au 31/12/2026, `6061` débit 250,00, `44586` débit 50,00, `408` crédit 300,00 (auxiliaire `FC`) ; extourne au 01/01/2027 : `408` débit 300,00, `6061` crédit 250,00, `44586` crédit 50,00 ; la charge de janvier : `6061` débit 250,00, `44566` débit 50,00, `401` crédit 300,00 ; `44586` et `408` soldés, et `6061` de 2027 ne compte pas deux fois ces 250,00 € ; 36. facture à établir : une prestation finie en décembre 2026, facturée le 05/01/2027, 1 000,00 € HT et 200,00 € de TVA : `418` débit 1 200,00 (auxiliaire du client), `706` crédit 1 000,00, `44587` crédit 200,00 ; extournée au 01/01/2027 ; la facture de janvier : `411` débit 1 200,00, `706` crédit 1 000,00, `4458511` crédit 200,00 ; `418` et `44587` soldés ; 37. produit constaté d'avance : un abonnement de 1 200,00 € HT facturé le 01/09/2026 pour la période du 01/09/2026 au 31/08/2027 : au prorata des mois, 1 200,00 × 8 ÷ 12 = 800,00 € ; au prorata des jours, 1 200,00 × 243 ÷ 365 = 798,90 € (79 890,41 centimes arrondis) ; `706` débit 800,00, `487` crédit 800,00, extourné au 01/01/2027 ; 38. provision pour litige : au 31/12/2026, 5 000,00 € : `6815` débit 5 000,00, `1511` crédit 5 000,00 ; au 31/12/2027, sa suite à 3 000,00 €, variation −2 000,00 : `1511` débit 2 000,00, `7815` crédit 2 000,00 ; au 31/12/2028, sa suite à 0, variation −3 000,00 : `1511` débit 3 000,00, `7815` crédit 3 000,00 ; `1511` soldé, aucune extourne ; une suite au même montant ne donne aucune écriture ; 39. créance douteuse : une facture de 2 980,00 € TTC (2 483,33 € HT, 496,67 € de TVA) impayée au 31/12/2026 : reclassement `416` débit 2 980,00, `411` crédit 2 980,00, à extourner ; base hors taxe 2 980,00 × 2 483,33 ÷ 2 980,00 = 2 483,33 €, dépréciée de moitié, 1 241,665 arrondis à 1 241,67 € : `6817` débit 1 241,67, `491` crédit 1 241,67 ; extourne au 01/01/2027 : `411` débit 2 980,00, `416` crédit 2 980,00 ; payée le 15/03/2027 (`5116` débit, `411` crédit 2 980,00) ; au 31/12/2027, sa suite à 0, variation −1 241,67 : `491` débit 1 241,67, `7817` crédit 1 241,67 ; `416`, `491` et `411` soldés (les montants de R17 pour le dossier) ; 40. stocks de deux établissements : `37` à 3 100,00 € à l'ouverture de 2027 (cas 21) ; au 31/12/2027, l'établissement A à 1 800,00 €, B à 1 650,50 € : `6037` débit 3 100,00, `37` crédit 3 100,00, `37` débit 3 450,50, `6037` crédit 3 450,50 ; `37` à 3 450,50 € ; la dépréciation des invendus de B, 200,00 € : `6817` débit 200,00, `397` crédit 200,00 ; 41. impôt sur les sociétés de 2027, 1 500,00 €, dont 1 200,00 € d'acomptes payés et affectés à `444` (L57) : `695` débit 1 500,00, `444` crédit 1 500,00 ; `444` créditeur de 300,00 €, le solde à payer ; 42. ouverture depuis un FEC remis : 2026 tenu par le cabinet, dont le FEC remis porte au 31/12/2026 la facture non parvenue du cas 35 (`6061` débit 250,00, `44586` débit 50,00, `408` crédit 300,00), la charge constatée d'avance du cas 20 (`486` débit 900,00, `616` crédit 900,00) et la provision du cas 38 (`1511` crédit 5 000,00) ; 2027 tenu dans PILIQI : à-nouveaux `408` crédit 300,00, `44586` débit 50,00, `486` débit 900,00, `1511` crédit 5 000,00 (avec les autres comptes de bilan) ; extourne d'ouverture du 01/01/2027 : `408` débit 300,00, `6061` crédit 250,00, `44586` crédit 50,00, `616` débit 900,00, `486` crédit 900,00 ; `408`, `44586` et `486` à zéro ; au 31/12/2027, la provision ramenée à 3 000,00 €, solde d'ouverture 5 000,00, variation −2 000,00 : `1511` débit 2 000,00, `7815` crédit 2 000,00 ; `1511` à 3 000,00 €, comme au cas 38 ; 20 bis. un abonnement de logiciel de 1 200,00 € TTC (1 000,00 € HT, 200,00 € de TVA) payé le 01/10/2026 pour douze mois, dans une société en franchise en base : la charge porte 1 200,00 € en `651`, et la charge constatée d'avance vaut 1 200,00 × 9 ÷ 12 = 900,00 € (`486` débit 900,00, `651` crédit 900,00), jamais 750,00 € (le hors-taxe) ; `base_prorata` au-delà de 1 200,00 € est refusé (`travaux_inventaire_societe_pieces_de_son_travail`) ; une facture non parvenue de 300,00 € TTC (250,00 € HT, 50,00 € de TVA) en franchise en base, au remboursement forfaitaire agricole ou en activité exonérée au dernier jour de l'exercice : `6061` débit 300,00, `408` crédit 300,00, `montant_tva` 0, un `montant_tva` de 50,00 refusé (D2 du quatrième contrôle) ; une facture à établir de 1 000,00 € HT dans une de ces trois sociétés : `418` débit 1 000,00, `706` crédit 1 000,00, `montant_tva` 0, un `montant_tva` de 200,00 refusé ; au prorata de 60 % : `6061` débit 270,00, `44586` débit 30,00, `408` crédit 300,00 ; 48. avoir à recevoir : une remise de fin d'année de 100,00 € HT à 20 % acquise en 2026, dont la note arrive en 2027 : `4098` débit 120,00, `6097` crédit 100,00, `44586` crédit 20,00, extourné au 01/01/2027 ; avoir à établir : une remise de 100,00 € HT à 20 % due à un client sur les ventes de 2026 : `7097` débit 100,00, `44587` débit 20,00, `4198` crédit 120,00, extourné au 01/01/2027 ; 49. stock d'un établissement fermé : `37` à 3 100,00 € à l'ouverture de 2027 (cas 21), le seul établissement fermé en juin 2027 sans stock restant : la clôture de 2027 est refusée tant que l'étape « stock » n'est pas validée ; la ligne `37` de l'établissement fermé, proposée à zéro et validée : `6037` débit 3 100,00, `37` crédit 3 100,00, puis la clôture passe ; 50. stocks hors marchandises : `31` à 500,00 € à l'ouverture, 800,00 € à la clôture ; `33` de 0 à 200,00 € : `6031` débit 500,00, `31` crédit 500,00, `31` débit 800,00, `6031` crédit 800,00, `33` débit 200,00, `7133` crédit 200,00, dans la même écriture que la variation de `37` (proposition de Q5) ; 51. annulation d'une ligne de stock : les lignes A (1 800,00 €) et B (1 650,50 €) du cas 40 validées ensemble ; l'annulation de A annule aussi B et extourne leur écriture de variation le même jour ; PILIQI repropose A et B, dont la nouvelle validation donne une nouvelle écriture ; à la clôture, l'écriture extournée ne s'extourne pas une seconde fois (proposition de Q7).

**Export au format FEC** :
- les 18 colonnes de l'article A. 47 A-1 (`cahier/1` § 17), et une 19e, `CodeEtbt`, le code de l'établissement, pour une société qui en a plusieurs (BOI-CF-IOR-60-40-20, § 410, dont l'exemple nomme la colonne « Code Etbt ») ; une écriture de la société porte le code du siège ;
- noms des champs en première ligne, séparateur tabulation, dates `AAAAMMJJ`, montants à la virgule, sans séparateur de milliers ; `Debit` et `Credit` portent toujours une valeur, `0,00` du côté non mouvementé (§ 210) ; tout autre champ sans valeur reste vide, jamais `0` (§ 70) ;
- nom : tenue « PILIQI », `<SIREN>FEC<AAAAMMJJ>.txt`, la date étant celle de la clôture de l'exercice (§ 30 et l'exemple du § 370) ; autres tenues, `<SIREN>-ecritures-PILIQI-<AAAAMMJJ>-<AAAAMMJJ>.txt` (début et fin de la période), qui n'est pas le FEC et ne prend pas son nom ; en tenue « Tenue par mon cabinet », la page de l'export propose aussi, une fois remis, le FEC du dossier (`documents_remis`, nature `fec`), tel qu'il a été remis, à télécharger par le propriétaire ou l'expert-comptable déclaré ;
- un descriptif l'accompagne (§ 30 : « obligatoirement accompagné d'une description conforme au XI de l'article A. 47 A-1 » ; § 100 ; § 390), en PDF, dans le même ZIP : les codes et les libellés des journaux ; la numérotation par journal dans l'ordre des dates, définitive au figement de chaque mois pour les écritures générées, à la validation pour les écritures enregistrées ; le sens de `EcritureDate` et de `ValidDate` et la règle de la période figée ; la liste des subdivisions de PILIQI avec leur parent et leur intitulé ; la forme des comptes auxiliaires ; les codes d'établissement avec leur nom ; pour une autre tenue, qu'il ne contient ni à-nouveaux ni écritures d'inventaire ;
- depuis les écritures validées de tous les établissements de la société (LP-18) et de la société, sans écriture de centralisation (§ 60), sans les écritures de solde des comptes de gestion (EF-M12-03) ;
- produit par le propriétaire ou l'expert-comptable déclaré, et par personne d'autre ; chaque export s'inscrit au journal d'audit de la société, catégorie « exports » ;
- écrit et contrôlé par `base/calculs/fec.js` (L37), que le module 17 reprend pour le FEC du dossier : colonnes, dates, équilibre de chaque écriture, suite des numéros de chaque journal, à-nouveaux en tête, totaux égaux à la balance ; le rapport du contrôle s'affiche ; un fichier qui échoue ne se télécharge pas (`ErreurTechnique`) ;
- une société dont la clôture de caisse de l'exercice (`clotures_periodes`) ne tombe pas le jour de clôture de l'exercice déclaré reçoit, en tête de l'écran de l'export et dans l'« À faire » du propriétaire, le signalement T28.2, sans blocage.

**Rapports exportables (S112)** : chiffre d'affaires, marges, TVA, meilleurs produits, stock (dont « Stock à une date », au coût moyen pondéré) et impayés, en PDF et en XLSX, sur la période et les établissements choisis, par les mêmes lectures que l'écran (LP-29 pour la société, la portée du compte dans un établissement) ; `Fichiers.csv` désamorce les formules (S162) ; chaque export s'inscrit au journal d'audit, catégorie « exports ». Un compte d'un cabinet et l'expert-comptable déclaré n'en exportent aucun (LP-65).

**Tables nouvelles (partie 11 de `cahier/2`, « Banque et comptabilité de la société », 10 tables, toutes de niveau société, `BelongsToSociete`)** : `affectations_operations_bancaires`, `exercices_comptables`, `ecritures_societe`, `lignes_ecriture_societe`, `lettrages_societe`, `lignes_lettrage_societe`, `immobilisations_societe`, `travaux_inventaire_societe`, `fec_societe`, `etats_annuels_societe` ; leurs comptes cités par `(societe_id, …) → users (societe_id, id)`, jamais par une clé simple ; avant nettoyage : 31 unicités, 60 clés, 57 contrôles, 57 déclencheurs, dont 35 nommés (avec les deux tables de la première partie, les 33, 65, 61 et 59 (37) du § 6.1). Nettoyage : la partie 11 prend ce titre ; `lignes_fiche_stock`, `fiches_stock` et `lignes_inventaire_ouverture` changent pour ST1 (module 19).

**Déclencheurs nommés à écrire (37).** Liste écrite par la correction 4b du plan comptable, d'après le recomptage du § 6.1 : les 2 de la première partie et les 35 de la seconde, tous déjà dans `cahier/2`.
- Première partie :
  - `telechargements_documents_par_la_case_du_lien`
  - `telechargements_documents_demandeur_de_la_societe_ou_de_son_cabinet`
- Affectations des opérations bancaires :
  - `affectations_operations_bancaires_dans_son_operation`
  - `affectations_operations_bancaires_contre_passation_exacte`
  - `affectations_operations_bancaires_contrepartie_valide`
  - `affectations_operations_bancaires_compte_qui_tient_la_comptabilite`
- Exercices :
  - `exercices_comptables_sans_chevauchement`
  - `exercices_comptables_tenue_avant_la_premiere_saisie`
  - `exercices_comptables_cabinet_lie_avec_les_acces_exiges`
  - `exercices_comptables_cloture_dans_l_ordre`
  - `exercices_comptables_compte_qui_tient_la_comptabilite`
  - `exercices_comptables_premier_exercice_sans_comptabilite_anterieure`
- Écritures et leurs lignes :
  - `ecritures_societe_validee_ni_changee_ni_effacee`
  - `ecritures_societe_numerotation_sans_trou`
  - `ecritures_societe_equilibree_a_la_validation`
  - `ecritures_societe_de_la_tenue_piliqi`
  - `ecritures_societe_compte_qui_tient_la_comptabilite`
  - `lignes_ecriture_societe_d_un_brouillard`
  - `lignes_ecriture_societe_compte_connu`
- Lettrages :
  - `lettrages_societe_a_somme_nulle`
  - `lettrages_societe_compte_qui_tient_la_comptabilite`
  - `lignes_lettrage_societe_ligne_du_compte_lettre`
- Immobilisations :
  - `immobilisations_societe_figee_apres_sa_premiere_dotation`
  - `immobilisations_societe_de_sa_charge`
  - `immobilisations_societe_cession_de_sa_ligne`
  - `immobilisations_societe_compte_qui_tient_la_comptabilite`
- Travaux d'inventaire :
  - `travaux_inventaire_societe_valide_ni_change_ni_efface`
  - `travaux_inventaire_societe_de_la_tenue_piliqi`
  - `travaux_inventaire_societe_pieces_de_son_travail`
  - `travaux_inventaire_societe_suite_de_l_exercice_precedent`
  - `travaux_inventaire_societe_ecriture_de_son_travail`
  - `travaux_inventaire_societe_compte_qui_tient_la_comptabilite`
- FEC et états annuels :
  - `fec_societe_dans_son_exercice`
  - `fec_societe_compte_qui_tient_la_comptabilite`
  - `etats_annuels_societe_contenu_inchangeable`
  - `etats_annuels_societe_d_un_exercice_clos`
  - `etats_annuels_societe_compte_qui_tient_la_comptabilite`

**Gestes** :
- `export_comptable.produire` (FEC ou écritures de gestion, avec son descriptif, son jeton, contrôlé, au journal d'audit) ; `rapport.exporter` ;
- `exercice_comptable.tenue` (propriétaire seul, depuis l'espace de sa société ; passages et refus sous « Qui tient la comptabilité ») ; `exercice_comptable.reprendre` (propriétaire seul : reprise d'un exercice « à reprendre ») ; `a_nouveaux_societe.valider` (à-nouveaux venus d'un FEC remis ou d'une balance, avec leur extourne d'ouverture, « Ouverture d'un exercice ») ;
- banque (L57) : `operation_bancaire.affecter`, en une ou plusieurs parts dont la somme égale l'opération, et `operation_bancaire.contre_passer_affectation` (une erreur se corrige par une affectation contraire, en ajout seul) ;
- comptabilité générale : les gestes nommés ci-dessus ;
- afficher un journal, une écriture, le grand livre ou la balance d'une période déjà chargée, ou passer d'une écriture à son document, est un geste d'affichage : zéro appel.

**Écrans** :
- l'export comptable dans 108 « Télécharger les documents », avec le rapport de son contrôle ;
- « Journaux et écritures » dans l'espace de la société (propriétaire, expert-comptable déclaré), avec le filtre par établissement, ses vues « Grand livre » et « Balance », la saisie, le lettrage ;
- « Banque » de la société (092) : l'affectation de chaque opération ;
- « Immobilisations », « Inventaire », « Clôture de l'exercice » (six étapes), « Comptes annuels et liasse », « Tenue de la comptabilité » ;
- le bouton « Exporter » des pages 075, 086 et 087 ;
- images à faire accepter (`CLAUDE.md`, point 8, détaillé dans `ecrans.md`) : chacun de ces écrans, le rapport du contrôle de l'export et le choix d'un rapport ; les écrans du dossier du cabinet (modules 16 et 17) servent de modèle.

**Tests.**
- Node :
  - chaque ligne de l'inventaire donne son écriture, équilibrée au centime, sur ses cas de référence ;
  - la racine de chaque compte de la correspondance (son plus long préfixe) est un compte du PCG du 1er janvier 2026, et chaque compte qui n'y est pas est dans la liste écrite des subdivisions de PILIQI, avec son parent ; aucune subdivision ne finit par 8 dans la classe 4 ni par 9 ; le module 16, qui met `pcg_comptes` en service, ajoute le test qui revérifie chaque racine contre cette table (écrit au module 16) ;
  - la TVA d'une prestation passe de `44585…` à `44571…` à chaque encaissement, pour sa TVA exigible gardée et jamais pour un autre montant ; `44585…` revient à zéro quand les encaissements soldent la facture (cas 3) et après l'avoir d'une prestation impayée (cas 4) ; après l'avoir d'une prestation payée en partie, il garde la TVA du crédit resté au client, et revient à zéro quand ce crédit sert (cas 5) ;
  - un encaissement reçu le 28/02 et saisi le 20/03 porte `EcritureDate` 0228 et `ValidDate` 0320 ; reçu le 28/12/2026 et saisi le 03/03/2027, décembre et janvier étant figés, il porte `EcritureDate` 20270201 et « survenu le 28/12/2026 » ; dans le journal `AC`, une facture d'achat du 02/03 inscrite le 10/03 et une du 05/03 inscrite le 06/03 portent, au figement de mars, les numéros dans l'ordre 02/03 puis 05/03 ; une écriture saisie datée avant la dernière validée de son journal est refusée ;
  - deux exports d'un exercice dont toutes les périodes sont figées, à un jour d'écart, sont identiques octet pour octet ; un document inscrit plus tard ne change aucun numéro d'un mois figé ;
  - une écriture saisie datée d'une période figée est refusée ; une écriture déséquilibrée d'un centime est refusée à la validation ; une écriture validée ne se modifie ni ne s'efface ;
  - une écriture saisie qui mouvemente `44571…`, `44566` ou `44585…` est refusée ; une écriture d'inventaire de facture non parvenue (`6061` débit 100,00, `44586` débit 20,00, `408` crédit 120,00) est acceptée, et refusée au journal `OD` ;
  - l'export a ses 18 colonnes, une 19e `CodeEtbt` pour une société de deux établissements et pas pour une société d'un seul, `0,00` dans `Debit` ou `Credit` du côté non mouvementé et aucun `0` ailleurs, ses totaux égaux à la balance, son descriptif ; tenue « PILIQI » : nom `<SIREN>FEC<AAAAMMJJ>.txt`, à-nouveaux en tête ; autres tenues : l'autre nom, ni à-nouveaux ni inventaire ; un fichier faussé (écriture déséquilibrée, numéro sauté) échoue au contrôle et ne se télécharge pas ;
  - `CompAuxLib` reste le nom figé sur le document (le module 21 ajoute le test après l'anonymisation d'une fiche) ;
  - la somme des parts d'une affectation égale son opération, ou elle est refusée ; une affectation se contre-passe, jamais ne s'efface ; une facture d'achat payée par une affectation est lettrée ;
  - tenue (L53, L55, L56, L65, L67) : seul le propriétaire la choisit, depuis l'espace de sa société ; un administrateur, l'expert-comptable déclaré et tout compte du cabinet sont refusés ; de `piliqi` vers une autre tenue, refusée après la première écriture enregistrée validée autre que les à-nouveaux, acceptée avec les seuls à-nouveaux ; « Tenue par mon cabinet » refusée, en base comme dans le geste, pour un lien qui n'ouvre qu'une sélection d'établissements (même tous ceux d'aujourd'hui), pour chacune des sept cases décochée tour à tour, sans le partage de la banque, pour une déclaration ou un cabinet non vérifié ; acceptée avec tous les accès ; elle ferme la saisie et la clôture de la société ; chaque exercice n'a qu'un FEC : le FEC de la société pour un exercice en `cabinet_lie` est refusé, celui que le cabinet remet se télécharge par le propriétaire et l'expert-comptable déclaré, et un second FEC remis pour le même exercice est refusé ;
  - retrait d'un accès exigé (L53) : sans confirmation, refusé avec le message de la confirmation ; avec elle, la reprise puis le retrait dans la même transaction ; le retrait seul, sans reprise, refusé en base par chacun des trois déclencheurs ; la fin du lien du côté du cabinet est acceptée et rend l'exercice « à reprendre » sans qu'aucune ligne de la société ne change ;
  - reprise (L55, L64, L67), un test par point : les écritures générées de tout l'exercice repris sont, document pour document et numéro pour numéro, celles d'une société jumelle toujours tenue dans PILIQI ; une opération diverse datée d'un mois figé s'inscrit au premier jour non figé avec « survenu le … », une datée d'un mois ouvert garde sa date ; les à-nouveaux de l'exercice repris, validés depuis le FEC remis de l'exercice précédent, égalent ses soldes de bilan et sont datés du premier jour même quand ce mois est figé ; une CA3 déposée par le cabinet et notée par le propriétaire génère sa liquidation ; une période sans CA3 notée bloque la clôture ; après la fin du lien, le cabinet lit son dossier de l'exercice et n'y écrit plus, et ne lit plus aucune pièce du client ; un FEC remis pour un exercice repris est refusé ;
  - la clôture refuse un brouillard, une opération non affectée, `4711` non soldé ; les à-nouveaux portent les premiers numéros de l'exercice suivant, datés du 01/01 même quand janvier est figé ; une écriture d'inventaire datée du 31/12 et validée le 15/03, avant la clôture, est acceptée ; l'extourne d'une charge constatée d'avance, au journal `IN` du 01/01, est acceptée quand janvier est figé ; une écriture d'inventaire de l'exercice suivant, datée de son dernier jour, est refusée tant que l'exercice est ouvert, et acceptée après sa clôture, ses numéros suivant ceux des extournes ; un exercice clos ne se rouvre pas ;
  - ouverture (L64 ; le chemin du FEC remis, qui lit `documents_remis`, et le cas 42 en L67 : troisième contrôle, A8), un test par chemin : exercice précédent clos dans PILIQI et exercice suivant tenu dans PILIQI à la clôture ; le même, repris ensuite (`exercice_comptable.reprendre`) ; passé de `hors_piliqi` à `piliqi` après un exercice clos dans PILIQI ; à-nouveaux depuis le FEC remis (cas 42) ; depuis la balance d'un exercice tenu hors de PILIQI ; premier exercice depuis une balance ; chacun laisse chaque compte de rattachement à zéro au premier jour, avec ses extournes au journal `IN` datées du premier jour et acceptées quand ce mois est figé ; une extourne d'ouverture qui laisse `408` à 0,01 € refusée, une seconde extourne d'ouverture du même exercice refusée ; une écriture `IN` avant l'extourne d'ouverture refusée, et des à-nouveaux après une écriture `IN` validée refusés ; la provision du cas 42 reprise de 2 000,00 € sans suite, et un solde d'ouverture de 5 000,01 € refusé ; passer de `piliqi` à `cabinet_lie` reste permis avec les seuls à-nouveaux et leurs extournes ;
  - travaux d'inventaire (L62), un test par type sur ses cas de référence (20, 21, 35 à 41) : son écriture équilibrée au centime, au journal `IN`, datée du dernier jour, « à extourner » ou non selon son type ; chaque écriture à extourner extournée une seule fois, au premier jour de l'exercice suivant, à la dernière étape de la clôture, même quand ce mois est figé ; aucune extourne d'une provision, d'une dépréciation, d'un stock ou de l'impôt ; limites : la part au prorata des jours arrondie une fois (897,53 et 798,90), au prorata des mois (900,00 et 800,00), une période qui finit le dernier jour de l'exercice refusée et une qui finit le lendemain acceptée, une part égale à sa base acceptée et d'un centime de plus refusée, une provision reprise jusqu'à zéro, une suite au même montant sans écriture, une ligne de stock à zéro, deux paires nulles sans écriture de variation, un reclassement égal au reste dû accepté et d'un centime de plus refusé ;
  - travaux d'inventaire refusés en base : un compte hors de la liste de son type (`6061` pour un produit constaté d'avance, `408` pour une facture à établir, `6811` pour une provision), une TVA sur un autre travail qu'une facture non parvenue ou à établir, une facture à établir sans client, un fournisseur sur un autre travail qu'une facture non parvenue, un reclassement sans facture, un prorata sans période, une suite d'un autre exercice que le précédent, d'un autre type, d'un autre compte ou d'une autre facture, une `variation` qui n'est pas la différence, une seconde suite de la même provision, une seconde ligne de stock du même établissement dans l'exercice, une écriture d'un autre journal, d'un autre exercice ou d'un autre jour, un travail dans un exercice tenu par le cabinet, hors de PILIQI ou clos, un travail validé changé ou effacé (son annulation seule passe), une charge non validée, une facture non émise ou d'un autre client ;
  - isolation des travaux d'inventaire : un établissement, un client, une facture, un fournisseur, une charge, une suite ou une écriture d'une autre société refusés par les clés composées ; un client ou une facture d'un autre établissement de la même société que celui du travail refusés ; un travail d'une autre société n'est ni lu ni désigné (« Page introuvable » par son uuid) ; un administrateur, un comptable, un vendeur, un observateur et tout compte du cabinet lié refusés (QE15) ; concurrence : deux `inventaire_societe.valider` du même travail donnent une seule écriture, deux `inventaire_societe.valider_stock` du même exercice une seule écriture de variation ; `base/calculs/inventaire.js` rend les mêmes lignes pour un travail de la société et pour le même travail du dossier d'un cabinet (module 17) ;
  - cession (L61, L37) : la sortie par cession désigne une ligne marquée d'une facture émise du jour de la sortie, et prend son hors-taxe pour prix ; refusées : une ligne non marquée, d'une facture brouillon, d'un autre jour, d'une autre société ou d'un autre établissement que celui du bien, une seconde sortie sur la même ligne, une ligne marquée avec un produit ou au régime de la marge ; l'écriture de la facture met la ligne marquée en `757`, son avoir la débite ; la clôture refusée tant qu'une ligne marquée émise dans l'exercice n'a pas de sortie ;
  - seul le propriétaire ou l'expert-comptable déclaré saisit, clôture ou exporte ; un compte du cabinet lié, un administrateur, un comptable et un vendeur sont refusés ; aucune donnée d'une autre société n'est lue ni désignée ;
  - T28.2 signalé quand la clôture de caisse de l'exercice et l'exercice déclaré diffèrent d'un jour, et pas quand ils coïncident ;
  - un rapport ne compte que les établissements de la portée du compte ; « Stock à une date » rend la valeur du grand livre à ce jour ; un CSV désamorce `=SOMME(A1:A9)` ;
  - concurrence : deux onglets qui valident deux écritures du même journal donnent deux numéros qui se suivent ; deux affectations de la même opération dont la somme dépasserait l'opération : la seconde est refusée.
  - troisième contrôle, comptes (A1, M4) : chaque compte des listes fermées de `travaux_inventaire_societe_comptes_de_son_type`, de `travaux_inventaire_comptes_de_son_type` et de `ecritures_societe_equilibree_a_la_validation` est au PCG 2026 ou est une subdivision de PILIQI écrite avec son parent (`4672`, `4681`, `4673`) ; refusés en base : `4287`, `4387`, `4486`, `4487` et `4687` (absents du PCG 2026), `4284` avec un compte autre que `691…`, `691` avec un autre compte de bilan que `4284`, un compte de résultat vide pour un autre type que le reclassement ; permis : `4282`, `4284`/`691`, `4286`, `4382`, `4386`, `44811`, `44812`, `4681`, `1688` ; `2768`, `439`, `4482`, `4672` ; une facture non parvenue ou une charge constatée d'avance en `66…`, un produit constaté d'avance en `76…` ; un avoir à recevoir (`4098`, `6097`, `44586`) et un avoir à établir (`7097`, `44587`, `4198`), à extourner (cas 48), un avoir à établir sans client refusé, un avoir à recevoir avec le client d'un établissement refusé ; une facture non parvenue d'immobilisation (`4084`) refusée (hors de PILIQI, CS1) ;
  - montants hors taxe et TVA non déductible (A5) : cas 20 bis, un par régime (franchise en base, activité exonérée, prorata de 60 %, droit entier) ; refusés : un `montant_tva` non nul d'une société en franchise ; puis un test par régime et par compte (D2 et Q3 du quatrième contrôle) : une facture non parvenue avec 50,00 € en `44586` et une facture à établir avec 200,00 € en `44587` (cas 35 et 36), permises au réel normal et au régime simplifié agricole, refusées en franchise en base, au remboursement forfaitaire agricole et en activité exonérée, un avoir à recevoir et un avoir à établir de même ; avec ces trois régimes, les mêmes travaux à `montant_tva` 0, permis, le cas 35 portant 300,00 € en `6061` ; le régime lu au dernier jour de l'exercice : une franchise en base en vigueur le 31/12, `montant_tva` non nul refusé ; la même franchise en vigueur le 01/01 suivant, permis ; une franchise qui cesse le 31/12 (réel normal le 31/12), permis ; une `base_prorata` d'une charge constatée d'avance au-delà de ce que sa charge porte au compte du travail (limite : égale, permise ; un centime de plus, refusée) ;
  - stocks (A3, A4) : cas 49 et 50 ; refusés en base : un stock `31` avec `6037`, `37` avec `7135`, un compte de stock hors de la liste, deux lignes proposées ou validées du même compte pour le même établissement et le même exercice (deux comptes différents, permis) ; la clôture refusée tant qu'un compte de stock a un solde sans ligne validée pour ce compte, ou qu'un établissement qui a suivi un stock, fermé ou cédé compris, n'a pas de ligne `37` validée, permise ensuite ; PILIQI propose une ligne `37` par établissement qui a suivi un stock dans l'exercice, et aucune ligne `31` à `35` (Q5) ; une société dont les à-nouveaux portent 3 100,00 € en `37` et dont aucun établissement n'a suivi de stock (D7 du quatrième contrôle) : aucune ligne proposée, la clôture refusée ; la ligne `37` saisie par `inventaire_societe.saisir` sur un établissement de la société, avec l'état du stock en pièce, à 2 800,00 €, validée : `6037` débit 3 100,00, `37` crédit 3 100,00, `37` débit 2 800,00, `6037` crédit 2 800,00, la clôture permise ; la même ligne sur un établissement d'une autre société, refusée (clé composée), et par un administrateur, refusée ; une seconde ligne `37` du même établissement, refusée ;
  - à-nouveaux exigés (A6) : la clôture d'un exercice dont l'exercice précédent est tenu hors de PILIQI, sans à-nouveaux validés, refusée ; permise avec eux ; permise sans eux pour le premier exercice d'une société déclaré sans comptabilité antérieure par le propriétaire ; refusés : cette déclaration sur un exercice qui n'est pas le premier de la société, par un autre compte que le propriétaire, après la première étape de la clôture, ou son retrait une fois une écriture validée ;
  - à-nouveaux depuis une balance (A7, et D1 du quatrième contrôle) : PILIQI propose, calculé au premier jour, le solde de chaque compte de la liste (`411` et `4117` par auxiliaire, `4191`, `401`, `404` et `4216` par auxiliaire, `165`, `4671`, `4471`, `4673`, `44571…` et `44585…` par territoire et par taux, `44572`, `44582`, `4452`, `44573`, `44574`, `44562`, `44566`, `44567`, `44551`, `44581`, `44583`, `530`, `5112` et `5115` à `5118` par établissement, `58`), un test par compte sur une société qui l'a mouvementé ; la validation est refusée tant qu'un de ces comptes diffère d'un centime, permise quand ils sont égaux ; un test par famille : `44571` saisi en un seul compte au lieu de `4457111` et `4457112`, refusé ; `5116` saisi pour la société au lieu de chaque établissement, refusé ; `44567` saisi à un autre montant que la ligne 27 de la dernière déclaration déposée avant le premier jour, refusé, égal, permis ; la retenue de garantie d'un client (`4117`) saisie à son `411`, refusée ; `44583` d'un remboursement demandé et non reçu (cas 17 quinquies), égal, permis, à zéro, refusé ; le même après sa décision du cas 17 sexies sans le virement reçu (400,00 €), égal, permis, à 1 000,00 €, refusé ; `512101`, `4711`, `444`, `447` et `2183` saisis à tout montant, permis (non rapprochés) ; une différence avec la balance portée en `471` avec son motif, la clôture refusée tant que `4711` n'est pas soldé ; après la validation, `44571…` et `44585…` reviennent à zéro à la liquidation des CA3 suivantes et chaque auxiliaire client se lettre (le cas du troisième contrôle : `44571` de décembre saisi en un seul compte, refusé) ;
  - annulation et extournes (A10, M1) : cas 51 ; l'annulation d'une seule ligne de stock, une autre gardant l'écriture, refusée ; la clôture n'extourne pas l'écriture d'un travail annulé, déjà extournée, et passe ; une suite d'une provision à zéro n'est pas reproposée l'année suivante (Q6) ;
  - CA3 notées (B1) : l'écriture de liquidation se génère depuis la note de `ca3_societe` que nulle autre ne remplace, datée de son dépôt ; une correction génère, à sa date, l'extourne de l'écriture remplacée et la sienne, et l'export d'un mois figé avant la correction reste identique octet pour octet ; une note au-delà de la borne ne génère rien et bloque la clôture, sa correction dans la borne génère son écriture et débloque ; liquidation qui attend (correction 4d du plan comptable) : avril noté avant mars, mars ni déclaré ni noté : avril sans écriture ni alerte d'écart, l'« À faire » « La CA3 de mars 2026 est à noter : la liquidation d'avril l'attend. », clôture refusée ; mars noté ensuite : l'écriture de mars se génère, puis celle d'avril, une seule fois, et la clôture n'est plus bloquée par elles ; une correction de mars faite ensuite : l'extourne de l'écriture de mars et la sienne, et l'écriture d'avril ne se régénère pas ; une correction d'avril pendant qu'avril attend : rien à extourner, et la correction attend à son tour ; après la levée d'une suspension, mars, finie avant la levée, ni déclarée ni notée, avril noté, qui ancre de nouveau la chaîne, et mai noté : avril et mai attendent tous deux mars, sans écriture ni alerte d'écart ; mars noté : les écritures de mars, d'avril et de mai se génèrent, une seule fois chacune ; une note au-delà de la borne quand chaque période d'avant est notée et qu'aucune demande d'avant n'attend sa décision : l'alerte, comme avant ; la même note quand la demande de janvier attend sa décision : attente, sans alerte, puis, la décision notée sans rien changer à l'écart, l'alerte ; une liquidation générée après le figement du mois de son dépôt : datée du premier jour de la première période non figée, avec « survenu le … » ; une période déposée par le cabinet lié a sa copie (module 17) et son écriture, générée dans un exercice que tient la société, jamais dans un exercice en tenue cabinet_lie non repris, générée à sa reprise, et ne bloque plus la clôture ; un exercice qui couvre une suspension levée : clôture refusée tant qu'une période finie avant la levée n'a pas de CA3 déposée, notée ou copiée, même quand la période suivante, notée, ancre de nouveau la chaîne (correction 4c du plan comptable), permise après sa note, ou après sa copie quand le cabinet lié l'a préparée et télétransmise de nouveau après la levée, refusée encore après une transmission rejetée (Q5 du quatrième contrôle ; correction 4b du plan comptable) ; remboursement demandé (cas 17 quinquies, Q1 et D3 du quatrième contrôle) : la note avec sa ligne 26 génère `44583` débit et `44567` crédit de 1 000,00 € dans l'écriture de liquidation, `44567` garde 2 000,00 € ; la même note sans ligne 26 : aucune écriture, alerte, clôture bloquée ; une copie du cabinet portant la case 26 génère la même écriture ; une déclaration annuelle (CA12A) avec un excédent de 1 500 € dont 600 € demandés : `44567` débit 1 500,00, `44583` débit 600,00, `44567` crédit 600,00 ; décision sur un remboursement (cas 17 sexies, correction 4b du plan comptable) : l'écriture du 15/03 (`44551` débit 200,00, `44567` débit 300,00, `6352` débit 100,00, `44583` crédit 600,00), la même quelle que soit la période du report (correction 4d du plan comptable) ; mars noté le 18/04 avec sa ligne 27 tapée avec les 300,00, la décision notée le 20/04 avec la période mars : la liquidation de mars attend jusqu'au 20/04, sans écriture ni alerte, avec l'« À faire » « Une décision sur le remboursement demandé pour janvier 2026 est à noter : la liquidation de mars l'attend. », puis se génère, une seule fois, créditant `44567` de toute sa ligne 22 ; mars noté sans les 300,00 et liquidé, puis la décision avec la période mars : refusée (`remboursements_credit_tva_decision_une_seule_fois`, branche de ce module), avril permise ; une demande annulee après sa décision : l'écriture de sa décision reste, et sa part refusée en la forme ne revient plus ; le virement reçu qui solde `44583`, une décision accordée et versée en entier sans écriture, une part imputée sur `444` puis sur `447`, chacune au débit de son compte, la décision d'une autre société jamais lue ; une société résiliée, révoquée ou close, puis une société suspendue : chaque étape de la clôture refusée en base, même quand tout le reste est levé ; la même société réactivée : permise ;
  - règles G (4a189e28) : cas 43 à 47 et 14 ; un ticket transformé ne change ni la TVA de sa période ni le stock ; la TVA autoliquidée d'une acquisition n'entre pas dans le coût du stock ; celle d'une importation se date de la déclaration en douane, et un achat validé avant elle n'a d'abord que `607` et `401` ; au remboursement forfaitaire agricole et en activité exonérée, aucune ligne `4452` ni `44573` ; une facture en devise sans taux ne se valide pas ; l'écart de change va en `656` ou `756` au règlement qui solde la facture, jamais avant ; les frais du prestataire de paiement en ligne s'écrivent une seule fois, qu'ils passent par l'affectation ou par la charge de sa facture de frais ; un avoir de fournisseur sur une charge ne rend jamais plus que ce qui reste de la charge (limite : égal, permis ; un centime de plus, refusé) ;
  - isolation : une note `ca3_societe`, un exercice, une facture d'achat rattachée ou un compte d'une autre société ou d'un autre établissement, refusés à l'écriture (clés composées) et absents de chaque lecture ; LP-64 ne rend que les notes de la société ; « Comptes cités » et « Chaînes » de la nuit rendent zéro ligne ;
  - concurrence (groupe `concurrence`) : deux corrections de la même note lancées ensemble, une seule passe (`ca3_societe_une_correction`) ; deux premières notes de la même période, une seule passe (`ca3_societe_une_premiere_note`) ; l'annulation du stock et la clôture lancées ensemble, sous verrou de l'exercice, l'une attend l'autre ;
- Navigateur : chaque geste de l'export, des rapports, de la banque, de la saisie, du lettrage, des immobilisations, de l'inventaire (proposer, saisir chaque type, valider, valider le stock, écarter, annuler), de la clôture et des états annuels ; changer de type de travail dans le formulaire, voir la part au prorata calculée, afficher un journal, le grand livre, la balance, passer d'une écriture à son document et changer de période : zéro appel.

**Questions à l'éditeur** : QE8 (plan de comptes personnalisable), QE14 (qui marque une ligne de cession d'immobilisation), QE15 (qui tient la comptabilité générale de la société en tenue « PILIQI »), QE16 (prorata des jours ou des mois), QE21 (stocks autres que les marchandises), QE22 (provision à zéro), QE23 (annulation du stock), QE24 (auxiliaires du dossier), partie 5. La comptabilité générale de la société (QE12, puis CO4) est tranchée par l'éditeur le 09/12/2026 ; la CA3 du cabinet lié, copiée dans la société à l'accusé (QE18), et la clôture d'un exercice qui couvre une suspension (QE25) sont tranchées par le coordinateur le 09/12/2026 (`charges-et-tva.md`, `cabinets.md`).

**`cahier/6`** : aucune ligne tant que ces tables ne sont pas mises en service dans la maquette (C11). **`cahier/5`** : L37 cite D20, CS1 et la famille `ecritures` ; L36 cite les rapports exportables ; L53, L55, L57, L58, L59, L60, L61, L62, L64, L65, L66 et L67 codent chacun la part de la société de leur sujet.

---

### Module 12 · Livre de police et objets d'occasion

**Phase de `cahier/5`** : 3.7 « Occasion (étape 14) et guichet unique OSS » (L42 à L44 ; L45, l'OSS, est au module 7 pour son compteur) ; le relecteur TVA et caisse relit la marge et les espèces.

**Tables mises en service (9).**
- `declarations_prealables`, `pieces_declaration_prealable` ;
- `livres_police`, `rachats`, `objets_rachetes`, `mentions_rachat`, `pieces_rachat`, `presentations_livre` ;
- `clotures_caisse_personnelles_rachats`.

Avant nettoyage : 13 unicités, 33 clés, 16 contrôles, 41 déclencheurs, dont 19 nommés.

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
  - `livres_police_d_un_etablissement_d_occasion` (`livres_police_d_une_societe_commerce` dans `cahier/2`, que ce module renomme)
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

**Écritures de la société (étape 5 ; module 11, seconde partie ; D20)** : ce module ajoute à `base/calculs/ecritures.js` les écritures de ses documents, calculées depuis leurs montants enregistrés, et leurs cas 22 à 24 à la famille `ecritures` (`cahier/5`, L37 et L42 à L44) :
- rachat inscrit au livre de police : journal `AC`, à la date du rachat, `607` débit du prix d'achat, `401` crédit, auxiliaire `VP` et l'uuid court du rachat, `CompAuxLib` le nom du vendeur figé au livre ; aucune TVA (achat à un particulier) ;
- paiement du rachat : journal de caisse du mode dans l'établissement (`CA-ESP`, `CA-VIR` ou `CA-CHQ`), `401` débit, compte du mode crédit (`530`, `5116` ou `5112`) ;
- vente sur la marge : journal `VT`, `411` débit du prix TTC, `707` crédit du prix moins la TVA sur la marge, `44571…` crédit de la TVA sur la marge, au taux normal du territoire ; une marge nulle ou négative donne une TVA nulle, jamais négative ;
- dépôt-vente : à la vente, la vente sur la marge ci-dessus et, au journal `AC`, à la même date, `607` débit et `401` crédit (auxiliaire `DV` et l'uuid court de l'objet) de la somme nette due au déposant, connue à la vente ; son règlement : `401` débit, compte du mode crédit ; le dépôt et la restitution d'un invendu ne donnent aucune écriture ;
- cas de référence : 22. un rachat de 60,00 € payé en espèces : `607` débit 60,00, `401` (VP) crédit 60,00 ; `401` (VP) débit 60,00, `530` crédit 60,00 ; 23. l'objet revendu 120,00 € : marge 60,00 € TTC, TVA 60,00 × 20 ÷ 120 = 10,00 € : `411` débit 120,00, `707` crédit 110,00, `4457111` crédit 10,00 ; 24. un objet en dépôt vendu 100,00 €, 70,00 € nets dus au déposant : marge 30,00 €, TVA 5,00 € : `411` débit 100,00, `707` crédit 95,00, `4457111` crédit 5,00 ; `607` débit 70,00, `401` (DV) crédit 70,00 ; 34. relevé de la marge globale d'un mois (globalisation, L44) : ventes sous globalisation 1 200,00 € TTC portées entières en `707`, achats 600,00 € TTC en `607`, marge globale 600,00 €, TVA 600,00 × 20 ÷ 120 = 100,00 € : `707` débit 100,00, `4457111` crédit 100,00 ; une marge globale nulle ou négative ne donne aucune écriture ; L44, qui conçoit le relevé, confirme ce que portent les lignes vendues sous globalisation.

**Règles à réécrire** : `achats-et-stock.md` (produits nés du livre de police, rien de nouveau si déjà écrit).

**Tests.**
- Node :
  - un rachat sans l'autorisation est refusé ; un responsable ne la coche pas ;
  - un IMEI en double parmi les objets en stock est refusé, et permis quand l'autre est vendu ;
  - vingt objets dans un lot passent, vingt et un sont refusés ;
  - les parts égales au prix au centime ;
  - le paiement en espèces d'un lot au-delà de la limite est refusé, la limite exacte permise ;
  - une pièce ne se modifie jamais ;
  - aucune copie d'identité n'est gardée ;
  - écritures : les cas 22 à 24 équilibrés au centime ; une marge négative ne donne aucune TVA ; la somme due au déposant entre au journal `AC` à la date de la vente, jamais à celle du dépôt ; un objet en dépôt invendu ne donne aucune écriture ; `CompAuxLib` reste le nom figé au livre.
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

Avant nettoyage : 18 unicités, 24 clés, 7 contrôles, 18 déclencheurs, dont 12 nommés.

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
- `liens_cabinet.origine` : la liste écrite de ses valeurs, dont `declaration` pour un lien né du rattachement d'une déclaration à son cabinet (copie LP-66, module 16 ; exception du déclencheur `exercices_comptables_tenue_avant_la_premiere_saisie`).
- `referentiel_autorisations_cabinet` : liste « - Lignes : » des huit cases (`cabinets.md`), toutes cochées par défaut sauf les téléchargements.
- RG-BD-05 : texte de `suite-T1.md`.
- « Écarts sans décision », écart 2 : décision légale de Claude, écrite dans `cahier/4`. La paie (salariés, bulletins, DSN), les registres légaux (décisions, mouvements de titres, registre unique du personnel) et les bénéficiaires effectifs se remettent à la société au fil de l'eau, comme `documents_remis`, parce que la loi veut que la société tienne ses registres et garde les doubles des bulletins. Le reste de la production reste au cabinet (S40).
- Les quatre écarts sont alors tranchés :
  - écarts 1 et 4 au module 1 ;
  - écart 3 au module 6, qui cite `prix-et-tva.md` pour les millionièmes d'euro ;
  - écart 2 ici.

  La section « Écarts sans décision » se retire de `cahier/2`.

**Déclencheurs nommés à écrire (12 de `cahier/2`, et 4 que ce module y ajoute).**
- Les 12 de `cahier/2` :
  - `cabinets_de_type_cabinet`
  - `dossiers_cabinet_d_un_cabinet`
  - `equipes_dossier_d_un_compte_du_cabinet`
  - `invitations_d_un_cabinet`
  - `liens_cabinet_declaration_sans_compte_ouvert`
  - `liens_cabinet_tous_les_etablissements_ou_une_selection_liens`
  - `liens_entre_un_cabinet_et_un_client`
  - `liens_cabinet_tous_les_etablissements_ou_une_selection_etablissements`
  - `etablissements_cabinet_d_un_lien_actif`
  - `liens_cabinet_comptes_des_deux_societes` (nommé dans `cahier/2` au module 1, garde de la clé simple déclarée `demande_par`, `repondu_par` et `termine_par`, codé ici)
  - `liens_cabinet_tous_les_etablissements_d_un_exercice_tenu_par_le_cabinet` (lit `exercices_comptables`, module 11 : « Qui tient la comptabilité ») (déjà dans `cahier/2` ; ajouté à cette liste par la correction 4b du plan comptable)
  - `autorisations_cabinet_case_d_un_exercice_tenu_par_le_cabinet` (lit `exercices_comptables`, module 11 : « Qui tient la comptabilité ») (déjà dans `cahier/2` ; ajouté à cette liste par la correction 4b du plan comptable)
- Les 4 que ce module ajoute à `cahier/2` :
  - `equipes_dossier_signataire_inscrit_et_verifie`
  - `equipes_dossier_donne_par_le_proprietaire`
  - `cabinets_responsable_lcbft_membre_actif`
  - `qualites_membres_d_un_membre_du_cabinet`

**Données fictives.**
- Le cabinet de `claire`, sa vérification et ses membres (`CP` à `CB` de 1.15) ;
- leurs qualités ;
- les dossiers liés et non liés, avec leur équipe ;
- un second cabinet (`CX`) ;
- des invitations et des demandes de rattachement ;
- les liens actifs avec leurs cases et leurs établissements (dont un lien sur une sélection d'établissements et un lien dont une case est décochée).

**Services simulés** : `Services.ordre` ; `Services.insee.unite(siren)`, déjà simulé (module 2), pour `dossier.creer`.

**Lectures permises** : LP-11, LP-12, LP-36, LP-37, LP-42 à LP-46, LP-48, LP-53 à LP-57, LP-59 (cas du cabinet qui invite), LP-60.

**Gestes.**
- Membres et qualités :
  - `cabinet.membre.creer`, `cabinet.membre.retirer`, `cabinet.membre.reintegrer` ;
  - `qualite.declarer`, `qualite.verifier` (avec `avant` : `Services.ordre`), `qualite.retirer` ;
  - `lcbft.designer`.
- Dossiers et équipes :
  - `dossier.creer` (S126 : ne lit aucune société inscrite ; avec `avant` : `Services.insee.unite(siren)`) : il écrit `dossiers_cabinet.date_creation`, la date de création de l'entreprise lue au répertoire Sirene (`dateCreationUniteLegale`), nulle quand le répertoire n'en donne pas et pour un foyer fiscal, jamais copiée de la société cliente ; chaque relecture du répertoire pour ce dossier la relit et la réécrit, sans rien changer d'enregistré, et aucun geste de ce plan ne relit encore le répertoire pour un dossier (correction 4d du plan comptable) ;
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
- Tenue de la comptabilité par le cabinet (`comptabilite.md` ; module 11, seconde partie, codé par L53 qui crée `exercices_comptables`) : `lien.terminer` du côté du client, et `lien.cases` ou `lien.etablissements` quand ils retirent un accès exigé, font d'abord la reprise de chaque exercice confié au cabinet sans FEC remis, après la confirmation qui le dit, puis le retrait, dans la même transaction ; `lien.terminer` du côté du cabinet n'écrit rien dans la société (l'exercice devient « à reprendre »).
- Copie au rattachement (LP-66, ajoutée au module 16, complétée au module 17) : `rattachement.repondre` et `lien.accepter`, quand ils rattachent une déclaration à son cabinet, copient dans leur transaction le travail de l'expert-comptable déclaré dans le dossier du client.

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
  - `dossier.creer` et la date de création (correction 4d du plan comptable) : le répertoire donne le 15/03/2026, `dossiers_cabinet.date_creation` vaut le 15/03/2026 ; sans date au répertoire, nulle ; un SIREN inscrit dont la société a une autre date de création : la date du répertoire, jamais celle de la société, et le même résultat que pour un SIREN libre ; un foyer fiscal : nulle ;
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

**Tables mises en service (3)** : `partages_dossier`, `referentiel_partages_dossier`, `comptes_expert_comptable`. 4 unicités, 6 clés, 5 déclencheurs, dont 3 nommés.

**Nettoyage de `cahier/2`.** `referentiel_partages_dossier` : liste « - Lignes : » des cinq partages (`cabinets.md`).

**Déclencheurs nommés à écrire (3)** : `partages_dossier_d_un_lien_actif`, `comptes_expert_comptable_coherents`, `partages_dossier_banque_d_un_exercice_tenu_par_le_cabinet` (lit `exercices_comptables`, module 11 : « Qui tient la comptabilité » ; déjà dans `cahier/2` ; ajouté à cette liste par la correction 4b du plan comptable).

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
- Partages : `partage.accorder`, `partage.retirer` (propriétaire) ; retirer la banque en lecture seule d'un lien qui tient un exercice sans FEC remis fait d'abord sa reprise, après la confirmation (`comptabilite.md` ; module 11, seconde partie).
- Déclaration : `expert_comptable.declarer`, `expert_comptable.personne_ajouter`.
- Comptes de l'expert-comptable :
  - `expert_comptable.compte.suspendre`, `expert_comptable.compte.reactiver`, `expert_comptable.compte.retirer`, `expert_comptable.compte.reintegrer`, `expert_comptable.compte.redonner_acces` ;
  - `expert_comptable.mot_de_passe.choisir` (espace `lien`).
- `rattachement.automatique` : planificateur, à la vérification d'un cabinet, LP-52 ; la copie du travail de l'expert-comptable déclaré (LP-66) s'y ajoute au module 16.

**Écrans à rebrancher.**
- `app-compta.js` : `tVentesAchats` (LP-39 ; les rachats y sont des pièces sous « Factures d'achat », S130).
- `app-cab.js` : `tPieces`, `tRecDep` (partie lecture).
- `app-cabr2.js` : `pgChargesClient` (LP-30), `pgTvaClient` (LP-34), `pgTelechargerCab` (LP-28).
- `app-cabr.js` : `pgDashCab` (LP-38, LP-34).
- `app-zip.js` : ZIP du cabinet.
- `app-real4.js` : `pgSocCabinet`, partie expert-comptable déclaré.
- Écrans nouveaux des comptes de l'expert-comptable déclaré (S139), avec leurs images.
- Écran nouveau « Stock et chiffres » (décision de l'éditeur du 09/12/2026) : dans le dossier d'un client lié (LP-39) et dans « Ventes et achats » de l'expert-comptable déclaré (LP-25), en lecture seule : le stock de chaque établissement ouvert, article par article (désignation, référence, quantité, valeur au coût moyen pondéré), à la date choisie ; les chiffres du client par mois et par année (ventes, achats, charges, TVA, stock), sur les seuls établissements ouverts ; aucun bouton de comptage, de casse ni d'ajustement ; passer d'un mois, d'une année ou d'un établissement à l'autre dans la période chargée est un geste d'affichage, sans appel ; choisir une autre date du stock est une lecture ; image à faire accepter avant le code.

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
  - LP-29 reste introuvable pour tous (LP-65) ;
  - stock et chiffres (LP-39, LP-25) : lus sans case, même toutes les cases décochées ; un établissement non ouvert n'a ni stock ni part dans les chiffres ; la valeur à une date égale « Stock à une date » de la société ; aucun geste de stock n'est permis à un compte du cabinet ni à `EC` (refus, sans rien écrire) ; lien terminé : introuvable.
- Navigateur : chaque écran du cabinet sur un client lié, une case décochée, un lien terminé ; les écrans de `EC` ; « Stock et chiffres » : passer d'un mois ou d'un établissement à l'autre dans la période chargée, zéro appel ; une autre date du stock, une lecture.

**`cahier/6`** : les règles des 3 tables ; la section « Ce que la maquette ne prouve pas » reçoit `AccesDesCabinets` de PILIQI et ses tests d'isolation SQL.

**`cahier/5`** : L49 et L50.

---

### Module 15 · Échanges entre le cabinet et le client lié (M18) et « Mon cabinet »

**Phase de `cahier/5`** : 3.8 (L52, messagerie et « Mon cabinet ») et 3.9 (L70, vue miroir et fin de liaison, M18).

**Tables mises en service (8).**
- Partie 4 : `suivis_pieces_cabinet`, `questions_pieces`.
- Partie 14 : `pieces_deposees`, `documents_remis`, `questions_dossier`, `demandes_documents`, `fils_messages`, `messages`.

Avant nettoyage : 13 unicités, 52 clés, 9 contrôles, 15 déclencheurs, dont 9 nommés.

**Nettoyage de `cahier/2`.**
- `suivis_pieces_cabinet` : l'état « Traitée » (S130).
- `documents_remis` : la remise au fil de l'eau de l'écart 2 (module 13), avec la liste des natures remises (livrables, doubles des bulletins, registres légaux, bénéficiaires effectifs).
- `fils_messages` et `messages` : qui voit un fil (S163).

**Déclencheurs nommés à écrire (9).**
- `fils_messages_ouvert_par_le_cabinet_ou_le_client_lie` (nommé dans `cahier/2` au module 1, garde de la clé simple déclarée `ouvert_par`, codé ici)
- `messages_auteur_du_cabinet_ou_du_client_lie` (nommé dans `cahier/2` au module 1, garde de la clé simple déclarée `auteur_id`, codé ici)
- `questions_dossier_reponse_du_client_lie` (nommé dans `cahier/2` au module 1, garde de la clé simple déclarée `repondue_par`, codé ici)
- `suivis_pieces_cabinet_lien_actif_et_case_cochee`
- `questions_pieces_reponse_d_un_compte_qui_voit_la_piece`
- `pieces_deposees_jamais_modifiees`
- `pieces_deposees_gardee_une_fois_comptabilisee`
- `documents_remis_seule_la_lecture`
- `documents_remis_fec_d_un_exercice_tenu_par_le_cabinet` (troisième contrôle, A9 ; codé par L67, qui remet le FEC : refuse un FEC remis pour un exercice qui n'est pas en tenue cabinet_lie par ce lien, ou qui est repris, sous le verrou de la ligne de `exercices_comptables` que prend aussi la reprise)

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

34 unicités, 97 clés, 23 contrôles (`parametres_fiscaux_dossier_regime_tva_connu` compris, écrit à la correction 4b du plan comptable, et `parametres_fiscaux_dossier_rythme_du_reel`, écrit à la correction 4d), 17 déclencheurs, dont 8 nommés.

**Nettoyage de `cahier/2`.**
- `vigilances_lcbft` : ÉQUIPE 5.3 (décidée par le signataire au moment de la décision, aucune colonne de déclaration de soupçon).
- `lettres_mission` : signée par le signataire du dossier et, côté client, par le propriétaire avec la double authentification (`suite-T1.md`).
- `pcg_comptes` : liste « - Lignes : » limitée, dans la maquette, aux comptes qu'elle utilise ; PILIQI charge le plan entier (même règle que la NAF, module 2).
- `parametres_fiscaux_dossier` (correction 4b du plan comptable) : le contrôle `parametres_fiscaux_dossier_regime_tva_connu` limite la valeur du paramètre `regime_tva` aux cinq valeurs du régime de TVA d'une société (`regimes_tva_societe_regime_connu` : reel_normal, franchise_en_base, simplifie_agricole, remboursement_forfaitaire_agricole, activite_exoneree) ; les autres paramètres n'en sont pas touchés ; correction 4d du plan comptable : la colonne `rythme_ca3` (mensuel ou trimestriel), sur la ligne `regime_tva` du réel normal seulement, choisie sans valeur par défaut (contrôle `parametres_fiscaux_dossier_rythme_du_reel`), datée et en ajout seul comme celle d'une société (`tva-exigible-et-regimes.md`, « Régime de TVA daté ») : chaque changement du rythme ajoute une ligne `regime_tva` datée qui recopie le régime, et la CA3 du dossier se prépare au rythme en vigueur pour sa période ; le rythme d'un client lié se lit dans les réglages fiscaux communs de la société par LP-37, jamais dans ce paramètre.
- Écritures bâties depuis les pièces et copie au rattachement (module 11, seconde partie ; LP-66) : `ecritures.origine` prend `copie_expert_comptable` ; `ecritures` reçoit `piece_uuid` (uuid de la pièce ou du document, sans clé vers la société) et `piece_rang`, avec l'unicité (dossier_id, exercice_id, piece_uuid, piece_rang) où piece_uuid IS NOT NULL ; `ecritures`, `lettrages` et `pieces_dossier` reçoivent `copie_source_uuid` nul, avec l'unicité (dossier_id, copie_source_uuid) où il n'est pas nul ; `pieces_dossier.origine` prend `copie_expert_comptable` ; chaque phrase dit que ces lignes ne visent la société par aucune clé.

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

**Lectures permises** : LP-49, partie exercices, écritures (brouillards marqués « en cours »), banque et lettrage, pour « Mon cabinet » ; LP-66, créée ici : la copie du travail de l'expert-comptable déclaré au rattachement (exercices, écritures, lettrages, charges), complétée au module 17.

**Gestes.**
- Dossier : `exercice.ouvrir`, `parametres_fiscaux_dossier.regler` (au réel normal, le régime avec le rythme de la CA3, une nouvelle ligne datée à chaque changement ; correction 4d du plan comptable), `lettre_mission.signer`, `mission.ajouter`.
- Vigilance : `vigilance.decider`, `beneficiaire.noter`.
- Plan et tiers : `compte.ajouter`, `tiers.ajouter`.
- Écritures :
  - `ecriture.saisir`, `ecriture.valider` ;
  - `ecriture.extourner` : une erreur se corrige par une extourne, RG-BD-07 ;
  - `lettrage.faire`, `lettrage.defaire`.
- Pièces : `piece.affecter`, `proposition.accepter`, `regle.creer`, `modele.creer`, `import.ecritures`.
- Banque : `releve.importer`, `rapprochement.faire`.
- Écritures du dossier bâties depuis les pièces (EF-M01-15 redéfinie ; décisions de l'éditeur du 09/12/2026, `comptabilite.md` ; module 11, seconde partie) : `ecritures.reprendre_documents`, par le collaborateur comptable ou le chef de mission, pour un exercice que le client lié confie au cabinet (tenue « Tenue par mon cabinet », lue par LP-37) : pour chaque pièce de l'exercice que le lien ouvre (LP-39 : factures et tickets, paiements, avoirs, clôtures de caisse, factures d'achat, avoirs fournisseur ; LP-30 : charges), une pièce du dossier (`pieces_dossier`, origine `ventes_et_achats` ou `charge`) et son écriture proposée, calculée par `base/calculs/ecritures.js` depuis les montants que la pièce porte, avec la correspondance de comptes du module 11, que le cabinet valide (`proposition.accepter`) ; la banque partagée (LP-40) se rapproche par `releve.importer` et `rapprochement.faire` ; le stock de clôture et les chiffres par mois viennent de LP-39 (stock et chiffres, sans case) ; le dossier ne lit jamais `ecritures_societe` ni les écritures que la société calcule, et n'écrit rien dans la société ; chaque écriture bâtie ou copiée porte l'uuid de sa pièce et son rang dans la pièce, uniques dans l'exercice du dossier : une pièce n'y entre qu'une fois, et une pièce déjà couverte par une écriture copiée au rattachement n'est pas reprise ; ses à-nouveaux viennent de la copie, ou du FEC de l'exercice précédent que le propriétaire dépose (`pieces_deposees`) et que le cabinet importe (`import.ecritures`) ; refusée pour un exercice que le client ne confie pas au cabinet (« Cet exercice n'est pas confié à votre cabinet. »).
- Copie du travail de l'expert-comptable déclaré au rattachement (`cabinets.md` ; LP-66 ; décision de l'éditeur du 09/12/2026) :
  - quand : dans la transaction du geste qui rattache une déclaration à son cabinet, de l'un de ses trois chemins : `rattachement.automatique` (planificateur, module 14), `rattachement.repondre` (le propriétaire de la société accepte la demande du cabinet, module 13), `lien.accepter` (le propriétaire du cabinet accepte la désignation faite par le propriétaire d'une société qui a une déclaration en cours de ce SIREN, module 13) ; ce module ajoute la copie aux trois gestes et le module 17 la complète ; si la copie échoue, le rattachement n'a pas lieu ;
  - ce qui est lu, depuis le contexte de la société, par LP-66 seule, dans le périmètre de ce que l'expert-comptable déclaré pouvait lire : la comptabilité générale de chaque exercice tenu dans PILIQI (jamais un exercice tenu hors de PILIQI, ni un exercice tenu par un autre cabinet, dont le FEC remis n'est pas son travail), limitée aux établissements de la déclaration et à la société sans établissement (en attente de la réponse de l'éditeur à Q1, QE17 ; sens le plus sûr pour l'isolation, troisième contrôle, B2) : les écritures, générées comprises, d'un établissement de la déclaration ou de la société, sauf une écriture de la société qui cite un établissement hors de la déclaration (affectation bancaire d'une facture d'un tel établissement, `411` d'un de ses clients et `CompAuxLib`, reclassement en `416` ou `462`, facture à établir, ligne de cession, à-nouveaux de ses clients), les lettrages dont toutes les lignes sont copiées, et jamais un FEC archivé dont la colonne `CodeEtbt` cite un autre établissement ; les charges de « Toute la société » et des établissements de la déclaration, avec leurs pièces ; les déclarations de TVA de la société ;
  - destinations (ce module) : chaque exercice → `exercices_dossier` (mêmes dates ; `clos` s'il est clos dans la société) ; les écritures validées → `ecritures` et `lignes_ecriture`, origine `copie_expert_comptable`, avec leur journal, leur numéro, leurs dates (`EcritureDate`, `ValidDate`), leur libellé et leur pièce : toutes celles d'un exercice clos, telles que son FEC archivé ; pour l'exercice en cours, les écritures enregistrées validées et les écritures générées des seuls mois figés, qui ont leurs numéros définitifs (celles des mois ouverts, aux numéros provisoires, ne se copient pas : le dossier les bâtit depuis les pièces si le client lui confie l'exercice) ; les journaux et les comptes qu'elles citent, créés dans le dossier s'ils n'y sont pas ; les lettrages → `lettrages` et `lignes_lettrage` ; chaque charge, son fichier copié → `pieces_dossier` (origine `copie_expert_comptable`, statut `comptabilisee`, `lecture` portant le fournisseur figé, le numéro, la date et les montants de chaque ligne) ;
  - destinations (module 17) : immobilisations → `immobilisations` et `annuites_amortissement` ; clôtures → `clotures_exercice_dossier` ; FEC archivés (`fec_societe`) → `fec_generes` (motif `archive`, le fichier copié, son empreinte gardée) ; comptes annuels et liasse (`etats_annuels_societe`) → `plaquettes` (nature `comptes_annuels`, publiée) et `declarations_fiscales` avec `valeurs_declaration` ; CA3 notées (`ca3_societe`, `source` notee, la note que nulle autre ne remplace, LP-64 ; jamais une copie de la CA3 qu'un cabinet lié a télétransmise), crédits de départ (`credits_de_tva`, LP-35) et remboursements de crédit (`remboursements_credit_tva`, ceux que portent ces notes) → `declarations_fiscales` (formulaire `3310-CA3`, ou celui de la déclaration annuelle notée, statut `deposee_par_la_societe`, montant dû ou crédit) ; comptes annuels, liasse et FEC archivés seulement quand la déclaration couvre tous les établissements (Q1, QE17) ;
  - jamais copiés : un brouillard, un document, une fiche, le stock hors des écritures, une donnée d'un établissement hors de la déclaration, les opérations bancaires (leur affectation n'entre que par ses écritures), rien d'une autre société ;
  - auteur : chaque ligne copiée garde les noms figés de la société (auteur, validation, clôture) ; ses colonnes de compte non nulles, qui visent un compte du cabinet, prennent le propriétaire du cabinet ; `copie_source_uuid` garde l'uuid de la ligne copiée (ou du document d'une écriture générée), pour mémoire, sans aucune clé vers la société, et l'unicité (dossier, `copie_source_uuid`) refuse une seconde copie ;
  - journal d'audit : une entrée dans chacune des deux sociétés, catégorie « opérations », avec le nombre de lignes copiées par sorte, jamais leur contenu ;
  - la tenue : la copie ne change la tenue d'aucun exercice de la société, qui reste au choix du propriétaire (`comptabilite.md`) ; s'il confie ensuite au cabinet l'exercice en cours (exception de `exercices_comptables_tenue_avant_la_premiere_saisie`), le dossier le continue depuis les pièces que la copie ne couvre pas, ses numéros suivant, dans chaque journal, ceux des écritures copiées.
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
  - `parametres_fiscaux_dossier_regime_tva_connu` (correction 4b du plan comptable) : `regime_tva` à chacune des cinq valeurs du régime d'une société, permis ; `reel_simplifie`, `franchise`, une valeur vide ou en majuscules (`REEL_NORMAL`), refusés ; un autre paramètre (`regime_benefices`, `imposition`) à une valeur hors de cette liste, permis ; isolation : le paramètre d'un dossier d'un autre cabinet jamais lu ; le régime simplifié d'imposition n'a plus de valeur : un dossier au régime simplifié jusqu'au 31/12/2026, ou jusqu'à la clôture de son exercice ouvert en 2026, se paramètre comme une société (recette R21 et EF-M01-03 réécrites, correction 4c du plan comptable) : `regime_tva` reel_normal, avec son rythme, daté du lendemain, le 01/01/2027 au trimestriel pour R21, le lendemain de la clôture pour un exercice décalé (clôture le 31/03/2027 : le 01/04/2027), permis ; `reel_simplifie` à toute date, refusé ; sa dernière CA12 ou CA12E bornée comme pour la société (`declarations_fiscales_derniere_ca12_du_dossier`, module 17) ;
  - `parametres_fiscaux_dossier_rythme_du_reel` (correction 4d du plan comptable) : `regime_tva` reel_normal avec `rythme_ca3` mensuel ou trimestriel, permis ; reel_normal sans rythme, refusé ; un rythme sur une ligne `regime_tva` franchise_en_base ou simplifie_agricole, ou sur un autre paramètre (`imposition`), refusé ; `MENSUEL`, `annuel` ou une valeur vide, refusés ; R21 : reel_normal trimestriel daté du 01/01/2027, puis reel_normal mensuel daté du 01/04/2027, permis, la ligne du 01/01/2027 restant telle quelle ; une modification ou un effacement d'une ligne, refusés (ajout seul) ; une seconde ligne `regime_tva` à la même date, refusée (unicité) ; isolation : le paramètre d'un dossier d'un autre cabinet jamais lu ;
  - un rôle sans « production » est refusé ;
  - un membre sans rôle sur le dossier ne lit rien du dossier ;
  - « Mon cabinet » ne montre ni la vigilance, ni la rentabilité, ni les notes internes ;
  - le CSV est désamorcé et inscrit au journal d'audit du client ;
  - écritures bâties depuis les pièces : pour un exercice confié, chaque pièce que le lien ouvre donne son écriture une fois et une seule, égale à celle que la société calcule pour le même document (même correspondance, mêmes montants) ; une pièce d'un établissement non ouvert ou d'une case décochée n'entre pas ; aucune requête du geste ne lit `ecritures_societe` ni une table de la partie 11 de `cahier/2`, et aucune ligne de la société ne change (instantané de la société avant et après, égal) ; refusée pour un exercice non confié ;
  - copie au rattachement (LP-66), pour chacun des trois gestes : les écritures, lettrages et charges de la société arrivent dans le dossier, avec leurs numéros et leurs noms figés ; une charge d'un établissement hors de la déclaration, un brouillard, un exercice tenu hors de PILIQI ou par un autre cabinet ne sont pas copiés ; avec une déclaration qui n'ouvre que l'établissement A d'une société de deux établissements (troisième contrôle, B2 ; en attente de la réponse de l'éditeur à Q1, QE17) : une écriture générée d'une facture de B, et l'affectation bancaire de la société qui solde cette facture (`411` du client de B, son `CompAuxLib`), ne sont pas copiées ; un lettrage qui réunit une ligne de A et une ligne de B n'est pas copié, un lettrage des seules lignes de A l'est ; un FEC archivé dont la colonne `CodeEtbt` cite B n'est pas copié, ni les comptes annuels ni la liasse (cas joué au module 17, qui crée leurs tables de destination) ; avec une déclaration de tous les établissements, tout est copié ; les écritures générées des mois ouverts de l'exercice en cours ne le sont pas ; rien d'une autre société n'est lu (une seconde société du même SIREN de cabinet déclaré, avec ses écritures, reste intacte et absente du dossier) et aucune ligne de la société ne change ; une copie qui échoue annule le rattachement ; une seconde copie de la même ligne est refusée ; le journal d'audit des deux sociétés a son entrée ; la tenue de chaque exercice de la société reste celle d'avant ; l'exercice en cours copié, confié ensuite au cabinet, se continue depuis les pièces sans compter deux fois une pièce copiée, et le passage est refusé dès qu'une écriture de la société y a été validée après le rattachement ; concurrence : un rattachement automatique et une acceptation par le propriétaire en même temps ne copient qu'une fois (groupe `concurrence`) ;
  - plan de comptes : `pcg_comptes` mis en service, la racine de chaque compte de la correspondance du module 11 (son plus long préfixe) est revérifiée contre cette table, et chaque subdivision de PILIQI a son parent dans la table.
- Navigateur : chaque geste de la saisie, du lettrage, de la banque, des pièces ; régler le régime de TVA et le rythme de la CA3 d'un dossier, et changer le rythme ; la vue miroir côté client.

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

35 unicités, 89 clés, 13 contrôles, 19 déclencheurs, dont 5 nommés.

**Nettoyage de `cahier/2`.**
- `signatures_electroniques` (ÉQUIPE 5.3) : nom, qualité, n° d'inscription et conseil régional du signataire figés, n° d'inscription du cabinet figé, empreinte du PDF.
- `travaux_inventaire` (inventaire, M10) : les types, les comptes, les montants, la période et le prorata, la suite d'une provision et sa variation de `travaux_inventaire_societe` (module 11, seconde partie), avec les mêmes contraintes ; son `uuid` ; ses statuts `propose`, `a_decider`, `valide`, `ecarte` ; l'auxiliaire du dossier ; le type `creance_douteuse` devient `reclassement_creance` et `depreciation_creance`, et `conges_payes` une charge à payer en `4282`, `4382` et `44811` ; les types `avoir_a_recevoir` et `avoir_a_etablir`, les comptes du PCG 2026 et la variation par compte de stock, comme la société (troisième contrôle, A1, A4, M4) ; `montant_ouverture`, le solde d'ouverture d'une provision ou d'une dépréciation venue des à-nouveaux du dossier sans travail de l'exercice précédent du dossier (A2) ; le stock `37` du client se lit par LP-39 à la date de clôture et se fige à la validation, le cabinet ne comptant ni ne changeant jamais le stock (décision de l'éditeur du 09/12/2026, 99d0e18a), et les stocks `31` à `35` se saisissent depuis leur état d'inventaire (proposition de Q5, QE21) ; deux déclencheurs nommés : `travaux_inventaire_suite_de_l_exercice_precedent`, `travaux_inventaire_ecriture_de_son_travail`.
- Copie au rattachement (LP-66) : `immobilisations`, `clotures_exercice_dossier`, `fec_generes`, `plaquettes` et `declarations_fiscales` reçoivent `copie_source_uuid` nul, avec l'unicité (dossier_id, copie_source_uuid) où il n'est pas nul, sans clé vers la société ; `declarations_fiscales.statut` prend `deposee_par_la_societe`.
- `declarations_fiscales` (recette R21 et EF-M01-03 réécrites, correction 4c du plan comptable ; `tva-exigible-et-regimes.md`, « Fin du régime simplifié ») : le déclencheur nommé `declarations_fiscales_derniere_ca12_du_dossier` borne la dernière CA12 et la dernière CA12E d'un dossier sans client lié (formulaire `3517-S`, hors copie au rattachement) comme `ca3_societe_declaration_de_son_regime` celles d'une société : la CA12 commence le 01/01/2026, ou le jour de la création de l'entreprise du dossier quand il tombe en 2026 (`dossiers_cabinet.date_creation`, lue au répertoire Sirene par `dossier.creer`, module 13 ; sans date, le 01/01/2026), et finit le 31/12/2026, ou la veille du régime qui la suit quand il prend effet en 2026 (la première ligne `regime_tva` de `parametres_fiscaux_dossier` dont la `date_effet` tombe en 2026 après son premier jour) ; la CA12E couvre l'exercice du dossier ouvert en 2026 et clos entre janvier et novembre 2027 (`exercices_dossier`, de son premier à son dernier jour) ; tout autre `3517-S` est refusé ; pour un client lié, `declaration.preparer` applique les mêmes bornes, le régime et la date de création lus par LP-37, et la copie à l'accusé les retrouve dans `ca3_societe_declaration_de_son_regime`.

**Déclencheurs nommés à écrire (5 de `cahier/2`, et 1 que ce module y ajoute)** : `declarations_fiscales_accord_du_proprietaire` (garde de la clé simple déclarée `accord_par`), `valeurs_declaration_d_une_declaration_en_preparation`, `signatures_electroniques_signataire_du_cabinet_ou_du_client_lie` (nommé dans `cahier/2` au module 1, garde de la clé simple déclarée `signataire_id`, codé ici), `travaux_inventaire_suite_de_l_exercice_precedent`, `travaux_inventaire_ecriture_de_son_travail`, `declarations_fiscales_derniere_ca12_du_dossier` (absent de `cahier/2` : ce module l'y ajoute ; correction 4c du plan comptable).

**Lectures permises.**
- LP-41 : identité légale d'un client lié, pour créer sa fiche client dans l'établissement du cabinet, depuis la lettre de mission.
- LP-49, partie déclarations en préparation et leur accord, révision, clôture, temps passé, livrables en cours.
- LP-66 complétée : la copie, au rattachement, des immobilisations, des clôtures, des FEC archivés, des comptes annuels et de la liasse, et des déclarations de TVA de la société (module 16).
- LP-67 : à l'accusé de la DGFiP d'une CA3 que le cabinet lié a télétransmise pour un client, la transmission, sa déclaration et ses cases, lues dans le cabinet, filtrées par lui et par la transmission, et copiées dans la société cliente du lien par la tâche `declaration.accuse_recu`, jamais par un geste du cabinet (L60).
- LP-68 (correction 4c du plan comptable, élargie à la correction 4d ; `isolation-et-lectures.md`, espace du cabinet) : pour préparer la CA3 d'un client lié, pour les membres de l'équipe du dossier qui la préparent (collaborateur comptable et chef de mission), l'état de suspension ou de résiliation de la société, le seul fait qu'elle a noté une CA3 pour une période, et chaque remboursement demandé par une CA3 de la société, télétransmise par ce cabinet ou notée, avec la décision notée sur lui (la période et le montant de la demande, la date de la décision, l'instant de sa note, ses quatre parts et la période de son report), lus dans la société par le lien actif ; une demande annulee n'est pas rendue ; lue par `declaration.preparer`, `declaration.valeur`, l'envoi au client et `declaration.transmettre` (L60).

**Gestes.**
- Déclarations :
  - `declaration.preparer`, `declaration.valeur` ; la CA3 se prépare au rythme en vigueur pour sa période (correction 4d du plan comptable) : pour un dossier sans client lié, celui de `parametres_fiscaux_dossier` (`rythme_ca3` de la ligne `regime_tva` du réel normal), pour un client lié, celui de la société lu par LP-37 ; mensuelle sur un mois civil, trimestrielle sur un trimestre civil, toute autre période refusée ;
  - `declaration.accord` : le propriétaire de la société, dans « Mon cabinet », avec la double authentification, ou une question à la place ; après une transmission de la propriété, le nouveau propriétaire ;
  - le circuit de `charges-et-tva.md` : à préparer, préparée (collaborateur comptable ou chef de mission), validée et envoyée au client (chef de mission), accord, télétransmise (chef de mission, au titre du mandat du signataire), accusé de réception de la DGFiP, visible dans les deux espaces ; rien ne part sans signataire valable ; la déclaration annuelle du régime simplifié agricole suit le même circuit sur l'année ; aucune déclaration pour une société sans établissement d'un territoire de la TVA, ni en franchise, au remboursement forfaitaire agricole ou en activité exonérée ;
  - `declaration.transmettre` (EDI simulé), refusé pour une CA3 dont la ligne 22 n'est plus celle que donnent la chaîne et les décisions lues par LP-68 pour sa période (correction 4d du plan comptable), refusé dès la suspension, la résiliation, la révocation ou la fermeture de la société cliente (`charges-et-tva.md`) ;
  - suspension et levée (`charges-et-tva.md`, « Société suspendue, résiliée, révoquée ou close » ; correction 4b du plan comptable) : pendant la suspension de la société cliente, `declaration.preparer`, `declaration.valeur`, l'envoi au client, `declaration.accord` et `declaration.transmettre` sont refusés, même pour une période antérieure, l'état de la société lu par LP-68 ; après la levée, chaque période qui n'a dans PILIQI ni CA3 déposée, ni note, ni copie se prépare de nouveau comme avant la suspension, une période finie avant la levée comprise ; une période dont la transmission a été rejetée se prépare de nouveau ; une période déjà copiée (une transmission acceptée de ce dossier pour elle, lue dans le cabinet) ou déjà notée par la société est refusée à la préparation, à l'envoi au client et à la télétransmission, le seul fait de la note lu par LP-68 (correction 4c du plan comptable), et L60 code ce refus ;
  - ligne 22 de la CA3 que le cabinet prépare (`charges-et-tva.md`, « Report du crédit de TVA » ; corrections 4c et 4d du plan comptable) : `declaration.preparer` ajoute à la ligne 22 la part refusée en la forme de chaque décision notée, lue par LP-68, dont la période du report est celle de la CA3, une seule fois, que la demande soit portée par une CA3 que ce cabinet a télétransmise ou par une note de la société ; jamais selon l'instant de la note ni celui de la préparation ; une demande annulee ne compte pas ;
  - `declaration.reprendre_apres_decision` (origine `systeme` ; correction 4d du plan comptable) : quand `remboursement_credit_tva.noter_decision` note une part refusée en la forme dans une société qui a un lien actif, la tâche, lancée après sa transaction avec le lien et la période du report, que LP-68 rend déjà au cabinet, fait dans sa propre transaction, dans le cabinet du lien, filtrée par lui et par le dossier du lien : la CA3 de cette période, préparée et pas encore télétransmise (`declarations_fiscales.statut` en_preparation, a_accorder, question ou accordee), revient à reprendre : statut en_preparation, accord effacé (`accord_par`, `accord_par_nom`, `accord_le`), et l'« À faire » de l'équipe du dossier et celui du propriétaire de la société le disent ; `declaration.preparer` la reprend, sa ligne 22 portant la part, et le propriétaire donne de nouveau son accord ; une CA3 déjà télétransmise (transmise ou acceptee) ne change pas, et la tâche lève une alerte dans l'« À faire » du propriétaire de la société et du chef de mission du dossier ; elle ne lit rien d'autre de la société, n'écrit rien dans la société, ne touche ni un autre dossier ni un autre cabinet, et ne fait rien quand le lien n'est plus actif ; ce n'est jamais un geste de la société dans le cabinet ;
  - `declaration.accuse_recu` (origine `systeme`, l'EDI simulé rendant l'accusé de la DGFiP) : pose `transmissions_edi.statut` (acceptee ou rejetee), `accuse` et `accuse_le`, et la déclaration à acceptee ou rejetee ; puis, dans sa propre transaction, pour une CA3 ou une déclaration annuelle acceptée, la copie dans la société cliente (`ca3_societe`, `source` deposee_par_le_cabinet ; `charges-et-tva.md`, `cabinets.md` ; QE18 tranchée) : le formulaire (3310-CA3 donne ca3, 3517-AGR-SD ca12a, 3517-S ca12 ou ca12e selon sa période), la période, la ligne 26, la ligne 27 et la TVA nette due (cases 26, 27 et 28 de `valeurs_declaration`, une case absente valant 0 ; la ligne 26 : Q1 du quatrième contrôle), les acomptes imputés d'une déclaration annuelle, la date de dépôt écrite dans l'accusé, l'instant de l'accusé, le fichier de l'accusé copié dans la société, le lien et l'identifiant de la transmission ; la tâche lit, par LP-67 seule, la société du cabinet filtrée par elle et par la transmission, écrit dans la société cliente du lien du dossier filtrée par elle, se rejoue sans doublon (`ca3_societe_une_copie_par_transmission`), rejoue un conflit d'unicité de la même période en relisant la période, ne copie jamais un accusé antérieur à celui de la dernière copie de la période (elle finit alors sans alerte), et lève une alerte dans l'« À faire » du propriétaire de la société et du chef de mission du dossier à tout autre refus de la base ; avec une ligne 26 positive, elle écrit dans la même transaction la demande de remboursement de la copie (`remboursements_credit_tva`, sans auteur, demandée à la date de dépôt de l'accusé), ou, quand la copie remplace une ligne de la même ligne 26, lui fait suivre la demande de cette ligne, sa décision gardée (correction 4c du plan comptable) ; quand la ligne 26 change, elle annule la demande de la ligne remplacée, avec sa décision si elle en a une, gardées en historique, et écrit la nouvelle demande, sans décision, quand la nouvelle ligne 26 est positive : la copie, la CA3 acceptée par la DGFiP, n'est jamais refusée pour une décision notée (correction 4d du plan comptable) ; ce n'est jamais un geste du cabinet ; la copie s'inscrit au journal d'audit de la société au nom de PILIQI, et lui reste à la fin du lien ; une transmission envoyee, deposee ou rejetee ne copie rien.
- Immobilisations : `immobilisation.ajouter`, `amortissement.calculer`.
- Inventaire : `inventaire.saisir`, `inventaire.valider` (l'écriture du dossier par `base/calculs/inventaire.js`), `inventaire.mettre_a_decider`, `inventaire.ecarter`, l'extourne au premier jour de l'exercice suivant du dossier ; `inventaire.saisir` et `inventaire.valider` refusent un `montant_tva` non nul (facture non parvenue, avoir à recevoir, facture à établir, avoir à établir) quand le client est en franchise en base, au remboursement forfaitaire agricole ou en activité exonérée au dernier jour de l'exercice du dossier : le régime d'un client lié se lit dans ses réglages fiscaux communs par LP-37, celui d'un dossier sans client lié dans `parametres_fiscaux_dossier` (paramètre regime_tva), aucun déclencheur de `travaux_inventaire` ne lisant la société du client (D2 et Q3 du quatrième contrôle) ; le travail de stock lit par LP-39 les stocks des établissements que le lien ouvre, à la date de clôture, sans les compter ni les changer.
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
- FEC du dossier : par `base/calculs/fec.js`, écrit au module 11 (seconde partie, export de la société), auquel ce module ajoute les à-nouveaux en tête et les écritures d'inventaire du dossier ; aucun second format ni second contrôle. Pour un exercice que le client confie au cabinet (« Tenue par mon cabinet », `comptabilite.md`), ce FEC est celui de la société, au nom `<SIREN du client>FEC<AAAAMMJJ>.txt` : les seules écritures du dossier, bâties depuis les pièces (module 16), copiées au rattachement s'il y en a, et ses à-nouveaux et écritures d'inventaire, numérotées par le dossier sans rupture dans chaque journal ; à la sixième étape de la clôture du dossier, dans la même transaction, le cabinet le remet au client : il se copie dans la société (`documents_remis`, nature `fec`, un seul par exercice), où le propriétaire ou l'expert-comptable déclaré le télécharge ; la société n'en produit aucun pour cet exercice (décision de l'éditeur du 09/12/2026 ; CS1) ; un exercice que la société a repris (fin du lien ou accès retiré avant la remise) ne reçoit plus de FEC du cabinet.
- Code commun avec la société : `immobilisation.ajouter`, `amortissement.calculer`, la clôture en six étapes, `fec.generer` et la liasse servent aussi à la société en tenue « PILIQI » (module 11, seconde partie : `immobilisation_societe.ajouter`, `amortissement.calculer`, la clôture de `exercices_comptables`, `fec_societe.produire`, `etats_annuels_societe.produire`), par les mêmes fonctions de `base/calculs/`, chacune sur les tables de sa portée.

**Tests.**
- Node :
  - une déclaration ne se transmet pas sans l'accord du propriétaire ;
  - une valeur ne change plus après la préparation ;
  - seul le signataire signe ;
  - le bloc de signature fige ses champs ;
  - une facture d'honoraires naît dans l'établissement du cabinet, jamais dans celui du client ;
  - LP-41 ne copie que dénomination, SIREN, n° de TVA et adresse du siège ;
  - le FEC se génère depuis les écritures validées seules ;
  - le FEC du dossier, écrit par `base/calculs/fec.js` du module 11, porte ses à-nouveaux en tête et ses écritures d'inventaire, et le contrôle de ce fichier rejette un FEC du dossier faussé (écriture déséquilibrée, numéro sauté) ;
  - LP-68 (corrections 4c et 4d du plan comptable ; `isolation-et-lectures.md`, espace du cabinet) : le collaborateur comptable et le chef de mission de l'équipe du dossier d'un client lié lisent, par le lien actif, l'état de la société (active, suspendue ou résiliée ; une société suspendue rend son état, et la préparation est refusée), le seul fait d'une note pour une période (vrai pour une période notée, faux pour une période sans note, faux pour une période qui n'a que la copie du cabinet), et chaque demande non annulee de la société, portée par une CA3 que ce cabinet a télétransmise ou par une note de la société (élargie à la correction 4d), avec sa décision : la période et le montant de la demande, la date de la décision, l'instant de sa note, ses quatre parts et la période de son report ; une demande sans décision rend sa période et son montant seuls ; les champs rendus sont ceux-là seuls : jamais la ligne 27, la TVA nette due ni les acomptes imputés d'une CA3 notée, ni sa date de dépôt (`demandee_le` comprise), son accusé ou son auteur, jamais le compte de la dette imputée ni l'auteur de la décision ; jamais une demande annulee, ni la demande portée par la copie de la CA3 d'un autre cabinet ; refusés, en `Introuvable` sans rien révéler : un autre cabinet, un lien terminé, un membre hors de l'équipe du dossier, le propriétaire du cabinet hors de l'équipe, un assistant et un membre en consultation de l'équipe, qui ne préparent pas la CA3 ; isolation : une autre société cliente du même cabinet jamais lue par le lien de celle-ci ;
  - ligne 22 de la CA3 que prépare le cabinet, et préparation qui revient à reprendre (`charges-et-tva.md`, « Report du crédit de TVA » ; correction 4d du plan comptable ; les tests de la correction 4c, qui suivaient l'instant de la note et celui de la préparation, leurs limites à 9 h 59 et à 10 h 01 comprises, remplacés) : 300 € refusés en la forme par une décision du 15/03 sur la demande de la CA3 de janvier que le cabinet a télétransmise, notée par la société le 20/04 avec la période mars : la CA3 de mars, que le cabinet a préparée le 19/04 et sur laquelle le propriétaire a donné son accord le 19/04, revient à reprendre à la tâche `declaration.reprendre_apres_decision` (statut en_preparation, accord effacé, l'« À faire » de l'équipe et celui du propriétaire de la société le disent) ; `declaration.transmettre` refusé d'ici là ; préparée de nouveau, elle porte les 300 € sur sa ligne 22, une seule fois, puis l'accord et la télétransmission passent, et la liquidation de sa copie n'a pas d'écart ; avril ne les porte pas ; la même décision avec la période avril : la CA3 de mars ne change pas, et celle d'avril les porte ; une décision sur la demande d'une CA3 que la société a notée elle-même (après la levée d'une suspension), avec la période avril : la CA3 d'avril du cabinet la porte ; une décision dont la demande est annulee : aucune CA3 ne la porte ; une part refusée au fond ou imputée, jamais ; une CA3 de mars déjà télétransmise (transmise ou acceptee) : elle ne change pas, et l'alerte se lève dans l'« À faire » du propriétaire de la société et du chef de mission ; isolation : la tâche n'écrit que dans le dossier du lien de la société ; la CA3 de mars d'un autre dossier du même cabinet, d'un autre cabinet, ou d'un dossier dont le lien est terminé, reste telle quelle ; une société sans lien actif : aucune tâche ; une décision notée entre l'accord et la télétransmission, avant le passage de la tâche : `declaration.transmettre` refusé, la ligne 22 n'étant plus celle de la chaîne ;
  - demande de remboursement d'une copie (correction 4c du plan comptable ; `ca3_societe_sa_demande_de_remboursement`) : une CA3 copiée avec une ligne 26 de 1 000 € écrit sa demande dans la transaction de la copie, sans auteur, demandée à la date de dépôt de l'accusé ; une copie qui remplace une note de la même période (après la levée d'une suspension) : la demande de la note la suit, sans auteur, à la date de dépôt de la copie ; après une décision notée sur elle : une copie de même ligne 26 permise, la demande la suit sans changer de date ni de décision ; une copie dont la ligne 26 diffère (999 € ou 1 001 € pour 1 000 €), permise, sans alerte (correction 4d du plan comptable : le refus de la correction 4c et son alerte retirés) : l'ancienne demande et sa décision restent lisibles dans l'espace de la société, annulees, et la nouvelle demande, de 999,00 € ou de 1 001,00 €, n'a pas de décision ; une copie dont la ligne 26 est à 0 qui remplace une note qui en avait une : la demande devient annulee, sans nouvelle demande ; concurrence (groupe `concurrence`) : après la levée d'une suspension, pour une période finie avant la levée, une note et une copie de la même période lancées ensemble, une seule première ligne passe : la note d'abord, la copie, rejouée en relisant la période, la remplace et la demande la suit ; la copie d'abord, la note refusée ; une seule demande dans les deux cas, du montant de la ligne 26 qui reste ;
  - dernière CA12 et dernière CA12E d'un dossier (`declarations_fiscales_derniere_ca12_du_dossier` ; recette R21 et EF-M01-03 réécrites, correction 4c du plan comptable) : un dossier sans client lié au régime simplifié jusqu'au 31/12/2026, exercice civil, `regime_tva` reel_normal trimestriel daté du 01/01/2027 : sa CA12 du 01/01/2026 au 31/12/2026 permise, du 02/01/2026 ou jusqu'au 30/12/2026 refusée, une CA12 qui finit en 2027 refusée ; une entreprise du dossier créée le 15/03/2026 (`dossiers_cabinet.date_creation`) : sa CA12 du 15/03/2026 permise, du 14/03/2026 et du 16/03/2026 refusées ; sans date de création : du 01/01/2026 permise ; un `regime_tva` daté du 01/10/2026 : sa CA12 jusqu'au 30/09/2026 permise, jusqu'au 01/10/2026 refusée ; un exercice du dossier ouvert le 01/04/2026 et clos le 31/03/2027, `regime_tva` reel_normal daté du 01/04/2027 : sa CA12E du 01/04/2026 au 31/03/2027 permise, décalée d'un jour refusée, une CA12E d'un exercice clos le 31/12/2027 refusée ; rythme de la CA3 du dossier (R21 ; correction 4d du plan comptable) : `declaration.preparer` prépare la CA3 du premier trimestre 2027, du 01/01/2027 au 31/03/2027, et refuse une CA3 mensuelle de janvier 2027 ; avec une ligne reel_normal mensuel datée du 01/04/2027, la CA3 d'avril 2027 permise, celle du deuxième trimestre 2027 refusée ; un client lié : le rythme de la société lu par LP-37, jamais le paramètre du dossier ; isolation : l'exercice ou le paramètre d'un dossier d'un autre cabinet jamais lu ;
  - client en « Tenue par mon cabinet » (L65, L67) : le FEC du dossier ne contient que des écritures du dossier, chaque pièce une fois ; sa remise à la sixième étape le copie dans la société (`documents_remis`, nature `fec`), dans la même transaction ; le propriétaire et l'expert-comptable déclaré le téléchargent, un administrateur et tout compte du cabinet depuis l'espace de la société sont refusés ; le FEC de la société pour cet exercice est refusé ; un second FEC remis pour le même exercice est refusé ; une remise pour un exercice repris est refusée ; le lien terminé après la remise laisse le FEC à la société ;
  - copie au rattachement, part du module 17 (LP-66) : immobilisations et annuités, clôtures, FEC archivés (même empreinte), comptes annuels et liasse, CA3 notées et remboursements de crédit arrivent dans le dossier ; rien d'autre de la société n'est lu, aucune autre société n'est touchée ; avec une déclaration qui n'ouvre que l'établissement A d'une société de deux établissements (troisième contrôle, B2 ; en attente de la réponse de l'éditeur à Q1, QE17) : une immobilisation de B n'est pas copiée, une immobilisation de A ou sans établissement l'est ; un FEC archivé dont la colonne `CodeEtbt` cite B, les comptes annuels et la liasse ne sont pas copiés ; avec une déclaration de tous les établissements, tout est copié ; seule la dernière note d'une période de `ca3_societe` est copiée ;
  - copie de la CA3 du cabinet lié à l'accusé (LP-67 ; QE18 tranchée ; L60) : une CA3 télétransmise et acceptée est copiée dans la société cliente (`ca3_societe`, `source` deposee_par_le_cabinet) avec son formulaire, sa période, sa ligne 26 (0 sans case 26), sa ligne 27, sa TVA nette due, la date de dépôt de l'accusé et le fichier de l'accusé ; une CA3 qui demande 1 000 € de remboursement (case 26) et reporte 2 000 € (case 27) : copiée avec `ligne_26` 100 000 et `ligne_27` 200 000, et son écriture est celle du cas 17 quinquies ; la déclaration annuelle du régime simplifié agricole acceptée, copiée en ca12a avec ses acomptes imputés ; rien sans accusé : une transmission envoyee, deposee ou rejetee ne copie rien, et la période reste sans CA3 ; la copie déclare la période (`TvaDeLaPeriode`) et ancre la chaîne par sa ligne 27 ; écriture de liquidation de la copie : générée dans un exercice en tenue piliqi, aucune dans un exercice en tenue cabinet_lie non repris, générée à sa reprise ; une copie au-delà de la borne : aucune écriture, alerte, clôture bloquée, comme une note ; refusés en base : une copie sans lien, sans transmission ou sans instant d'accusé, une copie avec un auteur, une note sans auteur (`ca3_societe_source_et_auteur`), une copie dont le lien n'a jamais été actif, une note d'une période qui a une copie tant que le lien est actif ; isolation : la copie ne s'écrit que dans la société cliente du lien du dossier, jamais dans le cabinet ni dans une autre société ; LP-67 ne rend que la période, la ligne 26, la ligne 27, la TVA nette due, les acomptes imputés, la date de dépôt et l'accusé de la transmission traitée, filtrés par le cabinet qui l'a envoyée et par elle, jamais une transmission d'un autre cabinet ni d'un autre dossier, et aucun geste du cabinet ne l'appelle : appelée hors de la tâche `declaration.accuse_recu` (origine systeme), elle lève `Introuvable` ; une copie qui citerait le lien d'une autre société refusée (clé composée) ; LP-64 la lit dans l'espace de la société par qui y voit la TVA, jamais un administrateur sans la TVA ni un compte du cabinet depuis l'espace de la société ; LP-66 ne copie pas dans le dossier d'un nouveau cabinet une copie d'un cabinet lié précédent ; état de la société : une copie dont l'accusé arrive après la suspension de la société cliente, permise, et la télétransmission après la suspension refusée ; reprise après la levée (correction 4b du plan comptable), société au mensuel suspendue le 15/03 et réactivée le 20/05 : le 19/05, la préparation, la valeur, l'envoi, l'accord et la télétransmission de mars, chacun refusé ; le 20/05, le cabinet prépare, envoie, reçoit l'accord et télétransmet mars, finie avant la levée et sans CA3 : permis, et sa copie arrive à l'accusé ; mars déjà copiée : préparation refusée ; mars déjà notée par la société : préparation, envoi et télétransmission refusés, le seul fait de la note lu par LP-68 (correction 4c du plan comptable) ; une période dont la transmission a été rejetée : préparation de nouveau permise, et note de la société permise ; la chaîne du crédit (règle réécrite, correction 4c du plan comptable) : tant que mars n'est ni déclarée dans PILIQI ni notée et qu'avril ne l'est pas non plus, avril et mai sont des estimations sans crédit reporté ; avril copiée, mars toujours sans CA3 : mai part de la ligne 27 d'avril ; une fois mars copiée, avril encore sans CA3, la ligne 22 d'avril est la ligne 27 de mars ; fin du lien : la copie reste, LP-64 la lit, et une note qui la corrige, avec un motif, est permise ; la même transmission rejouée (accusé reçu deux fois) : une seule copie ; concurrence (groupe `concurrence`) : deux accusés de la même période, celui du 10/06 et celui du 12/06, traités ensemble, puis dans un ordre, puis dans l'autre : à la fin, la copie du 12/06 est la dernière ligne de la période, aucune alerte ; une copie qui remplacerait une copie d'accusé postérieur refusée en base (`ca3_societe_note_valable`) ;
  - `amortissement.calculer` donne la même dotation pour une immobilisation du dossier et pour la même immobilisation de la société (cas 20 du module 11 : 166,67 €) ;
  - inventaire du dossier (L62) : R16 et R17 ; les cas 20 bis, 35 à 41 et 48 à 51 du module 11 rejoués dans un dossier donnent les mêmes lignes ; le cas 42 rejoué dans un dossier dont le premier exercice part d'à-nouveaux importés : la provision ramenée de 5 000,00 à 3 000,00 €, `montant_ouverture` 5 000,00, variation −2 000,00, `1511` débit 2 000,00, `7815` crédit 2 000,00 ; refusés : un `montant_ouverture` quand l'exercice précédent du dossier a un travail validé de même type et même compte, ou au-delà du solde du compte dans les à-nouveaux du dossier (limite : égal, permis), une `variation` autre que `montant` moins `montant_ouverture` ; deux lignes de stock du même compte dans le même exercice du dossier refusées, deux comptes différents permis ; D2 et Q3 du quatrième contrôle, un test par régime et par compte : une facture non parvenue avec `44586` et une facture à établir avec `44587` d'un client lié au réel normal, permises par `inventaire.saisir` et `inventaire.valider` ; en franchise en base, au remboursement forfaitaire agricole et en activité exonérée au dernier jour de l'exercice, refusées, à `montant_tva` 0, permises ; la franchise en vigueur le lendemain du dernier jour, permises ; le régime d'un client d'un autre cabinet ou d'un lien terminé n'est jamais lu (LP-37 filtrée par le lien actif) ; un dossier sans client lié en franchise (`parametres_fiscaux_dossier`), refusées ; le travail de stock d'un client en « Tenue par mon cabinet » vaut la somme des stocks lus par LP-39 à la date de clôture, et aucun mouvement de stock du client ne naît ; un travail de stock pour un établissement que le lien n'ouvre pas est impossible (LP-39 ne le lit pas) ; refusés en base : une suite d'un autre dossier ou d'un autre exercice, une extourne d'une provision ou d'un stock, une écriture d'un autre dossier.
- Navigateur : chaque geste ; la CA3 qui revient à reprendre après une décision notée par le client, son « À faire » et sa nouvelle préparation ; les six étapes de la clôture ; la facture d'honoraires de bout en bout ; la CA3 télétransmise, son accusé, puis sa copie sur la page TVA de la société, marquée « déposée par le cabinet lié ».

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

### Module 19 · Stock avancé : comptage, casse, catégories, unités, import, cession d'un établissement

**Phase de `cahier/5`** : 3.11 (L78, étape 7) ; la sortie du stock d'un établissement cédé (`societe-et-etablissements.md`) et l'archive finale de sa caisse (étape 3, L26) s'y conçoivent, parce qu'elles ont besoin du grand livre du module 5. Un agent Opus code la validation des fiches (coût moyen, TVA à reverser) ; le relecteur TVA et caisse la relit.

**Objet.** Toute correction du stock à la main passe par un document numéroté de l'établissement : la fiche de comptage ou de casse. S'y ajoutent les catégories et les unités des produits, l'import d'un catalogue et d'un inventaire d'ouverture par un fichier, et la cession d'un établissement, dont le stock sort au coût moyen.

**Étape 0 · Étude de complétude** (`nouveau-piliqi.md`, décision du 09/12/2026 ; 2.0, point 0). Avant les écrans, l'agent écrit `en-cours/etude-module-19.md` sur cette liste, d'après les lois en vigueur (relues sur Légifrance, le BOFiP, le site de la CNIL et les textes européens) et les besoins des professionnels qui se servent de cette partie : chaque besoin, sa source, ce qui le porte dans ce module, ou « manque ». Un manque s'ajoute au module (tables dans `cahier/2`, gestes, écrans) ; une règle légale qu'aucune entrée ne tranche reçoit sa décision dans `cahier/4` (2.0, point 4) ; l'image de chaque écran nouveau passe à l'éditeur avant son code.
- l'inventaire au moins une fois tous les douze mois et sa valorisation (C. com. L. 123-12 ; coût moyen pondéré, S149 ; ST1) : feuille de comptage imprimable, comptage en plusieurs fois, comptage sans voir la quantité du grand livre ;
- casse, perte, vol et démarque, et la TVA déduite à reverser (ST1, BOI-TVA-DED-60-30) ;
- le stock à la date de clôture de l'exercice, que lit l'expert-comptable, et la dépréciation d'un stock invendable, écriture d'inventaire de la comptabilité de la société (module 11, seconde partie ; décision de l'éditeur du 09/12/2026, « Toute la comptabilité ») ;
- la date limite et le numéro de lot d'un produit alimentaire (règlement (CE) n° 178/2002, traçabilité), pour un établissement qui en vend ;
- les unités et leurs codes de la facture électronique (norme EN 16931, recommandations n° 20 et 21 de la CEE-ONU), limitées aux unités qui se comptent en nombres entiers, les quantités de PILIQI étant toujours entières (`ecrans.md`) : aucune unité de poids, de volume, de longueur ni de surface ; un produit vendu au poids se compte par son conditionnement (un sac, une boîte) ;
- le seuil de réapprovisionnement et l'alerte de rupture, besoin courant des commerçants, et le passage d'un produit d'un établissement à un autre de la même société, à étudier dans les limites de l'isolation (aucun document ne vise deux établissements) ;
- la cession d'un établissement : valeur du stock sorti et document qui la justifie (`societe-et-etablissements.md`).

**Tables mises en service (5, nouvelles, écrites dans `cahier/2` le 09/12/2026).**
- Partie 7, toutes de niveau établissement (`BelongsToEtablissement`, clés composées `(etablissement_id, …)`, les comptes cités par `(societe_id, …) → users (societe_id, id)`) :
  - `fiches_stock` : `nature` (`comptage` ou `casse`), `numero` donné à la validation dans la séquence `fiche_stock` de l'établissement, `motif` écrit, `motif_casse` (`destruction`, `perte`, `vol`), `reference_plainte` d'un vol, `demarque_inconnue` d'un comptage, `statut` (`brouillon`, `validee`), `compte_le`, `valide_le`, `valide_par`, `tva_a_reverser` ; unicités `(uuid)`, `(etablissement_id, id)`, `(etablissement_id, numero)` ;
  - `lignes_fiche_stock` : `quantite_comptee` ou `quantite_cassee` (une seule), et, figés à la validation, `quantite_au_livre`, `ecart`, `cout_unitaire_ht` (dix-millièmes d'euro), `tva_deduite_unitaire` (dix-millièmes d'euro), `tva_a_reverser` ; unicités `(fiche_stock_id, produit_id)` et `(fiche_stock_id, position)` ;
  - `categories_produits` et `unites_produits` (`code_unece`, BT-130 de la facture électronique, dans la liste fermée des unités qui se comptent : `C62`, `H87`, `PR`, `SET`, `DZN`, `XBX`, `XPK`, `XBO`, `XRO`, `XSA`), chacune unique par `(etablissement_id, nom_normalise)`, archivées jamais supprimées ;
  - `imports_catalogue` : le fichier (nom, type lu, taille, empreinte SHA-256, original gardé, contrôle antivirus), ses lignes lues, acceptées et refusées, son rapport, `statut` (`controle`, `applique`, `abandonne`) ; unicité partielle `imports_catalogue_un_fichier_applique` `(etablissement_id, nature, empreinte_sha256)` où `statut = 'applique'`.

15 unicités, 11 clés, 23 contrôles, 18 déclencheurs, dont 11 nommés.

**Nettoyage de `cahier/2`.**
- `produits` : `categorie_id` et `unite_id`, nuls, clés `(etablissement_id, categorie_id) → categories_produits (etablissement_id, id)` et `(etablissement_id, unite_id) → unites_produits (etablissement_id, id)` ; une catégorie ou une unité archivée reste sur ses produits et ne se choisit plus ; un produit sans unité porte le code `C62` dans la facture électronique. `services` reçoit `categorie_id` de même.
- `mouvements_stock` : sa phrase sur `source_type` ajoute la fiche validée (`fiche_stock`, types `ajustement_comptage` et `sortie_casse`) et la période d'activité fermée pour cession (`periode_activite`, types `sortie_cession` et `entree_annulation_cession`) ; `mouvements_stock_justifies` refuse tout ajustement sans fiche validée de l'établissement, et toute sortie de cession sans période fermée pour cession.
- `sequences_documents` : le type `fiche_stock`, numéroté comme les autres documents de l'établissement.
- `referentiel_autorisations_etablissement` : le libellé de `produit.ajuster_stock` devient « Produits : ajuster le stock (fiches de comptage et de casse) ».
- `lignes_inventaire_ouverture` : `taux_tva_deduite` (centièmes de point), le taux de la TVA déduite à l'achat d'un article au régime normal, 0 quand l'achat n'a porté aucune TVA déductible, vide pour un objet sur la marge (contrôle `lignes_inventaire_ouverture_taux_deduit`) ; le module 5, qui met la table en service, l'écrit dans `cahier/6`.
- `periodes_activite` : la phrase dit que la fermeture pour cession écrit, dans sa transaction, la sortie de tout le stock au coût moyen.
- La TVA de la période (module 10) additionne la TVA à reverser des fiches validées dans la période, enregistrée sur chaque ligne, à la ligne « TVA antérieurement déduite à reverser » de la CA3 (ST1) ; aucune colonne nouvelle.
- Chaque table nouvelle reçoit sa liste « - Ce que font ses déclencheurs : » (déjà écrite) et sa section « ## Contrôle de la nuit » (déjà écrite) ; le module relit les deux.

**Déclencheurs nommés à écrire (11).**
- Fiches :
  - `fiches_stock_validee_jamais_supprimee`
  - `fiches_stock_validee_intouchable`
  - `fiches_stock_valideur_autorise`
  - `fiches_stock_auteur_de_l_etablissement`
  - `fiches_stock_d_un_etablissement_qui_revend`
- Lignes :
  - `lignes_fiche_stock_de_sa_fiche_ouverte`
  - `lignes_fiche_stock_produit_suivi`
  - `lignes_fiche_stock_quantite_selon_la_nature`
- Imports :
  - `imports_catalogue_fini_intouchable`
  - `imports_catalogue_auteur_de_l_etablissement`
  - `imports_catalogue_inventaire_d_un_etablissement_qui_revend`

**Décisions légales à écrire dans `cahier/4` avant le code** : **ST1** (casse, perte, vol et manquants d'inventaire : reversement de la TVA déduite sauf destruction justifiée et vol avec dépôt de plainte ; inventaire annuel), écrite le 09/12/2026 ; déjà dans `cahier/4`, cités sans être récrits : S26 (original d'un fichier reçu), S47 par `achats-et-stock.md` (stock d'un objet d'occasion).

**Services simulés** : `Services.antivirus.examiner(fichier)`, nouveau (1.11) : « sain » pour tout fichier, « infecté » pour la chaîne d'essai EICAR ; il sert aussi aux modules 20 et 21.

**Données fictives** (`fictif/m19.js`) : catégories et unités de chaque établissement « Revente d'articles » ; deux fiches de comptage validées et une en brouillon ; une fiche de casse « destruction » et une « vol » avec sa plainte ; un import de catalogue appliqué dans l'établissement repris par une autre société (`COMPTES.md`).

**Lectures permises** : aucune nouvelle. L'import ne lit que le fichier : jamais les données de la société qui cède. La valeur du stock sorti à la cession n'est lue que par le propriétaire de la société qui cède, dans sa portée.

**Gestes.**
- Fiches :
  - `fiche_stock.creer` (nature, motif, motif de casse, référence de plainte) ; `fiche_stock.ligne_ajouter`, `fiche_stock.ligne_modifier`, `fiche_stock.ligne_retirer` ;
  - `fiche_stock.supprimer` : un brouillon seulement, ses lignes d'abord (D3) ;
  - `fiche_stock.valider`, avec son jeton : lit le grand livre à `compte_le`, fige chaque ligne, donne le numéro, écrit un mouvement par ligne qui a un écart, et la TVA à reverser de chaque ligne (ST1) : quantité manquante × `tva_deduite_unitaire`, arrondie une fois au centime, la fiche en portant la somme. `tva_deduite_unitaire` est la TVA réellement déduite par unité, moyenne pondérée calculée sur les mêmes mouvements, dans le même ordre et avec le même arrondi au dix-millième que le coût moyen pondéré (S149) : une entrée d'achat ajoute la TVA déductible de sa ligne d'achat (0 pour un achat à un fournisseur en franchise ou dans une société sans droit à déduction), une entrée d'inventaire d'ouverture l'arrondi de son coût × `taux_tva_deduite`, une entrée du livre de police rien ; une sortie la laisse inchangée. Aucune TVA à reverser pour une destruction prouvée (BOI-TVA-DED-60-30, § 30), un vol prouvé par une plainte (§ 40) ni une démarque inconnue (§ 50) : la case « Démarque inconnue » d'un comptage, avec l'avertissement que la dispense ne vaut que tant que les disparitions restent dans les proportions habituellement constatées dans l'établissement, sans plainte. La TVA déduite est reversée entière, même dans une société mixte : le prorata ne touche pas les factures d'achat de marchandises.
- Catégories et unités : `categorie.creer`, `categorie.renommer`, `categorie.archiver`, `unite.creer`, `unite.archiver` ; `produit.categoriser`.
- Imports :
  - `import_catalogue.deposer` : contrôle du fichier (type lu dans son contenu, taille, antivirus), lecture des lignes, rapport des refus, rien d'écrit dans le catalogue ;
  - `import_catalogue.appliquer`, avec son jeton : crée les produits et les services acceptés, ou l'inventaire d'ouverture en brouillon (module 5), qui se valide ensuite comme tout inventaire ; un même fichier ne s'applique qu'une fois ;
  - `import_catalogue.abandonner`.
- Cession : `etablissement.ceder` (propriétaire, mot de passe redemandé) : ferme l'établissement pour cession, ou le passe à la cession s'il était fermé, fait sortir tout son stock au coût moyen, inscrit la valeur hors taxe sortie au journal d'audit et la montre au propriétaire pour la rapprocher du prix de cession, et produit l'archive finale de sa caisse (module 6) ; rien d'autre ne bouge.
- Rappel : l'« À faire » d'un établissement suivi en stock qui n'a validé aucune fiche de comptage depuis douze mois rappelle l'inventaire de fin d'exercice (ST1) ; c'est une lecture, sans geste.
- Qui : le propriétaire, un responsable de l'établissement, ou un compte qui a `produit.ajuster_stock` valide une fiche ; un compte d'un cabinet et l'expert-comptable déclaré ne font aucun de ces gestes (S70).

**Écrans.**
- À rebrancher : 020 et 059 « Inventaire d'ouverture » (`app-real2.js`, `pgInventaire`), qui gagnent l'onglet « Comptage » ; la fiche produit (catégorie, unité).
- À créer, avec leurs images à faire accepter (`CLAUDE.md`, point 8), numérotés à la suite de 229 dans `ECRANS.md` : liste et fiche de comptage ; fiche de casse ; catégories et unités ; import (dépôt, rapport des refus, application) ; cession d'un établissement (confirmation et valeur du stock sorti). Filtrer les lignes d'une fiche déjà chargée est un geste d'affichage : zéro appel.

**Corrections et intégrations** : aucune de T1 ; la phrase de la feuille de route sur le comptage par le cabinet est tranchée par l'éditeur le 09/12/2026 : aucun inventaire de comptage par un compte du cabinet (S70 ; partie 5).

**Cas de référence** : famille `stock_avance` : 7 comptés pour 9 au livre donnent un mouvement de −2 au coût moyen de 2,5000 € HT, valeur −5,00 € ; 9 pour 9, aucun mouvement ; 10 articles achetés 25,00 € HT à 20 % (TVA déduite 5,00 €, soit 0,5000 € par unité) : un manquant de 2 donne 1,00 € de TVA à reverser, et le même 1,00 € dans une société mixte au prorata de 80 % ; le même manquant marqué « Démarque inconnue », aucune ; les mêmes articles achetés à un fournisseur en franchise, aucune ; 10 de plus achetés 25,00 € HT à 5,5 % (TVA de la ligne 1,38 €) : moyenne (10 × 0,5000 + 1,38) ÷ 20 = 0,3190 €, un manquant de 2 donne 0,64 € ; si 4 des 10 premiers étaient vendus avant ce second achat : (6 × 0,5000 + 1,38) ÷ 16 = 0,27375, arrondi à 0,2738 €, un manquant de 2 donne 0,55 € ; une casse « destruction » justifiée, aucune ; un vol avec plainte, aucune ; la cession d'un stock de 10 à 2,5000 € sort 25,00 € HT.

**Écriture de la société (étape 5 ; module 11, seconde partie ; D20)** : ce module ajoute à `base/calculs/ecritures.js` l'écriture d'une fiche validée qui a une TVA à reverser : journal `AC`, à la date de la validation, `607` débit et `44574` crédit, du montant de la fiche ; aucune écriture sans TVA à reverser ; cas 25 de la famille `ecritures` : le manquant de 2 ci-dessus, `607` débit 1,00, `44574` crédit 1,00 ; la CA3 de la période porte ce montant en « TVA antérieurement déduite à reverser » (module 10).

**Règles à réécrire** (à proposer au coordinateur, `.claude/` n'étant pas touché par ce plan) : `achats-et-stock.md` nomme les fiches de comptage et de casse, leur motif, leur valideur, et la TVA à reverser (ST1) ; la démarque inconnue et la TVA réellement déduite y sont nommées ; la phrase de la feuille de route (`.claude/feuille-de-route.md`, étape 7 : « un compte du cabinet lié seulement pour un inventaire de comptage ») est tranchée par l'éditeur le 09/12/2026 (aucun inventaire de comptage par un compte du cabinet ; partie 5) ; `achats-et-stock.md`, qui dit déjà « jamais par un compte d'un cabinet », ne change pas sur ce point ; `catalogue.md` reçoit les catégories et les unités ; `societe-et-etablissements.md` nomme le geste de cession.

**Tests.**
- Node :
  - fiche sans motif refusée ; casse sans motif de casse refusée ; plainte sur une casse qui n'est pas un vol refusée ;
  - validée par le propriétaire, par un responsable, par un compte qui a `produit.ajuster_stock` ; refusée à un vendeur sans la case, à tout compte d'un cabinet, à l'expert-comptable déclaré ;
  - une fiche validée ne change plus et ne se supprime plus ; un brouillon se supprime avec ses lignes ;
  - quantité décimale refusée ; une unité hors de la liste fermée (`KGM`, `LTR`) refusée ; deux lignes du même produit refusées ; un article fabriqué ou un objet d'occasion refusé dans une fiche ;
  - un mouvement d'ajustement sans fiche validée refusé par la base ; une fiche dans un établissement sans « Revente d'articles » refusée ;
  - écart et coût moyen figés au centime sur les cas de référence ; TVA à reverser arrondie une fois, de part et d'autre d'un demi-centime ; `tva_deduite_unitaire` sur les cas de référence (0,5000, 0,3190, 0,2738 et 0 € pour l'achat en franchise) ;
  - démarque inconnue : permise sur un comptage, refusée sur une casse (`fiches_stock_demarque_d_un_comptage`), sans TVA à reverser, avec l'avertissement affiché ; l'écriture du cas 25 équilibrée, aucune écriture pour une fiche sans TVA à reverser ;
  - inventaire d'ouverture : une ligne au régime normal d'un produit suivi sans `taux_tva_deduite`, ou avec un taux hors de la liste, refusée ; une ligne sur la marge avec un taux refusée ;
  - import : un type annoncé `text/csv` dont le contenu est un exécutable refusé ; une référence en double sans tenir compte de la casse refusée ; une ligne sans quantité refusée ; un même fichier appliqué deux fois refusé ; l'inventaire d'un import dans un établissement sans « Revente d'articles » refusé ;
  - cession : stock sorti au coût moyen, valeur au journal d'audit, établissement jamais rouvert ; aucune facture, aucun paiement, aucune archive de la société qui cède ne bouge ;
  - la TVA à reverser d'une fiche validée compte dans la TVA de la période de sa validation, jamais dans une autre ; rien dans une société en franchise, en activité exonérée ou hors des territoires de la TVA ;
  - le rappel de l'inventaire : absent la veille des douze mois après la dernière fiche de comptage validée, présent le jour même ;
  - isolation : une fiche, une catégorie, une unité ou un import d'un autre établissement ou d'une autre société n'est jamais lu ni désigné (« Page introuvable ») ;
  - deux onglets qui valident deux fiches sur le même produit : la seconde lit le livre après la première.
- Navigateur : chaque geste du comptage, de la casse, des catégories, des unités, de l'import et de la cession ; filtrer une fiche : zéro appel.

**`cahier/6`** : les règles des 5 tables, et celles que le nettoyage ajoute à `produits`, `services` et `mouvements_stock`.

**`cahier/5`** : L78 cite ce module, les 5 tables et ST1 ; son « Entrée » ne dit plus « que `cahier/2` ne décrit pas encore » ; sa marque « Attend l'écran de la maquette » tombe quand les images sont acceptées ; la cession y entre, avec l'archive finale de L26.

---

### Module 20 · Pièces jointes, contacts et coordonnées bancaires des fournisseurs

**Phase de `cahier/5`** : 3.11 (L79, étape 8) ; le relecteur sécurité de l'isolation relit les téléchargements de pièces.

**Objet.** Une pièce jointe appartient à l'établissement du document ou de la fiche qui la porte, ou à la société pour une fiche fournisseur ; les contacts d'un client sont de son établissement, ceux d'un fournisseur de la société ; les coordonnées bancaires d'un fournisseur sont de la société, chaque changement une ligne nouvelle.

**Étape 0 · Étude de complétude** (`nouveau-piliqi.md`, décision du 09/12/2026 ; 2.0, point 0). Avant les écrans, l'agent écrit `en-cours/etude-module-20.md` sur cette liste, d'après les lois en vigueur (relues sur Légifrance, le BOFiP, le site de la CNIL et les textes européens) et les besoins des professionnels qui se servent de cette partie : chaque besoin, sa source, ce qui le porte dans ce module, ou « manque ». Un manque s'ajoute au module (tables dans `cahier/2`, gestes, écrans) ; une règle légale qu'aucune entrée ne tranche reçoit sa décision dans `cahier/4` (2.0, point 4) ; l'image de chaque écran nouveau passe à l'éditeur avant son code.
- la conservation des pièces justificatives pendant dix ans (C. com. L. 123-22) et l'original d'une pièce reçue (S26) ;
- la facture reçue sur papier et numérisée, copie fidèle (CGI, art. 289, VI ; arrêté du 22 mars 2017 ; BOI-TVA-DECLA-30-20-30) ;
- la sécurité des fichiers reçus (`emails-audit-fichiers.md` ; `developpement.md`, « Sécurité » : aucun fichier ne s'ouvre au seul fait de connaître son chemin) ;
- les contacts : données personnelles réduites au nécessaire, information des personnes, opposition à la prospection (RGPD, art. 5, 13 et 21) ;
- les coordonnées bancaires d'un fournisseur : fraude au changement d'IBAN (QE7), vérification du bénéficiaire d'un virement (règlement (UE) 2024/886) ;
- la taille et les formats des pièces (QE10) ; un HEIC (photo d'iPhone) s'accepte et se convertit en JPEG à la réception (`emails-audit-fichiers.md`, « Fichiers reçus »).

**Tables mises en service (5, nouvelles, écrites dans `cahier/2` le 09/12/2026).**
- Partie 5 :
  - `pieces_jointes` (établissement) : un seul porteur parmi `client_id`, `produit_id`, `devis_id`, `facture_id`, `avoir_id`, `facture_achat_id`, `avoir_fournisseur_id` (`num_nonnulls(…) = 1`), chacun par une clé composée `(etablissement_id, …)` ; le fichier comme S26 (original octet pour octet, copie nettoyée, empreinte SHA-256, type lu, antivirus) ; `archivee_le` et `effacee_le` posés une fois ;
  - `pieces_jointes_fournisseurs` (société) : la pièce d'une fiche fournisseur, clé `(societe_id, fournisseur_id) → fournisseurs (societe_id, id)` ;
  - `contacts_clients` (établissement) et `contacts_fournisseurs` (société) : un seul contact principal en cours par fiche (unicités partielles `contacts_clients_un_principal`, `contacts_fournisseurs_un_principal`) ;
  - `rib_fournisseurs` (société) : `titulaire`, `iban` (contrôle de forme), `bic`, pièce du RIB ; une seule ligne en cours par fournisseur (`rib_fournisseurs_un_en_cours`), un changement pose `remplacee_le` sur l'ancienne et écrit la nouvelle, dans la même transaction.

13 unicités, 25 clés, 15 contrôles, 25 déclencheurs, dont 10 nommés.

**Nettoyage de `cahier/2`.**
- `clients` reçoit `anonymise_le` (module 21) ; rien d'autre ici.
- `pieces_de_charge`, `pieces_fournisseur`, `pieces_deposees` gardent leurs tables : une pièce justificative d'un document a déjà la sienne ; `pieces_jointes` ne porte que les pièces ajoutées à côté (bon de commande, photo, plan), sans jamais remplacer une pièce justificative.
- Les quatre tables nouvelles de la société et `pieces_jointes` reçoivent leur contrôle de la nuit (déjà écrit) ; le module le relit.

**Déclencheurs nommés à écrire (10).**
- Pièces :
  - `pieces_jointes_contenu_jamais_modifie`
  - `pieces_jointes_auteur_de_l_etablissement`
  - `pieces_jointes_document_emis_garde`
  - `pieces_jointes_fournisseurs_contenu_jamais_modifie`
  - `pieces_jointes_fournisseurs_jamais_ecrites_par_un_comptable`
- Contacts :
  - `contacts_clients_auteur_de_l_etablissement`
  - `contacts_fournisseurs_jamais_ecrits_par_un_comptable`
- Coordonnées bancaires :
  - `rib_fournisseurs_seul_le_remplacement`
  - `rib_fournisseurs_cle_iban_juste`
  - `rib_fournisseurs_jamais_ecrits_par_un_comptable`

**Décisions légales** : déjà dans `cahier/4`, citées sans être récrites : S26 (original d'une pièce reçue, gardé octet pour octet 10 ans). Le contrôle de l'IBAN (norme ISO 13616, reste de la division par 97 égal à 1) n'est pas une règle de droit à trancher.

**Services simulés** : `Services.antivirus.examiner` (module 19).

**Données fictives** (`fictif/m20.js`) : deux pièces par établissement (une sur une facture émise, une sur une fiche client) ; un contact principal et un second contact pour trois clients ; un contact et un RIB pour chaque fournisseur, dont un RIB remplacé ; IBAN de la liste vérifiée, code banque 99999 (C13, partie 4).

**Lectures permises** : aucune nouvelle d'abord. Les contacts, les pièces et le RIB d'un fournisseur se lisent dans l'espace de la société, par qui gère les fournisseurs. Proposée au coordinateur (rapport, RP2) : LP-06 complétée, le contact principal d'un fournisseur (nom, fonction, e-mail, téléphone) lu dans un établissement par qui y voit les fournisseurs ; l'IBAN n'est jamais lu dans un établissement. Tant que la règle ne l'écrit pas, la fiche fournisseur d'un établissement ne montre pas le contact.

**Gestes.**
- Pièces : `piece_jointe.deposer` (porteur désigné par son uuid, relu dans l'établissement actif avant l'écriture), `piece_jointe.archiver`, `piece_jointe.telecharger` (lecture : original ou copie, journalisée) ; de même `piece_jointe_fournisseur.deposer`, `piece_jointe_fournisseur.archiver`.
- Contacts : `contact_client.ajouter`, `contact_client.modifier`, `contact_client.principal`, `contact_client.archiver` ; de même pour `contact_fournisseur`.
- Coordonnées bancaires : `rib_fournisseur.remplacer` (propriétaire ou administrateur qui gère les fournisseurs, double authentification redemandée), avec son jeton, au journal d'audit de la société avec l'IBAN avant et après (S111) ; un e-mail avertit le propriétaire de chaque changement (partie 5, QE7).
- Qui : les cases de la fiche qui porte la pièce ou le contact (`client.update`, `produit.update`, `fournisseur.update`, `facture.create`…) ; jamais un compte d'un cabinet ni l'expert-comptable déclaré (RG-M18-07, S70).

**Écrans.**
- À rebrancher : fiches client (005, 031, 044) et fournisseur (017, 056), fiches des documents (facture, avoir, devis, facture d'achat, avoir fournisseur), qui gagnent les onglets « Pièces jointes » et « Contacts ».
- À créer, avec leurs images à faire accepter : l'onglet « Pièces jointes » (dépôt, liste, aperçu) ; l'onglet « Contacts » ; « Coordonnées bancaires » d'un fournisseur, avec son historique.

**Corrections et intégrations** : **S123** (contacts d'un fournisseur dans la société) ; **S111** (changement d'IBAN journalisé avant et après) ; S60 (format HEIC) est tranché par la règle (`emails-audit-fichiers.md`, « Fichiers reçus ») : un HEIC s'accepte et se convertit en JPEG à la réception, par une bibliothèque libre ajoutée selon la règle des paquets (`outillage.md`), qui marche sur le serveur comme sur le poste Windows ; la pièce garde le JPEG converti, qui s'affiche, et l'original HEIC, avec leurs deux empreintes ; dans la maquette, `Services.fichiers.convertirHeic` simule la conversion (QE11 retirée).

**Règles à réécrire** (à proposer) : `catalogue.md` nomme les contacts et les coordonnées bancaires des fournisseurs, et qui les écrit ; `emails-audit-fichiers.md`, « Fichiers reçus », nomme les pièces jointes et leur taille maximale (partie 5, QE10).

**Tests.**
- Node :
  - une pièce sans porteur ou avec deux porteurs refusée ; d'un document d'un autre établissement, refusée sans révéler qu'il existe (« Page introuvable ») ;
  - un fichier infecté (EICAR) ou d'un type non permis refusé avant toute écriture ; le type annoncé par le navigateur ignoré ;
  - le fichier et son empreinte ne changent jamais ; une pièce d'une facture émise ne s'archive pas ;
  - un second contact principal en cours refusé ; un contact d'une fiche archivée se lit encore, ne se modifie plus ;
  - IBAN juste ; clé fausse ; pays inconnu ; un changement d'IBAN écrit une ligne nouvelle et pose la fin de l'ancienne, l'ancienne ne change plus ; deux onglets qui changent le même RIB : le second reçoit le refus de l'unicité, jamais deux RIB en cours ;
  - un compte d'un cabinet refusé sur chaque geste ; un administrateur d'une sélection ne lit pas les RIB s'il ne gère pas les fournisseurs ;
  - isolation : une pièce, un contact ou un RIB d'une autre société jamais lu, même par son uuid ;
  - HEIC : une photo HEIC acceptée et convertie en JPEG à la réception, l'original et le JPEG gardés avec leurs empreintes, le JPEG affiché ; un fichier nommé `.heic` dont le contenu n'est pas un HEIC refusé avant toute écriture ; une conversion qui échoue ne garde rien et le dit en français.
- Navigateur : chaque geste ; ouvrir l'onglet d'une fiche déjà chargée : zéro appel ; le dépôt d'une photo HEIC et son aperçu en JPEG.

**`cahier/6`** : les règles des 5 tables.

**`cahier/5`** : L79 cite ce module et ses 5 tables ; son « Entrée » ne dit plus « que `cahier/2` ne décrit pas encore ».

---

### Module 21 · Données personnelles, conservation et effacements

**Phase de `cahier/5`** : 3.11 (L80, étape 9) et CT3 pour sa campagne, hors maquette ; le relecteur sécurité de l'isolation relit chaque effacement.

**Objet.** La société, responsable du traitement des données de ses clients, répond à leurs demandes (export, anonymisation) ; PILIQI n'efface que ce que la liste fermée de `caisse-et-clotures.md` permet, chacun à son échéance ; le sort des sociétés jamais validées se tranche ; la durée de conservation s'affiche ; la démonstration publique ne charge aucun traceur.

**Étape 0 · Étude de complétude** (`nouveau-piliqi.md`, décision du 09/12/2026 ; 2.0, point 0). Avant les écrans, l'agent écrit `en-cours/etude-module-21.md` sur cette liste, d'après les lois en vigueur (relues sur Légifrance, le BOFiP, le site de la CNIL et les textes européens) et les besoins des professionnels qui se servent de cette partie : chaque besoin, sa source, ce qui le porte dans ce module, ou « manque ». Un manque s'ajoute au module (tables dans `cahier/2`, gestes, écrans) ; une règle légale qu'aucune entrée ne tranche reçoit sa décision dans `cahier/4` (2.0, point 4) ; l'image de chaque écran nouveau passe à l'éditeur avant son code.
- les droits des personnes (accès, rectification, effacement, limitation, portabilité, opposition ; RGPD, art. 15 à 21) et le délai d'un mois (art. 12) (DP1) ;
- les durées de conservation de la gestion commerciale (référentiel de la CNIL) et les fiches sans document (DP2), les inscriptions jamais validées (DP3) ;
- le contrat de sous-traitance entre l'éditeur et chaque société (RGPD, art. 28) et les registres des traitements (art. 30) ;
- la violation de données : registre, notification à la CNIL dans les 72 heures, information des personnes (art. 33 et 34) ;
- les traceurs de la démonstration publique (lignes directrices de la CNIL) et le lieu d'hébergement des données (transferts hors de l'Union, chapitre V) ;
- les documents émis, que l'anonymisation ne touche jamais (`caisse-et-clotures.md`, conservation et effacements).

**Tables mises en service (1, nouvelle, écrite dans `cahier/2` le 09/12/2026).**
- Partie 5 : `demandes_donnees_personnelles` (établissement) : `client_id`, `nature` (`export`, `anonymisation`), `recue_le`, `echeance_le` (un mois après la réception, RGPD art. 12.3), `statut` (`recue`, `faite`, `refusee`), `motif_refus`, le fichier d'export (empreinte, chemin, fin de conservation à 7 jours), qui la note et qui la traite.

2 unicités, 4 clés, 6 contrôles, 5 déclencheurs, dont 2 nommés.

**Nettoyage de `cahier/2`.**
- `clients` : `anonymise_le timestamptz` nul, posé une fois (`clients_anonymise_le_figee`) ; une fiche anonymisée ne se modifie plus et ne se choisit plus sur un document nouveau.
- La liste fermée des effacements (`caisse-et-clotures.md`, « Conservation et effacements ») reçoit, après décision du coordinateur (RP3) : le fichier d'export d'une demande, 7 jours après sa production ; les envois des webhooks, 30 jours après l'événement (module 22) ; les journaux système, un an après leur écriture (module 25) ; les données personnelles des comptes d'une inscription jamais validée, 5 ans après sa clôture (DP3).
- `demandes_inscription`, `users` et `societes` : la phrase de chaque table dit ce que DP3 efface et ce qu'elle garde (la ligne de la société close, son SIREN et sa date de clôture, sans nom ni adresse de personne).

**Déclencheurs nommés à écrire (2)** : `demandes_donnees_personnelles_auteur_de_l_etablissement`, `demandes_donnees_personnelles_anonymisation_permise`.

**Décisions légales à écrire dans `cahier/4` avant le code** : **DP1** (export et anonymisation d'un client), **DP2** (durées de conservation des fiches et des prospects : alerte, sans purge automatique), **DP3** (inscriptions jamais validées), écrites le 09/12/2026 ; déjà dans `cahier/4`, citées sans être récrites : S11 (départ d'une société ou d'un cabinet), S22 (identité du vendeur du livre de police), S26 (originaux), EQ5 (anti-blanchiment) ; S161 (durées affichées) vient de `CONTRADICTIONS.md`.

**Services simulés** : `Services.antivirus` (module 19) pour le fichier d'export ; le planificateur (1.12) fait les effacements, d'origine `systeme`.

**Données fictives** (`fictif/m21.js`) : une demande d'export faite, une d'anonymisation faite (sa fiche « Client anonymisé », ses factures intactes), une reçue à huit jours de son échéance, une refusée parce que le client a une facture due ; une inscription close depuis cinq ans moins un jour et une depuis cinq ans et un jour.

**Lectures permises** : aucune nouvelle d'abord ; la demande se note dans l'établissement du client. Proposée au coordinateur (RP2) : dans l'espace de la société, pour le propriétaire seul, la recherche d'une personne parmi les clients de tous les établissements de la société (nom, e-mail, établissement, uuid de la fiche), pour répondre à une demande qui vise la société entière.

**Gestes.**
- `donnees_client.demande_noter` (propriétaire ou responsable de l'établissement) ;
- `donnees_client.exporter`, avec son jeton : un fichier (JSON et CSV dans un ZIP) qui ne contient que la fiche du client demandé, ses contacts, ses pièces jointes de fiche et la liste de ses documents émis avec leurs PDF, de son seul établissement ; gardé 7 jours ;
- `donnees_client.anonymiser`, avec son jeton et le mot de passe redemandé : refusé tant que le client a une facture due, un devis en cours ou un document en brouillon (DP1) ; vide la fiche (« Client anonymisé »), efface ses contacts et le fichier des pièces jointes de sa fiche ; ses documents émis gardent leurs mentions, conservés à part comme documents légaux ;
- `donnees_client.refuser`, avec un motif ;
- l'« À faire » du propriétaire et du responsable montre chaque fiche client sans aucun document depuis trois ans (DP2), avec l'anonymisation proposée ; c'est une lecture : rien ne s'efface sans le geste de la société ;
- `planificateur.effacer` (origine `systeme`, une portée à la fois, filtrée par établissement ou par société) : chaque effacement de la liste, à son jour d'échéance au calendrier de l'établissement, jamais la veille.

**Écrans à créer**, avec leurs images à faire accepter : « Données personnelles » d'une fiche client (demandes, échéance, export, anonymisation) ; la page « Conservation » de l'espace de la société (durées affichées : opérations 10 ans, journal des accès 5 ans, vérification 5 ans après la fin de la relation, S161) ; l'« À faire » d'une demande à moins de huit jours de son échéance, et d'une fiche client sans document depuis trois ans (DP2).

**Corrections et intégrations** : **S161** ; **S11** (export complet d'une société qui part) reste à la procédure de départ (module 25) ; la démonstration publique : le contrôle de 1.16 que la page ne charge aucune ressource d'un autre site est déjà C0 ; le module 26 pose la politique de contenu ; ici, un test vérifie qu'aucune donnée de la démonstration ne quitte le navigateur (`demonstration.md`) ; l'analyse d'impact de la vérification des sociétés par courrier se tient à jour dans `cahier/` (document du dépôt, relu à chaque changement de `verifications_societe` ou de `codes_confirmation`).

**Cas de référence** : famille `conservation` : une ligne du livre de police d'un exercice clos le 2027-12-31 perd l'identité du vendeur le 2038-01-01, jamais le 2037-12-31 (S22) ; une demande reçue le 2027-01-31 a son échéance le 2027-02-28 ; une inscription close le 2027-03-01 perd les données de ses comptes le 2032-03-01.

**Règles à réécrire** (à proposer) : `caisse-et-clotures.md`, liste fermée des effacements (RP3) ; `catalogue.md`, la fiche anonymisée ; `societe-et-etablissements.md`, le sort des inscriptions jamais validées (DP3).

**Tests.**
- Node :
  - chaque effacement la veille de son échéance (rien ne s'efface) et le jour même (l'effacement se fait) ; aucune autre suppression permise par la base ;
  - une anonymisation refusée tant qu'une facture est due, permise après son dernier paiement ; un document émis jamais modifié par l'anonymisation de son client ;
  - export comptable : l'export d'un exercice dont toutes les périodes sont figées, refait après l'anonymisation d'un client, est identique octet pour octet au précédent : `CompAuxLib` est le nom figé sur le document, jamais celui de la fiche (module 11, seconde partie ; M8 de la revue) ;
  - un export qui ne contient que le client demandé, de son seul établissement ; le fichier effacé au septième jour ;
  - une fiche sans document depuis trois ans moins un jour : aucune alerte ; trois ans jour pour jour : l'alerte, et rien ne s'efface ;
  - un vendeur, un compte d'un cabinet et l'expert-comptable déclaré refusés sur chaque geste ;
  - une demande d'un autre établissement jamais lue ni désignée ;
  - un effacement du planificateur ne touche qu'une portée à la fois ; deux onglets : un effacement et une lecture de la même ligne.
- Navigateur : chaque geste ; le parcours entier d'une anonymisation.

**`cahier/6`** : les règles de `demandes_donnees_personnelles` et de `clients_anonymise_le_figee`.

**`cahier/5`** : L80 cite ce module, DP1 à DP3 et la table ; CT3 reste hors maquette.

---

### Module 22 · API v1 et webhooks

**Phase de `cahier/5`** : 3.11 (L81, étape 10) ; le relecteur sécurité de l'isolation relit la portée des jetons et le contenu des envois.

**Objet.** Un jeton de l'API agit au nom du compte qui le crée, dans une seule portée (la société, ou un établissement), avec les seules autorisations cochées que ce compte a lui-même ; chaque écriture passe par le même geste que l'écran ; les webhooks envoient, signés, les événements choisis de la portée.

**Étape 0 · Étude de complétude** (`nouveau-piliqi.md`, décision du 09/12/2026 ; 2.0, point 0). Avant les écrans, l'agent écrit `en-cours/etude-module-22.md` sur cette liste, d'après les lois en vigueur (relues sur Légifrance, le BOFiP, le site de la CNIL et les textes européens) et les besoins des professionnels qui se servent de cette partie : chaque besoin, sa source, ce qui le porte dans ce module, ou « manque ». Un manque s'ajoute au module (tables dans `cahier/2`, gestes, écrans) ; une règle légale qu'aucune entrée ne tranche reçoit sa décision dans `cahier/4` (2.0, point 4) ; l'image de chaque écran nouveau passe à l'éditeur avant son code.
- la sécurité des API (référentiel OWASP API Security Top 10) : portée de chaque jeton, révocation, rotation, expiration, journal d'usage ;
- la limitation de débit, la pagination et les demandes répétées (jeton de demande, `paiements-et-avoirs.md`) ;
- les webhooks : signature, rejeu sans doublon, arrêt d'une adresse qui échoue, données personnelles réduites dans chaque envoi (RGPD, art. 5 et 32) ;
- le versionnement, la dépréciation d'une version et la documentation publique, besoins des développeurs des clients ;
- l'accès d'un outil tiers aux données d'un client de la société (RGPD, art. 28) ;
- l'accord de l'éditeur sur l'API et ses événements (QE3, QE9).

**Tables mises en service (4, nouvelles, écrites dans `cahier/2` le 09/12/2026).**
- Partie 1 :
  - `jetons_api` (société) : `etablissement_id` nul pour toute la société, `user_id` (compte au nom duquel il agit), `prefixe`, `empreinte_du_jeton_api` (secret, SHA-256, unique comme `liens_des_devis.jeton_hache` : un secret aléatoire de 256 bits ne dit rien d'une autre société), `limite_par_minute` (1 à 600, 60 par défaut), `expire_le` (un an au plus), révocation ;
  - `autorisations_jetons_api` (société) : une case de l'établissement ou une case de la société, en ajout seul.
- Partie 2 :
  - `adresses_webhooks` (société) : `url` en `https://`, `evenements` (liste jsonb), `secret_de_signature_webhook` (secret, chiffré), désactivation (par le compte, ou après des échecs répétés) ;
  - `envois_webhooks` (société) : un envoi par événement et par adresse (`(adresse_webhook_id, cle_de_rejeu)` unique), `corps` sans `id` ni colonne secrète, objet désigné par son uuid, tentatives, effacé 30 jours après l'événement (`envois_webhooks_effacement_apres_expiration_*`).

10 unicités, 15 clés, 13 contrôles, 16 déclencheurs, dont 5 nommés.

**Nettoyage de `cahier/2`.**
- `echanges_interfaces` : sa phrase nomme l'interface `api_v1` et `webhooks` ; chaque demande de l'API et chaque envoi s'y inscrit, rejoué sans doublon (S111).
- `actions_traitees` et `actions_traitees_de_la_societe` : le jeton de demande d'une écriture de l'API est celui que l'appel envoie (en-tête `Idempotency-Key`), lié au contenu ; `user_id` est le compte du jeton.

**Déclencheurs nommés à écrire (5)** : `jetons_api_compte_qui_ouvre_sa_portee`, `jetons_api_un_an_au_plus`, `autorisations_jetons_api_de_la_portee_du_jeton`, `adresses_webhooks_compte_qui_ouvre_sa_portee`, `envois_webhooks_seul_l_envoi_avance`.

**Décisions légales** : aucune nouvelle ; la transmission de données de la société à un outil qu'elle choisit se fait sur son instruction (RGPD art. 28.3.a), point écrit dans DP1 (`cahier/4`).

**Services simulés** : `Services.webhooks.recevoir(url, corps, signature)`, nouveau (1.11) : répond 200 pour une adresse en `https://outil.example/…`, 500 pour `https://panne.example/…`, et n'appelle rien ; chaque envoi s'affiche dans un panneau « Webhooks envoyés » du bandeau, à côté de « Courriers et e-mails envoyés ». Le planificateur retente un envoi en échec à 1, 5, 30 minutes, puis 2, 6 et 24 heures ; après dix échecs à la suite, l'adresse se désactive et le propriétaire reçoit un e-mail.

**Données fictives** (`fictif/m22.js`) : un jeton de société du propriétaire de la société fictive principale, un jeton d'établissement d'un responsable, un révoqué ; une adresse qui réussit, une en panne.

**Lectures permises** : aucune nouvelle ; un jeton ne lit que ce que lit son compte dans sa portée, par les mêmes fonctions (`Lire`, `LP`), jamais plus.

**Gestes.**
- `jeton_api.creer` : montre le jeton une seule fois ; `jeton_api.revoquer`.
- `adresse_webhook.creer`, `adresse_webhook.modifier` (événements de la liste fermée de l'API v1 : QE9), `adresse_webhook.desactiver`, `adresse_webhook.reactiver`, `adresse_webhook.essayer` (envoi d'essai).
- `api.appeler(jeton, methode, ressource, corps)` : la porte de l'API dans la maquette (il n'y a pas de réseau) ; elle vérifie le jeton (empreinte, expiration, révocation, compte encore autorisé dans la portée), la limite par minute (horloge de la maquette), puis appelle le geste de l'écran avec la session du compte du jeton ; elle rend le code HTTP, le corps et l'en-tête `Link` de la pagination par curseur (100 lignes au plus).
- Ressources de la version 1 (QE3) : clients, produits, services, devis, factures, avoirs, paiements, factures d'achat et avoirs fournisseur, fournisseurs de la société, en lecture ; en écriture, ce que l'écran permet au compte du jeton, par le même geste et le même jeton de demande.

**Écrans à créer**, avec leurs images à faire accepter : « API et webhooks » dans l'espace de la société et dans les paramètres d'un établissement (jetons, cases, adresses, derniers envois et leur statut) ; la page de documentation de l'API v1, en lecture.

**Corrections et intégrations** : **S111** pour l'API.

**Règles à réécrire** (à proposer) : `outillage.md`, l'accord de l'éditeur sur l'API REST et ses webhooks (QE3) ; `isolation-et-lectures.md` dit qu'un jeton n'ouvre que la portée de son compte ; `paiements-et-avoirs.md`, le jeton de demande de l'API.

**Tests.**
- Node :
  - un jeton d'un établissement refusé dans un autre, avec la réponse 404 de toute ressource inconnue, sans dire que l'objet existe ;
  - un jeton révoqué, expiré, ou dont le compte a perdu la portée : 401 ;
  - une case non cochée : 403 sur une ressource de la portée ;
  - un jeton d'un vendeur, d'un observateur, d'un compte d'un cabinet ou de l'expert-comptable déclaré : création refusée par la base ;
  - la limite atteinte (60e demande de la minute) puis dépassée (61e : 429, avec `Retry-After`) ;
  - une demande rejouée avec le même jeton de demande rend le même résultat ; le même jeton avec un autre contenu est refusé ;
  - la pagination rend chaque ligne une fois, même quand une ligne s'ajoute entre deux pages ;
  - un webhook qui échoue puis réussit : un seul envoi réussi ; un événement rejoué : un seul envoi par adresse ;
  - le corps d'un envoi n'a aucun `id` ni aucune colonne secrète ; sa signature HMAC-SHA256 se vérifie avec le secret ;
  - un événement d'un établissement ne part jamais vers une adresse d'un autre établissement ;
  - deux onglets qui écrivent le même objet par l'API et par l'écran : le second reçoit le refus de la base ou le même résultat.
- Navigateur : chaque geste des écrans « API et webhooks » ; un appel de l'API depuis la console de la démonstration.

**`cahier/6`** : les règles des 4 tables.

**`cahier/5`** : L81 cite ce module et ses 4 tables ; son « Entrée » garde l'accord de l'éditeur (QE3).

---

### Module 23 · Intégrations externes et paiement en ligne

**Phase de `cahier/5`** : 3.11 (L82, étape 11) ; un agent Opus code l'encaissement en ligne (caisse sécurisée) ; le relecteur TVA et caisse et le relecteur sécurité de l'isolation le relisent.

**Objet.** Le paiement en ligne d'une facture et les outils comptables branchés sur les événements, d'après les réponses de l'éditeur du 09/12/2026 :
- PILIQI enregistre seul le paiement reçu, dès que le prestataire le confirme, au nom de l'établissement, sans vendeur ; la facture est payée aussitôt ; la clôture du jour le montre en mode « Paiement en ligne » ;
- pour un devis, l'établissement le transforme d'abord en facture, puis le client reçoit un lien pour payer ; rien ne part sans l'établissement ;
- les frais du prestataire sont payés par l'établissement sur son propre compte chez lui ; PILIQI ne prend rien sur les paiements ;
- l'argent va directement au compte de l'entreprise chez le prestataire, jamais à l'éditeur (décision du 02/11) ;
- rien n'est jamais remboursé ; une contestation par la banque du client s'enregistre comme une contre-passation, et la facture redevient due.

**Étape 0 · Étude de complétude** (`nouveau-piliqi.md`, décision du 09/12/2026 ; 2.0, point 0). Avant les écrans, l'agent écrit `en-cours/etude-module-23.md` sur cette liste, d'après les lois en vigueur (relues sur Légifrance, le BOFiP, le site de la CNIL et les textes européens) et les besoins des professionnels qui se servent de cette partie : chaque besoin, sa source, ce qui le porte dans ce module, ou « manque ». Un manque s'ajoute au module (tables dans `cahier/2`, gestes, écrans) ; une règle légale qu'aucune entrée ne tranche reçoit sa décision dans `cahier/4` (2.0, point 4) ; l'image de chaque écran nouveau passe à l'éditeur avant son code.
- le paiement en ligne et son prestataire (PE1 ; DSP2, directive (UE) 2015/2366, art. 3 et 97 : exclusion du prestataire technique, authentification forte) ;
- aucune donnée de carte chez PILIQI (norme PCI DSS du prestataire) ;
- les frais d'un paiement par carte, qu'aucun supplément ne fait payer au client (C. mon. fin. L. 112-12) ;
- la contestation d'un paiement et la facture qui redevient due ; rien n'est remboursé (`paiements-et-avoirs.md`) ;
- les mentions de la facture due : pénalités de retard et indemnité forfaitaire de recouvrement (C. com. L. 441-10, D. 441-5), lien de paiement dans l'envoi ;
- les outils comptables branchés : ce qu'ils lisent, l'export des écritures (module 11, seconde partie, CS1), le choix des outils (QE5).

**Tables mises en service (4, nouvelles, écrites dans `cahier/2` le 09/12/2026).**
- Partie 2 : `connexions_integrations` (société) : l'outil (liste fermée de l'éditeur, QE5), sa portée, son jeton d'accès chiffré, le jeton de l'API et l'adresse de webhooks qu'il utilise ; une connexion en cours par outil et par portée.
- Partie 6, toutes de niveau établissement :
  - `comptes_paiement_en_ligne` : le compte de l'établissement chez le prestataire (QE4), au nom de l'entreprise, ses secrets chiffrés, un seul en cours ;
  - `liens_paiement` : le lien d'une facture émise, pour son reste dû, l'empreinte du jeton de l'adresse (secret), un seul ouvert par facture ;
  - `paiements_en_ligne` : la confirmation du prestataire (`reference_prestataire` et `cle_de_rejeu` uniques dans l'établissement), l'encaissement inscrit (`paiement_id`), la contestation et sa contre-passation.

17 unicités, 19 clés, 12 contrôles, 15 déclencheurs, dont 7 nommés.

**Nettoyage de `cahier/2`** (les tables du module 6 sont en service ; un agent Opus fait ces changements) :
- `paiements` : le mode `en_ligne` (« Paiement en ligne ») ; `cree_par` nul seulement pour ce mode (contrôle `cree_par IS NOT NULL OR mode_paiement = 'en_ligne'`) ; `garde_vente_paiements` laisse passer l'encaissement sans compte du mode `en_ligne` ; la phrase dit qu'un paiement en ligne n'est inscrit que par `paiement_en_ligne.confirmer` ;
- `0-controle-verifier-isolation.md`, « Ventes et encaissements » : une ligne de `paiements` du mode `en_ligne` sans compte n'est une anomalie que si aucune ligne de `paiements_en_ligne` ne la désigne ; un contrôle nouveau signale un paiement `en_ligne` que rien ne désigne ;
- `clotures_caisse` : le total du mode « Paiement en ligne » à part ; un paiement en ligne n'entre dans aucune caisse personnelle ;
- `actions_traitees` : `user_id` nul pour une action du système (confirmation du prestataire), le jeton étant alors la clé de rejeu de la notification ;
- `envois_documents` : le type `lien_paiement` (l'e-mail qui porte le lien).

**Déclencheurs nommés à écrire (7).**
- `connexions_integrations_par_le_proprietaire`
- `comptes_paiement_en_ligne_par_le_proprietaire`
- `comptes_paiement_en_ligne_societe_validee`
- `liens_paiement_d_une_facture_emise`
- `liens_paiement_auteur_de_l_etablissement`
- `paiements_en_ligne_seule_la_contestation`
- `paiements_en_ligne_montant_du_lien`

**Décisions légales à écrire dans `cahier/4` avant le code** : **PE1** (PILIQI prestataire technique, jamais en possession des fonds ; l'encaissement à la confirmation ; frais à la charge de l'entreprise ; contestation ; TVA exigible d'un paiement en ligne), écrite le 09/12/2026 ; déjà dans `cahier/4`, citées sans être récrites : S19 (TVA des prestations exigible à l'encaissement), S20 (acomptes).

**Services simulés** (1.11), nouveaux :
- `Services.paiement.ouvrirCompte(etablissement)` : rend un identifiant de compte et le secret des notifications, actif après une confirmation simulée (J+1 au calendrier) ;
- `Services.paiement.payer(lien, carte)` : la page de paiement simulée ; la carte `4242 4242 4242 4242` réussit, `4000 0000 0000 0002` est refusée ; le succès produit une notification signée, que le planificateur remet aussitôt à `paiement_en_ligne.confirmer` ;
- `Services.paiement.contester(reference)` : une contestation de la banque du client, notifiée de même ;
- `Services.outilComptable.recevoir(evenement)` : l'outil comptable simulé, qui reçoit les événements par une adresse de webhooks (module 22) et lit par un jeton.

**Données fictives** (`fictif/m23.js`) : un compte de paiement actif dans deux établissements ; trois factures payées en ligne, dont une contestée ; un lien ouvert, un expiré ; un outil comptable fictif, marqué comme tel (`outil-comptable-fictif`, QE5), branché sur la société fictive principale.

**Lectures permises** : proposées au coordinateur (RP2), sans numéro tant que `isolation-et-lectures.md` ne les écrit pas :
- la page publique de paiement, ouverte par le lien : la facture qu'il désigne (numéro, date, montant dû, nom et adresse de l'établissement, nom du client), jamais une autre, comme LP-14 pour le devis ;
- la notification du prestataire, reçue hors de tout panneau : le compte et le lien désignés par l'identifiant du compte et l'empreinte du lien, filtrés par établissement, après la vérification de la signature.

**Gestes.**
- `paiement_en_ligne.compte_ouvrir` et `paiement_en_ligne.compte_retirer` (propriétaire seul, double authentification) ;
- `lien_paiement.creer` (qui a `paiement.creer` dans l'établissement) : sur une facture émise, pour son reste dû ; `lien_paiement.envoyer` par e-mail (module 7) ; `lien_paiement.retirer` ;
- `devis.transformer_en_facture` (module 7) puis `lien_paiement.creer` : le chemin d'un devis accepté ;
- `paiement_en_ligne.confirmer` (origine `systeme`, sur la notification signée) : vérifie la signature et le montant, inscrit l'encaissement du mode « Paiement en ligne » dans la caisse sécurisée, avec sa TVA exigible répartie comme tout encaissement (S19), ferme le lien ; une notification rejouée rend le même résultat ;
- `paiement_en_ligne.contester` (origine `systeme`) : contre-passe l'encaissement ; la facture redevient due ; rien n'est remboursé ;
- `integration.connecter` et `integration.retirer` (propriétaire ou administrateur de la portée) ;
- un surplus (le client paie après un paiement au comptoir du même reste dû) devient un crédit du client, comme tout trop-perçu (`paiements-et-avoirs.md`) ; le lien se ferme dès que le reste dû est nul.

**Écrans à créer**, avec leurs images à faire accepter : « Paiement en ligne » des paramètres de l'établissement (compte, statut, frais rappelés) ; le bouton « Lien de paiement » de la fiche facture ; la page publique de paiement ; « Intégrations » de l'espace de la société ; la ligne « Paiement en ligne » de la clôture du jour.

**Corrections et intégrations** : **S116** (services extérieurs choisis par l'éditeur : QE4, QE5) ; le geste du paiement au comptoir (module 6) refuse le mode `en_ligne`.

**Cas de référence** : famille `paiement_en_ligne` : une prestation de 120,00 TTC à 20 % payée en ligne : 20,00 de TVA exigible à la confirmation ; une facture mixte de 240,00 TTC à 20 % (120,00 de biens livrés, 120,00 de services), dont 120,00 encaissés au comptoir : le lien porte le reste dû de 120,00, et à sa confirmation la TVA exigible des services se répartit comme pour tout encaissement partiel (S19) ; la contestation contre-passe l'encaissement et sa TVA exigible.

**Écritures de la société (étape 5 ; module 11, seconde partie ; D20)** : ce module ajoute à `base/calculs/ecritures.js` les écritures du paiement en ligne, calculées depuis les montants enregistrés, et le cas 14 de la famille `ecritures` :
- confirmation : journal `CA-EL` de l'établissement, à la date de la confirmation, `5118` « Paiements en ligne à encaisser » débit, `411` crédit, et la TVA exigible gardée de l'encaissement : `44585…` débit, `44571…` crédit ;
- contestation : la contre-passation, l'inverse, TVA exigible gardée comprise, à la date de la contestation ;
- versement du prestataire sur le compte bancaire de l'entreprise : l'opération bancaire s'affecte (module 11, L57) à `5118` pour le montant des paiements versés et à `6278` pour les frais retenus ;
- cas 14 : une prestation de 240,00 € TTC à 20 % payée en ligne : `5118` débit 240,00, `411` crédit 240,00, `4458511` débit 40,00, `4457111` crédit 40,00 ; sa contestation, l'inverse ; le versement de 236,40 € (frais de 3,60 €) : `512101` débit 236,40, `6278` débit 3,60, `5118` crédit 240,00.

**Règles à réécrire** (à proposer, RP4) : `paiements-et-avoirs.md` (paiement en ligne sans vendeur, contestation) ; `caisse-et-clotures.md` (mode « Paiement en ligne » dans la clôture du jour) ; `documents-de-vente.md` (devis transformé en facture avant le lien) ; `comptes-et-equipe.md` (« Ventes » : un encaissement du système n'est la vente d'aucun compte).

**Tests.**
- Node :
  - une notification dont la signature est fausse, refusée sans rien écrire ; rejouée, un seul encaissement ;
  - un paiement en ligne d'un établissement jamais imputé dans un autre, même si la notification nomme une facture d'un autre établissement ;
  - un lien sur une facture en brouillon, payée ou d'un compte de paiement retiré, refusé ; un second lien ouvert refusé ;
  - un compte de paiement ouvert par un administrateur, un compte d'un cabinet ou l'expert-comptable déclaré : refusé ; dans une société suspendue : refusé ;
  - l'encaissement en ligne n'a pas de vendeur et passe la garde des ventes ; un encaissement au comptoir sans compte est refusé ;
  - la contestation contre-passe, la facture redevient due, aucun remboursement ;
  - deux onglets : un paiement en ligne et un paiement au comptoir du même reste dû ; le second devient un crédit du client, jamais deux fois le même dû ;
  - TVA exigible au centime sur les cas de référence ;
  - écritures : le cas 14 équilibré au centime ; la contestation remet `5118`, `411`, `4458511` et `4457111` à leur solde d'avant la confirmation ; `5118` revient à zéro quand le versement du prestataire est affecté.
- Navigateur : chaque geste ; le parcours entier, de la facture au lien, au paiement simulé et à la clôture du jour.

**`cahier/6`** : les règles des 4 tables et celles que le nettoyage change sur `paiements`, `clotures_caisse` et `actions_traitees`.

**`cahier/5`** : L82 cite ce module, PE1 et ses 4 tables ; son « Entrée » ne dit plus que la règle du paiement en ligne reste à trancher (réponses du 09/12/2026) ; ses marques gardent le choix du prestataire (QE4) et des outils (QE5).

---

### Module 24 · Abonnements et facturation des sociétés par l'éditeur

**Phase de `cahier/5`** : 3.11 (L83, étape 12) ; un agent Opus code la facturation ; le relecteur TVA et caisse la relit.

**Objet.** Chaque société validée souscrit un plan pour ses établissements ; l'éditeur la facture chaque mois, pour les jours où chacun de ses établissements est ouvert ; un cabinet a son plan et peut payer l'abonnement d'un client qu'il invite ; la suspension, la résiliation et la réactivation se font au niveau de la société.

**Étape 0 · Étude de complétude** (`nouveau-piliqi.md`, décision du 09/12/2026 ; 2.0, point 0). Avant les écrans, l'agent écrit `en-cours/etude-module-24.md` sur cette liste, d'après les lois en vigueur (relues sur Légifrance, le BOFiP, le site de la CNIL et les textes européens) et les besoins des professionnels qui se servent de cette partie : chaque besoin, sa source, ce qui le porte dans ce module, ou « manque ». Un manque s'ajoute au module (tables dans `cahier/2`, gestes, écrans) ; une règle légale qu'aucune entrée ne tranche reçoit sa décision dans `cahier/4` (2.0, point 4) ; l'image de chaque écran nouveau passe à l'éditeur avant son code.
- les factures de l'éditeur (AB1) : mentions entre professionnels (CGI, annexe II, art. 242 nonies A ; C. com. L. 441-9), numérotation, avoir, facture électronique ;
- les délais de paiement, les pénalités et l'indemnité de 40 € (C. com. L. 441-10, D. 441-5) ;
- le prélèvement SEPA, son mandat et son rejet (règlement (UE) n° 260/2012) (QE6) ; la plateforme agréée de l'éditeur (QE13) ;
- la TVA d'un service rendu à un professionnel, selon le territoire du siège du client (CIBS, L. 211-92, L. 215-4 et L. 215-5 ; `territoires-et-ventes-hors-de-france.md` ; AB1) ;
- les conditions générales, la résiliation, la suspension et la réactivation, et les données de la société après la résiliation (`caisse-et-clotures.md`, conservation) ;
- les plans, leurs prix et l'abonnement payé par un cabinet (QE1, QE2).

**Tables mises en service (7, nouvelles, écrites dans `cahier/2` le 09/12/2026, `suspensions_societe` au troisième contrôle du plan comptable, après la réponse à QE25).**
- Partie 16 : `plans_abonnement` (site) : `code`, `nom`, `pour_un_cabinet`, `prix_mensuel_ht` par établissement actif (QE1), `limite_comptes`, `limite_etablissements`, `fonctionnalites` (liste), `valable_du`, `valable_au` ; un prix ne change jamais, un nouveau prix est une nouvelle ligne.
- Partie 1 :
  - `periodes_abonnement` (société) : le plan, `statut` (`actif`, `suspendu`, `resilie`), `debut_le`, `fin_le`, le mode de paiement, le mandat, `lien_payeur_id` (le lien du cabinet qui paie, accepté par le client) ; une seule en cours par société ;
  - `series_factures_editeur` (site) : la série de chaque société facturée, un préfixe tiré au hasard, qui ne dit rien de l'ordre ni du nombre des inscriptions (AB1) ;
  - `factures_editeur`, `lignes_facture_editeur`, `paiements_factures_editeur` (société) : la facture ou l'avoir, figé à l'émission, son destinataire figé, le territoire du siège du client (`territoire_tva`) et la mention de TVA qu'il impose (`mention_tva`, contrôle `factures_editeur_mention_du_territoire`), ses lignes par établissement et jours actifs, calculées depuis leur HT, au taux de 20 % ou de 8,5 % ou sans taux (`lignes_facture_editeur_taux_connu`), ses paiements et leurs rejets ;
  - `suspensions_societe` (société) : chaque suspension de la société et sa levée (`motif`, `suspendue_le`, `levee_le`), ouverte par chaque geste qui suspend la société et levée par celui qui la rend active, jamais par une résiliation, une révocation ou une fermeture ; en ajout seul hors la pose unique de la levée ; lue par les CA3 notées après la levée (module 10, `ca3_societe_compte_qui_note`) et par la chaîne du crédit.

19 unicités, 15 clés, 27 contrôles, 25 déclencheurs, dont 7 nommés.

**Nettoyage de `cahier/2`.**
- `societes` : la phrase de la suspension et de la résiliation dit leur effet sur l'abonnement ; aucune colonne nouvelle.
- `ca3_societe` : la branche de la levée d'une suspension de `ca3_societe_compte_qui_note`, déjà écrite (QE25 tranchée le 09/12/2026 ; critère de la période finie avant la levée au quatrième contrôle, Q5), qui lit `suspensions_societe` ; ce module la code.
- `0-controle-verifier-isolation.md` : `plans_abonnement` et `series_factures_editeur` sont de portée globale ; le contrôle de la nuit des tables de la société est déjà écrit ; « Tables de l'éditeur hors des scopes » (écrite le 09/12/2026, M9 de la revue) dit pourquoi `series_factures_editeur` et `journal_editeur` sont hors de `BelongsToSociete`, et contrôle chaque nuit leur filtre par société.

**Déclencheurs nommés à écrire (7)** : `plans_abonnement_prix_jamais_modifie`, `periodes_abonnement_societe_validee`, `periodes_abonnement_par_le_proprietaire`, `factures_editeur_emise_intouchable`, `factures_editeur_d_une_societe_validee`, `lignes_facture_editeur_taux_du_territoire_du_siege`, `suspensions_societe_seule_la_levee` ; et la branche de la levée de `ca3_societe_compte_qui_note` (module 10).

**Décisions légales à écrire dans `cahier/4` avant le code** : **AB1** (les factures de l'éditeur : série par société, mentions, TVA, pénalités et indemnité de 40 €, facture électronique, conservation), écrite le 09/12/2026 ; déjà dans `cahier/4`, citée sans être récrite : S11 (ce que l'éditeur garde au départ d'une société).

**Services simulés** (1.11), nouveaux :
- `Services.encaissementEditeur.prelever(mandat, montant)` : le prestataire de paiement de l'éditeur (QE6) ; réussit, ou rejette le prélèvement d'une société fictive marquée « impayé », notifié J+3 ;
- `Services.pdp.deposer` (module 9), avec l'éditeur pour émetteur : le dépôt de la facture de l'éditeur sur sa plateforme agréée (QE13).

**Données fictives** (`fictif/m24.js`) : trois plans (QE1 : valeurs fictives, marquées comme telles, jusqu'à la réponse de l'éditeur) ; un abonnement par société fictive validée ; douze mois de factures pour la société fictive principale, dont un mois où un établissement a fermé le 10 ; un prélèvement rejeté puis régularisé ; le cabinet fictif payant l'abonnement d'un client invité.

**Lectures permises** : aucune nouvelle dans les espaces des sociétés ; le propriétaire et l'administrateur de tous les établissements lisent les factures de l'éditeur de leur société ; un compte qui ne voit pas tous les établissements n'en lit aucune, puisque chaque ligne nomme un établissement. Les lectures de l'éditeur viennent au module 25 (RP1). Proposée au coordinateur (QE2) : le cabinet qui paie l'abonnement d'un client lit sur sa propre facture le nom de ce client et un montant forfaitaire, jamais le nombre de ses établissements.

**Gestes.**
- `abonnement.souscrire` (propriétaire, à la validation de la société ; une société non validée ne souscrit pas) ; `abonnement.changer_de_plan` (le nouveau plan au jour même : la ligne en cours se clôt la veille) ; `abonnement.resilier` (fin du mois en cours) ; `abonnement.reactiver` ;
- `abonnement.mandat` (prélèvement SEPA ou carte, chez le prestataire de l'éditeur) ;
- `abonnement.payeur_cabinet_accepter` (le propriétaire accepte que le cabinet qui l'invite paie) ;
- `facturation.emettre` (origine `systeme`, le premier jour du mois, au calendrier de Paris, pour le mois écoulé) : une ligne par établissement, pour ses jours ouverts d'après `periodes_activite`, montant HT = prix mensuel × jours ouverts ÷ jours du mois, arrondi une fois au centime, TVA de la ligne selon le territoire du siège de la société cliente, figé sur la facture (`territoire_tva`), arrondie une fois au centime sur le HT de la ligne, puis TTC = HT + TVA (AB1) : 20 % en métropole et en Corse ; 8,5 % en Guadeloupe, en Martinique et à La Réunion, où le service est situé chez le client et reste à la TVA française, due par l'éditeur (L. 211-92, L. 215-4, L. 215-5), sans mention d'autoliquidation ; aucune TVA française, avec la mention « TVA non applicable, art. L. 211-92 du CIBS », en Guyane, à Mayotte, à Saint-Martin, à Saint-Barthélemy, à Saint-Pierre-et-Miquelon et hors de l'Union européenne ; aucune, avec la mention « Autoliquidation » et le numéro de TVA du client, pour un client assujetti d'un autre pays de l'Union ; les taux se lisent dans la liste datée des taux par territoire (`taux_tva_territoires`, S13), à la date de la fin de la période facturée ; aucune facture d'une société non validée, d'une société sans établissement ouvert dans le mois (hors l'établissement d'un cabinet), ni d'un mois tout entier suspendu ; la facture se dépose sur la plateforme agréée de l'éditeur ;
- `facturation.paiement` et `facturation.rejet` (origine `systeme`) ; un rejet pose la facture « due » et, après 15 jours sans paiement, la suspension pour impayé ;
- `facturation.avoir` (éditeur, module 25) : un avoir qui corrige une facture, jamais une facture modifiée ;
- limites : la création d'un compte ou d'un établissement au-delà de la limite du plan est refusée avec le message du plan ; une fonctionnalité hors du plan s'affiche fermée, avec le plan qui l'ouvre.
- Suspension et résiliation (réponse de l'éditeur du 09/12/2026) : PILIQI arrête la CA3 de la société et ses charges ne se déposent plus (les gestes du module 10 refusent `charge.creer`, `charge.valider` et la préparation de la CA3 dans une société suspendue ou résiliée) ; les clôtures de caisse et l'e-reporting de ses établissements continuent. Chaque suspension s'ouvre dans `suspensions_societe`, et la réactivation la lève (`levee_le`), dans la transaction du geste ; une résiliation, une révocation ou une fermeture ne la lèvent pas. Après la levée (règle réécrite le 09/12/2026, correction 4b du plan comptable), chaque période qui n'a dans PILIQI ni CA3 déposée, ni note, ni copie se prépare de nouveau dans PILIQI comme avant la suspension (module 17, ou la note sans cabinet lié), et la société note, même avec un cabinet lié, chaque période finie avant la levée qu'elle a déjà déclarée hors de PILIQI (module 10 ; Q5 du quatrième contrôle), une transmission rejetée ne comptant pas comme une CA3 déposée ; tant qu'une période finie avant la levée n'est ni déclarée dans PILIQI ni notée, les périodes qui la suivent, jusqu'à la première déclarée dans PILIQI ou notée, dont la ligne 27 ancre de nouveau la chaîne, sont des estimations sans crédit reporté, et l'exercice qui la couvre ne se clôture pas (règle réécrite, correction 4c du plan comptable) ; une société résiliée, révoquée ou close ne clôture plus d'exercice dans PILIQI (module 11) ; le crédit de départ n'est pas la voie de la reprise (QE25 tranchée le 09/12/2026, `charges-et-tva.md`).

**Écrans à créer**, avec leurs images à faire accepter : « Abonnement » de l'espace de la société (plan, établissements comptés, prochain prélèvement, changement de plan, résiliation) ; « Factures de PILIQI » (liste, PDF) ; le choix d'un plan à la validation de la société ; le bandeau d'une société suspendue pour impayé ; le bandeau d'une société résiliée ou révoquée, qui montre la même lecture seule qu'une société suspendue et dit pourquoi, et que ses documents se conservent dix ans (`societe-et-etablissements.md`, décision de l'éditeur du 09/12/2026) ; dans l'espace du cabinet, « Abonnements payés pour mes clients ».

**Corrections et intégrations** : la réponse de l'éditeur du 09/12/2026 sur la société suspendue ou résiliée (`charges-et-tva.md`, ligne 40, à réécrire : RP5) ; `societe-et-etablissements.md`, « Une société sans établissement ne vend rien et n'est jamais facturée », que TA, partie 4, rend sans objet.

**Cas de référence** : famille `abonnement` (valeurs fictives jusqu'à QE1) : deux établissements à 30,00 € HT par mois, l'un fermé le 10 d'un mois de 30 jours : 30,00 + 30,00 × 9 ÷ 30 = 39,00 € HT, TVA 7,80 €, TTC 46,80 € ; un établissement rouvert le 21 d'un mois de 31 jours : 30,00 × 11 ÷ 31 = 10,645… arrondi à 10,65 € HT ; une société non validée : aucune facture ; TVA selon le siège, sur 30,00 € HT d'un mois entier : métropole ou Corse, TVA 6,00 €, TTC 36,00 € ; La Réunion, TVA 8,5 % 2,55 €, TTC 32,55 €, sans mention d'autoliquidation ; Guyane, aucune TVA, TTC 30,00 € et la mention « TVA non applicable, art. L. 211-92 du CIBS » ; client belge assujetti, aucune TVA et la mention « Autoliquidation » ; un établissement ouvert 17 jours d'un mois de 31 : 30,00 × 17 ÷ 31 = 16,451… arrondi à 16,45 € HT, TVA 3,29 € à 20 %, 1,40 € à 8,5 %.

**Règles à réécrire** (à proposer) : `societe-et-etablissements.md` (abonnement, suspension pour impayé, résiliation, réactivation) ; `cabinets.md`, « L'abonnement d'un cabinet » (QE2) ; `charges-et-tva.md`, ligne 40 (RP5).

**Tests.**
- Node :
  - société non validée, suspendue, résiliée, réactivée : facturée ou non, selon les cas de référence ;
  - TVA de la facture selon le siège du client, sur les cas de référence : 20 % en métropole et en Corse ; 8,5 %, sans mention, en Guadeloupe, en Martinique et à La Réunion ; aucune, avec « TVA non applicable, art. L. 211-92 du CIBS », en Guyane, à Mayotte, à Saint-Martin, à Saint-Barthélemy, à Saint-Pierre-et-Miquelon et hors de l'Union ; aucune, avec « Autoliquidation », pour un assujetti d'un autre pays de l'Union ; une facture dont la mention ne suit pas son territoire refusée par la base (`factures_editeur_mention_du_territoire`) ; un taux hors de 20 % et 8,5 % refusé (`lignes_facture_editeur_taux_connu`) ; la TVA calculée sur le HT de la ligne, arrondie une fois, de part et d'autre d'un demi-centime ;
  - une société résiliée ou révoquée : lecture seule comme une société suspendue, le bandeau qui dit pourquoi et la conservation de dix ans, ses documents téléchargeables, aucun geste d'écriture permis ;
  - un établissement fermé puis rouvert dans le mois ; fermé tout le mois : aucune ligne ;
  - une limite du plan atteinte (permis) puis dépassée (refusé) ;
  - une facture émise ne change plus ; un avoir la corrige ; un numéro jamais redonné ; deux sociétés ont deux séries dont le préfixe ne dit rien de l'ordre des inscriptions ;
  - aucune facture de l'éditeur ne se lit par un compte qui ne voit pas tous les établissements ; aucune ligne ne nomme un établissement d'une autre société ;
  - dans une société suspendue, une charge et une CA3 refusées, une clôture de caisse et un e-reporting faits ;
  - `suspensions_societe` : la suspension s'ouvre au geste qui suspend, dans sa transaction ; une seconde suspension ouverte de la même société refusée (`suspensions_societe_une_en_cours`) ; une suspension d'une société qui n'est pas suspendue refusée ; la levée posée par la réactivation ; une levée posée avant que la société soit active refusée ; une levée changée ou effacée, un motif ou un instant de suspension changé, une ligne effacée : refusés (`suspensions_societe_seule_la_levee`, `suspensions_societe_sans_suppression_delete`) ; une levée qui n'est pas après la suspension refusée ; une société suspendue puis résiliée : la suspension reste ouverte ; le contrôle de la nuit relève une société suspendue sans suspension ouverte et une société active avec une suspension ouverte ; deux suspensions de la même société lancées ensemble (groupe `concurrence`) : une seule s'ouvre ; isolation : une suspension n'est lue que dans sa société ; les CA3 notées après la levée et la chaîne du crédit de la reprise, qui repart de la ligne 27 de la première période déclarée ou notée après une période non déclarée (module 10 ; correction 4c du plan comptable ; bornes de la période finie avant la levée, de part et d'autre de la veille de la levée ; Q5 du quatrième contrôle) ; la reprise (correction 4b du plan comptable) : une période finie avant la levée, sans CA3, préparée et télétransmise de nouveau par le cabinet le jour de la levée, permise, la veille, refusée (module 17), et une transmission rejetée qui ne compte pas ; la clôture de l'exercice qui couvre la suspension (module 11) ;
  - deux onglets : une fermeture d'établissement le jour de la facturation ; la facture compte l'établissement jusqu'à la veille, jamais deux fois.
- Navigateur : chaque geste ; le parcours d'une souscription et d'un changement de plan.

**`cahier/6`** : les règles des 7 tables.

**`cahier/5`** : L83 cite ce module, AB1 et ses 7 tables ; son « Entrée » garde les choix de l'éditeur (QE1, QE2, QE6, QE13).

---

### Module 25 · Administration de l'éditeur

**Phase de `cahier/5`** : 3.11 (L84, étape 13) et CT4 pour sa campagne, hors maquette ; le relecteur sécurité de l'isolation relit chaque lecture de l'éditeur ; le second contrôle après une faille d'isolation s'applique.

**Objet.** L'espace de l'éditeur, hors de toute société : ses opérateurs, ses lectures, ses procédures exceptionnelles reprises des commandes `editeur:*`, la récupération du compte d'un propriétaire, les statistiques, les journaux du système, l'attestation de la caisse sécurisée de chaque établissement, et l'accès aux données d'un établissement, seulement explicite, borné et audité.

**Étape 0 · Étude de complétude** (`nouveau-piliqi.md`, décision du 09/12/2026 ; 2.0, point 0). Avant les écrans, l'agent écrit `en-cours/etude-module-25.md` sur cette liste, d'après les lois en vigueur (relues sur Légifrance, le BOFiP, le site de la CNIL et les textes européens) et les besoins des professionnels qui se servent de cette partie : chaque besoin, sa source, ce qui le porte dans ce module, ou « manque ». Un manque s'ajoute au module (tables dans `cahier/2`, gestes, écrans) ; une règle légale qu'aucune entrée ne tranche reçoit sa décision dans `cahier/4` (2.0, point 4) ; l'image de chaque écran nouveau passe à l'éditeur avant son code.
- l'accès de l'éditeur aux données d'un établissement (AD1) : motif, durée, lecture seule, journal, information du propriétaire (`developpement.md`, « Sécurité » : un moyen explicite et audité) ;
- les réquisitions judiciaires et administratives (C. proc. pén., art. 60-1, 77-1-1 et 99-3) (AD1) ;
- la sécurité des comptes des opérateurs : double authentification, moindre privilège, revue des accès (recommandations de l'ANSSI) ;
- la conservation des données de connexion et des journaux du système (décret n° 2021-1362 ; AD1, un an) ;
- l'attestation de l'éditeur pour la caisse sécurisée (CGI, art. 286, I, 3° bis ; S17) ;
- la récupération du compte d'un propriétaire et le transfert de propriété forcé : preuve d'identité et pouvoir de représentation (`comptes-et-equipe.md`) ;
- les statistiques de l'éditeur, sans aucun nom ni aucune donnée d'un client (RGPD, art. 5).

**Tables mises en service (6, nouvelles, écrites dans `cahier/2` le 09/12/2026).**
- Partie 2 :
  - `operateurs_editeur` (site) : comptes distincts de ceux des sociétés (`identifiant_operateur` unique, empreinte Argon2id du secret, clé de la double authentification chiffrée), `est_administrateur`, désactivation ; ils remplacent la liste `EDITEUR_OPERATEURS` du code existant ;
  - `journal_editeur` (site, en ajout seul) : chaque acte (connexion, procédure, lecture, ouverture, suspension), son opérateur et, pour une procédure grave, le second opérateur, la société et l'établissement visés, la justification et l'empreinte de la pièce ;
  - `ouvertures_editeur` (établissement) : l'accès d'un opérateur aux données d'un établissement, `origine` (`demande_du_proprietaire`, `incident`, `requisition`), `motif`, `ouvert_le`, `ferme_au_plus_tard_le` (24 heures au plus) ;
  - `recuperations_propriete` (société) : justificatif, code par courrier recommandé (empreinte secrète), opposition de 7 jours, deux opérateurs distincts, une seule en cours par société ;
  - `journaux_systeme` (site) : les comptes rendus de la vérification de la nuit, de `caisse:verifier`, du planificateur et des files d'attente, sans donnée personnelle, effacés au bout d'un an.
- Partie 6 : `attestations_editeur` (établissement, en ajout seul) : l'attestation individuelle de l'éditeur pour la caisse sécurisée d'un établissement (S17), une par version de PILIQI.

12 unicités, 16 clés, 16 contrôles, 22 déclencheurs, dont 5 nommés.

**Nettoyage de `cahier/2`.**
- `etablissements` : `etablissements_cede_ne_se_rouvre_pas` reçoit l'exception de l'annulation d'une cession par l'éditeur (`AnnulerCessionAction`), inscrite à `journal_editeur` dans la même transaction ; l'entrée du stock au même coût suit (`entree_annulation_cession`, module 19).
- `societes` et `etablissements` : la suspension et sa levée par l'éditeur s'inscrivent à `journal_editeur` ; la phrase le dit.
- `0-controle-verifier-isolation.md` : `operateurs_editeur`, `journal_editeur` et `journaux_systeme` sont de portée globale, jamais lus par un compte d'une société.
- `attestations_editeur` : `cahier/5`, L26 crée la table avec la délivrance par la commande de l'éditeur ; L84 ajoute la clé vers `operateurs_editeur` en modifiant sa migration de création (une seule migration de création par table, `developpement.md`, « Développement : toujours repartir de zéro »).

**Déclencheurs nommés à écrire (5)** : `operateurs_editeur_un_administrateur_actif`, `ouvertures_editeur_seule_la_fermeture`, `ouvertures_editeur_demande_du_proprietaire`, `recuperations_propriete_apres_le_delai_d_opposition`, `journaux_systeme_seule_la_lecture`.

**Décisions légales à écrire dans `cahier/4` avant le code** : **AD1** (accès de l'éditeur aux données d'un établissement : sous-traitant, sur instruction, motivé, borné, visible du propriétaire ; journaux système un an), écrite le 09/12/2026 ; déjà dans `cahier/4`, citées sans être récrites : S17 (attestation de l'éditeur), S11 (départ d'une société), et les procédures que tranchent les règles (`societe-et-etablissements.md`, `cabinets.md`, `caisse-et-clotures.md`).

**Services simulés** : `Services.recommande.envoyer` (module 2) pour le code de la récupération ; `Services.authentificateur.code` (module 2) pour la double authentification des opérateurs.

**Données fictives** (`fictif/m25.js`, `COMPTES.md`) : deux opérateurs fictifs, un administrateur (`ed-admin`) et un opérateur (`ed-ops`) ; un journal de l'éditeur de trente jours ; une ouverture fermée, demandée par le propriétaire de la société fictive principale ; une récupération en opposition ; trente nuits de journaux système, dont une anomalie.

**Lectures permises.**
- LP-58 : l'examen exceptionnel d'un SIREN, fonction et test (déplacée de l'ancien module 19).
- Proposées au coordinateur (RP1), sans numéro tant que `isolation-et-lectures.md` ne les écrit pas : pour un opérateur de l'éditeur, la liste des sociétés (dénomination, SIREN, type, statut, dates, nombre d'établissements, plan), des établissements (SIRET, code, ville, statut, activités), des comptes (identifiant, rôle, statut, dernière connexion ; jamais un secret), des abonnements et des factures de l'éditeur ; les statistiques, agrégées, sans nom ; les données d'un établissement seulement pendant une ouverture en cours, par l'opérateur qui l'a ouverte, en lecture seule, chaque page lue inscrite à `journal_editeur`.

**Gestes.**
- Opérateurs : `operateur.creer`, `operateur.desactiver` (un administrateur de l'éditeur) ; `operateur.connexion` (identifiant, secret, double authentification) ; tout geste de l'espace de l'éditeur refuse une session d'une société, et tout geste d'une société refuse une session d'opérateur.
- Sociétés et établissements : `editeur.suspendre_societe`, `editeur.lever_suspension`, `editeur.suspendre_etablissement`, `editeur.lever_suspension_etablissement`, chacun avec sa justification ; `editeur.suspendre_societe` ouvre la suspension de la société dans `suspensions_societe` (motif editeur) et `editeur.lever_suspension` la lève, dans la transaction du geste (module 24 ; une suspension levée ouvre la note des CA3 déposées pendant elle, module 10).
- Procédures (une par commande `editeur:*` gardée par L01, L09, L26 et L46, chacune par l'action de sa commande, avec sa justification, sa pièce et son inscription à `journal_editeur`, celles que `ProcedureDeLEditeur` dit graves avec un second opérateur) : clôture d'une inscription (refus, type d'activité choisi par erreur) ; consultation et examen des pièces ; nouveau courrier et traitement à la main d'un courrier non reçu ; révocation d'une société qui a pris le SIREN d'un autre ; libération d'un SIRET (et d'un SIRET saisi par erreur) ; vérification, refus et retrait de l'inscription d'un cabinet à l'Ordre, constat de sa radiation (LP-57) ; examen (LP-58) et correction exceptionnelle d'un SIREN, et la régularisation des factures qui en suit ; correction du territoire ; changement légal de fin d'exercice ; annulation d'une cession ; retrait d'un ticket Z non signé.
- Récupération : `recuperation.ouvrir` (justificatif), `recuperation.envoyer_code` (courrier recommandé à l'adresse officielle du siège lue au registre national des entreprises, à défaut, pour une association, au répertoire Sirene, comme à l'inscription : `societe-et-etablissements.md`, « Vérification de la société »), `recuperation.saisir_code`, `recuperation.opposer` (tout compte de la société, propriétaire ou administrateur, avant le terme), `recuperation.faire` (après le délai de 7 jours, deux opérateurs) ; le transfert forcé passe par `transmissions_propriete` (module 2).
- Accès : `ouverture.ouvrir` (motif, origine ; une demande du propriétaire se fait depuis son espace par `assistance.demander`), `ouverture.fermer` ; le propriétaire voit chaque ouverture, en cours ou passée, et la ferme lui-même.
- Attestation : `attestation.delivrer` (une par établissement et par version) ; le propriétaire la télécharge et signe le volet 2 (module 6).
- Journaux : `journal_systeme.marquer_lu`.

**Écrans à créer**, avec leurs images à faire accepter : connexion de l'éditeur ; tableau de bord (statistiques) ; sociétés, fiche d'une société ; établissements ; comptes ; abonnements et factures ; une page par procédure ; récupération ; ouvertures en cours ; journal de l'éditeur ; journaux système ; attestations ; et, dans l'espace de la société, « Assistance de PILIQI » (demander, voir et fermer une ouverture). L'espace de l'éditeur n'entre jamais dans la démonstration publique (`build.py --publique`, contrôle du module 26).

**Corrections et intégrations** : **S139** pour l'espace de l'éditeur (écrans que la maquette ne montrait pas) ; la feuille de route, étape 13, reprise élément par élément.

**Cas de référence** : aucun calcul d'argent hors des procédures, qui reprennent ceux de leurs modules (avoir de régularisation : module 6 ; stock de l'annulation de cession : module 19).

**Règles à réécrire** (à proposer) : `isolation-et-lectures.md`, les lectures de l'éditeur (RP1) ; `comptes-et-equipe.md`, les opérateurs de l'éditeur et la récupération du compte d'un propriétaire ; `caisse-et-clotures.md`, l'effacement des journaux système (RP3).

**Tests.**
- Node :
  - chaque procédure permise et refusée (justification vide, pièce manquante, second opérateur absent ou le même) ;
  - le délai d'opposition la veille de son terme (refus de faire) et le jour du terme (permis) ; une opposition après le terme refusée ;
  - le code de récupération part à l'adresse du siège du registre national des entreprises, même quand le répertoire Sirene en donne une autre ; à celle du répertoire Sirene seulement pour une association que le registre ne connaît pas ;
  - révocation : la société révoquée passe en lecture seule, comme une société suspendue, avec le bandeau qui dit pourquoi et la conservation de dix ans ; ses documents restent téléchargeables ;
  - un compte d'une société refusé sur chaque geste de l'éditeur ; un opérateur refusé sur chaque geste d'une société ;
  - une ouverture de plus de 24 heures refusée ; une lecture de l'établissement hors d'une ouverture en cours : `Introuvable` ; chaque lecture pendant l'ouverture inscrite à `journal_editeur` ; l'ouverture se voit du propriétaire ;
  - le dernier administrateur de l'éditeur ne se désactive pas ;
  - le journal de l'éditeur ne se modifie ni ne se supprime ; un journal système s'efface au bout d'un an, jamais avant ;
  - une seconde attestation pour la même version refusée ;
  - deux onglets, deux opérateurs sur la même procédure : la seconde reçoit le refus du statut.
- Navigateur : chaque geste de chaque écran de l'éditeur ; la récupération de bout en bout, l'horloge avancée de 7 jours.

**`cahier/6`** : les règles des 6 tables.

**`cahier/5`** : L84 cite ce module, AD1 et ses 6 tables ; son « Code existant » dit que ses écrans appellent les actions des commandes `editeur:*` gardées par L01, L09, L26 et L46 (`cahier/8`, `app-http-console-et-autres.md`) ; L26 crée `attestations_editeur`.

---

### Module 26 · Écrans communs et finition

**Phase de `cahier/5`** : 3.12 (L86, écrans de chaque rôle ; L88, mise en ligne et démonstration publique), pour ce qui touche la démonstration. Les étapes 7 à 13 (L78 à L84) ont chacune leur module, de 19 à 25.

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

**Contrôle final.**
- `tables-en-service.json` est la liste de toutes les tables générées.
- `verifier.py` le contrôle désormais à chaque construction (C3 devient « égalité »).
- `S`, `load()` et `save()` d'état, `Pont.compteParPersonne` et la clé `piliqi-demo-state` ont disparu.
- C8 vérifie qu'aucun `S.` ne reste dans `app-*.js`.
- Aucun geste `transition.*` ne reste (C9).
- Chaque lecture permise de 1.7 a sa fonction et son test (C10), LP-58 comprise (module 25) ; l'espace de l'éditeur n'est pas dans la démonstration publique.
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
- Test `aucune-requete.js` : Playwright ouvre la page, fait le parcours guidé entier et chaque geste des modules 1 à 26 de `deux-onglets.js`, et attend zéro requête réseau après le chargement (`page.on('request')`) ; les services simulés des modules 19 à 25 (antivirus, webhooks, paiement, encaissement de l'éditeur) n'en font aucune.
- Chaque PDF, ticket, export, ZIP et Factur-X porte « Démonstration — sans valeur », vérifié par `pdftotext` sur un exemplaire de chaque, factures de l'éditeur, exports de données personnelles et FEC de la société compris.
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
| 11 | LP-26, LP-29, LP-65, `Fichiers.csv` | graphiques, téléchargements | oui | isolation |
| 11, seconde partie | `base/calculs/ecritures.js` (correspondance, écritures, lettrage, grand livre, balance), `base/calculs/fec.js` (format et contrôle du FEC, repris au module 17), LP-18 | « Journaux et écritures », rapports exportables, données fictives | oui | TVA et caisse ; isolation |
| 12 | marge, espèces, parts du lot, déclencheurs du livre | écrans du livre et de l'occasion | oui | TVA et caisse |
| 13 | LP du module, gestes du lien et de l'équipe, déclencheurs | écrans de ÉQUIPE 5.1 | oui | isolation |
| 14 | toutes les LP du module | écrans du cabinet sur un client, écrans de l'expert-comptable déclaré | oui | isolation |
| 15 | LP-40, LP-51, déclencheurs | écrans des échanges | oui | isolation |
| 16 | écritures, lettrage, rapprochement, écritures de TVA, LP-49 | écrans de la production | oui | TVA et caisse ; isolation (portée par dossier) |
| 17 | déclarations, liasse, FEC du dossier (par `base/calculs/fec.js` du module 11), honoraires, LP-41 | écrans | oui | TVA et caisse |
| 18 | calculs de la paie et des dividendes, LP-50 | écrans des missions | oui | TVA et caisse ; isolation |
| 19 | validation des fiches de comptage et de casse (coût moyen, TVA à reverser), sortie du stock à la cession, déclencheurs du stock | catégories, unités, import, écrans, données fictives | oui | TVA et caisse |
| 20 | déclencheurs des pièces jointes et des coordonnées bancaires, portée de chaque pièce | écrans des pièces jointes, des contacts et de l'IBAN | oui | isolation |
| 21 | anonymisation, export, effacements du planificateur | écrans des demandes et de la conservation | oui | isolation |
| 22 | jetons de l'API, portée et autorisations, signature des webhooks | page de documentation, écrans des jetons et des adresses | oui | isolation |
| 23 | encaissement en ligne, contestation, notification du prestataire, nettoyage de `paiements` et des clôtures | écrans du paiement en ligne et des intégrations, page publique | oui | TVA et caisse ; isolation |
| 24 | facturation de l'éditeur (jours actifs, TVA, avoirs), suspension et résiliation | écrans de l'abonnement et des factures de PILIQI | oui | TVA et caisse |
| 25 | opérateurs, lectures de l'éditeur, ouvertures, récupération, procédures graves | écrans de l'espace de l'éditeur | oui | isolation |
| 26 | politique de contenu, contrôle final de `verifier.py` | écrans communs, police, cartes, test sans requête | oui | isolation (contrôle final) |

**Corrections après la revue.**
- Une correction simple se fait en Sonnet 5.5, `high`.
- Une correction qui touche l'argent, la TVA, la caisse ou l'isolation se fait en Opus 5.5, `xhigh`.
- Après la correction d'une faille d'isolation, un second contrôle se fait en Opus 5.5, `xhigh`.

**Planification.** La planification d'un module qui découvre un point que ce plan ne règle pas se fait en Opus 5.5, `xhigh`, et s'écrit dans ce fichier avant le code.

---

## 4. Les risques et leurs parades

| Risque | Parade |
| --- | --- |
| **Taille de la page.** 2,22 Mo aujourd'hui ; police Inter intégrée (module 26) ; schéma, référentiels, catalogue des messages. | Les données fictives ne sont pas dans la page : seule leur graine (`seed.json`) y est, et les lignes se génèrent à l'ouverture. Les référentiels NAF et PCG ne gardent que les codes utilisés. C15 arrête la construction au-delà de 8 Mo, la moitié du plafond d'un artifact. |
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
| **Une contradiction entre la maquette et le cahier, ou un point qu'aucun des deux ne tranche**, découverte en cours de module. | Le module la soumet à l'éditeur (`nouveau-piliqi.md`), arrête ce point seul et fait le reste. La question s'écrit dans le compte rendu et dans la note de reprise. |
| **Une image d'écran pas encore acceptée** (`CLAUDE.md`, point 8). | Le module produit les images au début. En attendant l'accord, il fait le moteur, les gestes et les tests Node. L'écran se code seulement après l'accord, et comme l'image. |
| **Données personnelles dans les données fictives.** | Noms, adresses et numéros entièrement fictifs ; e-mails en `.example` ; SIREN, SIRET et IBAN de la liste vérifiée (C13) ; IBAN avec le code banque 99999. |

---

## 5. Les questions à l'éditeur

**Aucune pour les modules 1 à 10, 12, 14, 15, 18 et 26.** Le troisième contrôle du plan comptable (09/12/2026) ajoute QE17 à QE25, ses questions Q1 à Q8 et la clôture d'un exercice qui couvre une suspension ; QE18 et QE25 sont tranchées le même jour (ci-dessous, « Questions retirées ») ; les autres, QE17 et QE19 à QE24, touchent les modules 11, 13, 16 et 17 : chacune porte sa proposition, appliquée en attendant la réponse et marquée « en attente ». Pour les autres modules, chaque point s'y tranche par une règle, une étude acceptée, une décision technique ou une décision légale de Claude (`organisation-du-travail.md`, « Règles légales et réglementaires »).

**La seconde partie du module 11 (comptabilité de la société, étape 5) et les modules 19 à 25** (étapes 7 à 13), ajoutés le 09/12/2026, ont des choix de produit qu'aucune règle ne tranche. Chacun porte une proposition ; le module code tout le reste, avec des valeurs fictives marquées comme telles, et n'arrête que le point de sa question jusqu'à la réponse (partie 4, « Une contradiction… »).

| N° | Question | Proposition | Module(s) |
| --- | --- | --- | --- |
| QE1 | Les plans de l'abonnement : leurs noms, leurs prix, leurs limites (comptes, établissements, fonctionnalités), le prix d'un établissement ouvert une partie du mois, des prix HT ou TTC. | Trois plans pour les entreprises et un pour les cabinets ; un prix mensuel HT par établissement ouvert, compté au jour ; aucune limite de fonctionnalité à la mise en production (étape 15 de la feuille de route). | 24 |
| QE2 | L'abonnement d'un cabinet d'expertise comptable et des clients qu'il invite : qui paie, et ce que la facture du cabinet montre. | Un forfait par client invité, sur la facture du cabinet, avec le seul nom du client, jamais le nombre de ses établissements ; le client accepte que le cabinet paie. | 24 |
| QE3 | L'accord de l'éditeur sur l'API REST et ses webhooks (`outillage.md`), et les ressources de la version 1. | API v1 en lecture sur les ressources du module 22, en écriture par les mêmes gestes que l'écran ; webhooks signés. | 22 |
| QE4 | Le prestataire du paiement en ligne. | Un établissement de paiement agréé par l'ACPR ou passeporté en France, qui ouvre un compte au nom de l'entreprise et lui verse l'argent directement. | 23 |
| QE5 | Les outils comptables et les intégrations à la mise en production (étape 15 de la feuille de route). | Aucun outil réel nommé à la mise en production : les outils se branchent par l'API et les webhooks. La maquette n'en montre qu'un, fictif et marqué comme tel (`outil-comptable-fictif`) ; la contrainte de la liste fermée (`connexions_integrations_outil_connu`, `outil IN (…)`) s'écrit dans `cahier/2` avec les outils que l'éditeur retient. | 23 |
| QE6 | Le prestataire de paiement qui encaisse les abonnements des sociétés. | Prélèvement SEPA, carte en second, chez un établissement de paiement agréé par l'ACPR ou passeporté en France. | 24 |
| QE7 | La confirmation d'un changement d'IBAN d'un fournisseur. | La double authentification redemandée, et un e-mail au propriétaire à chaque changement. | 20 |
| QE8 | Un plan de comptes personnalisable par la société. | Aucun à la mise en production (étape 15 de la feuille de route) : le PCG du 1er janvier 2026 et les subdivisions écrites de PILIQI, un compte auxiliaire par client et par fournisseur ; les écritures saisies de la société ne prennent que ces comptes. | 11 |
| QE9 | La liste des événements des webhooks. | Création, émission, envoi et paiement d'une facture ou d'un avoir ; acceptation d'un devis ; validation d'un achat ; clôture du jour. | 22 |
| QE10 | La taille maximale d'une pièce jointe. | 20 Mo par fichier. | 20 |
| QE13 | La plateforme agréée où l'éditeur dépose ses propres factures, émises à des sociétés établies en France. | La plateforme agréée retenue pour SUPER PDP (module 9), l'éditeur y étant émetteur. | 24 |
| QE14 | Qui marque une ligne de facture « Cession d'un bien d'investissement de la société » (son HT en `757`, PCG art. 1214-46), et qui la relie à la sortie de l'immobilisation. | Tout compte qui prépare la facture dans l'établissement la marque sur le brouillon ; la sortie qui la désigne reste au propriétaire et à l'expert-comptable déclaré (QE15) ; la clôture est refusée tant qu'une ligne marquée émise n'a pas de sortie. Autres choix : le propriétaire seul, quand il vend dans l'établissement ; aucune marque, le prix allant en `707` puis reclassé en `757` par une opération diverse. | 11 |
| QE15 | Qui saisit et valide, en tenue « PILIQI », les écritures de la comptabilité générale de la société : opérations diverses, immobilisations et leur sortie, travaux d'inventaire (provisions, charges et produits constatés d'avance, factures non parvenues et à établir, stocks de clôture, impôt), clôture et à-nouveaux. | Le propriétaire et l'expert-comptable déclaré seuls, comme l'export du FEC (`comptabilite.md`) ; jamais un administrateur, un comptable, un vendeur, un observateur ni un compte du cabinet lié. Autres choix : ajouter une autorisation « Comptabilité » que le propriétaire coche à un administrateur ou à un comptable de la société ; le propriétaire seul. | 11 |
| QE16 | Le calcul d'une charge ou d'un produit constaté d'avance : au prorata des jours ou des mois (EF-M10-02, « paramètre du dossier » pour le cabinet), et qui le choisit dans la société. | Un choix de chaque travail, proposé aux mois quand la période commence un premier jour et finit un dernier jour de mois, aux jours sinon ; le dossier du cabinet garde son paramètre. Autres choix : un réglage de la société ; toujours les jours. | 11 |
| QE17 | Q1 du troisième contrôle. La copie au rattachement remet au cabinet la comptabilité générale de la société : quand la déclaration n'ouvre qu'une sélection d'établissements, copier les écritures de tous les établissements (`cabinets.md`, « copie du travail ») ou seulement celles des établissements de la déclaration (`cabinets.md`, établissements de la déclaration) ? | Seulement les écritures, lettrages et lignes du FEC des établissements de la déclaration, plus celles de la société sans établissement ; jamais un FEC archivé, des comptes annuels ni une liasse qui contiennent un autre établissement (appliquée, LP-66). | 16, 17 |
| QE19 | Q3 du troisième contrôle. Un cabinet suspendu (« suspend seulement l'accès », `cabinets.md`) laisse un exercice en « Tenue par mon cabinet » sans personne pour le tenir. | Une alerte dans l'« À faire » du propriétaire, qui propose la reprise (retrait d'un accès ou fin du lien), sans reprise d'office. | 11, 13 |
| QE20 | Q4 du troisième contrôle. Le propriétaire qui veut reprendre la tenue d'un exercice sans rien retirer à son cabinet (qui garde la paie ou la liasse) ne le peut qu'en retirant un accès. | Un geste « Reprendre cet exercice dans PILIQI » (`reprise_motif` choix_du_proprietaire), à trancher puisque la règle ne prévoit que deux causes. | 11 |
| QE21 | Q5 du troisième contrôle. Comment se saisit le stock de matières premières, d'en-cours et de produits (comptes `31` à `35`) d'un établissement qui n'a pas coché « Revente d'articles » ? | Une ligne de stock saisie, avec son état d'inventaire en pièce, par le propriétaire ou l'expert-comptable déclaré (le cabinet, dans son dossier) ; seule la ligne `37` se propose depuis « Stock à une date » (appliquée). | 11, 17 |
| QE22 | Q6 du troisième contrôle. Une provision ou une dépréciation ramenée à zéro reste-t-elle une suite proposée l'année suivante ? | Non : elle sort de la liste dès qu'elle vaut zéro (appliquée). | 11, 17 |
| QE23 | Q7 du troisième contrôle. L'annulation d'une ligne de stock annule-t-elle tout le stock de l'exercice ? | Oui : toutes les lignes de stock s'annulent ensemble, leur écriture de variation s'extourne une fois et PILIQI repropose les lignes (appliquée). | 11 |
| QE24 | Q8 du troisième contrôle. Les auxiliaires du dossier du cabinet sont-ils ceux de PILIQI (`C`, `F` et l'uuid court), pour que le FEC remis rouvre l'exercice suivant de la société sans rapprochement ? | Oui ; LP-39 rendrait alors l'uuid court du client et du fournisseur de chaque pièce (non appliqué : LP-39 ne change qu'avec la réponse) ; d'ici là, les à-nouveaux venus d'un FEC remis se rapprochent comme ceux d'une balance. | 11, 16, 17 |

Questions retirées le 09/12/2026 : QE11 (le format HEIC), que la règle tranche déjà (`emails-audit-fichiers.md`, « Fichiers reçus » : converti en JPEG à la réception ; module 20) ; QE12 (la comptabilité générale d'une société), tranchée par l'éditeur (ci-dessous) ; QE18 (la CA3 que le cabinet lié télétransmet), tranchée par le coordinateur : PILIQI la copie dans la société à l'accusé de la DGFiP (`ca3_societe`, modules 10 et 17), et la copie lui reste à la fin du lien (`charges-et-tva.md`, `cabinets.md`) ; QE25 (la clôture d'un exercice qui couvre une suspension), tranchée par le coordinateur : après la levée, chaque période qui n'a dans PILIQI ni CA3 déposée, ni note, ni copie se prépare de nouveau dans PILIQI comme avant la suspension, ou, quand la société l'a déjà déclarée hors de PILIQI, se note par elle, même avec un cabinet lié pour une période finie avant la levée (Q5 du quatrième contrôle ; règle réécrite le 09/12/2026, correction 4b du plan comptable), l'exercice qui couvre une période finie avant la levée ne se clôturant qu'ensuite, et une société résiliée, révoquée ou close ne clôture plus d'exercice dans PILIQI (`charges-et-tva.md` ; modules 10, 11 et 24). Les numéros ne se redonnent pas.

**Décisions de l'éditeur du 09/12/2026** (réponses aux points CO1 à CO6, qui ne sont plus des contradictions ouvertes ; la feuille de route est corrigée par le coordinateur, et les règles écrites par lui dans `.claude/rules/`, `comptabilite.md`, `cabinets.md` et `isolation-et-lectures.md`) :
- CO1, CO2 et CO3, « les décisions les plus récentes » : aucun graphique pour le cabinet ni pour l'expert-comptable déclaré (LP-65 ; module 11) ; aucun inventaire de comptage par un compte du cabinet (S70 ; module 19) ; l'export comptable réservé au propriétaire et à l'expert-comptable déclaré (LP-18 ; module 11) ;
- CO4 et QE12, « Toute la comptabilité » : PILIQI tient toute la comptabilité générale de chaque société, y compris d'une société sans cabinet lié : écritures saisies, à-nouveaux, immobilisations et amortissements, charges et produits constatés d'avance, provisions, stocks de clôture, rapprochement bancaire, clôture et réouverture de l'exercice, comptes annuels, liasse fiscale, FEC conforme et son contrôle (module 11, seconde partie ; CS1) ;
- CO5, « Tenue par mon cabinet » (réponse 1A) : le propriétaire choisit la tenue de chaque exercice, depuis l'espace de sa société ; la tenue par le cabinet exige que le lien ouvre tous les établissements, présents et futurs, les sept cases et la banque en lecture seule ; le dossier bâtit ses écritures depuis les seules pièces que le lien lui ouvre, sans jamais lire les écritures de la société ni écrire dans sa comptabilité ; le FEC de l'exercice est celui du dossier, remis par le cabinet et copié dans la société ; la société reprend tout l'exercice si le lien prend fin avant la remise ou si le propriétaire retire un accès exigé (module 11, seconde partie, « Qui tient la comptabilité » ; modules 13, 14, 16, 17 ; CS1) ; « comptabilité déjà dans Piliqi » (EF-M01-15) est la copie au rattachement, sinon le départ depuis les pièces ;
- copie du travail de l'expert-comptable déclaré au rattachement de sa déclaration à son cabinet (LP-66 ; module 16, complétée au module 17) ;
- CO6, « Tenue hors de PILIQI par mon expert-comptable » (réponse 2A) : acceptée, choisie par le propriétaire (module 11, seconde partie) ;
- stock et chiffres : le cabinet lié et l'expert-comptable déclaré voient, sans case, le stock de chaque établissement ouvert et les chiffres du client par mois et par année, sans jamais compter ni changer le stock (LP-39, LP-25 ; module 14, écran « Stock et chiffres »).

Les décisions que ce plan prend, avec leur raison :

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
| D20 | Les écritures comptables que génèrent les documents de la société se calculent depuis leurs montants enregistrés, à la demande, et ne se gardent dans aucune table (module 11, seconde partie) ; les écritures saisies, d'inventaire et d'à-nouveaux de la comptabilité générale de la société (décision de l'éditeur du 09/12/2026) ont leurs tables (`ecritures_societe`, `lignes_ecriture_societe`), chaque travail d'inventaire la sienne (`travaux_inventaire_societe`, qui garde l'objet, la pièce, les montants figés, la valeur du stock de clôture et la suite d'une provision), et une validée ne change ni ne s'efface. | Une écriture gardée à côté de son document pourrait en diverger ; le calcul est déterministe et rejoué par les cas de référence ; le FEC produit se garde comme tout téléchargement. |

**Ce qui attend l'éditeur sans être une question de ce plan.**
- Les images des écrans nouveaux, une par écran, dans le compte rendu du module qui les produit (`CLAUDE.md`, point 8) :
  - écrans hors connexion ;
  - activités ;
  - « Membres et équipes » ;
  - comptes de l'expert-comptable déclaré ;
  - « Stock et chiffres » du dossier d'un client lié et de l'expert-comptable déclaré (module 14) ;
  - « Honoraires à facturer » ;
  - modèle M6-b ;
  - TGCA ;
  - « Journaux et écritures » et le choix d'un rapport (module 11) ;
  - comptage, casse, catégories et unités, import, cession (module 19) ;
  - pièces jointes, contacts, coordonnées bancaires d'un fournisseur (module 20) ;
  - données personnelles d'une fiche client, page « Conservation » (module 21) ;
  - « API et webhooks », documentation de l'API (module 22) ;
  - paiement en ligne, page publique de paiement, « Intégrations » (module 23) ;
  - abonnement, factures de PILIQI, choix d'un plan, abonnements payés par le cabinet (module 24) ;
  - espace de l'éditeur et « Assistance de PILIQI » (module 25).
- Plus aucun texte de rappel de `CLAUDE.md` : ses rappels sont à jour depuis le 08/12 (commits `6bee11d0` et `8b367527`).

---

## 6. Couverture

Les nombres de cette partie sont calculés par script, sur ce fichier et sur `cahier/2` tel qu'il est aujourd'hui. Chaque module les recompte après son nettoyage. Le § 6.1 et les lignes « Avant nettoyage » des modules sont recomptés au quatrième contrôle du plan comptable (09/12/2026), par le lecteur de `generer_schema.py` : les unicités listées, la clé primaire comprise quand elle est écrite ; les déclencheurs nommés, ceux dont `famille_du_declencheur` ne reconnaît pas la famille (1.5) ; chaque table à un seul module, d'après ses « Tables mises en service », `lignes_inventaire_ouverture` au module 5 et `fiches_stock` et `lignes_fiche_stock` au module 19, qui les mettent en service, le module 11 ne faisant que les changer.

### 6.1 Tables et règles par module

| Module | Tables de `cahier/2` | Unicités | Clés | Contrôles | Déclencheurs (dont nommés) | Tables nouvelles |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 19 | 39 | 36 | 25 | 45 (23) | — |
| 2 | 11 | 12 | 22 | 3 | 11 (0) | `referentiel_naf` |
| 3 | 3 | 2 | 1 | 0 | 3 (0) | `referentiel_motifs_exoneration`, `motifs_exoneration_societe`, `taux_tgca`, `reglages_tgca_societe` |
| 4 | 4 | 7 | 10 | 1 | 13 (3) | — |
| 5 | 11 | 19 | 40 | 24 | 26 (21) | — |
| 6 | 19 | 30 | 61 | 18 | 51 (2) | — |
| 7 | 8 | 12 | 24 | 8 | 13 (0) | `ventes_distance_annee` |
| 8 | 0 | 0 | 0 | 0 | 0 (0) | `chantiers`, `retenues_garantie`, `tarifs_taxe_sejour`, `taxes_sejour`, `etats_taxe_sejour`, `contrats_location`, `depots_garantie`, `clotures_caisse_personnelles_depots` |
| 9 | 4 | 7 | 7 | 1 | 1 (1) | — |
| 10 | 10 | 27 | 31 | 45 | 33 (22) | `prorata_deduction`, `regularisations_prorata` |
| 11 | 12 | 33 | 65 | 61 | 59 (37) | — |
| 12 | 9 | 13 | 33 | 16 | 41 (19) | — |
| 13 | 8 | 18 | 24 | 7 | 18 (12) | `qualites_membres` |
| 14 | 3 | 4 | 6 | 0 | 5 (3) | — |
| 15 | 8 | 13 | 52 | 9 | 15 (9) | — |
| 16 | 24 | 34 | 97 | 23 | 17 (8) | — |
| 17 | 25 | 35 | 89 | 13 | 19 (5) | `honoraires_a_facturer` |
| 18 | 22 | 25 | 71 | 2 | 12 (2) | — |
| 19 | 5 | 15 | 11 | 23 | 18 (11) | — |
| 20 | 5 | 13 | 25 | 15 | 25 (10) | — |
| 21 | 1 | 2 | 4 | 6 | 5 (2) | — |
| 22 | 4 | 10 | 15 | 13 | 16 (5) | — |
| 23 | 4 | 17 | 19 | 12 | 15 (7) | — |
| 24 | 7 | 19 | 15 | 27 | 25 (7) | — |
| 25 | 6 | 12 | 16 | 16 | 22 (5) | — |
| 26 | 0 | 0 | 0 | 0 | 0 (0) | — |
| **Total** | **232** | **418** | **774** | **368** | **508 (214)** | **18** |

232 tables de `cahier/2`, celles que `generer_schema.py` génère (C2) : `controles_livre_cabinet`, supprimée avant d'avoir existé, n'en est plus (module 12), les 31 tables des modules 19 à 25 y sont écrites depuis le 09/12/2026, et les 10 de la comptabilité de la société (module 11, seconde partie) le même jour, après la décision de l'éditeur, `travaux_inventaire_societe` à la seconde correction, `ca3_societe` (module 10) au troisième contrôle du plan comptable, et `suspensions_societe` (module 24) après la réponse à QE25. Les 2 068 règles de ces tables (418 unicités, 774 clés, 368 contrôles, 508 déclencheurs, dont 214 nommés ; la correction 4b du plan comptable ajoute à `remboursements_credit_tva` une clé, cinq contrôles et un déclencheur nommé, et à `parametres_fiscaux_dossier` un contrôle ; la correction 4c ajoute à `remboursements_credit_tva` une unicité, une clé, un contrôle et un déclencheur nommé, et à `ca3_societe` un déclencheur nommé ; la correction 4d ajoute à `remboursements_credit_tva` un contrôle et lui retire un déclencheur nommé, et ajoute à `parametres_fiscaux_dossier` un contrôle) ont chacune leur module, et chacune une ligne de `cahier/6`, plus celles des tables nouvelles des modules 2 à 17 et des déclencheurs nouveaux.

### 6.2 Corrections T1 (`CONTRADICTIONS.md`, partie 4)

44 numéros, de S120 à S163. Tous ont un module ; certains en ont deux, quand la correction touche deux espaces.

| Numéro | Module(s) |
| --- | --- |
| S120 | 1 |
| S121 | 1 |
| S122 | 1 |
| S123 | 4, 20 |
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
| S139 | 2, 14, 25, 26 |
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
| S157 | 26 |
| S158 | 13 |
| S159 | 4 |
| S160 | 26 |
| S161 | 2, 21 |
| S162 | 11, 16 |
| S163 | 15 |

### 6.3 Relevés de `suite-T1.md` (copie de travail et `notes/nouveau-piliqi/suite-T1.md`)

22 points relevés, tous placés. Les points ouverts des règles d'argent, des cabinets et des collectivités sont tranchés par l'agent Opus du module nommé, dans `cahier/4`, avant le code.

| Point | Module(s) |
| --- | --- |
| S105 | 1 |
| S21 | 12 |
| S106 | 3 |
| S102 | 26 |
| S57 | 26 |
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
| AM-6 | 26 |
| AM-7 | 17 |
| AM-8 | 6 |
| AM-9 | 10 |
| AM-10 | 26 |
| AM-11 | 18 |
| AM-12 | 11 |
| AM-13 | 26 |

### 6.5 Lectures permises

68 lectures, LP-01 à LP-68, chacune avec sa fonction et son module (table de 1.7), comptée au module qui la crée :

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
| 16 | 2 | LP-49, LP-66 |
| 17 | 3 | LP-41, LP-67, LP-68 |
| 18 | 1 | LP-50 |
| 25 | 1 | LP-58 |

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
| Feuille de route, étapes 5 et 6 | journaux, écritures, plan de comptes, grand livre, balance et export au format du FEC de la société (CS1) ; rapports exportables | 11 (seconde partie) |
| Décision de l'éditeur du 09/12/2026 (`nouveau-piliqi.md`) | étude de complétude au début de chaque module ; pour la comptabilité, la liste qu'elle donne | 2.0, point 0 ; 11 (seconde partie, étude écrite d'avance) ; 19 à 25 (liste d'étude de chaque module) |
| Feuille de route, étapes 7 à 13 | stock avancé ; pièces jointes, contacts, coordonnées bancaires ; données personnelles ; API et webhooks ; intégrations et paiement en ligne ; abonnements ; administration de l'éditeur | 19 ; 20 ; 21 ; 22 ; 23 ; 24 ; 25 |
| Réponses de l'éditeur du 09/12/2026 | paiement en ligne (enregistré par PILIQI seul, au nom de l'établissement, sans vendeur ; devis transformé en facture ; frais à la charge de l'établissement ; argent versé à l'entreprise ; contestation contre-passée) | 23 |
|  | société suspendue ou résiliée (CA3 arrêtée, charges refusées, clôtures et e-reporting continués ; après la levée, chaque période sans CA3 déposée, notée ni copiée préparée de nouveau dans PILIQI ou notée) | 24 |
