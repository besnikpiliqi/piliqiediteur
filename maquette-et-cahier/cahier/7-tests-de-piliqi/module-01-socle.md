# Module 1 · Socle : sociétés, établissements, comptes, autorisations, journal d'audit, panneaux

8 décembre 2026

Ce fichier décrit chaque test de PILIQI que conçoit le module 1 de la maquette : chaque règle de la base et chaque clé
de `cahier/6` qui n'est pas dans `tests-generaux.md`, chaque ligne du registre qui nomme ce fichier, chaque geste de
`maquette/demo/base/gestes/m01.js` (permis, refusé, et ses variantes), chaque écran du module 1 et chacun de ses gestes
en navigateur, d'après les images acceptées de `en-cours/images-module-1/`, la maquette corrigée après la revue du
rebranchement (panneau hors de la portée, `etablissement.creer` qui lit le répertoire Sirene, gestes montrés égaux aux
gestes acceptés, identifiant de connexion, erreurs inattendues) et les décisions du coordinateur et de l'éditeur du
08/12/2026. La forme d'une entrée est dans `0-lire-ce-cahier.md`.

## Données du module 1

- **`Tests\Support\JeuDIsolation`** (`tests-generaux.md`, « Données communes ») : A « Atelier Morel » (validée, réel
  normal mensuel), A1 « Morel Lyon » (métropole, principal, code `LYO`), A2 « Morel Fort-de-France » (Martinique, code
  `FDF`) ; B « Boulangerie Lebrun » (franchise en base), B1 « Lebrun Nantes » ; comptes de A : P (propriétaire, « Je
  vends moi-même ici » coché dans A1 seulement), AT (administrateur de tous les établissements), AS (administrateur de
  A1 seul), R (responsable de A1), V (vendeur de A1), O (observateur de A1) ; P de B ; dès L46 le cabinet C et ses
  comptes CP, CS, CC, CL, lié à A ; dès L50 l'expert-comptable déclaré EC de B. Le module 1 lui ajoute :
  - R2, V2 (responsable et vendeur de A2) ; AT reçoit `societe.etablissements.gerer`, `societe.responsables.nommer`,
    `societe.acces.redonner` et `societe.parametres.gerer` ; AS reçoit `societe.responsables.nommer` et
    `societe.acces.redonner`, sans l'accès à tous ;
  - les états nommés des fabriques que les entrées citent : `Etablissement::factory()->ferme('temporaire' |
    'cessation' | 'cession')`, `->avecActivites([...])`, `->diffusionPartielle()`, `Societe::factory()->cabinet()`,
    `->suspendue()`, `->resiliee()`, `->revoquee()`, `->nonValidee()`, `User::factory()->suspendu()`, `->retire()`,
    `->parLeProprietaire()` (statut décidé par le propriétaire) ;
  - le répertoire Sirene de l'INSEE, derrière l'interface `RepertoireSirene` (L09) : les tests de ce fichier passent
    par son implémentation HTTP, et `Http::fake` répond à la place de l'INSEE, sur l'adresse exacte de chaque SIRET
    demandé, avec `Http::preventStrayRequests()` (aucune autre requête ne part) ; l'adresse de l'API et la forme de sa
    réponse sont celles de la documentation de l'API Sirene, que L09 fixe et recopie dans `tests/Fixtures/sirene/`
    (état administratif, statut de diffusion, adresse, code postal, commune et son libellé, code d'activité et sa
    nomenclature) ; un SIRET sans entrée répond « non trouvé » (inconnu au répertoire) ; `Http::assertSentCount` et
    `Http::assertNothingSent` comptent les lectures. Les entrées reprennent le champ `repertoire` de
    `fictif/numeros-fictifs.json`, rendues sous le SIREN de la société du test (A sauf mention), chacune avec un NIC
    qui donne un SIRET à clé juste : une entrée active en métropole (celle de …00038 : « CAVE FERRAND », « 5 place des
    Terreaux », 69001 Lyon, commune 69381, 47.25Z en NAF rév. 2), une en Guyane (celle de …00053 : Cayenne, commune
    97302, 47.29Z), et sur le même modèle une à Mayotte (commune 97611) et une à Saint-Martin (commune 97801), une
    fermée (celle de …00087 : « FERRAND CROIX-ROUSSE », 69004 Lyon, commune 69384), une active en diffusion partielle
    (celle de …00095 : ni enseigne, ni voie, ni complément, ni code postal ; commune 69266, Villeurbanne ; 47.11G en
    NAF 2025), et un NIC à clé juste sans entrée (inconnu au répertoire).
- **`Tests\Browser\Support\JeuDesEcransDuModule1`** (L11, complété par L12 et L05) : les données des images acceptées
  (`en-cours/images-module-1/LISEZMOI.md`, tirées de `fictif/m01.js`), créées par les fabriques, jamais par le semis :
  - « SAS Maison Ferrand », SIREN fictif 007 788 995, propriétaire C. Ferrand ; ses établissements `LYO` « Lyon · Les
    Halles » (…00012, principal, métropole, commune 69383, « Revente d'articles », vérifié le 07/01/2027), `FDF`
    « Fort-de-France · Martinique » (…00020, 97209), `MAR` « Marigot · Boutique et location de voitures » (…00046,
    Saint-Martin, 97801, « Revente d'articles » et « Location »), `GUS` « Gustavia · Hôtel » (…00061, Saint-Barthélemy,
    97701, « Hébergement », fermé temporairement le 24/10/2027), `SPM` « Saint-Pierre · Gîte » (…00079,
    Saint-Pierre-et-Miquelon, 97502, « Hébergement ») ; ses comptes : L. Ferrand (administrateur de `FDF` seul, avec
    `societe.acces.redonner` et `societe.etablissements.gerer`, sans l'accès à tous : la décision C5 du coordinateur du
    08/12/2026 lui donne cette case pour que l'image C5 mène au refus de l'accès à tous), M. Joseph (responsable de
    `LYO`, avec « Télécharger les documents »), P. Lucien (responsable de `FDF`), J. Marie-Rose (vendeur de `FDF`),
    D. Roux (vendeur de `LYO`, mot de passe encore son identifiant, 17 cases sur 51), A. Vidal (observateur de `LYO`,
    8 sur 51) ; le répertoire Sirene de son SIREN, répondu par `Http::fake` comme dans le jeu d'isolation, a en plus
    « Cave Ferrand · Terreaux » (…00038, 47.25Z, Lyon 1er, 69381) et « Cayenne » (…00053, 47.29Z, 97302), libres,
    « Croix-Rousse » (…00087, fermé au répertoire) et « Villeurbanne » (…00095, en diffusion partielle, commune 69266,
    47.11G en NAF 2025) ;
  - « SAS Mobile Express », propriétaire S. Haddad ; `PAR` (principal), `MTR`, `VIN` « Vincennes · Château » (« Revente
    d'articles » et « Objets d'occasion », commune 94080) ; L. Fontaine (administrateur de tous les établissements, avec
    les autorisations de la société de ce rôle), H. Perrin (responsable de `MTR`), T. Girard (vendeur de `VIN`, avec
    « Livre de police : inscrire un rachat », 18 sur 52), K. Benali (responsable de `PAR`, nommé par L. Fontaine),
    A. Morin (vendeur de `PAR`, jamais connecté), R. Diallo (vendeur de `MTR`), E. Caron (observateur de `VIN`,
    suspendu), B. Lemaire (vendeur de `PAR`, retiré) ;
  - l'horloge au jour d'ancrage des images, `2027-12-03T09:00:00+01:00` ; les heures s'affichent à l'heure de Paris.
  Chaque test d'écran passe en mode clair puis en mode sombre (par `prefers-color-scheme` et par `data-theme`), à 1280
  et à 390 pixels de large.
- **Base** : PostgreSQL 18, `RefreshDatabase` ; `DatabaseMigrations` pour le groupe `concurrence` et pour les cas qui
  valident vraiment une transaction (déclencheurs différés).

## Conventions de ce fichier

- **Ordre des refus d'un geste** : une ligne hors de la portée de la session (une autre société, un établissement que le
  compte n'ouvre pas, un uuid absent ou forgé) rend `page.introuvable` avant tout contrôle d'autorisation, sans rien
  dire d'elle ; dans la portée, une autorisation manquante rend `refus.autorisation` avec le nom de l'autorisation
  (`proprietaire`, `equipe.vendeurs_observateurs`, `societe.responsables.nommer`, `societe.acces.redonner`,
  `societe.etablissements.gerer`, `acces_a_tous_les_etablissements` ou la case `parametres.gerer`) ; puis les contrôles
  de l'état et de la saisie, dans l'ordre de l'action ; enfin la base.
- **Autorisations retirées une à une** : pour chaque geste ouvert à un compte par une autorisation, une variante retire
  cette autorisation seule (case décochée, autorisation de la société retirée, accès à tous remplacé par une sélection)
  et attend le refus qui la nomme ; les autres autorisations du compte restent cochées.
- **Autre compte** : une variante « Autre compte : … » vise, par son uuid, la ligne d'un autre compte de la même
  société quand le geste lit ou écrit une ligne propre à un compte (notification, session, profil, mot de passe,
  identifiant, réponse d'un rejeu) : `page.introuvable`, ou rien de l'autre compte ne change. Quand la cible du geste
  est elle-même un compte, les variantes « Autre établissement », « Autorisations retirées une à une » et le refus de
  viser soi-même ou le propriétaire la couvrent.
- **Variante du cabinet** : le champ « Lot » dit « L46 ajoute la variante du cabinet » ; « L50 » celle de
  l'expert-comptable déclaré.
- **Jetons** : seuls `compte.creer` et `administrateur.creer` portent un jeton (de la société, table
  `actions_traitees_de_la_societe`) ; les autres gestes du module 1 sont protégés par leur état ou une unicité
  (`paiements-et-avoirs.md`, « Les autres gestes sont protégés par leur état »).
- **Marques** (`cahier/5`, 1.5) : « Attend le choix de l'éditeur : … », « Attend l'écran de la maquette : … »,
  « Entrée : … » ; une entrée marquée s'écrit telle quelle et se reprend quand le choix, l'écran ou l'entrée arrive.
- **Pages refusées** (décision de l'éditeur du 08/12/2026, `ecrans.md`) : un écran de l'espace courant que le compte
  n'a pas ouvre la page « Cette page n'est pas ouverte à votre compte. » (`page.pas_ouverte`, réponse 403) ; une fiche,
  un panneau ou un écran d'un autre établissement, d'une autre société ou d'une ligne qui n'existe pas ouvre la même
  page « Page introuvable » (`page.introuvable`, réponse 404), sans rien montrer de lui (ni nom, ni code, ni
  territoire, ni menu), la barre latérale restant celle de l'espace de la session ; aucune page ne s'intitule « Accès
  refusé ».
- **Ce que PILIQI doit faire** : chaque entrée décrit ce que les règles demandent à PILIQI. La maquette corrigée fait
  de même pour les écarts relevés par la revue indépendante du rebranchement (panneau d'un autre établissement,
  `etablissement.creer` qui lit le répertoire Sirene, gestes montrés égaux aux gestes acceptés, identifiant, erreurs
  inattendues) ; une entrée qui demande à PILIQI plus que la maquette le dit dans son « Résultat attendu ».
- **Démonstration seule** : la connexion de la démonstration (`connexion.demonstration`) et le sélecteur « Qui
  regarde » n'existent que dans la maquette publique : aucun test de PILIQI.

## Règles de la base

### `tests/Feature/Tenancy/ReglesDeLaBase/SocieteTest` · `test_societes_pkey`

- **Lot** : L03.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `societes.societes_pkey`
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : une société chargée avec l'id d'une autre.
  - Cas permis : une société chargée avec un id libre.
- **Geste** : `INSERT INTO societes` avec l'id donné (`OVERRIDING SYSTEM VALUE` pour une colonne identité), par une
  requête SQL directe (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23505` (`unique_violation`), la contrainte `societes_pkey` dans
    l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a pas pu être enregistrée. Rien n’a
    été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base inchangée (lignes de `societes` et
    des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : Les cas du fournisseur de données qui mettent en jeu une autre société, un autre
  établissement ou un compte d'ailleurs sont ses variantes : une société chargée avec l'id d'une autre. Aucun refus ne
  nomme la ligne de l'autre société.

### `tests/Feature/Tenancy/ReglesDeLaBase/SocieteTest` · `test_societes_uuid_unique`

- **Lot** : L03.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `societes.societes_uuid_unique`
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : l'uuid d'une autre société ; le même uuid écrit en
    majuscules.
  - Cas permis : un uuid neuf.
- **Geste** : `INSERT` ou `UPDATE` de `societes` qui écrit chaque cas, par une requête SQL directe (`DB::statement`),
  hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23505` (`unique_violation`), la contrainte `societes_uuid_unique`
    dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a pas pu être enregistrée. Rien
    n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base inchangée (lignes de `societes`
    et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : Les cas du fournisseur de données qui mettent en jeu une autre société, un autre
  établissement ou un compte d'ailleurs sont ses variantes : l'uuid d'une autre société. Aucun refus ne nomme la ligne
  de l'autre société.

### `tests/Feature/Tenancy/ReglesDeLaBase/SocieteTest` · `test_societes_siren_unique`

- **Lot** : L03 (création de la table) ; le lot du geste qui écrira la colonne ajoute son test de geste.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `societes.societes_siren_unique`
  - `CLAUDE.md` · Règles `unique`/`exists` : limitées à l'établissement ou à
  - `isolation-et-lectures.md` · Pour un même SIREN :
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : le SIREN d'une société active ; le SIREN d'un cabinet
    actif ; le SIREN d'une société résiliée mais pas close.
  - Cas permis : un SIREN libre ; le SIREN d'une inscription close ; le SIREN d'une société révoquée.
- **Geste** : `INSERT` ou `UPDATE` de `societes` qui écrit chaque cas, par une requête SQL directe (`DB::statement`),
  hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23505` (`unique_violation`), la contrainte `societes_siren_unique`
    dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a pas pu être enregistrée. Rien
    n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base inchangée (lignes de `societes`
    et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
  - Les tests du geste qui la touchent : `tests/Feature/Inscription/InscrireUneSocieteTest` ·
    `test_siren_deja_pris_refuse_sans_rien_dire_d_autre` ;
    `tests/Feature/Inscription/InscrireUneSocieteConcurrenceTest` · `test_deux_inscriptions_du_meme_siren` ;
    `tests/Feature/Inscription/InscrireUneSocieteConcurrenceTest` · `test_deux_inscriptions_du_meme_siren`.
- **Variantes d'isolation** : Les cas du fournisseur de données qui mettent en jeu une autre société, un autre
  établissement ou un compte d'ailleurs sont ses variantes : le SIREN d'un cabinet actif. Aucun refus ne nomme la
  ligne de l'autre société.

### `tests/Feature/Tenancy/ReglesDeLaBase/SocieteTest` · `test_societes_types_de_charge_habituels_liste`

- **Lot** : L03 (création de la table) ; le lot du geste qui écrira la colonne ajoute son test de geste.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `societes.societes_types_de_charge_habituels_liste`
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : un objet JSON ; une chaîne JSON.
  - Cas permis : une liste vide ; une liste d'un type.
- **Geste** : `INSERT` ou `UPDATE` de `societes` qui écrit chaque cas, par une requête SQL directe (`DB::statement`),
  hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23514` (`check_violation`), la contrainte
    `societes_types_de_charge_habituels_liste` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette
    opération n’a pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à
    l'écran ; base inchangée (lignes de `societes` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : sans objet : la contrainte ne lit que la ligne écrite ; elle vaut de même dans A et dans
  B.

### `tests/Feature/Tenancy/ReglesDeLaBase/SocieteTest` · `test_societes_code_activite_et_nomenclature`

- **Lot** : L03 (création de la table) ; le lot du geste qui écrira la colonne ajoute son test de geste.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `societes.societes_code_activite_et_nomenclature`
  - `outillage.md` · Codes d'activité (décision du 08/12/2026) : une table
  - `societe-et-etablissements.md` · PILIQI lit et garde le code d'activité de
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : un code sans nomenclature ; une nomenclature sans code ;
    une nomenclature inconnue.
  - Cas permis : ni code ni nomenclature ; un code de la NAF rév. 2 ; un code de la NAF 2025.
- **Geste** : `INSERT` ou `UPDATE` de `societes` qui écrit chaque cas, par une requête SQL directe (`DB::statement`),
  hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23514` (`check_violation`), la contrainte
    `societes_code_activite_et_nomenclature` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette
    opération n’a pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à
    l'écran ; base inchangée (lignes de `societes` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : sans objet : la contrainte ne lit que la ligne écrite ; elle vaut de même dans A et dans
  B.

### `tests/Feature/Tenancy/ReglesDeLaBase/SocieteTest` · `test_societes_statut_connu`

- **Lot** : L03 (création de la table) ; le lot du geste qui écrira la colonne ajoute son test de geste.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `societes.societes_statut_connu`
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : un statut hors de la liste ; un statut connu écrit en
    majuscules ; un statut vide.
  - Cas permis : le statut active ; le statut suspendue ; le statut resiliee ; le statut revoquee.
- **Geste** : `INSERT` ou `UPDATE` de `societes` qui écrit chaque cas, par une requête SQL directe (`DB::statement`),
  hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23514` (`check_violation`), la contrainte `societes_statut_connu`
    dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a pas pu être enregistrée. Rien
    n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base inchangée (lignes de `societes`
    et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : sans objet : la contrainte ne lit que la ligne écrite ; elle vaut de même dans A et dans
  B.

### `tests/Feature/Tenancy/ReglesDeLaBase/SocieteTest` · `test_societes_sans_suppression_delete`

- **Lot** : L03.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `societes.societes_sans_suppression_delete`
  - `societe-et-etablissements.md` · Une société et un établissement ne se suppriment
  - `CLAUDE.md` · Une facture émise ne change plus jamais et
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : supprimer une société ; supprimer une société créée dans
    la même transaction.
  - Cas permis : modifier une société.
- **Geste** : `DELETE FROM societes` d'une ligne de chaque cas, par une requête SQL directe (`DB::statement`), hors
  des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `P0001` (`raise_exception`), la règle
    `societes_sans_suppression_delete` nommée comme contrainte de l'erreur (`RAISE … USING CONSTRAINT`, que
    `RefusDeLaBase` lit) ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a pas pu être enregistrée.
    Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base inchangée (lignes de
    `societes` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : le même essai sur une ligne de B est refusé de même ; le refus ne dit rien de la ligne
  visée.

### `tests/Feature/Tenancy/ReglesDeLaBase/SocieteTest` · `test_societes_sans_suppression_truncate`

- **Lot** : L03.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `societes.societes_sans_suppression_truncate`
  - `societe-et-etablissements.md` · Une société et un établissement ne se suppriment
  - `CLAUDE.md` · Une facture émise ne change plus jamais et
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas permis : créer une société.
- **Geste** : lire `pg_trigger` pour `societes_sans_suppression_truncate` (déclencheur `BEFORE TRUNCATE`, `FOR EACH
  STATEMENT`, activé) ; puis `TRUNCATE societes CASCADE` par une requête SQL directe dans la transaction du test.
- **Résultat attendu** :
  - Le déclencheur existe, activé (`tgenabled = 'O'`), avant le vidage, au niveau de l'instruction.
  - `TRUNCATE societes CASCADE` : `QueryException`, SQLSTATE `P0001`, la règle `societes_sans_suppression_truncate`
    nommée comme contrainte de l'erreur ; sans `CASCADE`, PostgreSQL refuse d'abord par `0A000` quand une table cite
    `societes` : les deux refus laissent la table entière.
  - `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a pas pu être enregistrée. Rien n’a été modifié.
    »).
  - Base inchangée : lignes de la table et des tables qui la citent comptées avant et après.
- **Variantes d'isolation** : sans objet : un vidage porte sur toute la table, toutes sociétés confondues ; il est
  refusé pour toutes.

### `tests/Feature/Tenancy/ReglesDeLaBase/SocieteTest` · `test_societes_type_d_activite_connu_et_fixe`

- **Lot** : L03.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `societes.societes_type_d_activite_connu_et_fixe`
  - `societe-et-etablissements.md` · Les deux types de société et les six
  - `CLAUDE.md` · Logiciel indépendant (SaaS) vendu à des entreprises —
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : un type inconnu ; un type écrit en majuscules ; une
    entreprise qui devient cabinet ; un cabinet qui devient entreprise.
  - Cas permis : une entreprise ; un cabinet ; une modification qui garde le type.
- **Geste** : `INSERT` ou `UPDATE` de `societes` qui écrit chaque cas, par une requête SQL directe (`DB::statement`),
  hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `P0001` (`raise_exception`), la règle
    `societes_type_d_activite_connu_et_fixe` nommée comme contrainte de l'erreur (`RAISE … USING CONSTRAINT`, que
    `RefusDeLaBase` lit) ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a pas pu être enregistrée.
    Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base inchangée (lignes de
    `societes` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : Les cas du fournisseur de données qui mettent en jeu une autre société, un autre
  établissement ou un compte d'ailleurs sont ses variantes : une entreprise qui devient cabinet ; un cabinet qui
  devient entreprise ; un cabinet. Aucun refus ne nomme la ligne de l'autre société.

### `tests/Feature/Tenancy/ReglesDeLaBase/SocieteTest` · `test_societes_verification_conservee_jusqu_au_figee`

- **Lot** : L03 (création de la table) ; le lot du geste qui écrira la colonne ajoute son test de geste.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `societes.societes_verification_conservee_jusqu_au_figee`
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : la date posée sur une société active ; une société active
    créée avec la date ; la date changée une fois posée ; la date effacée une fois posée.
  - Cas permis : la date posée sur une société résiliée ; une société révoquée créée avec la date ; la même date
    réécrite.
- **Geste** : `INSERT` ou `UPDATE` de `societes` qui écrit chaque cas, par une requête SQL directe (`DB::statement`),
  hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `P0001` (`raise_exception`), la règle
    `societes_verification_conservee_jusqu_au_figee` nommée comme contrainte de l'erreur (`RAISE … USING CONSTRAINT`,
    que `RefusDeLaBase` lit) ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a pas pu être
    enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base inchangée
    (lignes de `societes` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : sans objet : la règle ne lit que la ligne écrite et sa propre société.

### `tests/Feature/Tva/ReglesDeLaBase/RegimeTvaSocieteTest` · `test_regimes_tva_societe_pkey`

- **Lot** : L10 (lot de la table dans `cahier/5` et `cahier/6`) ; la table sert dès le module 1 (le régime de la
  société se lit dans le panneau d'un établissement et dans l'espace de la société) : sa création est avancée au socle
  (décision du coordinateur du 08/12/2026), que `cahier/5` reporte en fin de module 1 ; ce lot suit alors le lot de
  création qu'il donne.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `regimes_tva_societe.regimes_tva_societe_pkey`
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : un régime chargé avec l'id d'un autre.
  - Cas permis : un régime chargé avec un id libre.
- **Geste** : `INSERT INTO regimes_tva_societe` avec l'id donné (`OVERRIDING SYSTEM VALUE` pour une colonne identité),
  par une requête SQL directe (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23505` (`unique_violation`), la contrainte
    `regimes_tva_societe_pkey` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a pas
    pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base
    inchangée (lignes de `regimes_tva_societe` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : l'id ou l'uuid d'une ligne de B est refusé de même (l'unicité vaut dans tout PILIQI) ;
  `refus.base.structure` (« Cette opération n’a pas pu être enregistrée. Rien n’a été modifié. ») ne nomme ni la ligne
  ni sa société.

### `tests/Feature/Tva/ReglesDeLaBase/RegimeTvaSocieteTest` · `test_regimes_tva_societe_societe_id_id_unique`

- **Lot** : L10 (lot de la table dans `cahier/5` et `cahier/6`) ; la table sert dès le module 1 (le régime de la
  société se lit dans le panneau d'un établissement et dans l'espace de la société) : sa création est avancée au socle
  (décision du coordinateur du 08/12/2026), que `cahier/5` reporte en fin de module 1 ; ce lot suit alors le lot de
  création qu'il donne.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `regimes_tva_societe.regimes_tva_societe_societe_id_id_unique`
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas permis : un nouveau régime.
- **Geste** : lire `pg_constraint` pour `regimes_tva_societe_societe_id_id_unique` ; puis insérer par une requête SQL
  directe une ligne de `regimes_tva_societe` qui reprend l'id d'une ligne existante avec la même société.
- **Résultat attendu** :
  - `regimes_tva_societe_societe_id_id_unique` existe : `contype = 'u'`, colonnes (`societe_id`, `id`) dans cet ordre,
    visée par les clés composées des tables qui citent `regimes_tva_societe` dans leur société (`confrelid`,
    `confkey`).
  - Le doublon est refusé par la clé primaire `regimes_tva_societe_pkey` (SQLSTATE `23505`) avant elle : aucun cas ne
    l'atteint seule (la maquette la marque « sans refus ») ; elle existe pour que les clés composées (`societe_id`, …)
    aient leur unicité.
  - Base inchangée (lignes de la table comptées avant et après).
- **Variantes d'isolation** : sans objet : aucune ligne ne peut être doublée ; les clés composées qui la visent sont
  éprouvées par `tests/Feature/Tenancy/ClesDeLaSocieteTest`.

### `tests/Feature/Tva/ReglesDeLaBase/RegimeTvaSocieteTest` · `test_regimes_tva_societe_societe_id_date_effet_unique`

- **Lot** : L10 (lot de la table dans `cahier/5` et `cahier/6`) ; la table sert dès le module 1 (le régime de la
  société se lit dans le panneau d'un établissement et dans l'espace de la société) : sa création est avancée au socle
  (décision du coordinateur du 08/12/2026), que `cahier/5` reporte en fin de module 1 ; ce lot suit alors le lot de
  création qu'il donne.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `regimes_tva_societe.regimes_tva_societe_societe_id_date_effet_unique`
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : deux régimes de la société au même jour.
  - Cas permis : le lendemain ; le même jour dans une autre société.
- **Geste** : `INSERT` ou `UPDATE` de `regimes_tva_societe` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23505` (`unique_violation`), la contrainte
    `regimes_tva_societe_societe_id_date_effet_unique` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` («
    Cette opération n’a pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE
    à l'écran ; base inchangée (lignes de `regimes_tva_societe` et des tables qu'écrit le cas comptées avant et
    après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : Les cas du fournisseur de données qui mettent en jeu une autre société, un autre
  établissement ou un compte d'ailleurs sont ses variantes : le même jour dans une autre société. Aucun refus ne nomme
  la ligne de l'autre société.

### `tests/Feature/Tva/ReglesDeLaBase/RegimeTvaSocieteTest` · `test_regimes_tva_societe_societe_id_foreign`

- **Lot** : L10 (lot de la table dans `cahier/5` et `cahier/6`) ; la table sert dès le module 1 (le régime de la
  société se lit dans le panneau d'un établissement et dans l'espace de la société) : sa création est avancée au socle
  (décision du coordinateur du 08/12/2026), que `cahier/5` reporte en fin de module 1 ; ce lot suit alors le lot de
  création qu'il donne.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `regimes_tva_societe.regimes_tva_societe_societe_id_foreign`
  - `CLAUDE.md` · Clés : en base, toute référence d'une table
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : une société qui n'existe pas.
  - Cas permis : une autre société, saisi par son propriétaire.
- **Geste** : `INSERT` ou `UPDATE` de `regimes_tva_societe` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23503` (`foreign_key_violation`), la contrainte
    `regimes_tva_societe_societe_id_foreign` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette
    opération n’a pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à
    l'écran ; base inchangée (lignes de `regimes_tva_societe` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : Les cas du fournisseur de données qui mettent en jeu une autre société, un autre
  établissement ou un compte d'ailleurs sont ses variantes : une autre société, saisi par son propriétaire. Aucun
  refus ne nomme la ligne de l'autre société.

### `tests/Feature/Tva/ReglesDeLaBase/RegimeTvaSocieteTest` · `test_regimes_tva_societe_societe_id_saisi_par_foreign`

- **Lot** : L10 (lot de la table dans `cahier/5` et `cahier/6`) ; la table sert dès le module 1 (le régime de la
  société se lit dans le panneau d'un établissement et dans l'espace de la société) : sa création est avancée au socle
  (décision du coordinateur du 08/12/2026), que `cahier/5` reporte en fin de module 1 ; ce lot suit alors le lot de
  création qu'il donne.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `regimes_tva_societe.regimes_tva_societe_societe_id_saisi_par_foreign`
  - `CLAUDE.md` · Clés : en base, toute référence d'une table
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : saisi par le compte d'une autre société ; saisi par un
    compte du cabinet ; saisi par un compte qui n'existe pas.
  - Cas permis : saisi par un administrateur de la société.
- **Geste** : `INSERT` ou `UPDATE` de `regimes_tva_societe` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23503` (`foreign_key_violation`), la contrainte
    `regimes_tva_societe_societe_id_saisi_par_foreign` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` («
    Cette opération n’a pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE
    à l'écran ; base inchangée (lignes de `regimes_tva_societe` et des tables qu'écrit le cas comptées avant et
    après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : Les cas du fournisseur de données qui mettent en jeu une autre société, un autre
  établissement ou un compte d'ailleurs sont ses variantes : saisi par le compte d'une autre société ; saisi par un
  compte du cabinet. Aucun refus ne nomme la ligne de l'autre société.

## Clés vers une table de la société

### `tests/Feature/Tenancy/ClesDeLaSocieteTest` · `test_regimes_tva_societe_societe_id_saisi_par_foreign`

- **Lot** : L10.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `regimes_tva_societe.regimes_tva_societe_societe_id_saisi_par_foreign`
  - `CLAUDE.md` · Clés : en base, toute référence d'une table
  - `CLAUDE.md` · Chaque société est strictement isolée des autres, et
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; pour chaque cas, une
    ligne valide de `regimes_tva_societe` (sa fabrique), qui ne diffère que par la colonne éprouvée.
  - Cas : saisi par le compte d'une autre société ; saisi par un compte du cabinet ; saisi par un compte qui n'existe
    pas ; saisi par un administrateur de la société.
- **Geste** : écrire chaque cas par une requête SQL directe, hors des actions et des scopes : la colonne éprouvée de
  `regimes_tva_societe` vise une ligne de `users` de A, puis la même ligne de B (et, vers un établissement, celle de
  A2 pour une ligne de A1).
- **Résultat attendu** :
  - La ligne d'une autre société (et, vers un établissement, d'un autre établissement de la même société quand la clé
    porte `etablissement_id`) : `QueryException`, SQLSTATE `23503`, la contrainte
    `regimes_tva_societe_societe_id_saisi_par_foreign` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` («
    Cette opération n’a pas pu être enregistrée. Rien n’a été modifié. ») ; base inchangée.
  - La ligne de sa propre société : écrite.
- **Variantes d'isolation** : Ce test est lui-même la variante d'isolation de la clé : société B contre société A.

## Règles de la base

### `tests/Feature/Tva/ReglesDeLaBase/RegimeTvaSocieteTest` · `test_regimes_tva_societe_regime_connu`

- **Lot** : L10 (lot de la table dans `cahier/5` et `cahier/6`) ; la table sert dès le module 1 (le régime de la
  société se lit dans le panneau d'un établissement et dans l'espace de la société) : sa création est avancée au socle
  (décision du coordinateur du 08/12/2026), que `cahier/5` reporte en fin de module 1 ; ce lot suit alors le lot de
  création qu'il donne.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `regimes_tva_societe.regimes_tva_societe_regime_connu`
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : un régime inconnu ; un régime écrit en majuscules.
  - Cas permis : la franchise en base ; le régime simplifié agricole ; le remboursement forfaitaire agricole ;
    l'activité exonérée ; le réel normal, trimestriel.
- **Geste** : `INSERT` ou `UPDATE` de `regimes_tva_societe` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23514` (`check_violation`), la contrainte
    `regimes_tva_societe_regime_connu` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération
    n’a pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base
    inchangée (lignes de `regimes_tva_societe` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : sans objet : la contrainte ne lit que la ligne écrite ; elle vaut de même dans A et dans
  B.

### `tests/Feature/Tva/ReglesDeLaBase/RegimeTvaSocieteTest` · `test_regimes_tva_societe_rythme_du_reel`

- **Lot** : L10 (lot de la table dans `cahier/5` et `cahier/6`) ; la table sert dès le module 1 (le régime de la
  société se lit dans le panneau d'un établissement et dans l'espace de la société) : sa création est avancée au socle
  (décision du coordinateur du 08/12/2026), que `cahier/5` reporte en fin de module 1 ; ce lot suit alors le lot de
  création qu'il donne.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `regimes_tva_societe.regimes_tva_societe_rythme_du_reel`
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : le réel normal sans rythme ; le réel normal annuel ; un
    rythme hors du réel normal.
  - Cas permis : le réel normal mensuel ; la franchise sans rythme.
- **Geste** : `INSERT` ou `UPDATE` de `regimes_tva_societe` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23514` (`check_violation`), la contrainte
    `regimes_tva_societe_rythme_du_reel` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette
    opération n’a pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à
    l'écran ; base inchangée (lignes de `regimes_tva_societe` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : sans objet : la contrainte ne lit que la ligne écrite ; elle vaut de même dans A et dans
  B.

### `tests/Feature/Tva/ReglesDeLaBase/RegimeTvaSocieteTest` · `test_regimes_tva_societe_debits_au_reel`

- **Lot** : L10 (lot de la table dans `cahier/5` et `cahier/6`) ; la table sert dès le module 1 (le régime de la
  société se lit dans le panneau d'un établissement et dans l'espace de la société) : sa création est avancée au socle
  (décision du coordinateur du 08/12/2026), que `cahier/5` reporte en fin de module 1 ; ce lot suit alors le lot de
  création qu'il donne.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `regimes_tva_societe.regimes_tva_societe_debits_au_reel`
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : l'option sur les débits en franchise ; l'option sur les
    débits en activité exonérée.
  - Cas permis : l'option au réel normal ; l'option au simplifié agricole ; sans l'option en franchise.
- **Geste** : `INSERT` ou `UPDATE` de `regimes_tva_societe` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23514` (`check_violation`), la contrainte
    `regimes_tva_societe_debits_au_reel` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette
    opération n’a pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à
    l'écran ; base inchangée (lignes de `regimes_tva_societe` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : sans objet : la contrainte ne lit que la ligne écrite ; elle vaut de même dans A et dans
  B.

### `tests/Feature/Tva/ReglesDeLaBase/RegimeTvaSocieteTest` · `test_regimes_tva_societe_ajout_seul_delete`

- **Lot** : L10 (lot de la table dans `cahier/5` et `cahier/6`) ; la table sert dès le module 1 (le régime de la
  société se lit dans le panneau d'un établissement et dans l'espace de la société) : sa création est avancée au socle
  (décision du coordinateur du 08/12/2026), que `cahier/5` reporte en fin de module 1 ; ce lot suit alors le lot de
  création qu'il donne.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `regimes_tva_societe.regimes_tva_societe_ajout_seul_delete`
  - `CLAUDE.md` · Une facture émise ne change plus jamais et
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : supprimer un régime.
  - Cas permis : ajouter un régime daté.
- **Geste** : `DELETE FROM regimes_tva_societe` d'une ligne de chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `P0001` (`raise_exception`), la règle
    `regimes_tva_societe_ajout_seul_delete` nommée comme contrainte de l'erreur (`RAISE … USING CONSTRAINT`, que
    `RefusDeLaBase` lit) ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a pas pu être enregistrée.
    Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base inchangée (lignes de
    `regimes_tva_societe` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : le même essai sur une ligne de B est refusé de même ; le refus ne dit rien de la ligne
  visée.

### `tests/Feature/Tva/ReglesDeLaBase/RegimeTvaSocieteTest` · `test_regimes_tva_societe_ajout_seul_truncate`

- **Lot** : L10 (lot de la table dans `cahier/5` et `cahier/6`) ; la table sert dès le module 1 (le régime de la
  société se lit dans le panneau d'un établissement et dans l'espace de la société) : sa création est avancée au socle
  (décision du coordinateur du 08/12/2026), que `cahier/5` reporte en fin de module 1 ; ce lot suit alors le lot de
  création qu'il donne.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `regimes_tva_societe.regimes_tva_societe_ajout_seul_truncate`
  - `CLAUDE.md` · Une facture émise ne change plus jamais et
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : vider la table.
  - Cas permis : ajouter un régime daté.
- **Geste** : lire `pg_trigger` pour `regimes_tva_societe_ajout_seul_truncate` (déclencheur `BEFORE TRUNCATE`, `FOR
  EACH STATEMENT`, activé) ; puis `TRUNCATE regimes_tva_societe CASCADE` par une requête SQL directe dans la
  transaction du test.
- **Résultat attendu** :
  - Le déclencheur existe, activé (`tgenabled = 'O'`), avant le vidage, au niveau de l'instruction.
  - `TRUNCATE regimes_tva_societe CASCADE` : `QueryException`, SQLSTATE `P0001`, la règle
    `regimes_tva_societe_ajout_seul_truncate` nommée comme contrainte de l'erreur ; sans `CASCADE`, PostgreSQL refuse
    d'abord par `0A000` quand une table cite `regimes_tva_societe` : les deux refus laissent la table entière.
  - `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a pas pu être enregistrée. Rien n’a été modifié.
    »).
  - Base inchangée : lignes de la table et des tables qui la citent comptées avant et après.
- **Variantes d'isolation** : sans objet : un vidage porte sur toute la table, toutes sociétés confondues ; il est
  refusé pour toutes.

### `tests/Feature/Tva/ReglesDeLaBase/RegimeTvaSocieteTest` · `test_regimes_tva_societe_ajout_seul_update`

- **Lot** : L10 (lot de la table dans `cahier/5` et `cahier/6`) ; la table sert dès le module 1 (le régime de la
  société se lit dans le panneau d'un établissement et dans l'espace de la société) : sa création est avancée au socle
  (décision du coordinateur du 08/12/2026), que `cahier/5` reporte en fin de module 1 ; ce lot suit alors le lot de
  création qu'il donne.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `regimes_tva_societe.regimes_tva_societe_ajout_seul_update`
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : changer le régime ; réécrire le motif.
  - Cas permis : ajouter un régime daté.
- **Geste** : `UPDATE regimes_tva_societe` de chaque colonne de chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `P0001` (`raise_exception`), la règle
    `regimes_tva_societe_ajout_seul_update` nommée comme contrainte de l'erreur (`RAISE … USING CONSTRAINT`, que
    `RefusDeLaBase` lit) ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a pas pu être enregistrée.
    Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base inchangée (lignes de
    `regimes_tva_societe` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : le même essai sur une ligne de B est refusé de même ; le refus ne dit rien de la ligne
  visée.

### `tests/Feature/Tenancy/ReglesDeLaBase/EtablissementTest` · `test_etablissements_pkey`

- **Lot** : L03.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `etablissements.etablissements_pkey`
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : un établissement chargé avec l'id d'un autre.
  - Cas permis : un établissement chargé avec un id libre.
- **Geste** : `INSERT INTO etablissements` avec l'id donné (`OVERRIDING SYSTEM VALUE` pour une colonne identité), par
  une requête SQL directe (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23505` (`unique_violation`), la contrainte `etablissements_pkey`
    dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a pas pu être enregistrée. Rien
    n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base inchangée (lignes de
    `etablissements` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : l'id ou l'uuid d'une ligne de B est refusé de même (l'unicité vaut dans tout PILIQI) ;
  `refus.base.structure` (« Cette opération n’a pas pu être enregistrée. Rien n’a été modifié. ») ne nomme ni la ligne
  ni sa société.

### `tests/Feature/Tenancy/ReglesDeLaBase/EtablissementTest` · `test_etablissements_uuid_unique`

- **Lot** : L03.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `etablissements.etablissements_uuid_unique`
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : l'uuid d'un établissement d'une autre société.
  - Cas permis : un uuid neuf.
- **Geste** : `INSERT` ou `UPDATE` de `etablissements` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23505` (`unique_violation`), la contrainte
    `etablissements_uuid_unique` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a
    pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base
    inchangée (lignes de `etablissements` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : Les cas du fournisseur de données qui mettent en jeu une autre société, un autre
  établissement ou un compte d'ailleurs sont ses variantes : l'uuid d'un établissement d'une autre société. Aucun
  refus ne nomme la ligne de l'autre société.

### `tests/Feature/Tenancy/ReglesDeLaBase/EtablissementTest` · `test_etablissements_societe_id_code_unique`

- **Lot** : L03.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `etablissements.etablissements_societe_id_code_unique`
  - `societe-et-etablissements.md` · Il a un code court, unique dans la
  - `societe-et-etablissements.md` · Établissements :
  - `CLAUDE.md` · Règles `unique`/`exists` : limitées à l'établissement ou à
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : le code d'un autre établissement de la société.
  - Cas permis : le code qu'un autre établissement de la société vient de quitter ; le même code dans une autre
    société.
- **Geste** : `INSERT` ou `UPDATE` de `etablissements` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23505` (`unique_violation`), la contrainte
    `etablissements_societe_id_code_unique` dans l'erreur ; `RefusDeLaBase` rend le `RefusMetier`
    `refus.etablissements.etablissements_societe_id_code_unique` (« Un établissement de la société a déjà ce code. »)
    ; base inchangée (lignes de `etablissements` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
  - Les tests du geste qui la touchent : `tests/Feature/Tenancy/CreerUnEtablissementTest` ·
    `test_code_deja_pris_dans_la_societe` ; `tests/Feature/Tenancy/ModifierUnEtablissementTest` ·
    `test_code_d_un_autre_etablissement` ; `tests/Feature/Tenancy/CreerUnEtablissementConcurrenceTest` ·
    `test_deux_creations_du_meme_code` ; `tests/Feature/Tenancy/CreerUnEtablissementConcurrenceTest` ·
    `test_deux_creations_du_meme_code`.
- **Variantes d'isolation** : Les cas du fournisseur de données qui mettent en jeu une autre société, un autre
  établissement ou un compte d'ailleurs sont ses variantes : le code d'un autre établissement de la société ; le code
  qu'un autre établissement de la société vient de quitter ; le même code dans une autre société. Aucun refus ne nomme
  la ligne de l'autre société.

### `tests/Feature/Tenancy/ReglesDeLaBase/EtablissementTest` · `test_etablissements_societe_id_id_unique`

- **Lot** : L03.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `etablissements.etablissements_societe_id_id_unique`
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas permis : un nouvel établissement.
- **Geste** : lire `pg_constraint` pour `etablissements_societe_id_id_unique` ; puis insérer par une requête SQL
  directe une ligne de `etablissements` qui reprend l'id d'une ligne existante avec la même société.
- **Résultat attendu** :
  - `etablissements_societe_id_id_unique` existe : `contype = 'u'`, colonnes (`societe_id`, `id`) dans cet ordre,
    visée par les clés composées des tables qui citent `etablissements` dans leur société (`confrelid`, `confkey`).
  - Le doublon est refusé par la clé primaire `etablissements_pkey` (SQLSTATE `23505`) avant elle : aucun cas ne
    l'atteint seule (la maquette la marque « sans refus ») ; elle existe pour que les clés composées (`societe_id`, …)
    aient leur unicité.
  - Base inchangée (lignes de la table comptées avant et après).
- **Variantes d'isolation** : sans objet : aucune ligne ne peut être doublée ; les clés composées qui la visent sont
  éprouvées par `tests/Feature/Tenancy/ClesDeLaSocieteTest`.

### `tests/Feature/Tenancy/ReglesDeLaBase/EtablissementTest` · `test_etablissements_un_principal_par_societe`

- **Lot** : L03.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `etablissements.etablissements_un_principal_par_societe`
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : un second établissement principal.
  - Cas permis : un établissement qui n'est pas le principal ; un nouveau principal une fois l'ancien déchargé.
- **Geste** : `INSERT` ou `UPDATE` de `etablissements` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23505` (`unique_violation`), la contrainte
    `etablissements_un_principal_par_societe` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette
    opération n’a pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à
    l'écran ; base inchangée (lignes de `etablissements` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
  - Les tests du geste qui la touchent : `tests/Feature/Tenancy/CreerUnEtablissementConcurrenceTest` ·
    `test_deux_premiers_etablissements_en_meme_temps` ; `tests/Feature/Tenancy/CreerUnEtablissementConcurrenceTest` ·
    `test_deux_premiers_etablissements_en_meme_temps`.
- **Variantes d'isolation** : sans objet : la règle ne lit que la ligne écrite et sa propre société.

### `tests/Feature/Tenancy/ReglesDeLaBase/EtablissementTest` · `test_etablissements_siret_par_societe`

- **Lot** : L03.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `etablissements.etablissements_siret_par_societe`
  - `societe-et-etablissements.md` · Le SIRET, à clé de contrôle valide, actif
  - `CLAUDE.md` · Règles `unique`/`exists` : limitées à l'établissement ou à
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : le SIRET d'un autre établissement de la société.
  - Cas permis : le SIRET d'un établissement qui l'a libéré ; le même SIRET dans une nouvelle société du même SIREN,
    l'ancienne révoquée (la réservation est dans sirets_etablissements).
- **Geste** : `INSERT` ou `UPDATE` de `etablissements` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23505` (`unique_violation`), la contrainte
    `etablissements_siret_par_societe` dans l'erreur ; `RefusDeLaBase` rend le `RefusMetier`
    `refus.etablissements.etablissements_siret_par_societe` (« Un établissement de la société a déjà ce SIRET. ») ;
    base inchangée (lignes de `etablissements` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
  - Les tests du geste qui la touchent : `tests/Feature/Tenancy/CreerUnEtablissementTest` ·
    `test_siret_deja_dans_la_societe` ; `tests/Feature/Tenancy/CreerUnEtablissementConcurrenceTest` ·
    `test_deux_creations_du_meme_siret` ; `tests/Feature/Tenancy/CreerUnEtablissementConcurrenceTest` ·
    `test_deux_creations_du_meme_siret`.
- **Variantes d'isolation** : Les cas du fournisseur de données qui mettent en jeu une autre société, un autre
  établissement ou un compte d'ailleurs sont ses variantes : le SIRET d'un autre établissement de la société. Aucun
  refus ne nomme la ligne de l'autre société.

### `tests/Feature/Tenancy/ReglesDeLaBase/EtablissementTest` · `test_etablissements_societe_id_foreign`

- **Lot** : L03.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `etablissements.etablissements_societe_id_foreign`
  - `CLAUDE.md` · Clés : en base, toute référence d'une table
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : une société qui n'existe pas.
  - Cas permis : une société qui existe.
- **Geste** : `INSERT` ou `UPDATE` de `etablissements` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23503` (`foreign_key_violation`), la contrainte
    `etablissements_societe_id_foreign` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération
    n’a pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base
    inchangée (lignes de `etablissements` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : sans objet : la règle ne lit que la ligne écrite et sa propre société.

### `tests/Feature/Tenancy/ReglesDeLaBase/EtablissementTest` · `test_etablissements_prix_du_devis_de_depannage`

- **Lot** : L03 (création de la table) ; le lot du geste qui écrira la colonne ajoute son test de geste.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `etablissements.etablissements_prix_du_devis_de_depannage`
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : un prix nul ; un prix négatif.
  - Cas permis : un centime ; sans prix.
- **Geste** : `INSERT` ou `UPDATE` de `etablissements` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23514` (`check_violation`), la contrainte
    `etablissements_prix_du_devis_de_depannage` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette
    opération n’a pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à
    l'écran ; base inchangée (lignes de `etablissements` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : sans objet : la contrainte ne lit que la ligne écrite ; elle vaut de même dans A et dans
  B.

### `tests/Feature/Tenancy/ReglesDeLaBase/EtablissementTest` · `test_etablissements_delai_paiement_jours_de_0_a_60`

- **Lot** : L03.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `etablissements.etablissements_delai_paiement_jours_de_0_a_60`
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : un délai de -1 jour ; un délai de 61 jours ; un délai de
    61 jours posé ensuite.
  - Cas permis : un délai de 0 jour ; un délai de 60 jours ; le délai par défaut (30 jours).
- **Geste** : `INSERT` ou `UPDATE` de `etablissements` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23514` (`check_violation`), la contrainte
    `etablissements_delai_paiement_jours_de_0_a_60` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` («
    Cette opération n’a pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE
    à l'écran ; base inchangée (lignes de `etablissements` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
  - Le geste refuse avant la base avec `refus.etablissements.delai_de_paiement` (« Le délai de paiement est de 0 à 60
    jours. ») : `tests/Feature/Tenancy/ModifierUnEtablissementTest` · `test_delai_de_paiement_aux_bornes`.
- **Variantes d'isolation** : sans objet : la contrainte ne lit que la ligne écrite ; elle vaut de même dans A et dans
  B.

### `tests/Feature/Tenancy/ReglesDeLaBase/EtablissementTest` · `test_etablissements_nom_non_vide`

- **Lot** : L03.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `etablissements.etablissements_nom_non_vide`
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : un nom vide ; un nom fait d'espaces ; un nom vidé
    ensuite.
  - Cas permis : un nom d'une lettre ; un nom de 150 caractères.
- **Geste** : `INSERT` ou `UPDATE` de `etablissements` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23514` (`check_violation`), la contrainte
    `etablissements_nom_non_vide` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a
    pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base
    inchangée (lignes de `etablissements` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
  - Le geste refuse avant la base avec `refus.etablissements.nom_obligatoire` (« Le nom de l’établissement est
    obligatoire. ») : `tests/Feature/Tenancy/CreerUnEtablissementTest` ·
    `test_nom_obligatoire_de_150_caracteres_au_plus`.
- **Variantes d'isolation** : sans objet : la contrainte ne lit que la ligne écrite ; elle vaut de même dans A et dans
  B.

### `tests/Feature/Tenancy/ReglesDeLaBase/EtablissementTest` · `test_etablissements_code_forme`

- **Lot** : L03.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `etablissements.etablissements_code_forme`
  - `societe-et-etablissements.md` · Il a un code court, unique dans la
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : un code d'un caractère ; un code en minuscules ; un code
    avec un tiret ; un code avec un espace ; un code vide ; un code passé en minuscules ensuite.
  - Cas permis : deux caractères ; dix caractères ; des chiffres seuls.
- **Geste** : `INSERT` ou `UPDATE` de `etablissements` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23514` (`check_violation`), la contrainte
    `etablissements_code_forme` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a pas
    pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base
    inchangée (lignes de `etablissements` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
  - Le geste refuse avant la base avec `refus.etablissements.code_invalide` (« Le code de l’établissement compte de 2
    à 10 lettres ou chiffres. ») : `tests/Feature/Tenancy/CreerUnEtablissementTest` ·
    `test_code_de_2_a_10_lettres_ou_chiffres`.
- **Variantes d'isolation** : sans objet : la contrainte ne lit que la ligne écrite ; elle vaut de même dans A et dans
  B.

### `tests/Feature/Tenancy/ReglesDeLaBase/EtablissementTest` · `test_etablissements_siret_forme`

- **Lot** : L03.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `etablissements.etablissements_siret_forme`
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : treize chiffres ; quatorze caractères dont une lettre ;
    le SIREN avec des espaces.
  - Cas permis : quatorze chiffres.
- **Geste** : `INSERT` ou `UPDATE` de `etablissements` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23514` (`check_violation`), la contrainte
    `etablissements_siret_forme` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a
    pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base
    inchangée (lignes de `etablissements` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
  - Le geste refuse avant la base avec `refus.etablissements.siret_invalide` (« Ce SIRET n’est pas valide. ») :
    `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_siret_invalide`.
- **Variantes d'isolation** : sans objet : la contrainte ne lit que la ligne écrite ; elle vaut de même dans A et dans
  B.

### `tests/Feature/Tenancy/ReglesDeLaBase/EtablissementTest` · `test_etablissements_code_postal_forme`

- **Lot** : L03.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `etablissements.etablissements_code_postal_forme`
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : quatre chiffres ; six chiffres ; une lettre ; avec un
    espace.
  - Cas permis : cinq chiffres ; un code postal d'outre-mer ; sans code postal (diffusion partielle).
- **Geste** : `INSERT` ou `UPDATE` de `etablissements` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23514` (`check_violation`), la contrainte
    `etablissements_code_postal_forme` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération
    n’a pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base
    inchangée (lignes de `etablissements` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
  - Le geste refuse avant la base avec `refus.etablissements.code_postal_invalide` (« Le code postal compte 5
    chiffres. ») : `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_code_postal_de_5_chiffres`.
- **Variantes d'isolation** : sans objet : la contrainte ne lit que la ligne écrite ; elle vaut de même dans A et dans
  B.

### `tests/Feature/Tenancy/ReglesDeLaBase/EtablissementTest` · `test_etablissements_code_commune_forme`

- **Lot** : L03.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `etablissements.etablissements_code_commune_forme`
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : quatre chiffres ; une Corse inconnue (2C) ; la Corse en
    minuscules ; des lettres.
  - Cas permis : cinq chiffres ; la Corse-du-Sud ; la Haute-Corse ; sans code commune.
- **Geste** : `INSERT` ou `UPDATE` de `etablissements` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23514` (`check_violation`), la contrainte
    `etablissements_code_commune_forme` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération
    n’a pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base
    inchangée (lignes de `etablissements` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
  - Le geste refuse avant la base avec `refus.etablissements.commune_invalide` (« Le code de la commune n’est pas
    valide. ») : `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_code_de_commune_invalide`.
- **Variantes d'isolation** : sans objet : la contrainte ne lit que la ligne écrite ; elle vaut de même dans A et dans
  B.

### `tests/Feature/Tenancy/ReglesDeLaBase/EtablissementTest` · `test_etablissements_ville_non_vide`

- **Lot** : L03.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `etablissements.etablissements_ville_non_vide`
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : une ville vide ; une ville faite d'espaces.
  - Cas permis : une ville ; sans ville (diffusion partielle).
- **Geste** : `INSERT` ou `UPDATE` de `etablissements` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23514` (`check_violation`), la contrainte
    `etablissements_ville_non_vide` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a
    pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base
    inchangée (lignes de `etablissements` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
  - Le geste refuse avant la base avec `refus.etablissements.ville_obligatoire` (« La ville est obligatoire. ») :
    `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_ville_obligatoire`.
- **Variantes d'isolation** : sans objet : la contrainte ne lit que la ligne écrite ; elle vaut de même dans A et dans
  B.

### `tests/Feature/Tenancy/ReglesDeLaBase/EtablissementTest` · `test_etablissements_mentions_non_vides`

- **Lot** : L03.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `etablissements.etablissements_mentions_non_vides`
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : la mention des pénalités de retard vide ; la mention de
    l'indemnité de recouvrement faite d'espaces ; la mention de l'escompte vide ; une mention vidée ensuite.
  - Cas permis : les trois mentions écrites ; une mention changée.
- **Geste** : `INSERT` ou `UPDATE` de `etablissements` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23514` (`check_violation`), la contrainte
    `etablissements_mentions_non_vides` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération
    n’a pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base
    inchangée (lignes de `etablissements` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
  - Le geste refuse avant la base avec `refus.etablissements.mention_obligatoire` (« Cette mention est obligatoire et
    compte au plus 500 caractères. ») : `tests/Feature/Tenancy/ModifierUnEtablissementTest` ·
    `test_mention_obligatoire_de_500_caracteres_au_plus`.
- **Variantes d'isolation** : sans objet : la contrainte ne lit que la ligne écrite ; elle vaut de même dans A et dans
  B.

### `tests/Feature/Tenancy/ReglesDeLaBase/EtablissementTest` · `test_etablissements_territoire_connu`

- **Lot** : L03.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `etablissements.etablissements_territoire_connu`
  - `societe-et-etablissements.md` · Les territoires de la TVA sont la métropole,
  - `territoires-et-ventes-hors-de-france.md` · Territoires de la TVA (décision du 08/12/2026) :
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : un territoire inconnu ; un territoire écrit autrement.
  - Cas permis : la métropole ; Saint-Pierre-et-Miquelon ; pas encore de territoire.
- **Geste** : `INSERT` ou `UPDATE` de `etablissements` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23514` (`check_violation`), la contrainte
    `etablissements_territoire_connu` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération
    n’a pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base
    inchangée (lignes de `etablissements` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
  - Le geste refuse avant la base avec `refus.etablissements.territoire_hors_de_piliqi` (« PILIQI ne couvre pas ce
    territoire. ») : `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_territoire_hors_de_piliqi`.
- **Variantes d'isolation** : sans objet : la contrainte ne lit que la ligne écrite ; elle vaut de même dans A et dans
  B.

### `tests/Feature/Tenancy/ReglesDeLaBase/EtablissementTest` · `test_etablissements_code_activite_et_nomenclature`

- **Lot** : L03.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `etablissements.etablissements_code_activite_et_nomenclature`
  - `outillage.md` · Codes d'activité (décision du 08/12/2026) : une table
  - `societe-et-etablissements.md` · PILIQI lit et garde le code d'activité de
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : un code sans nomenclature ; une nomenclature sans code ;
    une nomenclature inconnue.
  - Cas permis : ni code ni nomenclature ; un code et sa nomenclature.
- **Geste** : `INSERT` ou `UPDATE` de `etablissements` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23514` (`check_violation`), la contrainte
    `etablissements_code_activite_et_nomenclature` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` («
    Cette opération n’a pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE
    à l'écran ; base inchangée (lignes de `etablissements` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : sans objet : la contrainte ne lit que la ligne écrite ; elle vaut de même dans A et dans
  B.

### `tests/Feature/Tenancy/ReglesDeLaBase/EtablissementTest` · `test_etablissements_occasion_avec_articles`

- **Lot** : L03.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `etablissements.etablissements_occasion_avec_articles`
  - `societe-et-etablissements.md` · « Objets d'occasion », qui exige « Revente
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : objets d'occasion sans revente d'articles ; décocher la
    revente d'articles en gardant les objets d'occasion.
  - Cas permis : les deux cochées ; revente d'articles seule ; ni l'une ni l'autre.
- **Geste** : `INSERT` ou `UPDATE` de `etablissements` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23514` (`check_violation`), la contrainte
    `etablissements_occasion_avec_articles` dans l'erreur ; `RefusDeLaBase` rend le `RefusMetier`
    `refus.etablissements.etablissements_occasion_avec_articles` (« « Objets d’occasion » demande aussi « Revente
    d’articles ». ») ; base inchangée (lignes de `etablissements` et des tables qu'écrit le cas comptées avant et
    après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
  - Les tests du geste qui la touchent : `tests/Feature/Tenancy/CreerUnEtablissementTest` ·
    `test_objets_d_occasion_sans_revente_d_articles` ; `tests/Feature/Tenancy/CocherLesActivitesTest` ·
    `test_objets_d_occasion_sans_revente_d_articles`.
- **Variantes d'isolation** : sans objet : la contrainte ne lit que la ligne écrite ; elle vaut de même dans A et dans
  B.

### `tests/Feature/Tenancy/ReglesDeLaBase/EtablissementTest` · `test_etablissements_numero_enregistrement_a_13_chiffres`

- **Lot** : L03 (création de la table) ; le lot du geste qui écrira la colonne ajoute son test de geste.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `etablissements.etablissements_numero_enregistrement_a_13_chiffres`
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : 12 chiffres ; 13 caractères dont une lettre.
  - Cas permis : 13 chiffres ; sans numéro.
- **Geste** : `INSERT` ou `UPDATE` de `etablissements` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23514` (`check_violation`), la contrainte
    `etablissements_numero_enregistrement_a_13_chiffres` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure`
    (« Cette opération n’a pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de
    SQLSTATE à l'écran ; base inchangée (lignes de `etablissements` et des tables qu'écrit le cas comptées avant et
    après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : sans objet : la contrainte ne lit que la ligne écrite ; elle vaut de même dans A et dans
  B.

### `tests/Feature/Tenancy/ReglesDeLaBase/EtablissementTest` · `test_etablissements_statut_connu`

- **Lot** : L03.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `etablissements.etablissements_statut_connu`
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : un statut hors de la liste ; un statut connu écrit en
    majuscules ; un statut vide.
  - Cas permis : le statut actif ; le statut suspendu ; le statut fermé, avec son motif.
- **Geste** : `INSERT` ou `UPDATE` de `etablissements` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23514` (`check_violation`), la contrainte
    `etablissements_statut_connu` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a
    pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base
    inchangée (lignes de `etablissements` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : sans objet : la contrainte ne lit que la ligne écrite ; elle vaut de même dans A et dans
  B.

### `tests/Feature/Tenancy/ReglesDeLaBase/EtablissementTest` · `test_etablissements_motif_fermeture_connu`

- **Lot** : L03.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `etablissements.etablissements_motif_fermeture_connu`
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : un motif hors de la liste ; un motif connu écrit en
    majuscules ; un motif vide.
  - Cas permis : sans motif ; le motif temporaire ; le motif cessation ; le motif cession.
- **Geste** : `INSERT` ou `UPDATE` de `etablissements` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23514` (`check_violation`), la contrainte
    `etablissements_motif_fermeture_connu` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette
    opération n’a pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à
    l'écran ; base inchangée (lignes de `etablissements` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : sans objet : la contrainte ne lit que la ligne écrite ; elle vaut de même dans A et dans
  B.

### `tests/Feature/Tenancy/ReglesDeLaBase/EtablissementTest` · `test_etablissements_sans_suppression_delete`

- **Lot** : L03.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `etablissements.etablissements_sans_suppression_delete`
  - `societe-et-etablissements.md` · Une société et un établissement ne se suppriment
  - `CLAUDE.md` · Une facture émise ne change plus jamais et
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : supprimer un établissement ; supprimer un établissement
    créé dans la transaction.
  - Cas permis : renommer un établissement.
- **Geste** : `DELETE FROM etablissements` d'une ligne de chaque cas, par une requête SQL directe (`DB::statement`),
  hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `P0001` (`raise_exception`), la règle
    `etablissements_sans_suppression_delete` nommée comme contrainte de l'erreur (`RAISE … USING CONSTRAINT`, que
    `RefusDeLaBase` lit) ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a pas pu être enregistrée.
    Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base inchangée (lignes de
    `etablissements` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : le même essai sur une ligne de B est refusé de même ; le refus ne dit rien de la ligne
  visée.

### `tests/Feature/Tenancy/ReglesDeLaBase/EtablissementTest` · `test_etablissements_sans_suppression_truncate`

- **Lot** : L03.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `etablissements.etablissements_sans_suppression_truncate`
  - `societe-et-etablissements.md` · Une société et un établissement ne se suppriment
  - `CLAUDE.md` · Une facture émise ne change plus jamais et
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas permis : créer un établissement.
- **Geste** : lire `pg_trigger` pour `etablissements_sans_suppression_truncate` (déclencheur `BEFORE TRUNCATE`, `FOR
  EACH STATEMENT`, activé) ; puis `TRUNCATE etablissements CASCADE` par une requête SQL directe dans la transaction du
  test.
- **Résultat attendu** :
  - Le déclencheur existe, activé (`tgenabled = 'O'`), avant le vidage, au niveau de l'instruction.
  - `TRUNCATE etablissements CASCADE` : `QueryException`, SQLSTATE `P0001`, la règle
    `etablissements_sans_suppression_truncate` nommée comme contrainte de l'erreur ; sans `CASCADE`, PostgreSQL refuse
    d'abord par `0A000` quand une table cite `etablissements` : les deux refus laissent la table entière.
  - `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a pas pu être enregistrée. Rien n’a été modifié.
    »).
  - Base inchangée : lignes de la table et des tables qui la citent comptées avant et après.
- **Variantes d'isolation** : sans objet : un vidage porte sur toute la table, toutes sociétés confondues ; il est
  refusé pour toutes.

### `tests/Feature/Tenancy/ReglesDeLaBase/EtablissementTest` · `test_etablissements_siret_libere_le_figee`

- **Lot** : L03 (création de la table) ; le lot du geste qui écrira la colonne ajoute son test de geste.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `etablissements.etablissements_siret_libere_le_figee`
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : changer la date de libération ; effacer la date de
    libération.
  - Cas permis : poser la date de libération ; créer un établissement dont le SIRET est déjà libéré.
- **Geste** : `INSERT` ou `UPDATE` de `etablissements` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `P0001` (`raise_exception`), la règle
    `etablissements_siret_libere_le_figee` nommée comme contrainte de l'erreur (`RAISE … USING CONSTRAINT`, que
    `RefusDeLaBase` lit) ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a pas pu être enregistrée.
    Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base inchangée (lignes de
    `etablissements` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : sans objet : la règle ne lit que la ligne écrite et sa propre société.

### `tests/Feature/Tenancy/ReglesDeLaBase/EtablissementTest` · `test_etablissements_territoire_figee`

- **Lot** : L03.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `etablissements.etablissements_territoire_figee`
  - `societe-et-etablissements.md` · Le premier contrôle concluant fixe le territoire de
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : changer le territoire d'un établissement qui a un
    document numéroté ; effacer le territoire.
  - Cas permis : changer le territoire d'un établissement sans document numéroté (seule une séquence de produits) ;
    poser le territoire ; garder le territoire d'un établissement qui a un document numéroté.
- **Geste** : `INSERT` ou `UPDATE` de `etablissements` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `P0001` (`raise_exception`), la règle
    `etablissements_territoire_figee` nommée comme contrainte de l'erreur (`RAISE … USING CONSTRAINT`, que
    `RefusDeLaBase` lit) ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a pas pu être enregistrée.
    Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base inchangée (lignes de
    `etablissements` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
  - Le geste refuse avant la base avec `refus.etablissements.commune_du_repertoire` (« La commune et la ville de
    l’établissement sont celles du répertoire Sirene : elles ne changent qu’avec son SIRET. Un déménagement dans une
    autre commune passe par un changement de SIRET. ») ou, pour un code postal d'un autre territoire,
    `refus.etablissements.commune_et_code_postal` (« Le code postal n’est pas dans le même territoire que la commune
    de l’établissement au répertoire Sirene. ») : `tests/Feature/Tenancy/ModifierUnEtablissementTest` ·
    `test_demenagement_dans_un_autre_territoire`.
- **Variantes d'isolation** : sans objet : la règle ne lit que la ligne écrite et sa propre société.

### `tests/Feature/Tenancy/ReglesDeLaBase/EtablissementTest` · `test_etablissements_activite_gardee_par_ses_documents`

- **Lot** : L17 (premiers documents qui dépendent d'une activité : factures d'achat et produits suivis en stock de «
  Revente d'articles ») ; la règle est créée en L03 avec la table, sans document à garder ; L21 (factures), L30 (« Sur
  place »), L31 (nuitées), L32 (chantiers), L33 (contrats de location) et L42 (livre de police) ajoutent chacun le
  document de leur activité au fournisseur de données.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `etablissements.etablissements_activite_gardee_par_ses_documents`
  - `societe-et-etablissements.md` · « Revente d'articles » : produits suivis en
  - `societe-et-etablissements.md` · Un établissement qui n'a pas coché « Revente
  - `societe-et-etablissements.md` · Chacun garde sa caisse, ses stocks, ses ventes,
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas permis : décocher la revente d'articles d'un établissement sans autorisation d'articles.
  - Pour chaque activité, un établissement de A qui l'a cochée et un document qui en dépend (facture d'achat d'un
    produit suivi en stock pour « Revente d'articles », dès L17 ; inscription au livre de police pour « Objets
    d'occasion », dès L42 ; vente « Sur place », nuitée, chantier, contrat de location, dès L30 à L33) ; un autre
    établissement de A qui a la même case sans document. Au module 1, la maquette n'a aucun document et marque la
    règle « sans refus ».
- **Geste** : décocher l'activité par une requête SQL directe (`UPDATE etablissements SET revente_articles = false
  …`), dans l'établissement qui a le document, puis dans celui qui n'en a pas.
- **Résultat attendu** :
  - Établissement avec document : `QueryException`, SQLSTATE `P0001`, la règle
    `etablissements_activite_gardee_par_ses_documents` nommée comme contrainte de l'erreur ; `RefusDeLaBase` rend
    `refus.base.structure` (« Cette opération n’a pas pu être enregistrée. Rien n’a été modifié. ») ; l'écran du geste
    rend le message propre que le module qui la met en service ajoute au catalogue (refus C3 des images acceptées) ;
    base inchangée.
  - Établissement sans document : la case se décoche.
- **Variantes d'isolation** : Un document d'un autre établissement de A ou de B ne garde pas la case de A1 : la case
  de A1 se décoche quand seul A2 ou B1 a un document de cette activité.

### `tests/Feature/Tenancy/ReglesDeLaBase/EtablissementTest` · `test_etablissements_activites_gardees_par_les_autorisations`

- **Lot** : L03.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `etablissements.etablissements_activites_gardees_par_les_autorisations`
  - `societe-et-etablissements.md` · Les autorisations d'établissement se rangent en deux familles,
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : décocher la revente d'articles quand une affectation ici
    en porte une ; décocher les objets d'occasion quand le livre de police est coché ici ; décocher la revente
    d'articles quand une affectation à tous les établissements en porte une et qu'aucun autre établissement ne la
    coche ; décocher les objets d'occasion quand le livre de police est coché pour tous les établissements.
  - Cas permis : décocher la revente d'articles quand un autre établissement la coche ; décocher les objets d'occasion
    quand le livre de police n'est coché nulle part ; cocher une activité.
- **Geste** : `INSERT` ou `UPDATE` de `etablissements` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `P0001` (`raise_exception`), la règle
    `etablissements_activites_gardees_par_les_autorisations` nommée comme contrainte de l'erreur (`RAISE … USING
    CONSTRAINT`, que `RefusDeLaBase` lit) ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a pas pu
    être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base inchangée
    (lignes de `etablissements` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
  - Les tests du geste qui la touchent : `tests/Feature/Tenancy/CocherLesActivitesTest` ·
    `test_decocher_retire_les_cases_sans_objet`.
- **Variantes d'isolation** : Les cas du fournisseur de données qui mettent en jeu une autre société, un autre
  établissement ou un compte d'ailleurs sont ses variantes : décocher la revente d'articles quand une affectation à
  tous les établissements en porte une et qu'aucun autre établissement ne la coche ; décocher la revente d'articles
  quand un autre établissement la coche. Aucun refus ne nomme la ligne de l'autre société.

### `tests/Feature/Tenancy/ReglesDeLaBase/EtablissementTest` · `test_etablissements_siret_du_siren`

- **Lot** : L03.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `etablissements.etablissements_siret_du_siren`
  - `societe-et-etablissements.md` · Le SIRET, à clé de contrôle valide, actif
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : le SIRET d'un autre SIREN, à la création ; le SIRET d'un
    autre SIREN, posé ensuite ; le SIREN de la société ailleurs que devant.
  - Cas permis : un SIRET du SIREN de la société ; un nouveau SIRET du SIREN (déménagement) ; un SIRET d'un
    établissement de B dans B.
- **Geste** : `INSERT` ou `UPDATE` de `etablissements` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `P0001` (`raise_exception`), la règle
    `etablissements_siret_du_siren` nommée comme contrainte de l'erreur (`RAISE … USING CONSTRAINT`, que
    `RefusDeLaBase` lit) ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a pas pu être enregistrée.
    Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base inchangée (lignes de
    `etablissements` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
  - Le geste refuse avant la base avec `refus.etablissements.siret_hors_du_siren` (« Ce SIRET n’est pas un
    établissement de votre société : il ne commence pas par son SIREN. ») :
    `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_siret_hors_du_siren`.
- **Variantes d'isolation** : sans objet : la règle ne lit que la ligne écrite et sa propre société.

### `tests/Feature/Tenancy/ReglesDeLaBase/EtablissementTest` · `test_etablissements_delais_relance_forme`

- **Lot** : L03.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `etablissements.etablissements_delais_relance_forme`
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : une liste vide ; six délais ; un délai de 0 jour ; un
    délai de 366 jours ; deux délais égaux ; des délais qui reculent ; un demi-jour ; un délai écrit en texte ; un
    objet au lieu d'une liste ; une liste vidée ensuite.
  - Cas permis : un seul délai d'un jour ; cinq délais jusqu'à 365 jours ; les délais par défaut ; des délais changés
    ensuite.
- **Geste** : `INSERT` ou `UPDATE` de `etablissements` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `P0001` (`raise_exception`), la règle
    `etablissements_delais_relance_forme` nommée comme contrainte de l'erreur (`RAISE … USING CONSTRAINT`, que
    `RefusDeLaBase` lit) ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a pas pu être enregistrée.
    Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base inchangée (lignes de
    `etablissements` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
  - Le geste refuse avant la base avec `refus.etablissements.delais_de_relance` (« Indiquez de 1 à 5 délais de
    relance, de 1 à 365 jours, chacun plus long que le précédent. ») :
    `tests/Feature/Tenancy/ModifierUnEtablissementTest` · `test_delais_de_relance_aux_bornes`.
- **Variantes d'isolation** : sans objet : la règle ne lit que la ligne écrite et sa propre société.

### `tests/Feature/Tenancy/ReglesDeLaBase/EtablissementTest` · `test_etablissements_ferme_en_lecture_seule`

- **Lot** : L03.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `etablissements.etablissements_ferme_en_lecture_seule`
  - `societe-et-etablissements.md` · Société ou établissement suspendu, fermé, résilié ou révoqué
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : renommer un établissement fermé ; cocher une activité
    d'un établissement fermé ; suspendre un établissement fermé ; renommer un établissement à sa réouverture ; passer
    d'une fermeture temporaire à une cessation ; effacer le motif sans rouvrir ; cocher « Je vends moi-même ici » dans
    un établissement fermé ; poser l'instant de la vérification au répertoire d'un établissement qui reste fermé.
  - Cas permis : rouvrir un établissement fermé temporairement ; rouvrir un établissement en posant l'instant de sa
    vérification au répertoire Sirene ; rouvrir un établissement fermé pour cessation ; passer une fermeture à une
    cession ; libérer le SIRET d'un établissement fermé ; décocher « Je vends moi-même ici » dans un établissement
    fermé ; renommer un établissement suspendu ; renommer un établissement ouvert.
- **Geste** : `INSERT` ou `UPDATE` de `etablissements` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `P0001` (`raise_exception`), la règle
    `etablissements_ferme_en_lecture_seule` nommée comme contrainte de l'erreur (`RAISE … USING CONSTRAINT`, que
    `RefusDeLaBase` lit) ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a pas pu être enregistrée.
    Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base inchangée (lignes de
    `etablissements` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
  - Le geste refuse avant la base avec `refus.etablissements.ferme` (« Cet établissement est fermé. ») :
    `tests/Feature/Tenancy/ModifierUnEtablissementTest` · `test_etablissement_ferme_en_lecture_seule` ;
    `tests/Feature/Tenancy/CocherLesActivitesTest` · `test_etablissement_ferme`.
- **Variantes d'isolation** : sans objet : la règle ne lit que la ligne écrite et sa propre société.

### `tests/Feature/Tenancy/ReglesDeLaBase/EtablissementTest` · `test_etablissements_cede_ne_se_rouvre_pas`

- **Lot** : L03.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `etablissements.etablissements_cede_ne_se_rouvre_pas`
  - `societe-et-etablissements.md` · Seul le propriétaire cède un établissement (nom de
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : rouvrir un établissement cédé ; rouvrir un établissement
    cédé en gardant le motif ; changer le motif d'un établissement cédé.
  - Cas permis : libérer le SIRET d'un établissement cédé ; fermer un établissement pour une cession ; rouvrir un
    établissement fermé temporairement.
- **Geste** : `INSERT` ou `UPDATE` de `etablissements` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `P0001` (`raise_exception`), la règle
    `etablissements_cede_ne_se_rouvre_pas` nommée comme contrainte de l'erreur (`RAISE … USING CONSTRAINT`, que
    `RefusDeLaBase` lit) ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a pas pu être enregistrée.
    Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base inchangée (lignes de
    `etablissements` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
  - Le geste refuse avant la base avec `refus.etablissements.ne_se_rouvre_pas` (« Cet établissement ne se rouvre pas.
    ») : `tests/Feature/Tenancy/RouvrirUnEtablissementTest` · `test_etablissement_cede_ne_se_rouvre_pas`.
- **Variantes d'isolation** : sans objet : la règle ne lit que la ligne écrite et sa propre société.

### `tests/Feature/Tenancy/ReglesDeLaBase/EtablissementTest` · `test_etablissements_adresse_du_repertoire`

- **Lot** : L03.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `etablissements.etablissements_adresse_du_repertoire`
  - `societe-et-etablissements.md` · Un établissement en diffusion partielle (adresse exacte cachée
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : changer la colonne adresse sans changer de SIRET ;
    changer la colonne complement_adresse sans changer de SIRET ; changer la colonne code_postal sans changer de SIRET
    ; changer la colonne code_commune sans changer de SIRET ; changer la colonne ville sans changer de SIRET ; effacer
    la ville d'un établissement qui n'est pas en diffusion partielle ; changer l'adresse en passant en diffusion
    partielle dans la même écriture ; changer la colonne code_commune d'un établissement en diffusion partielle sans
    changer de SIRET ; changer la colonne ville d'un établissement en diffusion partielle sans changer de SIRET ;
    changer la ville en sortant de la diffusion partielle (l'ancienne ligne y était) ; effacer la commune d'un
    établissement en diffusion partielle.
  - Cas permis : changer l'adresse avec le SIRET (déménagement) ; changer l'adresse d'un établissement en diffusion
    partielle ; changer l'adresse en sortant de la diffusion partielle (l'ancienne ligne y était) ; changer la commune
    et la ville d'un établissement en diffusion partielle avec le SIRET (déménagement) ; écrire la même commune et la
    même ville d'un établissement en diffusion partielle ; écrire la même adresse ; créer un établissement avec son
    adresse.
  - « changer l'adresse d'un établissement en diffusion partielle » écrit la voie, le complément et le code postal,
    jamais la ville ; « changer l'adresse en sortant de la diffusion partielle » écrit la voie et le code postal.
- **Geste** : `INSERT` ou `UPDATE` de `etablissements` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `P0001` (`raise_exception`), la règle
    `etablissements_adresse_du_repertoire` nommée comme contrainte de l'erreur (`RAISE … USING CONSTRAINT`, que
    `RefusDeLaBase` lit) ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a pas pu être enregistrée.
    Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base inchangée (lignes de
    `etablissements` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
  - Le geste refuse avant la base avec `refus.etablissements.adresse_du_repertoire` (« L’adresse, la commune et le
    code postal de l’établissement sont ceux du répertoire Sirene : ils ne se modifient pas ici. Un déménagement passe
    par un changement de SIRET. ») ou, pour la commune ou la ville d'un établissement en diffusion partielle,
    `refus.etablissements.commune_du_repertoire` (« La commune et la ville de l’établissement sont celles du
    répertoire Sirene : elles ne changent qu’avec son SIRET. Un déménagement dans une autre commune passe par un
    changement de SIRET. ») : `tests/Feature/Tenancy/ModifierUnEtablissementTest` ·
    `test_adresse_du_repertoire_hors_diffusion_partielle` ; `tests/Feature/Tenancy/CreerUnEtablissementTest` ·
    `test_adresse_du_repertoire_hors_diffusion_partielle` ; `tests/Feature/Tenancy/CreerUnEtablissementTest` ·
    `test_champs_du_repertoire_refuses_de_l_ecran` ; `tests/Feature/Tenancy/ModifierUnEtablissementTest` ·
    `test_diffusion_partielle_voie_complement_et_code_postal`.
- **Variantes d'isolation** : sans objet : la règle ne lit que la ligne écrite et sa propre société.

### `tests/Feature/Authorization/ReglesDeLaBase/UserTest` · `test_users_pkey`

- **Lot** : L04.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `users.users_pkey`
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : un compte chargé avec l'id d'un autre.
  - Cas permis : un compte chargé avec un id libre.
- **Geste** : `INSERT INTO users` avec l'id donné (`OVERRIDING SYSTEM VALUE` pour une colonne identité), par une
  requête SQL directe (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23505` (`unique_violation`), la contrainte `users_pkey` dans
    l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a pas pu être enregistrée. Rien n’a
    été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base inchangée (lignes de `users` et des
    tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : l'id ou l'uuid d'une ligne de B est refusé de même (l'unicité vaut dans tout PILIQI) ;
  `refus.base.structure` (« Cette opération n’a pas pu être enregistrée. Rien n’a été modifié. ») ne nomme ni la ligne
  ni sa société.

### `tests/Feature/Authorization/ReglesDeLaBase/UserTest` · `test_users_uuid_unique`

- **Lot** : L04.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `users.users_uuid_unique`
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : l'uuid d'un compte d'une autre société.
  - Cas permis : un uuid neuf.
- **Geste** : `INSERT` ou `UPDATE` de `users` qui écrit chaque cas, par une requête SQL directe (`DB::statement`),
  hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23505` (`unique_violation`), la contrainte `users_uuid_unique`
    dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a pas pu être enregistrée. Rien
    n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base inchangée (lignes de `users` et
    des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : Les cas du fournisseur de données qui mettent en jeu une autre société, un autre
  établissement ou un compte d'ailleurs sont ses variantes : l'uuid d'un compte d'une autre société. Aucun refus ne
  nomme la ligne de l'autre société.

### `tests/Feature/Authorization/ReglesDeLaBase/UserTest` · `test_users_nouvelle_adresse_jeton_hache_unique`

- **Lot** : L04 (création de la table) ; le lot du geste qui écrira la colonne ajoute son test de geste.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `users.users_nouvelle_adresse_jeton_hache_unique`
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : le jeton haché d'un changement d'adresse d'un autre
    compte, dans une autre société.
  - Cas permis : un jeton différent ; deux comptes sans jeton (NULL distincts).
- **Geste** : `INSERT` ou `UPDATE` de `users` qui écrit chaque cas, par une requête SQL directe (`DB::statement`),
  hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23505` (`unique_violation`), la contrainte
    `users_nouvelle_adresse_jeton_hache_unique` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette
    opération n’a pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à
    l'écran ; base inchangée (lignes de `users` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : Les cas du fournisseur de données qui mettent en jeu une autre société, un autre
  établissement ou un compte d'ailleurs sont ses variantes : le jeton haché d'un changement d'adresse d'un autre
  compte, dans une autre société. Aucun refus ne nomme la ligne de l'autre société.

### `tests/Feature/Authorization/ReglesDeLaBase/UserTest` · `test_users_societe_id_id_unique`

- **Lot** : L04.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `users.users_societe_id_id_unique`
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas permis : un nouveau compte.
- **Geste** : lire `pg_constraint` pour `users_societe_id_id_unique` ; puis insérer par une requête SQL directe une
  ligne de `users` qui reprend l'id d'une ligne existante avec la même société.
- **Résultat attendu** :
  - `users_societe_id_id_unique` existe : `contype = 'u'`, colonnes (`societe_id`, `id`) dans cet ordre, visée par les
    clés composées des tables qui citent `users` dans leur société (`confrelid`, `confkey`).
  - Le doublon est refusé par la clé primaire `users_pkey` (SQLSTATE `23505`) avant elle : aucun cas ne l'atteint
    seule (la maquette la marque « sans refus ») ; elle existe pour que les clés composées (`societe_id`, …) aient
    leur unicité.
  - Base inchangée (lignes de la table comptées avant et après).
- **Variantes d'isolation** : sans objet : aucune ligne ne peut être doublée ; les clés composées qui la visent sont
  éprouvées par `tests/Feature/Tenancy/ClesDeLaSocieteTest`.

### `tests/Feature/Authorization/ReglesDeLaBase/UserTest` · `test_users_un_proprietaire_par_societe`

- **Lot** : L04 (création de la table) ; le lot du geste qui écrira la colonne ajoute son test de geste.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `users.users_un_proprietaire_par_societe`
  - `comptes-et-equipe.md` · Propriétaire : une société a un seul propriétaire,
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : un second propriétaire.
  - Cas permis : le propriétaire d'une nouvelle société ; un nouveau propriétaire après que l'ancien a quitté ce rôle.
- **Geste** : `INSERT` ou `UPDATE` de `users` qui écrit chaque cas, par une requête SQL directe (`DB::statement`),
  hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23505` (`unique_violation`), la contrainte
    `users_un_proprietaire_par_societe` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération
    n’a pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base
    inchangée (lignes de `users` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
  - Les tests du geste qui la touchent : `tests/Feature/Authorization/TransmettreLaProprieteTest` ·
    `test_un_seul_proprietaire_apres_la_transmission`.
- **Variantes d'isolation** : sans objet : la règle ne lit que la ligne écrite et sa propre société.

### `tests/Feature/Authorization/ReglesDeLaBase/UserTest` · `test_users_adresse_de_connexion`

- **Lot** : L04 (création de la table) ; le lot du geste qui écrira la colonne ajoute son test de geste.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `users.users_adresse_de_connexion`
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : l'adresse de connexion du propriétaire d'une autre
    société.
  - Cas permis : la même adresse pour un compte qui n'est pas propriétaire ; une autre adresse.
- **Geste** : `INSERT` ou `UPDATE` de `users` qui écrit chaque cas, par une requête SQL directe (`DB::statement`),
  hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23505` (`unique_violation`), la contrainte
    `users_adresse_de_connexion` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a
    pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base
    inchangée (lignes de `users` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : Les cas du fournisseur de données qui mettent en jeu une autre société, un autre
  établissement ou un compte d'ailleurs sont ses variantes : l'adresse de connexion du propriétaire d'une autre
  société. Aucun refus ne nomme la ligne de l'autre société.

### `tests/Feature/Authorization/ReglesDeLaBase/UserTest` · `test_users_societe_id_foreign`

- **Lot** : L04.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `users.users_societe_id_foreign`
  - `CLAUDE.md` · Clés : en base, toute référence d'une table
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : une société qui n'existe pas.
  - Cas permis : une société qui existe.
- **Geste** : `INSERT` ou `UPDATE` de `users` qui écrit chaque cas, par une requête SQL directe (`DB::statement`),
  hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23503` (`foreign_key_violation`), la contrainte
    `users_societe_id_foreign` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a pas
    pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base
    inchangée (lignes de `users` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : sans objet : la règle ne lit que la ligne écrite et sa propre société.

### `tests/Feature/Authorization/ReglesDeLaBase/UserTest` · `test_users_societe_id_cree_par_foreign`

- **Lot** : L04.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `users.users_societe_id_cree_par_foreign`
  - `CLAUDE.md` · Clés : en base, toute référence d'une table
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : créé par le compte d'une autre société ; créé par un
    compte qui n'existe pas.
  - Cas permis : créé par le propriétaire de la société.
- **Geste** : `INSERT` ou `UPDATE` de `users` qui écrit chaque cas, par une requête SQL directe (`DB::statement`),
  hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23503` (`foreign_key_violation`), la contrainte
    `users_societe_id_cree_par_foreign` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération
    n’a pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base
    inchangée (lignes de `users` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : Les cas du fournisseur de données qui mettent en jeu une autre société, un autre
  établissement ou un compte d'ailleurs sont ses variantes : créé par le compte d'une autre société. Aucun refus ne
  nomme la ligne de l'autre société.

## Clés vers une table de la société

### `tests/Feature/Tenancy/ClesDeLaSocieteTest` · `test_users_societe_id_cree_par_foreign`

- **Lot** : L04.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `users.users_societe_id_cree_par_foreign`
  - `CLAUDE.md` · Clés : en base, toute référence d'une table
  - `CLAUDE.md` · Chaque société est strictement isolée des autres, et
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; pour chaque cas, une
    ligne valide de `users` (sa fabrique), qui ne diffère que par la colonne éprouvée.
  - Cas : créé par le compte d'une autre société ; créé par un compte qui n'existe pas ; créé par le propriétaire de
    la société.
- **Geste** : écrire chaque cas par une requête SQL directe, hors des actions et des scopes : la colonne éprouvée de
  `users` vise une ligne de `users` de A, puis la même ligne de B (et, vers un établissement, celle de A2 pour une
  ligne de A1).
- **Résultat attendu** :
  - La ligne d'une autre société (et, vers un établissement, d'un autre établissement de la même société quand la clé
    porte `etablissement_id`) : `QueryException`, SQLSTATE `23503`, la contrainte `users_societe_id_cree_par_foreign`
    dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a pas pu être enregistrée. Rien
    n’a été modifié. ») ; base inchangée.
  - La ligne de sa propre société : écrite.
- **Variantes d'isolation** : Ce test est lui-même la variante d'isolation de la clé : société B contre société A.

## Règles de la base

### `tests/Feature/Authorization/ReglesDeLaBase/UserTest` · `test_users_societe_id_acces_redonne_par_foreign`

- **Lot** : L04.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `users.users_societe_id_acces_redonne_par_foreign`
  - `CLAUDE.md` · Clés : en base, toute référence d'une table
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : accès redonné par le compte d'une autre société.
  - Cas permis : accès redonné par le propriétaire.
- **Geste** : `INSERT` ou `UPDATE` de `users` qui écrit chaque cas, par une requête SQL directe (`DB::statement`),
  hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23503` (`foreign_key_violation`), la contrainte
    `users_societe_id_acces_redonne_par_foreign` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette
    opération n’a pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à
    l'écran ; base inchangée (lignes de `users` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : Les cas du fournisseur de données qui mettent en jeu une autre société, un autre
  établissement ou un compte d'ailleurs sont ses variantes : accès redonné par le compte d'une autre société. Aucun
  refus ne nomme la ligne de l'autre société.

## Clés vers une table de la société

### `tests/Feature/Tenancy/ClesDeLaSocieteTest` · `test_users_societe_id_acces_redonne_par_foreign`

- **Lot** : L04.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `users.users_societe_id_acces_redonne_par_foreign`
  - `CLAUDE.md` · Clés : en base, toute référence d'une table
  - `CLAUDE.md` · Chaque société est strictement isolée des autres, et
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; pour chaque cas, une
    ligne valide de `users` (sa fabrique), qui ne diffère que par la colonne éprouvée.
  - Cas : accès redonné par le compte d'une autre société ; accès redonné par le propriétaire.
- **Geste** : écrire chaque cas par une requête SQL directe, hors des actions et des scopes : la colonne éprouvée de
  `users` vise une ligne de `users` de A, puis la même ligne de B (et, vers un établissement, celle de A2 pour une
  ligne de A1).
- **Résultat attendu** :
  - La ligne d'une autre société (et, vers un établissement, d'un autre établissement de la même société quand la clé
    porte `etablissement_id`) : `QueryException`, SQLSTATE `23503`, la contrainte
    `users_societe_id_acces_redonne_par_foreign` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette
    opération n’a pas pu être enregistrée. Rien n’a été modifié. ») ; base inchangée.
  - La ligne de sa propre société : écrite.
- **Variantes d'isolation** : Ce test est lui-même la variante d'isolation de la clé : société B contre société A.

## Règles de la base

### `tests/Feature/Authorization/ReglesDeLaBase/UserTest` · `test_users_societe_id_statut_change_par_foreign`

- **Lot** : L04.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `users.users_societe_id_statut_change_par_foreign`
  - `CLAUDE.md` · Clés : en base, toute référence d'une table
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : statut changé par le compte d'une autre société.
  - Cas permis : statut changé par un administrateur de la société.
- **Geste** : `INSERT` ou `UPDATE` de `users` qui écrit chaque cas, par une requête SQL directe (`DB::statement`),
  hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23503` (`foreign_key_violation`), la contrainte
    `users_societe_id_statut_change_par_foreign` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette
    opération n’a pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à
    l'écran ; base inchangée (lignes de `users` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : Les cas du fournisseur de données qui mettent en jeu une autre société, un autre
  établissement ou un compte d'ailleurs sont ses variantes : statut changé par le compte d'une autre société. Aucun
  refus ne nomme la ligne de l'autre société.

## Clés vers une table de la société

### `tests/Feature/Tenancy/ClesDeLaSocieteTest` · `test_users_societe_id_statut_change_par_foreign`

- **Lot** : L04.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `users.users_societe_id_statut_change_par_foreign`
  - `CLAUDE.md` · Clés : en base, toute référence d'une table
  - `CLAUDE.md` · Chaque société est strictement isolée des autres, et
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; pour chaque cas, une
    ligne valide de `users` (sa fabrique), qui ne diffère que par la colonne éprouvée.
  - Cas : statut changé par le compte d'une autre société ; statut changé par un administrateur de la société.
- **Geste** : écrire chaque cas par une requête SQL directe, hors des actions et des scopes : la colonne éprouvée de
  `users` vise une ligne de `users` de A, puis la même ligne de B (et, vers un établissement, celle de A2 pour une
  ligne de A1).
- **Résultat attendu** :
  - La ligne d'une autre société (et, vers un établissement, d'un autre établissement de la même société quand la clé
    porte `etablissement_id`) : `QueryException`, SQLSTATE `23503`, la contrainte
    `users_societe_id_statut_change_par_foreign` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette
    opération n’a pas pu être enregistrée. Rien n’a été modifié. ») ; base inchangée.
  - La ligne de sa propre société : écrite.
- **Variantes d'isolation** : Ce test est lui-même la variante d'isolation de la clé : société B contre société A.

## Règles de la base

### `tests/Feature/Authorization/ReglesDeLaBase/UserTest` · `test_users_statut_connu`

- **Lot** : L04.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `users.users_statut_connu`
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : un statut hors de la liste ; un statut connu écrit en
    majuscules ; un statut vide.
  - Cas permis : le statut actif ; le statut suspendu ; le statut retiré.
- **Geste** : `INSERT` ou `UPDATE` de `users` qui écrit chaque cas, par une requête SQL directe (`DB::statement`),
  hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23514` (`check_violation`), la contrainte `users_statut_connu`
    dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a pas pu être enregistrée. Rien
    n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base inchangée (lignes de `users` et
    des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : sans objet : la contrainte ne lit que la ligne écrite ; elle vaut de même dans A et dans
  B.

### `tests/Feature/Authorization/ReglesDeLaBase/UserTest` · `test_users_nom_non_vide`

- **Lot** : L04.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `users.users_nom_non_vide`
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : un nom vide ; un nom fait d'espaces ; un nom vidé
    ensuite.
  - Cas permis : un nom d'une lettre ; un nom changé.
- **Geste** : `INSERT` ou `UPDATE` de `users` qui écrit chaque cas, par une requête SQL directe (`DB::statement`),
  hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23514` (`check_violation`), la contrainte `users_nom_non_vide`
    dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a pas pu être enregistrée. Rien
    n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base inchangée (lignes de `users` et
    des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
  - Le geste refuse avant la base avec `refus.comptes.nom_obligatoire` (« Le nom est obligatoire. ») :
    `tests/Feature/Authorization/CreerUnCompteTest` · `test_nom_obligatoire_de_255_caracteres_au_plus`.
- **Variantes d'isolation** : sans objet : la contrainte ne lit que la ligne écrite ; elle vaut de même dans A et dans
  B.

### `tests/Feature/Authorization/ReglesDeLaBase/UserTest` · `test_users_expert_comptable_de_sa_declaration`

- **Lot** : L04.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `users.users_expert_comptable_de_sa_declaration`
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : un expert-comptable sans adresse ; un compte qui quitte
    le rôle d'expert-comptable ; un compte qui prend le rôle d'expert-comptable.
  - Cas permis : un expert-comptable avec son adresse, encore sans ligne de comptes_expert_comptable ; un
    expert-comptable retiré, sans adresse ; l'expert-comptable qui garde son rôle.
- **Geste** : `INSERT` ou `UPDATE` de `users` qui écrit chaque cas, par une requête SQL directe (`DB::statement`),
  hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `P0001` (`raise_exception`), la règle
    `users_expert_comptable_de_sa_declaration` nommée comme contrainte de l'erreur (`RAISE … USING CONSTRAINT`, que
    `RefusDeLaBase` lit) ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a pas pu être enregistrée.
    Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base inchangée (lignes de `users`
    et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
  - Le geste refuse avant la base avec `refus.comptes.role_fixe` (« Le rôle de ce compte ne se change pas. ») :
    `tests/Feature/Authorization/ModifierUnCompteTest` · `test_role_de_l_expert_comptable_fixe`.
- **Variantes d'isolation** : sans objet : la règle ne lit que la ligne écrite et sa propre société.

### `tests/Feature/Authorization/ReglesDeLaBase/UserTest` · `test_users_role_coherent_avec_les_droits`

- **Lot** : L04.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `users.users_role_coherent_avec_les_droits`
  - `comptes-et-equipe.md` · Compte de membre : un compte de responsable,
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : un rôle hors de la liste ; un administrateur affecté,
    sans autorisation de société, qui devient propriétaire ; un administrateur qui n'a qu'une autorisation de société
    et devient propriétaire ; un membre du cabinet dans une entreprise ; un administrateur dans un cabinet ; un membre
    dans un cabinet ; un expert-comptable dans un cabinet ; un membre du cabinet qui a une autorisation de société ;
    un membre du cabinet affecté à tous les établissements ; un membre avec un rôle d'établissement qui devient
    administrateur ; un administrateur affecté sans rôle qui devient membre ; un administrateur qui n'a qu'une
    autorisation de société et devient membre ; le propriétaire d'une nouvelle société, adresse non confirmée ; un
    propriétaire dont le mot de passe est l'identifiant ; un membre du cabinet dont le mot de passe est l'identifiant
    ; un expert-comptable dont le mot de passe est l'identifiant.
  - Cas permis : un administrateur affecté à tous les établissements, sans autorisation de société ; un membre du
    cabinet dans le cabinet ; un propriétaire sans adresse ; un propriétaire à l'adresse confirmée ; un membre dont le
    mot de passe est l'identifiant ; un administrateur sans affectation ni autorisation qui devient propriétaire, la
    place libre (l'ancien propriétaire devient administrateur affecté) ; un membre sans affectation qui devient
    administrateur avec son affectation.
- **Geste** : `INSERT` ou `UPDATE` de `users` qui écrit chaque cas, par une requête SQL directe (`DB::statement`),
  hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `P0001` (`raise_exception`), la règle
    `users_role_coherent_avec_les_droits` nommée comme contrainte de l'erreur (`RAISE … USING CONSTRAINT`, que
    `RefusDeLaBase` lit) ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a pas pu être enregistrée.
    Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base inchangée (lignes de `users`
    et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
  - Le geste refuse avant la base avec `refus.comptes.pas_de_membre_dans_un_cabinet` (« Un cabinet d’expertise
    comptable n’a ni responsable, ni vendeur, ni observateur. ») ou `refus.administrateurs.pas_dans_un_cabinet` (« Un
    cabinet d’expertise comptable n’a pas d’administrateur. ») ou `refus.autorisations.compte_sans_autorisations` («
    Ce compte n’a pas d’autorisations à cocher. ») : `tests/Feature/Authorization/ModifierUnCompteTest` ·
    `test_changement_de_role_retire_ce_qui_ne_va_plus` ; `tests/Feature/Authorization/CreerUnCompteTest` ·
    `test_aucun_membre_dans_un_cabinet`.
- **Variantes d'isolation** : Les cas du fournisseur de données qui mettent en jeu une autre société, un autre
  établissement ou un compte d'ailleurs sont ses variantes : un membre du cabinet dans une entreprise ; un
  administrateur dans un cabinet ; un membre dans un cabinet ; un expert-comptable dans un cabinet ; un membre du
  cabinet qui a une autorisation de société ; un membre du cabinet affecté à tous les établissements ; un membre du
  cabinet dont le mot de passe est l'identifiant ; un membre du cabinet dans le cabinet. Aucun refus ne nomme la ligne
  de l'autre société.

### `tests/Feature/Authorization/ReglesDeLaBase/UserTest` · `test_users_sessions_fermees_sans_retour`

- **Lot** : L04.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `users.users_sessions_fermees_sans_retour`
  - `comptes-et-equipe.md` · Suspension et retrait : la suspension ou le
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : le numéro des sessions qui baisse de un ; le numéro des
    sessions qui revient à zéro ; une suspension qui fait baisser le numéro ; une suspension sans fermeture ; un
    retrait sans fermeture ; le retrait d'un compte suspendu, sans nouvelle fermeture ; un accès redonné sans
    fermeture ; un second accès redonné, une milliseconde plus tard, sans fermeture.
  - Cas permis : une modification sans statut ni accès, le numéro inchangé ; le numéro des sessions qui augmente de
    un, sans autre changement ; une suspension qui augmente le numéro de un ; un retrait qui l'augmente de deux ; le
    retrait d'un compte suspendu, qui augmente de nouveau le numéro ; la réactivation, le numéro inchangé ; la
    réintégration, le numéro inchangé ; un compte suspendu réécrit sans changer de statut, le numéro inchangé ; un
    accès redonné qui augmente le numéro de un ; le même instant d'accès redonné réécrit, le numéro inchangé ;
    l'effacement de l'accès redonné, le numéro inchangé ; un nouveau compte créé suspendu (l'insertion n'a aucune
    session à fermer).
- **Geste** : `INSERT` ou `UPDATE` de `users` qui écrit chaque cas, par une requête SQL directe (`DB::statement`),
  hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `P0001` (`raise_exception`), la règle
    `users_sessions_fermees_sans_retour` nommée comme contrainte de l'erreur (`RAISE … USING CONSTRAINT`, que
    `RefusDeLaBase` lit) ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a pas pu être enregistrée.
    Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base inchangée (lignes de `users`
    et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
  - Les tests du geste qui la touchent : `tests/Feature/Authorization/FermetureDesSessionsTest` ·
    `test_suspension_retrait_et_acces_redonne_ferment_les_sessions`.
- **Variantes d'isolation** : sans objet : la règle ne lit que la ligne écrite et sa propre société.

### `tests/Feature/Authorization/ReglesDeLaBase/UserTest` · `test_users_administrateur_avec_une_portee`

- **Lot** : L04.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `users.users_administrateur_avec_une_portee`
  - `comptes-et-equipe.md` · Administrateurs : seul le propriétaire les crée et
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : un administrateur créé sans affectation ; un
    administrateur créé avec son affectation, retirée dans la même transaction ; un membre sans affectation qui
    devient administrateur sans affectation ; le propriétaire qui devient administrateur sans affectation.
  - Cas permis : un administrateur créé avec son affectation à tous les établissements ; un administrateur créé avec
    une affectation à une sélection, écrite après lui ; un administrateur créé sans affectation qui devient membre
    avant la fin de la transaction ; un administrateur affecté renommé ; un administrateur affecté suspendu.
- **Geste** : `INSERT` ou `UPDATE` de `users` qui écrit chaque cas, par une requête SQL directe (`DB::statement`),
  hors des actions et des scopes, sous le compte de l'application. La règle est un déclencheur différé (`CONSTRAINT
  TRIGGER … DEFERRABLE INITIALLY DEFERRED`) : `RefreshDatabase` ne valide jamais la transaction, donc chaque cas finit
  par `SET CONSTRAINTS users_administrateur_avec_une_portee IMMEDIATE`, qui le fait répondre aussitôt ; un cas de
  plus, sous `DatabaseMigrations`, valide vraiment la transaction (`COMMIT`).
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `P0001` (`raise_exception`), la règle
    `users_administrateur_avec_une_portee` nommée comme contrainte de l'erreur (`RAISE … USING CONSTRAINT`, que
    `RefusDeLaBase` lit) ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a pas pu être enregistrée.
    Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base inchangée (lignes de `users`
    et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
  - `pg_trigger` : `tgdeferrable` et `tginitdeferred` vrais pour `users_administrateur_avec_une_portee`. Le cas validé
    (`COMMIT`) est refusé à la validation, avec le même SQLSTATE et la même règle, et rien de la transaction ne reste
    ; un cas permis validé reste.
  - Le geste refuse avant la base avec `refus.administrateurs.portee_vide` (« Choisissez au moins un établissement. »)
    : `tests/Feature/Authorization/CreerUnAdministrateurTest` · `test_portee_sans_etablissement`.
- **Variantes d'isolation** : sans objet : la règle ne lit que la ligne écrite et sa propre société.

### `tests/Feature/Authorization/ReglesDeLaBase/IdentifiantTest` · `test_identifiants_pkey`

- **Lot** : L04.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `identifiants.identifiants_pkey`
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : un identifiant chargé avec l'id d'un autre.
  - Cas permis : un identifiant chargé avec un id libre.
- **Geste** : `INSERT INTO identifiants` avec l'id donné (`OVERRIDING SYSTEM VALUE` pour une colonne identité), par
  une requête SQL directe (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23505` (`unique_violation`), la contrainte `identifiants_pkey`
    dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a pas pu être enregistrée. Rien
    n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base inchangée (lignes de
    `identifiants` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : l'id ou l'uuid d'une ligne de B est refusé de même (l'unicité vaut dans tout PILIQI) ;
  `refus.base.structure` (« Cette opération n’a pas pu être enregistrée. Rien n’a été modifié. ») ne nomme ni la ligne
  ni sa société.

### `tests/Feature/Authorization/ReglesDeLaBase/IdentifiantTest` · `test_identifiants_identifiant_unique`

- **Lot** : L04.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `identifiants.identifiants_identifiant_unique`
  - `comptes-et-equipe.md` · Identifiant de connexion : chaque compte, propriétaire compris,
  - `CLAUDE.md` · Règles `unique`/`exists` : limitées à l'établissement ou à
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : le numéro d'un compte d'une autre société (unique dans
    tout le logiciel) ; le numéro d'un compte de la même société.
  - Cas permis : un numéro libre.
- **Geste** : `INSERT` ou `UPDATE` de `identifiants` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23505` (`unique_violation`), la contrainte
    `identifiants_identifiant_unique` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération
    n’a pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base
    inchangée (lignes de `identifiants` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
  - Les tests du geste qui la touchent : `tests/Feature/Authorization/IdentifiantDeConnexionConcurrenceTest` ·
    `test_deux_tirages_du_meme_identifiant` ; `tests/Feature/Authorization/IdentifiantDeConnexionConcurrenceTest` ·
    `test_deux_tirages_du_meme_identifiant`.
- **Variantes d'isolation** : Les cas du fournisseur de données qui mettent en jeu une autre société, un autre
  établissement ou un compte d'ailleurs sont ses variantes : le numéro d'un compte d'une autre société (unique dans
  tout le logiciel). Aucun refus ne nomme la ligne de l'autre société.

### `tests/Feature/Authorization/ReglesDeLaBase/IdentifiantTest` · `test_identifiants_user_id_unique`

- **Lot** : L04.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `identifiants.identifiants_user_id_unique`
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : un second identifiant pour le même compte.
  - Cas permis : le premier identifiant d'un compte.
- **Geste** : `INSERT` ou `UPDATE` de `identifiants` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23505` (`unique_violation`), la contrainte
    `identifiants_user_id_unique` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a
    pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base
    inchangée (lignes de `identifiants` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : sans objet : la règle ne lit que la ligne écrite et sa propre société.

### `tests/Feature/Authorization/ReglesDeLaBase/IdentifiantTest` · `test_identifiants_societe_id_jeton_de_creation_unique`

- **Lot** : L04.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `identifiants.identifiants_societe_id_jeton_de_creation_unique`
  - `comptes-et-equipe.md` · Une demande de création répétée après une réponse
  - `paiements-et-avoirs.md` · Une demande répétée après une réponse perdue renvoie
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : le jeton de création d'un autre identifiant de la
    société.
  - Cas permis : le même jeton dans une autre société ; deux identifiants sans jeton (NULL distincts).
- **Geste** : `INSERT` ou `UPDATE` de `identifiants` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23505` (`unique_violation`), la contrainte
    `identifiants_societe_id_jeton_de_creation_unique` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` («
    Cette opération n’a pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE
    à l'écran ; base inchangée (lignes de `identifiants` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
  - Le geste refuse avant la base avec `refus.jeton.autre_demande` (« Cette demande a déjà été envoyée avec un autre
    contenu. Rechargez la page. ») : `tests/Feature/Tenancy/DemandesRepeteesTest` ·
    `test_meme_jeton_autre_contenu_refuse` ; `tests/Feature/Authorization/CreerUnCompteConcurrenceTest` ·
    `test_demande_repetee_ne_cree_qu_un_compte` ; `tests/Feature/Authorization/CreerUnCompteConcurrenceTest` ·
    `test_demande_repetee_ne_cree_qu_un_compte`.
- **Variantes d'isolation** : Les cas du fournisseur de données qui mettent en jeu une autre société, un autre
  établissement ou un compte d'ailleurs sont ses variantes : le même jeton dans une autre société. Aucun refus ne
  nomme la ligne de l'autre société.

### `tests/Feature/Authorization/ReglesDeLaBase/IdentifiantTest` · `test_identifiants_societe_id_foreign`

- **Lot** : L04.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `identifiants.identifiants_societe_id_foreign`
  - `CLAUDE.md` · Clés : en base, toute référence d'une table
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : une société qui n'existe pas.
  - Cas permis : la société du compte.
- **Geste** : `INSERT` ou `UPDATE` de `identifiants` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23503` (`foreign_key_violation`), la contrainte
    `identifiants_societe_id_foreign` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération
    n’a pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base
    inchangée (lignes de `identifiants` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : sans objet : la règle ne lit que la ligne écrite et sa propre société.

### `tests/Feature/Authorization/ReglesDeLaBase/IdentifiantTest` · `test_identifiants_societe_id_user_id_foreign`

- **Lot** : L04.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `identifiants.identifiants_societe_id_user_id_foreign`
  - `CLAUDE.md` · Clés : en base, toute référence d'une table
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : le compte d'une autre société ; un compte qui n'existe
    pas.
  - Cas permis : un compte de la société.
- **Geste** : `INSERT` ou `UPDATE` de `identifiants` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23503` (`foreign_key_violation`), la contrainte
    `identifiants_societe_id_user_id_foreign` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette
    opération n’a pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à
    l'écran ; base inchangée (lignes de `identifiants` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : Les cas du fournisseur de données qui mettent en jeu une autre société, un autre
  établissement ou un compte d'ailleurs sont ses variantes : le compte d'une autre société. Aucun refus ne nomme la
  ligne de l'autre société.

## Clés vers une table de la société

### `tests/Feature/Tenancy/ClesDeLaSocieteTest` · `test_identifiants_societe_id_user_id_foreign`

- **Lot** : L04.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `identifiants.identifiants_societe_id_user_id_foreign`
  - `CLAUDE.md` · Clés : en base, toute référence d'une table
  - `CLAUDE.md` · Chaque société est strictement isolée des autres, et
  - `comptes-et-equipe.md` · Comptes et équipe : un compte appartient pour
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; pour chaque cas, une
    ligne valide de `identifiants` (sa fabrique), qui ne diffère que par la colonne éprouvée.
  - Cas : le compte d'une autre société ; un compte qui n'existe pas ; un compte de la société.
- **Geste** : écrire chaque cas par une requête SQL directe, hors des actions et des scopes : la colonne éprouvée de
  `identifiants` vise une ligne de `users` de A, puis la même ligne de B (et, vers un établissement, celle de A2 pour
  une ligne de A1).
- **Résultat attendu** :
  - La ligne d'une autre société (et, vers un établissement, d'un autre établissement de la même société quand la clé
    porte `etablissement_id`) : `QueryException`, SQLSTATE `23503`, la contrainte
    `identifiants_societe_id_user_id_foreign` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette
    opération n’a pas pu être enregistrée. Rien n’a été modifié. ») ; base inchangée.
  - La ligne de sa propre société : écrite.
- **Variantes d'isolation** : Ce test est lui-même la variante d'isolation de la clé : société B contre société A.

## Règles de la base

### `tests/Feature/Authorization/ReglesDeLaBase/IdentifiantTest` · `test_identifiants_societe_id_etablissement_id_foreign`

- **Lot** : L04.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `identifiants.identifiants_societe_id_etablissement_id_foreign`
  - `CLAUDE.md` · Clés : en base, toute référence d'une table
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : l'établissement d'une autre société, à la création ;
    l'établissement d'une autre société, posé ensuite.
  - Cas permis : un établissement de la société ; aucun établissement.
- **Geste** : `INSERT` ou `UPDATE` de `identifiants` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23503` (`foreign_key_violation`), la contrainte
    `identifiants_societe_id_etablissement_id_foreign` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` («
    Cette opération n’a pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE
    à l'écran ; base inchangée (lignes de `identifiants` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : Les cas du fournisseur de données qui mettent en jeu une autre société, un autre
  établissement ou un compte d'ailleurs sont ses variantes : l'établissement d'une autre société, à la création ;
  l'établissement d'une autre société, posé ensuite. Aucun refus ne nomme la ligne de l'autre société.

## Clés vers une table de la société

### `tests/Feature/Tenancy/ClesDeLaSocieteTest` · `test_identifiants_societe_id_etablissement_id_foreign`

- **Lot** : L04.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `identifiants.identifiants_societe_id_etablissement_id_foreign`
  - `CLAUDE.md` · Clés : en base, toute référence d'une table
  - `CLAUDE.md` · Chaque société est strictement isolée des autres, et
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; pour chaque cas, une
    ligne valide de `identifiants` (sa fabrique), qui ne diffère que par la colonne éprouvée.
  - Cas : l'établissement d'une autre société, à la création ; l'établissement d'une autre société, posé ensuite ; un
    établissement de la société ; aucun établissement.
- **Geste** : écrire chaque cas par une requête SQL directe, hors des actions et des scopes : la colonne éprouvée de
  `identifiants` vise une ligne de `etablissements` de A, puis la même ligne de B (et, vers un établissement, celle de
  A2 pour une ligne de A1).
- **Résultat attendu** :
  - La ligne d'une autre société (et, vers un établissement, d'un autre établissement de la même société quand la clé
    porte `etablissement_id`) : `QueryException`, SQLSTATE `23503`, la contrainte
    `identifiants_societe_id_etablissement_id_foreign` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` («
    Cette opération n’a pas pu être enregistrée. Rien n’a été modifié. ») ; base inchangée.
  - La ligne de sa propre société : écrite.
- **Variantes d'isolation** : Ce test est lui-même la variante d'isolation de la clé : société B contre société A, A2
  contre A1.

## Règles de la base

### `tests/Feature/Authorization/ReglesDeLaBase/IdentifiantTest` · `test_identifiants_forme`

- **Lot** : L04.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `identifiants.identifiants_forme`
  - `comptes-et-equipe.md` · Identifiant de connexion : chaque compte, propriétaire compris,
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : huit chiffres commençant par zéro ; sept chiffres
    (complétés d'une espace) ; une lettre ; une espace devant.
  - Cas permis : le plus petit numéro ; le plus grand numéro.
- **Geste** : `INSERT` ou `UPDATE` de `identifiants` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23514` (`check_violation`), la contrainte `identifiants_forme`
    dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a pas pu être enregistrée. Rien
    n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base inchangée (lignes de
    `identifiants` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : sans objet : la contrainte ne lit que la ligne écrite ; elle vaut de même dans A et dans
  B.

### `tests/Feature/Authorization/ReglesDeLaBase/IdentifiantTest` · `test_garde_identifiants`

- **Lot** : L04.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `identifiants.garde_identifiants`
  - `comptes-et-equipe.md` · Il se lit dans le profil et ne
  - `comptes-et-equipe.md` · Identifiant de connexion : chaque compte, propriétaire compris,
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : la suppression d'un identifiant ; le numéro changé ; le
    compte changé ; le jeton de création posé après coup ; la date de création changée ; un établissement déjà posé
    changé ; un établissement déjà posé retiré.
  - Cas permis : la pose de l'établissement, de vide à un établissement ; l'établissement déjà posé réécrit tel quel ;
    la date de création réécrite à l'identique.
- **Geste** : `INSERT` ou `UPDATE` de `identifiants` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `P0001` (`raise_exception`), la règle `garde_identifiants` nommée
    comme contrainte de l'erreur (`RAISE … USING CONSTRAINT`, que `RefusDeLaBase` lit) ; `RefusDeLaBase` rend
    `refus.base.structure` (« Cette opération n’a pas pu être enregistrée. Rien n’a été modifié. »), sans nom de
    règle, de table ni de SQLSTATE à l'écran ; base inchangée (lignes de `identifiants` et des tables qu'écrit le cas
    comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : le même essai sur une ligne de B est refusé de même ; le refus ne dit rien de la ligne
  visée.

### `tests/Feature/Authorization/ReglesDeLaBase/IdentifiantTest` · `test_garde_identifiants_vidage`

- **Lot** : L04.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `identifiants.garde_identifiants_vidage`
  - `CLAUDE.md` · Une facture émise ne change plus jamais et
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : le vidage de la table.
  - Cas permis : une insertion n'est pas un vidage.
- **Geste** : lire `pg_trigger` pour `garde_identifiants_vidage` (déclencheur `BEFORE TRUNCATE`, `FOR EACH STATEMENT`,
  activé) ; puis `TRUNCATE identifiants CASCADE` par une requête SQL directe dans la transaction du test.
- **Résultat attendu** :
  - Le déclencheur existe, activé (`tgenabled = 'O'`), avant le vidage, au niveau de l'instruction.
  - `TRUNCATE identifiants CASCADE` : `QueryException`, SQLSTATE `P0001`, la règle `garde_identifiants_vidage` nommée
    comme contrainte de l'erreur ; sans `CASCADE`, PostgreSQL refuse d'abord par `0A000` quand une table cite
    `identifiants` : les deux refus laissent la table entière.
  - `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a pas pu être enregistrée. Rien n’a été modifié.
    »).
  - Base inchangée : lignes de la table et des tables qui la citent comptées avant et après.
- **Variantes d'isolation** : sans objet : un vidage porte sur toute la table, toutes sociétés confondues ; il est
  refusé pour toutes.

### `tests/Feature/Tenancy/ReglesDeLaBase/SiretEtablissementTest` · `test_sirets_etablissements_pkey`

- **Lot** : L11.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `sirets_etablissements.sirets_etablissements_pkey`
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : une réservation chargée avec l'id d'une autre.
  - Cas permis : une réservation chargée avec un id libre.
- **Geste** : `INSERT INTO sirets_etablissements` avec l'id donné (`OVERRIDING SYSTEM VALUE` pour une colonne
  identité), par une requête SQL directe (`DB::statement`), hors des actions et des scopes, sous le compte de
  l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23505` (`unique_violation`), la contrainte
    `sirets_etablissements_pkey` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a
    pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base
    inchangée (lignes de `sirets_etablissements` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : Les cas du fournisseur de données qui mettent en jeu une autre société, un autre
  établissement ou un compte d'ailleurs sont ses variantes : une réservation chargée avec l'id d'une autre. Aucun
  refus ne nomme la ligne de l'autre société.

### `tests/Feature/Tenancy/ReglesDeLaBase/SiretEtablissementTest` · `test_sirets_etablissements_siret_reserve`

- **Lot** : L11.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `sirets_etablissements.sirets_etablissements_siret_reserve`
  - `societe-et-etablissements.md` · Une société et un établissement ne se suppriment
  - `CLAUDE.md` · Règles `unique`/`exists` : limitées à l'établissement ou à
  - `isolation-et-lectures.md` · l'existence d'un code d'établissement d'une autre société qui
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : le SIRET réservé par une autre société (unique dans tout
    le logiciel) ; le SIRET réservé par un autre établissement de la société ; le SIRET seulement retiré, pas libéré.
  - Cas permis : le SIRET libéré par une autre société ; une réservation déjà libérée du même SIRET ; un SIRET libre.
- **Geste** : `INSERT` ou `UPDATE` de `sirets_etablissements` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23505` (`unique_violation`), la contrainte
    `sirets_etablissements_siret_reserve` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette
    opération n’a pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à
    l'écran ; base inchangée (lignes de `sirets_etablissements` et des tables qu'écrit le cas comptées avant et
    après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
  - Le geste refuse avant la base avec `refus.etablissements.siret_reserve` (« Ce SIRET reste réservé à l’historique
    de l’établissement « :etablissement » de la société. ») : `tests/Feature/Tenancy/CreerUnEtablissementTest` ·
    `test_siret_reserve_a_l_historique` ; `tests/Feature/Tenancy/CreerUnEtablissementTest` ·
    `test_siret_reserve_par_une_autre_societe_refuse_sans_rien_dire` ;
    `tests/Feature/Tenancy/CreerUnEtablissementConcurrenceTest` · `test_deux_creations_du_meme_siret` ;
    `tests/Feature/Tenancy/CreerUnEtablissementConcurrenceTest` · `test_deux_creations_du_meme_siret`.
- **Variantes d'isolation** : Les cas du fournisseur de données qui mettent en jeu une autre société, un autre
  établissement ou un compte d'ailleurs sont ses variantes : le SIRET réservé par une autre société (unique dans tout
  le logiciel) ; le SIRET réservé par un autre établissement de la société ; le SIRET libéré par une autre société.
  Aucun refus ne nomme la ligne de l'autre société.

### `tests/Feature/Tenancy/ReglesDeLaBase/SiretEtablissementTest` · `test_sirets_etablissements_un_actuel`

- **Lot** : L11.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `sirets_etablissements.sirets_etablissements_un_actuel`
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : un second SIRET actuel pour le même établissement.
  - Cas permis : un nouveau SIRET une fois l'ancien retiré ; un ancien SIRET déjà retiré du même établissement ; le
    SIRET actuel d'un autre établissement.
- **Geste** : `INSERT` ou `UPDATE` de `sirets_etablissements` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23505` (`unique_violation`), la contrainte
    `sirets_etablissements_un_actuel` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération
    n’a pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base
    inchangée (lignes de `sirets_etablissements` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : Les cas du fournisseur de données qui mettent en jeu une autre société, un autre
  établissement ou un compte d'ailleurs sont ses variantes : le SIRET actuel d'un autre établissement. Aucun refus ne
  nomme la ligne de l'autre société.

### `tests/Feature/Tenancy/ReglesDeLaBase/SiretEtablissementTest` · `test_sirets_etablissements_societe_id_foreign`

- **Lot** : L11.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `sirets_etablissements.sirets_etablissements_societe_id_foreign`
  - `CLAUDE.md` · Clés : en base, toute référence d'une table
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : une société qui n'existe pas.
  - Cas permis : la société de l'établissement.
- **Geste** : `INSERT` ou `UPDATE` de `sirets_etablissements` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23503` (`foreign_key_violation`), la contrainte
    `sirets_etablissements_societe_id_foreign` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette
    opération n’a pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à
    l'écran ; base inchangée (lignes de `sirets_etablissements` et des tables qu'écrit le cas comptées avant et
    après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : sans objet : la règle ne lit que la ligne écrite et sa propre société.

### `tests/Feature/Tenancy/ReglesDeLaBase/SiretEtablissementTest` · `test_sirets_etablissements_societe_id_etablissement_id_foreign`

- **Lot** : L11.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `sirets_etablissements.sirets_etablissements_societe_id_etablissement_id_foreign`
  - `CLAUDE.md` · Clés : en base, toute référence d'une table
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : l'établissement d'une autre société (C1, encore sans
    SIRET réservé) ; un établissement qui n'existe pas.
  - Cas permis : un établissement de la société.
- **Geste** : `INSERT` ou `UPDATE` de `sirets_etablissements` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23503` (`foreign_key_violation`), la contrainte
    `sirets_etablissements_societe_id_etablissement_id_foreign` dans l'erreur ; `RefusDeLaBase` rend
    `refus.base.structure` (« Cette opération n’a pas pu être enregistrée. Rien n’a été modifié. »), sans nom de
    règle, de table ni de SQLSTATE à l'écran ; base inchangée (lignes de `sirets_etablissements` et des tables
    qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : Les cas du fournisseur de données qui mettent en jeu une autre société, un autre
  établissement ou un compte d'ailleurs sont ses variantes : l'établissement d'une autre société (C1, encore sans
  SIRET réservé). Aucun refus ne nomme la ligne de l'autre société.

## Clés vers une table de la société

### `tests/Feature/Tenancy/ClesDeLaSocieteTest` · `test_sirets_etablissements_societe_id_etablissement_id_foreign`

- **Lot** : L11.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `sirets_etablissements.sirets_etablissements_societe_id_etablissement_id_foreign`
  - `CLAUDE.md` · Clés : en base, toute référence d'une table
  - `CLAUDE.md` · Chaque société est strictement isolée des autres, et
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; pour chaque cas, une
    ligne valide de `sirets_etablissements` (sa fabrique), qui ne diffère que par la colonne éprouvée.
  - Cas : l'établissement d'une autre société (C1, encore sans SIRET réservé) ; un établissement qui n'existe pas ; un
    établissement de la société.
- **Geste** : écrire chaque cas par une requête SQL directe, hors des actions et des scopes : la colonne éprouvée de
  `sirets_etablissements` vise une ligne de `etablissements` de A, puis la même ligne de B (et, vers un établissement,
  celle de A2 pour une ligne de A1).
- **Résultat attendu** :
  - La ligne d'une autre société (et, vers un établissement, d'un autre établissement de la même société quand la clé
    porte `etablissement_id`) : `QueryException`, SQLSTATE `23503`, la contrainte
    `sirets_etablissements_societe_id_etablissement_id_foreign` dans l'erreur ; `RefusDeLaBase` rend
    `refus.base.structure` (« Cette opération n’a pas pu être enregistrée. Rien n’a été modifié. ») ; base inchangée.
  - La ligne de sa propre société : écrite.
- **Variantes d'isolation** : Ce test est lui-même la variante d'isolation de la clé : société B contre société A, A2
  contre A1.

## Règles de la base

### `tests/Feature/Tenancy/ReglesDeLaBase/SiretEtablissementTest` · `test_sirets_etablissements_sans_suppression_delete`

- **Lot** : L11.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `sirets_etablissements.sirets_etablissements_sans_suppression_delete`
  - `societe-et-etablissements.md` · Une société et un établissement ne se suppriment
  - `CLAUDE.md` · Une facture émise ne change plus jamais et
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : la suppression d'une réservation ; la suppression d'une
    réservation libérée.
  - Cas permis : le retrait, qui garde la ligne.
- **Geste** : `DELETE FROM sirets_etablissements` d'une ligne de chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `P0001` (`raise_exception`), la règle
    `sirets_etablissements_sans_suppression_delete` nommée comme contrainte de l'erreur (`RAISE … USING CONSTRAINT`,
    que `RefusDeLaBase` lit) ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a pas pu être
    enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base inchangée
    (lignes de `sirets_etablissements` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : le même essai sur une ligne de B est refusé de même ; le refus ne dit rien de la ligne
  visée.

### `tests/Feature/Tenancy/ReglesDeLaBase/SiretEtablissementTest` · `test_sirets_etablissements_sans_suppression_truncate`

- **Lot** : L11.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `sirets_etablissements.sirets_etablissements_sans_suppression_truncate`
  - `societe-et-etablissements.md` · Une société et un établissement ne se suppriment
  - `CLAUDE.md` · Une facture émise ne change plus jamais et
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : le vidage de la table.
  - Cas permis : une insertion n'est pas un vidage.
- **Geste** : lire `pg_trigger` pour `sirets_etablissements_sans_suppression_truncate` (déclencheur `BEFORE TRUNCATE`,
  `FOR EACH STATEMENT`, activé) ; puis `TRUNCATE sirets_etablissements CASCADE` par une requête SQL directe dans la
  transaction du test.
- **Résultat attendu** :
  - Le déclencheur existe, activé (`tgenabled = 'O'`), avant le vidage, au niveau de l'instruction.
  - `TRUNCATE sirets_etablissements CASCADE` : `QueryException`, SQLSTATE `P0001`, la règle
    `sirets_etablissements_sans_suppression_truncate` nommée comme contrainte de l'erreur ; sans `CASCADE`, PostgreSQL
    refuse d'abord par `0A000` quand une table cite `sirets_etablissements` : les deux refus laissent la table
    entière.
  - `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a pas pu être enregistrée. Rien n’a été modifié.
    »).
  - Base inchangée : lignes de la table et des tables qui la citent comptées avant et après.
- **Variantes d'isolation** : sans objet : un vidage porte sur toute la table, toutes sociétés confondues ; il est
  refusé pour toutes.

### `tests/Feature/Tenancy/ReglesDeLaBase/PeriodeActiviteTest` · `test_periodes_activite_pkey`

- **Lot** : L11.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `periodes_activite.periodes_activite_pkey`
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : une période chargée avec l'id d'une autre.
  - Cas permis : une période chargée avec un id libre.
- **Geste** : `INSERT INTO periodes_activite` avec l'id donné (`OVERRIDING SYSTEM VALUE` pour une colonne identité),
  par une requête SQL directe (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23505` (`unique_violation`), la contrainte
    `periodes_activite_pkey` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a pas pu
    être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base inchangée
    (lignes de `periodes_activite` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : Les cas du fournisseur de données qui mettent en jeu une autre société, un autre
  établissement ou un compte d'ailleurs sont ses variantes : une période chargée avec l'id d'une autre. Aucun refus ne
  nomme la ligne de l'autre société.

### `tests/Feature/Tenancy/ReglesDeLaBase/PeriodeActiviteTest` · `test_periodes_activite_une_ouverte`

- **Lot** : L11.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `periodes_activite.periodes_activite_une_ouverte`
  - `societe-et-etablissements.md` · La société ferme elle-même un établissement et le
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : une seconde période ouverte dans le même établissement.
  - Cas permis : une période ouverte dans un autre établissement ; une période déjà fermée dans le même établissement
    ; une nouvelle période une fois la précédente fermée.
- **Geste** : `INSERT` ou `UPDATE` de `periodes_activite` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23505` (`unique_violation`), la contrainte
    `periodes_activite_une_ouverte` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a
    pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base
    inchangée (lignes de `periodes_activite` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
  - Le geste refuse avant la base avec `refus.etablissements.pas_ferme` (« Cet établissement n’est pas fermé. ») :
    `tests/Feature/Tenancy/RouvrirUnEtablissementTest` · `test_etablissement_ouvert_refuse`.
- **Variantes d'isolation** : Les cas du fournisseur de données qui mettent en jeu une autre société, un autre
  établissement ou un compte d'ailleurs sont ses variantes : une période ouverte dans un autre établissement. Aucun
  refus ne nomme la ligne de l'autre société.

### `tests/Feature/Tenancy/ReglesDeLaBase/PeriodeActiviteTest` · `test_periodes_activite_societe_id_etablissement_id_foreign`

- **Lot** : L11.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `periodes_activite.periodes_activite_societe_id_etablissement_id_foreign`
  - `CLAUDE.md` · Clés : en base, toute référence d'une table
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : l'établissement d'une autre société ; un établissement
    qui n'existe pas ; une société qui n'existe pas ; la société changée après coup.
  - Cas permis : un établissement de la société ; un établissement d'une autre société, avec sa société et son compte.
- **Geste** : `INSERT` ou `UPDATE` de `periodes_activite` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23503` (`foreign_key_violation`), la contrainte
    `periodes_activite_societe_id_etablissement_id_foreign` dans l'erreur ; `RefusDeLaBase` rend
    `refus.base.structure` (« Cette opération n’a pas pu être enregistrée. Rien n’a été modifié. »), sans nom de
    règle, de table ni de SQLSTATE à l'écran ; base inchangée (lignes de `periodes_activite` et des tables qu'écrit le
    cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : Les cas du fournisseur de données qui mettent en jeu une autre société, un autre
  établissement ou un compte d'ailleurs sont ses variantes : l'établissement d'une autre société ; un établissement
  d'une autre société, avec sa société et son compte. Aucun refus ne nomme la ligne de l'autre société.

## Clés vers une table de la société

### `tests/Feature/Tenancy/ClesDeLaSocieteTest` · `test_periodes_activite_societe_id_etablissement_id_foreign`

- **Lot** : L11.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `periodes_activite.periodes_activite_societe_id_etablissement_id_foreign`
  - `CLAUDE.md` · Clés : en base, toute référence d'une table
  - `CLAUDE.md` · Chaque société est strictement isolée des autres, et
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; pour chaque cas, une
    ligne valide de `periodes_activite` (sa fabrique), qui ne diffère que par la colonne éprouvée.
  - Cas : l'établissement d'une autre société ; un établissement qui n'existe pas ; une société qui n'existe pas ; la
    société changée après coup ; un établissement de la société ; un établissement d'une autre société, avec sa
    société et son compte.
- **Geste** : écrire chaque cas par une requête SQL directe, hors des actions et des scopes : la colonne éprouvée de
  `periodes_activite` vise une ligne de `etablissements` de A, puis la même ligne de B (et, vers un établissement,
  celle de A2 pour une ligne de A1).
- **Résultat attendu** :
  - La ligne d'une autre société (et, vers un établissement, d'un autre établissement de la même société quand la clé
    porte `etablissement_id`) : `QueryException`, SQLSTATE `23503`, la contrainte
    `periodes_activite_societe_id_etablissement_id_foreign` dans l'erreur ; `RefusDeLaBase` rend
    `refus.base.structure` (« Cette opération n’a pas pu être enregistrée. Rien n’a été modifié. ») ; base inchangée.
  - La ligne de sa propre société : écrite.
- **Variantes d'isolation** : Ce test est lui-même la variante d'isolation de la clé : société B contre société A, A2
  contre A1.

## Règles de la base

### `tests/Feature/Tenancy/ReglesDeLaBase/PeriodeActiviteTest` · `test_periodes_activite_societe_id_ouverte_par_foreign`

- **Lot** : L11.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `periodes_activite.periodes_activite_societe_id_ouverte_par_foreign`
  - `CLAUDE.md` · Clés : en base, toute référence d'une table
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : ouverte par le propriétaire d'une autre société ; ouverte
    par un membre d'un cabinet ; ouverte par un compte qui n'existe pas.
  - Cas permis : ouverte par le propriétaire ; ouverte sans compte (une ouverture automatique).
- **Geste** : `INSERT` ou `UPDATE` de `periodes_activite` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23503` (`foreign_key_violation`), la contrainte
    `periodes_activite_societe_id_ouverte_par_foreign` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` («
    Cette opération n’a pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE
    à l'écran ; base inchangée (lignes de `periodes_activite` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : Les cas du fournisseur de données qui mettent en jeu une autre société, un autre
  établissement ou un compte d'ailleurs sont ses variantes : ouverte par le propriétaire d'une autre société ; ouverte
  par un membre d'un cabinet. Aucun refus ne nomme la ligne de l'autre société.

## Clés vers une table de la société

### `tests/Feature/Tenancy/ClesDeLaSocieteTest` · `test_periodes_activite_societe_id_ouverte_par_foreign`

- **Lot** : L11.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `periodes_activite.periodes_activite_societe_id_ouverte_par_foreign`
  - `CLAUDE.md` · Clés : en base, toute référence d'une table
  - `CLAUDE.md` · Chaque société est strictement isolée des autres, et
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; pour chaque cas, une
    ligne valide de `periodes_activite` (sa fabrique), qui ne diffère que par la colonne éprouvée.
  - Cas : ouverte par le propriétaire d'une autre société ; ouverte par un membre d'un cabinet ; ouverte par un compte
    qui n'existe pas ; ouverte par le propriétaire ; ouverte sans compte (une ouverture automatique).
- **Geste** : écrire chaque cas par une requête SQL directe, hors des actions et des scopes : la colonne éprouvée de
  `periodes_activite` vise une ligne de `users` de A, puis la même ligne de B (et, vers un établissement, celle de A2
  pour une ligne de A1).
- **Résultat attendu** :
  - La ligne d'une autre société (et, vers un établissement, d'un autre établissement de la même société quand la clé
    porte `etablissement_id`) : `QueryException`, SQLSTATE `23503`, la contrainte
    `periodes_activite_societe_id_ouverte_par_foreign` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` («
    Cette opération n’a pas pu être enregistrée. Rien n’a été modifié. ») ; base inchangée.
  - La ligne de sa propre société : écrite.
- **Variantes d'isolation** : Ce test est lui-même la variante d'isolation de la clé : société B contre société A.

## Règles de la base

### `tests/Feature/Tenancy/ReglesDeLaBase/PeriodeActiviteTest` · `test_periodes_activite_societe_id_fermee_par_foreign`

- **Lot** : L11.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `periodes_activite.periodes_activite_societe_id_fermee_par_foreign`
  - `CLAUDE.md` · Clés : en base, toute référence d'une table
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : fermée par un compte qui n'existe pas ; fermée par le
    propriétaire d'une autre société.
  - Cas permis : fermée par le propriétaire.
- **Geste** : `INSERT` ou `UPDATE` de `periodes_activite` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23503` (`foreign_key_violation`), la contrainte
    `periodes_activite_societe_id_fermee_par_foreign` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` («
    Cette opération n’a pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE
    à l'écran ; base inchangée (lignes de `periodes_activite` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : Les cas du fournisseur de données qui mettent en jeu une autre société, un autre
  établissement ou un compte d'ailleurs sont ses variantes : fermée par le propriétaire d'une autre société. Aucun
  refus ne nomme la ligne de l'autre société.

## Clés vers une table de la société

### `tests/Feature/Tenancy/ClesDeLaSocieteTest` · `test_periodes_activite_societe_id_fermee_par_foreign`

- **Lot** : L11.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `periodes_activite.periodes_activite_societe_id_fermee_par_foreign`
  - `CLAUDE.md` · Clés : en base, toute référence d'une table
  - `CLAUDE.md` · Chaque société est strictement isolée des autres, et
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; pour chaque cas, une
    ligne valide de `periodes_activite` (sa fabrique), qui ne diffère que par la colonne éprouvée.
  - Cas : fermée par un compte qui n'existe pas ; fermée par le propriétaire d'une autre société ; fermée par le
    propriétaire.
- **Geste** : écrire chaque cas par une requête SQL directe, hors des actions et des scopes : la colonne éprouvée de
  `periodes_activite` vise une ligne de `users` de A, puis la même ligne de B (et, vers un établissement, celle de A2
  pour une ligne de A1).
- **Résultat attendu** :
  - La ligne d'une autre société (et, vers un établissement, d'un autre établissement de la même société quand la clé
    porte `etablissement_id`) : `QueryException`, SQLSTATE `23503`, la contrainte
    `periodes_activite_societe_id_fermee_par_foreign` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` («
    Cette opération n’a pas pu être enregistrée. Rien n’a été modifié. ») ; base inchangée.
  - La ligne de sa propre société : écrite.
- **Variantes d'isolation** : Ce test est lui-même la variante d'isolation de la clé : société B contre société A.

## Règles de la base

### `tests/Feature/Tenancy/ReglesDeLaBase/PeriodeActiviteTest` · `test_periodes_activite_sans_suppression_delete`

- **Lot** : L11.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `periodes_activite.periodes_activite_sans_suppression_delete`
  - `societe-et-etablissements.md` · Une société et un établissement ne se suppriment
  - `CLAUDE.md` · Une facture émise ne change plus jamais et
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : la suppression de la période ouverte ; la suppression
    d'une période fermée.
  - Cas permis : la fermeture, qui garde la ligne.
- **Geste** : `DELETE FROM periodes_activite` d'une ligne de chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `P0001` (`raise_exception`), la règle
    `periodes_activite_sans_suppression_delete` nommée comme contrainte de l'erreur (`RAISE … USING CONSTRAINT`, que
    `RefusDeLaBase` lit) ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a pas pu être enregistrée.
    Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base inchangée (lignes de
    `periodes_activite` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : le même essai sur une ligne de B est refusé de même ; le refus ne dit rien de la ligne
  visée.

### `tests/Feature/Tenancy/ReglesDeLaBase/PeriodeActiviteTest` · `test_periodes_activite_sans_suppression_truncate`

- **Lot** : L11.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `periodes_activite.periodes_activite_sans_suppression_truncate`
  - `societe-et-etablissements.md` · Une société et un établissement ne se suppriment
  - `CLAUDE.md` · Une facture émise ne change plus jamais et
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : le vidage de la table.
  - Cas permis : une insertion n'est pas un vidage.
- **Geste** : lire `pg_trigger` pour `periodes_activite_sans_suppression_truncate` (déclencheur `BEFORE TRUNCATE`,
  `FOR EACH STATEMENT`, activé) ; puis `TRUNCATE periodes_activite CASCADE` par une requête SQL directe dans la
  transaction du test.
- **Résultat attendu** :
  - Le déclencheur existe, activé (`tgenabled = 'O'`), avant le vidage, au niveau de l'instruction.
  - `TRUNCATE periodes_activite CASCADE` : `QueryException`, SQLSTATE `P0001`, la règle
    `periodes_activite_sans_suppression_truncate` nommée comme contrainte de l'erreur ; sans `CASCADE`, PostgreSQL
    refuse d'abord par `0A000` quand une table cite `periodes_activite` : les deux refus laissent la table entière.
  - `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a pas pu être enregistrée. Rien n’a été modifié.
    »).
  - Base inchangée : lignes de la table et des tables qui la citent comptées avant et après.
- **Variantes d'isolation** : sans objet : un vidage porte sur toute la table, toutes sociétés confondues ; il est
  refusé pour toutes.

### `tests/Feature/Authorization/ReglesDeLaBase/AffectationTest` · `test_affectations_pkey`

- **Lot** : L04.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `affectations.affectations_pkey`
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : une affectation chargée avec l'id d'une autre.
  - Cas permis : une affectation chargée avec un id libre.
- **Geste** : `INSERT INTO affectations` avec l'id donné (`OVERRIDING SYSTEM VALUE` pour une colonne identité), par
  une requête SQL directe (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23505` (`unique_violation`), la contrainte `affectations_pkey`
    dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a pas pu être enregistrée. Rien
    n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base inchangée (lignes de
    `affectations` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : Les cas du fournisseur de données qui mettent en jeu une autre société, un autre
  établissement ou un compte d'ailleurs sont ses variantes : une affectation chargée avec l'id d'une autre. Aucun
  refus ne nomme la ligne de l'autre société.

### `tests/Feature/Authorization/ReglesDeLaBase/AffectationTest` · `test_affectations_uuid_unique`

- **Lot** : L04.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `affectations.affectations_uuid_unique`
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : l'uuid d'une affectation d'une autre société ; le même
    uuid écrit en majuscules.
  - Cas permis : un uuid neuf ; l'uuid tiré par le moteur.
- **Geste** : `INSERT` ou `UPDATE` de `affectations` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23505` (`unique_violation`), la contrainte
    `affectations_uuid_unique` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a pas
    pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base
    inchangée (lignes de `affectations` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : Les cas du fournisseur de données qui mettent en jeu une autre société, un autre
  établissement ou un compte d'ailleurs sont ses variantes : l'uuid d'une affectation d'une autre société. Aucun refus
  ne nomme la ligne de l'autre société.

### `tests/Feature/Authorization/ReglesDeLaBase/AffectationTest` · `test_affectations_user_id_etablissement_id_unique`

- **Lot** : L04.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `affectations.affectations_user_id_etablissement_id_unique`
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : le même compte affecté deux fois au même établissement.
  - Cas permis : le même compte affecté à un autre établissement ; un autre compte affecté au même établissement.
- **Geste** : `INSERT` ou `UPDATE` de `affectations` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23505` (`unique_violation`), la contrainte
    `affectations_user_id_etablissement_id_unique` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` («
    Cette opération n’a pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE
    à l'écran ; base inchangée (lignes de `affectations` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
  - Les tests du geste qui la touchent : `tests/Feature/Authorization/PorteeDUnAdministrateurTest` ·
    `test_changement_de_portee_supprime_puis_insere`.
- **Variantes d'isolation** : Les cas du fournisseur de données qui mettent en jeu une autre société, un autre
  établissement ou un compte d'ailleurs sont ses variantes : le même compte affecté à un autre établissement ; un
  autre compte affecté au même établissement. Aucun refus ne nomme la ligne de l'autre société.

### `tests/Feature/Authorization/ReglesDeLaBase/AffectationTest` · `test_affectations_une_globale`

- **Lot** : L04.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `affectations.affectations_une_globale`
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : une seconde affectation à tous les établissements pour le
    même compte.
  - Cas permis : une affectation à tous les établissements pour un autre administrateur.
- **Geste** : `INSERT` ou `UPDATE` de `affectations` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23505` (`unique_violation`), la contrainte
    `affectations_une_globale` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a pas
    pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base
    inchangée (lignes de `affectations` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
  - Les tests du geste qui la touchent : `tests/Feature/Authorization/PorteeDUnAdministrateurTest` ·
    `test_tous_les_etablissements_en_une_affectation`.
- **Variantes d'isolation** : sans objet : la règle ne lit que la ligne écrite et sa propre société.

### `tests/Feature/Authorization/ReglesDeLaBase/AffectationTest` · `test_affectations_un_etablissement_par_membre`

- **Lot** : L04.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `affectations.affectations_un_etablissement_par_membre`
  - `comptes-et-equipe.md` · Compte de membre : un compte de responsable,
  - `comptes-et-equipe.md` · Une personne qui travaille dans plusieurs établissements de
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : un membre avec un rôle dans un second établissement
    (chargé sans déclencheurs : le déclencheur le refuse avant).
  - Cas permis : le premier rôle d'un membre ; une seconde affectation sans rôle pour un membre (chargée sans
    déclencheurs).
  - « Chargé sans déclencheurs » : le cas s'écrit après `ALTER TABLE … DISABLE TRIGGER <garde>` pour chaque garde
    nommée de `cahier/2` qui répondrait avant la règle éprouvée, dans la transaction du test (annulée à la fin), sous
    le compte propriétaire des tables, celui des migrations de la CI ; jamais `session_replication_role = replica`,
    qui suspendrait aussi les clés étrangères (déclencheurs internes de PostgreSQL).
- **Geste** : `INSERT` ou `UPDATE` de `affectations` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23505` (`unique_violation`), la contrainte
    `affectations_un_etablissement_par_membre` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette
    opération n’a pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à
    l'écran ; base inchangée (lignes de `affectations` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
  - Les tests du geste qui la touchent : `tests/Feature/Authorization/ModifierUnCompteTest` ·
    `test_membre_reste_dans_l_etablissement_de_son_identifiant`.
- **Variantes d'isolation** : sans objet : la règle ne lit que la ligne écrite et sa propre société.

### `tests/Feature/Authorization/ReglesDeLaBase/AffectationTest` · `test_affectations_societe_id_foreign`

- **Lot** : L04.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `affectations.affectations_societe_id_foreign`
  - `CLAUDE.md` · Clés : en base, toute référence d'une table
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : une société qui n'existe pas.
  - Cas permis : la société du compte.
- **Geste** : `INSERT` ou `UPDATE` de `affectations` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23503` (`foreign_key_violation`), la contrainte
    `affectations_societe_id_foreign` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération
    n’a pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base
    inchangée (lignes de `affectations` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : sans objet : la règle ne lit que la ligne écrite et sa propre société.

### `tests/Feature/Authorization/ReglesDeLaBase/AffectationTest` · `test_affectations_societe_id_nomme_par_foreign`

- **Lot** : L04.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `affectations.affectations_societe_id_nomme_par_foreign`
  - `CLAUDE.md` · Clés : en base, toute référence d'une table
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : nommé par le propriétaire d'une autre société ; nommé par
    un compte qui n'existe pas.
  - Cas permis : nommé par un administrateur de la société ; sans auteur de la nomination.
- **Geste** : `INSERT` ou `UPDATE` de `affectations` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23503` (`foreign_key_violation`), la contrainte
    `affectations_societe_id_nomme_par_foreign` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette
    opération n’a pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à
    l'écran ; base inchangée (lignes de `affectations` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : Les cas du fournisseur de données qui mettent en jeu une autre société, un autre
  établissement ou un compte d'ailleurs sont ses variantes : nommé par le propriétaire d'une autre société. Aucun
  refus ne nomme la ligne de l'autre société.

## Clés vers une table de la société

### `tests/Feature/Tenancy/ClesDeLaSocieteTest` · `test_affectations_societe_id_nomme_par_foreign`

- **Lot** : L04.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `affectations.affectations_societe_id_nomme_par_foreign`
  - `CLAUDE.md` · Clés : en base, toute référence d'une table
  - `CLAUDE.md` · Chaque société est strictement isolée des autres, et
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; pour chaque cas, une
    ligne valide de `affectations` (sa fabrique), qui ne diffère que par la colonne éprouvée.
  - Cas : nommé par le propriétaire d'une autre société ; nommé par un compte qui n'existe pas ; nommé par un
    administrateur de la société ; sans auteur de la nomination.
- **Geste** : écrire chaque cas par une requête SQL directe, hors des actions et des scopes : la colonne éprouvée de
  `affectations` vise une ligne de `users` de A, puis la même ligne de B (et, vers un établissement, celle de A2 pour
  une ligne de A1).
- **Résultat attendu** :
  - La ligne d'une autre société (et, vers un établissement, d'un autre établissement de la même société quand la clé
    porte `etablissement_id`) : `QueryException`, SQLSTATE `23503`, la contrainte
    `affectations_societe_id_nomme_par_foreign` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette
    opération n’a pas pu être enregistrée. Rien n’a été modifié. ») ; base inchangée.
  - La ligne de sa propre société : écrite.
- **Variantes d'isolation** : Ce test est lui-même la variante d'isolation de la clé : société B contre société A.

## Règles de la base

### `tests/Feature/Authorization/ReglesDeLaBase/AffectationTest` · `test_affectations_societe_id_user_id_foreign`

- **Lot** : L04.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `affectations.affectations_societe_id_user_id_foreign`
  - `CLAUDE.md` · Clés : en base, toute référence d'une table
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : le compte d'une autre société.
  - Cas permis : un compte de la société.
- **Geste** : `INSERT` ou `UPDATE` de `affectations` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23503` (`foreign_key_violation`), la contrainte
    `affectations_societe_id_user_id_foreign` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette
    opération n’a pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à
    l'écran ; base inchangée (lignes de `affectations` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : Les cas du fournisseur de données qui mettent en jeu une autre société, un autre
  établissement ou un compte d'ailleurs sont ses variantes : le compte d'une autre société. Aucun refus ne nomme la
  ligne de l'autre société.

## Clés vers une table de la société

### `tests/Feature/Tenancy/ClesDeLaSocieteTest` · `test_affectations_societe_id_user_id_foreign`

- **Lot** : L04.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `affectations.affectations_societe_id_user_id_foreign`
  - `CLAUDE.md` · Clés : en base, toute référence d'une table
  - `CLAUDE.md` · Chaque société est strictement isolée des autres, et
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; pour chaque cas, une
    ligne valide de `affectations` (sa fabrique), qui ne diffère que par la colonne éprouvée.
  - Cas : le compte d'une autre société ; un compte de la société.
- **Geste** : écrire chaque cas par une requête SQL directe, hors des actions et des scopes : la colonne éprouvée de
  `affectations` vise une ligne de `users` de A, puis la même ligne de B (et, vers un établissement, celle de A2 pour
  une ligne de A1).
- **Résultat attendu** :
  - La ligne d'une autre société (et, vers un établissement, d'un autre établissement de la même société quand la clé
    porte `etablissement_id`) : `QueryException`, SQLSTATE `23503`, la contrainte
    `affectations_societe_id_user_id_foreign` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette
    opération n’a pas pu être enregistrée. Rien n’a été modifié. ») ; base inchangée.
  - La ligne de sa propre société : écrite.
- **Variantes d'isolation** : Ce test est lui-même la variante d'isolation de la clé : société B contre société A.

## Règles de la base

### `tests/Feature/Authorization/ReglesDeLaBase/AffectationTest` · `test_affectations_societe_id_etablissement_id_foreign`

- **Lot** : L04.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `affectations.affectations_societe_id_etablissement_id_foreign`
  - `CLAUDE.md` · Clés : en base, toute référence d'une table
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : l'établissement d'une autre société ; une affectation
    chargée sans déclencheurs vers l'établissement d'une autre société (déplacer une affectation est refusé avant, par
    affectations_etablissement_jamais_change).
  - Cas permis : un établissement de la société ; tous les établissements.
  - « Chargé sans déclencheurs » : le cas s'écrit après `ALTER TABLE … DISABLE TRIGGER <garde>` pour chaque garde
    nommée de `cahier/2` qui répondrait avant la règle éprouvée, dans la transaction du test (annulée à la fin), sous
    le compte propriétaire des tables, celui des migrations de la CI ; jamais `session_replication_role = replica`,
    qui suspendrait aussi les clés étrangères (déclencheurs internes de PostgreSQL).
- **Geste** : `INSERT` ou `UPDATE` de `affectations` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23503` (`foreign_key_violation`), la contrainte
    `affectations_societe_id_etablissement_id_foreign` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` («
    Cette opération n’a pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE
    à l'écran ; base inchangée (lignes de `affectations` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : Les cas du fournisseur de données qui mettent en jeu une autre société, un autre
  établissement ou un compte d'ailleurs sont ses variantes : l'établissement d'une autre société ; une affectation
  chargée sans déclencheurs vers l'établissement d'une autre société (déplacer une affectation est refusé avant, par
  affectations_etablissement_jamais_change). Aucun refus ne nomme la ligne de l'autre société.

## Clés vers une table de la société

### `tests/Feature/Tenancy/ClesDeLaSocieteTest` · `test_affectations_societe_id_etablissement_id_foreign`

- **Lot** : L04.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `affectations.affectations_societe_id_etablissement_id_foreign`
  - `CLAUDE.md` · Clés : en base, toute référence d'une table
  - `CLAUDE.md` · Chaque société est strictement isolée des autres, et
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; pour chaque cas, une
    ligne valide de `affectations` (sa fabrique), qui ne diffère que par la colonne éprouvée.
  - Cas : l'établissement d'une autre société ; une affectation chargée sans déclencheurs vers l'établissement d'une
    autre société (déplacer une affectation est refusé avant, par affectations_etablissement_jamais_change) ; un
    établissement de la société ; tous les établissements.
- **Geste** : écrire chaque cas par une requête SQL directe, hors des actions et des scopes : la colonne éprouvée de
  `affectations` vise une ligne de `etablissements` de A, puis la même ligne de B (et, vers un établissement, celle de
  A2 pour une ligne de A1).
- **Résultat attendu** :
  - La ligne d'une autre société (et, vers un établissement, d'un autre établissement de la même société quand la clé
    porte `etablissement_id`) : `QueryException`, SQLSTATE `23503`, la contrainte
    `affectations_societe_id_etablissement_id_foreign` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` («
    Cette opération n’a pas pu être enregistrée. Rien n’a été modifié. ») ; base inchangée.
  - La ligne de sa propre société : écrite.
- **Variantes d'isolation** : Ce test est lui-même la variante d'isolation de la clé : société B contre société A, A2
  contre A1.

## Règles de la base

### `tests/Feature/Authorization/ReglesDeLaBase/AffectationTest` · `test_affectations_coherentes_avec_le_role`

- **Lot** : L04.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `affectations.affectations_coherentes_avec_le_role`
  - `comptes-et-equipe.md` · Le propriétaire coche toutes les autorisations, y compris
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : un rôle hors de la liste ; une affectation du
    propriétaire ; une affectation de l'expert-comptable ; une affectation sans rôle pour un membre ; un rôle pour un
    administrateur ; un rôle pour un membre du cabinet ; un membre du cabinet affecté à tous les établissements ; un
    membre affecté à tous les établissements ; un administrateur de tous les établissements affecté aussi à une
    sélection ; un administrateur d'une sélection affecté aussi à tous les établissements ; un responsable déplacé
    hors de l'établissement de son identifiant ; un membre dont l'identifiant n'a pas encore d'établissement ; un
    vendeur qui devient responsable avec client.view et produit.view ; un observateur qui devient responsable avec
    client.view ; un responsable avec les graphiques qui devient vendeur ; un responsable qui ajoute des charges et
    devient observateur ; un vendeur avec les notes de frais qui devient observateur.
  - Cas permis : un administrateur affecté à une sélection, sans rôle ; un membre du cabinet affecté sans rôle à un
    établissement du cabinet ; un vendeur dans l'établissement de son identifiant ; un responsable qui devient vendeur
    avec documents.telecharger seul ; un vendeur qui devient observateur avec client.view et produit.view ; un
    responsable avec ses trois cases ; un vendeur avec les notes de frais.
- **Geste** : `INSERT` ou `UPDATE` de `affectations` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `P0001` (`raise_exception`), la règle
    `affectations_coherentes_avec_le_role` nommée comme contrainte de l'erreur (`RAISE … USING CONSTRAINT`, que
    `RefusDeLaBase` lit) ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a pas pu être enregistrée.
    Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base inchangée (lignes de
    `affectations` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
  - Le geste refuse avant la base avec `refus.autorisations.jamais_au_vendeur` (« Les graphiques du tableau de bord et
    l’ajout de charges ne se cochent jamais à un vendeur ni à un observateur. ») ou
    `refus.autorisations.notes_de_frais_de_l_observateur` (« Un observateur ne dépose pas de notes de frais. ») ou
    `refus.comptes.etablissement_de_l_identifiant` (« Un compte reste dans l’établissement de son identifiant. ») ou
    `refus.autorisations.compte_sans_autorisations` (« Ce compte n’a pas d’autorisations à cocher. ») :
    `tests/Feature/Authorization/CocherLesAutorisationsTest` · `test_cases_jamais_au_vendeur_ni_a_l_observateur` ;
    `tests/Feature/Authorization/ModifierUnCompteTest` · `test_changement_de_role_retire_ce_qui_ne_va_plus`.
- **Variantes d'isolation** : Les cas du fournisseur de données qui mettent en jeu une autre société, un autre
  établissement ou un compte d'ailleurs sont ses variantes : un rôle pour un membre du cabinet ; un membre du cabinet
  affecté à tous les établissements ; un membre du cabinet affecté sans rôle à un établissement du cabinet. Aucun
  refus ne nomme la ligne de l'autre société.

### `tests/Feature/Authorization/ReglesDeLaBase/AffectationTest` · `test_affectations_etablissement_jamais_change`

- **Lot** : L04.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `affectations.affectations_etablissement_jamais_change`
  - `comptes-et-equipe.md` · Compte de membre : un compte de responsable,
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : une affectation déplacée dans un autre établissement de
    la société ; une affectation déplacée dans un établissement d'une autre société ; une affectation à une sélection
    passée à tous les établissements ; une affectation à tous les établissements passée à un seul.
  - Cas permis : le même établissement écrit de nouveau ; tous les établissements écrits de nouveau ; le rôle change,
    l'établissement reste.
- **Geste** : `INSERT` ou `UPDATE` de `affectations` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `P0001` (`raise_exception`), la règle
    `affectations_etablissement_jamais_change` nommée comme contrainte de l'erreur (`RAISE … USING CONSTRAINT`, que
    `RefusDeLaBase` lit) ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a pas pu être enregistrée.
    Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base inchangée (lignes de
    `affectations` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : Les cas du fournisseur de données qui mettent en jeu une autre société, un autre
  établissement ou un compte d'ailleurs sont ses variantes : une affectation déplacée dans un autre établissement de
  la société ; une affectation déplacée dans un établissement d'une autre société. Aucun refus ne nomme la ligne de
  l'autre société.

### `tests/Feature/Authorization/ReglesDeLaBase/AffectationTest` · `test_affectations_dans_un_etablissement_ouvert`

- **Lot** : L04.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `affectations.affectations_dans_un_etablissement_ouvert`
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : un vendeur ajouté dans un établissement fermé ; un
    vendeur ajouté dans un établissement suspendu ; un vendeur retiré d'un établissement fermé ; un vendeur qui
    devient observateur dans un établissement fermé ; un responsable qui devient vendeur dans un établissement
    suspendu ; l'affectation d'un vendeur passée à un autre membre dans un établissement fermé.
  - Cas permis : un vendeur ajouté dans un établissement ouvert ; un vendeur retiré d'un établissement ouvert ; une
    affectation sans rôle d'un administrateur ajoutée dans un établissement fermé ; une affectation sans rôle d'un
    administrateur retirée d'un établissement fermé ; l'affectation d'un vendeur d'un établissement fermé réécrite
    sans changer de rôle ni de compte.
- **Geste** : `INSERT` ou `UPDATE` de `affectations` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `P0001` (`raise_exception`), la règle
    `affectations_dans_un_etablissement_ouvert` nommée comme contrainte de l'erreur (`RAISE … USING CONSTRAINT`, que
    `RefusDeLaBase` lit) ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a pas pu être enregistrée.
    Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base inchangée (lignes de
    `affectations` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
  - Le geste refuse avant la base avec `refus.comptes.etablissement_ferme` (« Cet établissement est fermé : son équipe
    ne change plus. ») : `tests/Feature/Authorization/ModifierUnCompteTest` ·
    `test_equipe_d_un_etablissement_ferme_ne_change_plus`.
- **Variantes d'isolation** : sans objet : la règle ne lit que la ligne écrite et sa propre société.

### `tests/Feature/Authorization/ReglesDeLaBase/AffectationTest` · `test_affectations_portee_de_l_administrateur`

- **Lot** : L04.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `affectations.affectations_portee_de_l_administrateur`
  - `comptes-et-equipe.md` · Administrateurs : seul le propriétaire les crée et
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : la seule affectation d'un administrateur retirée ; la
    seule affectation d'un administrateur passée à un autre administrateur ; l'affectation à tous les établissements
    remplacée par une sélection pour un administrateur qui gère les paramètres de la société.
  - Cas permis : une sélection remplacée par une autre dans la même transaction ; une sélection remplacée par tous les
    établissements dans la même transaction ; une affectation d'administrateur retirée, une autre restant ;
    l'affectation à tous les établissements remplacée par une sélection pour un administrateur qui ne gère pas les
    paramètres ; l'affectation d'un membre retirée ; une affectation d'administrateur réécrite pour le même compte.
- **Geste** : `INSERT` ou `UPDATE` de `affectations` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application. La règle est un déclencheur
  différé (`CONSTRAINT TRIGGER … DEFERRABLE INITIALLY DEFERRED`) : `RefreshDatabase` ne valide jamais la transaction,
  donc chaque cas finit par `SET CONSTRAINTS affectations_portee_de_l_administrateur IMMEDIATE`, qui le fait répondre
  aussitôt ; un cas de plus, sous `DatabaseMigrations`, valide vraiment la transaction (`COMMIT`).
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `P0001` (`raise_exception`), la règle
    `affectations_portee_de_l_administrateur` nommée comme contrainte de l'erreur (`RAISE … USING CONSTRAINT`, que
    `RefusDeLaBase` lit) ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a pas pu être enregistrée.
    Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base inchangée (lignes de
    `affectations` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
  - `pg_trigger` : `tgdeferrable` et `tginitdeferred` vrais pour `affectations_portee_de_l_administrateur`. Le cas
    validé (`COMMIT`) est refusé à la validation, avec le même SQLSTATE et la même règle, et rien de la transaction ne
    reste ; un cas permis validé reste.
  - Le geste refuse avant la base avec `refus.administrateurs.portee_vide` (« Choisissez au moins un établissement. »)
    : `tests/Feature/Authorization/PorteeDUnAdministrateurTest` · `test_portee_sans_etablissement` ;
    `tests/Feature/Authorization/PorteeDUnAdministrateurTest` ·
    `test_sans_l_acces_a_tous_les_parametres_de_la_societe_partent`.
- **Variantes d'isolation** : sans objet : la règle ne lit que la ligne écrite et sa propre société.

### `tests/Feature/Authorization/ReglesDeLaBase/AutorisationAffectationTest` · `test_autorisations_affectations_pkey`

- **Lot** : L04.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `autorisations_affectations.autorisations_affectations_pkey`
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : la même case cochée deux fois.
  - Cas permis : une autre case pour la même affectation ; la même case pour une autre affectation.
- **Geste** : `INSERT INTO autorisations_affectations` avec l'id donné (`OVERRIDING SYSTEM VALUE` pour une colonne
  identité), par une requête SQL directe (`DB::statement`), hors des actions et des scopes, sous le compte de
  l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23505` (`unique_violation`), la contrainte
    `autorisations_affectations_pkey` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération
    n’a pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base
    inchangée (lignes de `autorisations_affectations` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
  - Les tests du geste qui la touchent : `tests/Feature/Authorization/CocherLesAutorisationsTest` ·
    `test_recocher_n_ajoute_que_ce_qui_manque`.
- **Variantes d'isolation** : sans objet : la règle ne lit que la ligne écrite et sa propre société.

### `tests/Feature/Authorization/ReglesDeLaBase/AutorisationAffectationTest` · `test_autorisations_affectations_affectation_id_foreign`

- **Lot** : L04.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `autorisations_affectations.autorisations_affectations_affectation_id_foreign`
  - `CLAUDE.md` · Clés : en base, toute référence d'une table
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : une affectation qui n'existe pas ; la suppression d'une
    affectation qui a encore des cases.
  - Cas permis : une affectation qui existe ; la suppression d'une affectation dont les cases sont parties avant.
- **Geste** : `INSERT` ou `UPDATE` de `autorisations_affectations` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23503` (`foreign_key_violation`), la contrainte
    `autorisations_affectations_affectation_id_foreign` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` («
    Cette opération n’a pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE
    à l'écran ; base inchangée (lignes de `autorisations_affectations` et des tables qu'écrit le cas comptées avant et
    après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : sans objet : la règle ne lit que la ligne écrite et sa propre société.

### `tests/Feature/Authorization/ReglesDeLaBase/AutorisationAffectationTest` · `test_autorisations_affectations_autorisation_foreign`

- **Lot** : L04.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `autorisations_affectations.autorisations_affectations_autorisation_foreign`
  - `CLAUDE.md` · Clés : en base, toute référence d'une table
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : une case absente du référentiel ; une case de société ;
    la suppression d'une case du référentiel encore cochée.
  - Cas permis : une case du référentiel ; la suppression d'une case du référentiel que personne n'a cochée.
- **Geste** : `INSERT` ou `UPDATE` de `autorisations_affectations` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23503` (`foreign_key_violation`), la contrainte
    `autorisations_affectations_autorisation_foreign` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` («
    Cette opération n’a pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE
    à l'écran ; base inchangée (lignes de `autorisations_affectations` et des tables qu'écrit le cas comptées avant et
    après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : sans objet : la règle ne lit que la ligne écrite et sa propre société.

### `tests/Feature/Authorization/ReglesDeLaBase/AutorisationAffectationTest` · `test_autorisations_affectations_sans_responsable`

- **Lot** : L04.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `autorisations_affectations.autorisations_affectations_sans_responsable`
  - `comptes-et-equipe.md` · Un responsable a tous les droits dans son
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : client.view sur l'affectation d'un responsable ; les
    graphiques sur l'affectation d'un vendeur ; l'ajout de charges sur l'affectation d'un observateur ; les notes de
    frais sur l'affectation d'un observateur.
  - Cas permis : les graphiques sur l'affectation d'un responsable ; l'ajout de charges sur l'affectation d'un
    responsable ; les notes de frais sur l'affectation d'un vendeur ; les graphiques sur l'affectation d'un
    administrateur ; une case pour un membre du cabinet.
- **Geste** : `INSERT` ou `UPDATE` de `autorisations_affectations` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `P0001` (`raise_exception`), la règle
    `autorisations_affectations_sans_responsable` nommée comme contrainte de l'erreur (`RAISE … USING CONSTRAINT`, que
    `RefusDeLaBase` lit) ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a pas pu être enregistrée.
    Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base inchangée (lignes de
    `autorisations_affectations` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
  - Le geste refuse avant la base avec `refus.autorisations.responsable_sans_case` (« Un responsable a toutes les
    autorisations de son établissement : seules celles du propriétaire se cochent pour lui. ») ou
    `refus.autorisations.jamais_au_vendeur` (« Les graphiques du tableau de bord et l’ajout de charges ne se cochent
    jamais à un vendeur ni à un observateur. ») ou `refus.autorisations.notes_de_frais_de_l_observateur` (« Un
    observateur ne dépose pas de notes de frais. ») : `tests/Feature/Authorization/CocherLesAutorisationsTest` ·
    `test_responsable_seulement_les_cases_du_proprietaire` ; `tests/Feature/Authorization/CocherLesAutorisationsTest`
    · `test_cases_jamais_au_vendeur_ni_a_l_observateur`.
- **Variantes d'isolation** : Les cas du fournisseur de données qui mettent en jeu une autre société, un autre
  établissement ou un compte d'ailleurs sont ses variantes : une case pour un membre du cabinet. Aucun refus ne nomme
  la ligne de l'autre société.

### `tests/Feature/Authorization/ReglesDeLaBase/AutorisationAffectationTest` · `test_autorisations_d_articles_seulement_avec_des_articles`

- **Lot** : L04.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `autorisations_affectations.autorisations_d_articles_seulement_avec_des_articles`
  - `societe-et-etablissements.md` · Les autorisations d'établissement se rangent en deux familles,
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : produit.view sur une affectation à un établissement sans
    « Revente d'articles » ; le livre de police dans un établissement sans « Objets d'occasion » ; produit.view pour
    tous les établissements d'une société dont aucun ne fait de la revente ; le livre de police pour tous les
    établissements d'une société sans objets d'occasion.
  - Cas permis : produit.create dans un établissement qui fait de la revente ; le livre de police dans un
    établissement qui a des objets d'occasion ; le livre de police pour tous les établissements d'une société dont un
    a des objets d'occasion ; produit.view pour tous les établissements d'une société dont un fait de la revente ; une
    case commune dans un établissement sans articles.
- **Geste** : `INSERT` ou `UPDATE` de `autorisations_affectations` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `P0001` (`raise_exception`), la règle
    `autorisations_d_articles_seulement_avec_des_articles` nommée comme contrainte de l'erreur (`RAISE … USING
    CONSTRAINT`, que `RefusDeLaBase` lit) ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a pas pu
    être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base inchangée
    (lignes de `autorisations_affectations` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
  - Le geste refuse avant la base avec `refus.autorisations.sans_objet_ici` (« Cette autorisation n’a pas de sens dans
    cet établissement, qui n’a pas coché l’activité qu’elle suppose. ») :
    `tests/Feature/Authorization/CocherLesAutorisationsTest` · `test_case_d_articles_sans_revente_d_articles`.
- **Variantes d'isolation** : sans objet : la règle ne lit que la ligne écrite et sa propre société.

### `tests/Feature/Authorization/ReglesDeLaBase/AutorisationSocieteTest` · `test_autorisations_societe_pkey`

- **Lot** : L04.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `autorisations_societe.autorisations_societe_pkey`
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : la même autorisation deux fois pour le même compte.
  - Cas permis : une autre autorisation pour le même compte ; la même autorisation pour un autre compte.
- **Geste** : `INSERT INTO autorisations_societe` avec l'id donné (`OVERRIDING SYSTEM VALUE` pour une colonne
  identité), par une requête SQL directe (`DB::statement`), hors des actions et des scopes, sous le compte de
  l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23505` (`unique_violation`), la contrainte
    `autorisations_societe_pkey` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a
    pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base
    inchangée (lignes de `autorisations_societe` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
  - Les tests du geste qui la touchent : `tests/Feature/Authorization/CocherLesAutorisationsTest` ·
    `test_autorisation_de_societe_jamais_en_double`.
- **Variantes d'isolation** : Les cas du fournisseur de données qui mettent en jeu une autre société, un autre
  établissement ou un compte d'ailleurs sont ses variantes : la même autorisation pour un autre compte. Aucun refus ne
  nomme la ligne de l'autre société.

### `tests/Feature/Authorization/ReglesDeLaBase/AutorisationSocieteTest` · `test_autorisations_societe_societe_id_foreign`

- **Lot** : L04.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `autorisations_societe.autorisations_societe_societe_id_foreign`
  - `CLAUDE.md` · Clés : en base, toute référence d'une table
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : une société qui n'existe pas.
  - Cas permis : la société du compte.
- **Geste** : `INSERT` ou `UPDATE` de `autorisations_societe` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23503` (`foreign_key_violation`), la contrainte
    `autorisations_societe_societe_id_foreign` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette
    opération n’a pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à
    l'écran ; base inchangée (lignes de `autorisations_societe` et des tables qu'écrit le cas comptées avant et
    après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : sans objet : la règle ne lit que la ligne écrite et sa propre société.

### `tests/Feature/Authorization/ReglesDeLaBase/AutorisationSocieteTest` · `test_autorisations_societe_societe_id_user_id_foreign`

- **Lot** : L04.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `autorisations_societe.autorisations_societe_societe_id_user_id_foreign`
  - `CLAUDE.md` · Clés : en base, toute référence d'une table
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : l'administrateur d'une autre société.
  - Cas permis : un administrateur de la société.
- **Geste** : `INSERT` ou `UPDATE` de `autorisations_societe` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23503` (`foreign_key_violation`), la contrainte
    `autorisations_societe_societe_id_user_id_foreign` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` («
    Cette opération n’a pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE
    à l'écran ; base inchangée (lignes de `autorisations_societe` et des tables qu'écrit le cas comptées avant et
    après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : Les cas du fournisseur de données qui mettent en jeu une autre société, un autre
  établissement ou un compte d'ailleurs sont ses variantes : l'administrateur d'une autre société. Aucun refus ne
  nomme la ligne de l'autre société.

## Clés vers une table de la société

### `tests/Feature/Tenancy/ClesDeLaSocieteTest` · `test_autorisations_societe_societe_id_user_id_foreign`

- **Lot** : L04.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `autorisations_societe.autorisations_societe_societe_id_user_id_foreign`
  - `CLAUDE.md` · Clés : en base, toute référence d'une table
  - `CLAUDE.md` · Chaque société est strictement isolée des autres, et
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; pour chaque cas, une
    ligne valide de `autorisations_societe` (sa fabrique), qui ne diffère que par la colonne éprouvée.
  - Cas : l'administrateur d'une autre société ; un administrateur de la société.
- **Geste** : écrire chaque cas par une requête SQL directe, hors des actions et des scopes : la colonne éprouvée de
  `autorisations_societe` vise une ligne de `users` de A, puis la même ligne de B (et, vers un établissement, celle de
  A2 pour une ligne de A1).
- **Résultat attendu** :
  - La ligne d'une autre société (et, vers un établissement, d'un autre établissement de la même société quand la clé
    porte `etablissement_id`) : `QueryException`, SQLSTATE `23503`, la contrainte
    `autorisations_societe_societe_id_user_id_foreign` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` («
    Cette opération n’a pas pu être enregistrée. Rien n’a été modifié. ») ; base inchangée.
  - La ligne de sa propre société : écrite.
- **Variantes d'isolation** : Ce test est lui-même la variante d'isolation de la clé : société B contre société A.

## Règles de la base

### `tests/Feature/Authorization/ReglesDeLaBase/AutorisationSocieteTest` · `test_autorisations_societe_autorisation_foreign`

- **Lot** : L04.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `autorisations_societe.autorisations_societe_autorisation_foreign`
  - `CLAUDE.md` · Clés : en base, toute référence d'une table
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : une autorisation absente du référentiel ; une
    autorisation d'établissement ; la suppression d'une autorisation du référentiel encore donnée.
  - Cas permis : une autorisation du référentiel ; la suppression d'une autorisation du référentiel que personne n'a.
- **Geste** : `INSERT` ou `UPDATE` de `autorisations_societe` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23503` (`foreign_key_violation`), la contrainte
    `autorisations_societe_autorisation_foreign` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette
    opération n’a pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à
    l'écran ; base inchangée (lignes de `autorisations_societe` et des tables qu'écrit le cas comptées avant et
    après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : sans objet : la règle ne lit que la ligne écrite et sa propre société.

### `tests/Feature/Authorization/ReglesDeLaBase/AutorisationSocieteTest` · `test_autorisations_societe_administrateur_seul`

- **Lot** : L04.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `autorisations_societe.autorisations_societe_administrateur_seul`
  - `comptes-et-equipe.md` · Administrateurs : seul le propriétaire les crée et
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : pour un membre ; pour le propriétaire ; pour
    l'expert-comptable ; pour un membre du cabinet ; pour un compte qui n'existe pas.
  - Cas permis : pour un administrateur affecté à une sélection ; pour un administrateur encore sans affectation,
    affecté plus loin dans la même transaction.
- **Geste** : `INSERT` ou `UPDATE` de `autorisations_societe` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `P0001` (`raise_exception`), la règle
    `autorisations_societe_administrateur_seul` nommée comme contrainte de l'erreur (`RAISE … USING CONSTRAINT`, que
    `RefusDeLaBase` lit) ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a pas pu être enregistrée.
    Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base inchangée (lignes de
    `autorisations_societe` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
  - Le geste refuse avant la base avec `refus.administrateurs.pas_un_administrateur` (« Ce compte n’est pas un
    administrateur. ») : `tests/Feature/Authorization/PorteeDUnAdministrateurTest` ·
    `test_compte_qui_n_est_pas_administrateur`.
- **Variantes d'isolation** : Les cas du fournisseur de données qui mettent en jeu une autre société, un autre
  établissement ou un compte d'ailleurs sont ses variantes : pour un membre du cabinet. Aucun refus ne nomme la ligne
  de l'autre société.

### `tests/Feature/Authorization/ReglesDeLaBase/AutorisationSocieteTest` · `test_autorisations_societe_parametres_avec_tous`

- **Lot** : L04.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `autorisations_societe.autorisations_societe_parametres_avec_tous`
  - `comptes-et-equipe.md` · Administrateurs : seul le propriétaire les crée et
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : pour un administrateur affecté à une sélection ; pour un
    administrateur encore sans affectation, même affecté à tous plus loin dans la transaction.
  - Cas permis : pour un administrateur affecté à tous les établissements ; pour un nouvel administrateur affecté à
    tous les établissements plus tôt dans la transaction ; une autre autorisation pour un administrateur d'une
    sélection.
- **Geste** : `INSERT` ou `UPDATE` de `autorisations_societe` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `P0001` (`raise_exception`), la règle
    `autorisations_societe_parametres_avec_tous` nommée comme contrainte de l'erreur (`RAISE … USING CONSTRAINT`, que
    `RefusDeLaBase` lit) ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a pas pu être enregistrée.
    Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base inchangée (lignes de
    `autorisations_societe` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
  - Le geste refuse avant la base avec `refus.administrateurs.parametres_avec_tous` (« Seul un administrateur de tous
    les établissements peut gérer les paramètres de la société. ») :
    `tests/Feature/Authorization/CreerUnAdministrateurTest` ·
    `test_parametres_de_la_societe_seulement_avec_l_acces_a_tous`.
- **Variantes d'isolation** : sans objet : la règle ne lit que la ligne écrite et sa propre société.

### `tests/Feature/Authorization/ReglesDeLaBase/ReferentielAutorisationsEtablissementTest` · `test_referentiel_autorisations_etablissement_pkey`

- **Lot** : L04.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `referentiel_autorisations_etablissement.referentiel_autorisations_etablissement_pkey`
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : une clé déjà au référentiel.
  - Cas permis : une clé nouvelle ; une clé qui ne diffère que par la casse.
- **Geste** : `INSERT INTO referentiel_autorisations_etablissement` avec l'id donné (`OVERRIDING SYSTEM VALUE` pour
  une colonne identité), par une requête SQL directe (`DB::statement`), hors des actions et des scopes, sous le compte
  de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23505` (`unique_violation`), la contrainte
    `referentiel_autorisations_etablissement_pkey` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` («
    Cette opération n’a pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE
    à l'écran ; base inchangée (lignes de `referentiel_autorisations_etablissement` et des tables qu'écrit le cas
    comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : sans objet : la règle ne lit que la ligne écrite et sa propre société.

### `tests/Feature/Authorization/ReglesDeLaBase/ReferentielAutorisationsEtablissementTest` · `test_referentiel_autorisations_etablissement_famille_connue`

- **Lot** : L04.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `referentiel_autorisations_etablissement.referentiel_autorisations_etablissement_famille_connue`
  - `societe-et-etablissements.md` · Les autorisations d'établissement se rangent en deux familles,
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : une famille inconnue ; une famille en majuscules ; une
    famille vide.
  - Cas permis : la famille articles ; la famille commune.
- **Geste** : `INSERT` ou `UPDATE` de `referentiel_autorisations_etablissement` qui écrit chaque cas, par une requête
  SQL directe (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23514` (`check_violation`), la contrainte
    `referentiel_autorisations_etablissement_famille_connue` dans l'erreur ; `RefusDeLaBase` rend
    `refus.base.structure` (« Cette opération n’a pas pu être enregistrée. Rien n’a été modifié. »), sans nom de
    règle, de table ni de SQLSTATE à l'écran ; base inchangée (lignes de `referentiel_autorisations_etablissement` et
    des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : sans objet : la contrainte ne lit que la ligne écrite ; elle vaut de même dans A et dans
  B.

### `tests/Feature/Authorization/ReglesDeLaBase/ReferentielAutorisationsSocieteTest` · `test_referentiel_autorisations_societe_pkey`

- **Lot** : L04.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `referentiel_autorisations_societe.referentiel_autorisations_societe_pkey`
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : une clé déjà au référentiel.
  - Cas permis : une clé nouvelle ; une clé de l'autre référentiel.
- **Geste** : `INSERT INTO referentiel_autorisations_societe` avec l'id donné (`OVERRIDING SYSTEM VALUE` pour une
  colonne identité), par une requête SQL directe (`DB::statement`), hors des actions et des scopes, sous le compte de
  l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23505` (`unique_violation`), la contrainte
    `referentiel_autorisations_societe_pkey` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette
    opération n’a pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à
    l'écran ; base inchangée (lignes de `referentiel_autorisations_societe` et des tables qu'écrit le cas comptées
    avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : sans objet : la règle ne lit que la ligne écrite et sa propre société.

### `tests/Feature/Facturation/ReglesDeLaBase/SequenceDocumentTest` · `test_sequences_documents_pkey`

- **Lot** : L21 (lot de la table dans `cahier/5` et `cahier/6`) ; la table sert dès le module 1 (la numérotation du
  moteur de la maquette s'en sert) : sa création est avancée au socle (décision du coordinateur du 08/12/2026), que
  `cahier/5` reporte en fin de module 1 ; ce lot suit alors le lot de création qu'il donne.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `sequences_documents.sequences_documents_pkey`
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : une séquence chargée avec l'id d'une autre.
  - Cas permis : une séquence chargée avec un id libre.
- **Geste** : `INSERT INTO sequences_documents` avec l'id donné (`OVERRIDING SYSTEM VALUE` pour une colonne identité),
  par une requête SQL directe (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23505` (`unique_violation`), la contrainte
    `sequences_documents_pkey` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a pas
    pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base
    inchangée (lignes de `sequences_documents` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : Les cas du fournisseur de données qui mettent en jeu une autre société, un autre
  établissement ou un compte d'ailleurs sont ses variantes : une séquence chargée avec l'id d'une autre. Aucun refus
  ne nomme la ligne de l'autre société.

### `tests/Feature/Facturation/ReglesDeLaBase/SequenceDocumentTest` · `test_sequences_documents_unique`

- **Lot** : L21 (lot de la table dans `cahier/5` et `cahier/6`) ; la table sert dès le module 1 (la numérotation du
  moteur de la maquette s'en sert) : sa création est avancée au socle (décision du coordinateur du 08/12/2026), que
  `cahier/5` reporte en fin de module 1 ; ce lot suit alors le lot de création qu'il donne.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `sequences_documents.sequences_documents_unique`
  - `societe-et-etablissements.md` · Il a un code court, unique dans la
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : la même séquence dans le même établissement ; une
    séquence sans période déjà ouverte (période vide par défaut) ; une séquence sans période déjà ouverte (période
    vide écrite).
  - Cas permis : le même type pour une autre période ; le même type et la même période dans un autre établissement de
    la société ; le même type et la même période dans un établissement d'une autre société ; un autre type pour la
    même période.
- **Geste** : `INSERT` ou `UPDATE` de `sequences_documents` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23505` (`unique_violation`), la contrainte
    `sequences_documents_unique` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a
    pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base
    inchangée (lignes de `sequences_documents` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
  - Les tests du geste qui la touchent : `tests/Feature/Facturation/NumerotationConcurrenceTest` ·
    `test_deux_documents_en_meme_temps_prennent_deux_numeros` ;
    `tests/Feature/Facturation/NumerotationConcurrenceTest` ·
    `test_deux_documents_en_meme_temps_prennent_deux_numeros`.
- **Variantes d'isolation** : Les cas du fournisseur de données qui mettent en jeu une autre société, un autre
  établissement ou un compte d'ailleurs sont ses variantes : le même type et la même période dans un autre
  établissement de la société ; le même type et la même période dans un établissement d'une autre société. Aucun refus
  ne nomme la ligne de l'autre société.

### `tests/Feature/Facturation/ReglesDeLaBase/SequenceDocumentTest` · `test_sequences_documents_etablissement_id_foreign`

- **Lot** : L21 (lot de la table dans `cahier/5` et `cahier/6`) ; la table sert dès le module 1 (la numérotation du
  moteur de la maquette s'en sert) : sa création est avancée au socle (décision du coordinateur du 08/12/2026), que
  `cahier/5` reporte en fin de module 1 ; ce lot suit alors le lot de création qu'il donne.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `sequences_documents.sequences_documents_etablissement_id_foreign`
  - `CLAUDE.md` · Clés : en base, toute référence d'une table
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : un établissement qui n'existe pas.
  - Cas permis : un établissement qui existe.
- **Geste** : `INSERT` ou `UPDATE` de `sequences_documents` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23503` (`foreign_key_violation`), la contrainte
    `sequences_documents_etablissement_id_foreign` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` («
    Cette opération n’a pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE
    à l'écran ; base inchangée (lignes de `sequences_documents` et des tables qu'écrit le cas comptées avant et
    après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : sans objet : la règle ne lit que la ligne écrite et sa propre société.

### `tests/Feature/Audit/ReglesDeLaBase/EntreeAuditTest` · `test_journal_audit_pkey`

- **Lot** : L05.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `journal_audit.journal_audit_pkey`
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : une entrée chargée avec l'id d'une autre.
  - Cas permis : une entrée chargée avec un id libre.
- **Geste** : `INSERT INTO journal_audit` avec l'id donné (`OVERRIDING SYSTEM VALUE` pour une colonne identité), par
  une requête SQL directe (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23505` (`unique_violation`), la contrainte `journal_audit_pkey`
    dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a pas pu être enregistrée. Rien
    n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base inchangée (lignes de
    `journal_audit` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : Les cas du fournisseur de données qui mettent en jeu une autre société, un autre
  établissement ou un compte d'ailleurs sont ses variantes : une entrée chargée avec l'id d'une autre. Aucun refus ne
  nomme la ligne de l'autre société.

### `tests/Feature/Audit/ReglesDeLaBase/EntreeAuditTest` · `test_journal_audit_uuid_unique`

- **Lot** : L05.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `journal_audit.journal_audit_uuid_unique`
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : l'uuid d'une entrée d'une autre société ; le même uuid
    écrit en majuscules.
  - Cas permis : un uuid neuf ; l'uuid tiré par le moteur.
- **Geste** : `INSERT` ou `UPDATE` de `journal_audit` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23505` (`unique_violation`), la contrainte
    `journal_audit_uuid_unique` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a pas
    pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base
    inchangée (lignes de `journal_audit` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : Les cas du fournisseur de données qui mettent en jeu une autre société, un autre
  établissement ou un compte d'ailleurs sont ses variantes : l'uuid d'une entrée d'une autre société. Aucun refus ne
  nomme la ligne de l'autre société.

### `tests/Feature/Audit/ReglesDeLaBase/EntreeAuditTest` · `test_journal_audit_societe_id_id_unique`

- **Lot** : L05.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `journal_audit.journal_audit_societe_id_id_unique`
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas permis : une nouvelle entrée.
- **Geste** : lire `pg_constraint` pour `journal_audit_societe_id_id_unique` ; puis insérer par une requête SQL
  directe une ligne de `journal_audit` qui reprend l'id d'une ligne existante avec la même société.
- **Résultat attendu** :
  - `journal_audit_societe_id_id_unique` existe : `contype = 'u'`, colonnes (`societe_id`, `id`) dans cet ordre, visée
    par les clés composées des tables qui citent `journal_audit` dans leur société (`confrelid`, `confkey`).
  - Le doublon est refusé par la clé primaire `journal_audit_pkey` (SQLSTATE `23505`) avant elle : aucun cas ne
    l'atteint seule (la maquette la marque « sans refus ») ; elle existe pour que les clés composées (`societe_id`, …)
    aient leur unicité.
  - Base inchangée (lignes de la table comptées avant et après).
- **Variantes d'isolation** : sans objet : aucune ligne ne peut être doublée ; les clés composées qui la visent sont
  éprouvées par `tests/Feature/Tenancy/ClesDeLaSocieteTest`.

### `tests/Feature/Audit/ReglesDeLaBase/EntreeAuditTest` · `test_journal_audit_sequence_etablissement`

- **Lot** : L05.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `journal_audit.journal_audit_sequence_etablissement`
  - `emails-audit-fichiers.md` · Il est en ajout seul, chaîné par établissement
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : le même numéro dans la même catégorie du même
    établissement.
  - Cas permis : le numéro suivant ; le même numéro dans un autre établissement ; le même numéro dans une autre
    catégorie.
- **Geste** : `INSERT` ou `UPDATE` de `journal_audit` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23505` (`unique_violation`), la contrainte
    `journal_audit_sequence_etablissement` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette
    opération n’a pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à
    l'écran ; base inchangée (lignes de `journal_audit` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
  - Les tests du geste qui la touchent : `tests/Feature/Audit/InscrireAuJournalConcurrenceTest` ·
    `test_deux_inscriptions_dans_la_meme_chaine` ; `tests/Feature/Audit/InscrireAuJournalConcurrenceTest` ·
    `test_deux_inscriptions_dans_la_meme_chaine`.
- **Variantes d'isolation** : Les cas du fournisseur de données qui mettent en jeu une autre société, un autre
  établissement ou un compte d'ailleurs sont ses variantes : le même numéro dans un autre établissement. Aucun refus
  ne nomme la ligne de l'autre société.

### `tests/Feature/Audit/ReglesDeLaBase/EntreeAuditTest` · `test_journal_audit_sequence_societe`

- **Lot** : L05.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `journal_audit.journal_audit_sequence_societe`
  - `emails-audit-fichiers.md` · Il est en ajout seul, chaîné par établissement
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : le même numéro dans la même catégorie de la société.
  - Cas permis : le numéro suivant ; le même numéro dans une autre société ; le même numéro dans un établissement de
    la société ; le même numéro dans une autre catégorie.
- **Geste** : `INSERT` ou `UPDATE` de `journal_audit` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23505` (`unique_violation`), la contrainte
    `journal_audit_sequence_societe` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération
    n’a pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base
    inchangée (lignes de `journal_audit` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
  - Les tests du geste qui la touchent : `tests/Feature/Audit/InscrireAuJournalConcurrenceTest` ·
    `test_deux_inscriptions_dans_la_meme_chaine` ; `tests/Feature/Audit/InscrireAuJournalConcurrenceTest` ·
    `test_deux_inscriptions_dans_la_meme_chaine`.
- **Variantes d'isolation** : Les cas du fournisseur de données qui mettent en jeu une autre société, un autre
  établissement ou un compte d'ailleurs sont ses variantes : le même numéro dans une autre société. Aucun refus ne
  nomme la ligne de l'autre société.

### `tests/Feature/Audit/ReglesDeLaBase/EntreeAuditTest` · `test_journal_audit_societe_id_foreign`

- **Lot** : L05.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `journal_audit.journal_audit_societe_id_foreign`
  - `CLAUDE.md` · Clés : en base, toute référence d'une table
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : une société qui n'existe pas.
  - Cas permis : une société qui existe.
- **Geste** : `INSERT` ou `UPDATE` de `journal_audit` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23503` (`foreign_key_violation`), la contrainte
    `journal_audit_societe_id_foreign` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération
    n’a pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base
    inchangée (lignes de `journal_audit` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : sans objet : la règle ne lit que la ligne écrite et sa propre société.

### `tests/Feature/Audit/ReglesDeLaBase/EntreeAuditTest` · `test_journal_audit_auteur_id_foreign`

- **Lot** : L05.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `journal_audit.journal_audit_auteur_id_foreign`
  - `CLAUDE.md` · Clés : en base, toute référence d'une table
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : un auteur qui n'existe pas.
  - Cas permis : un auteur de la société ; un auteur d'une autre société, chargé sans déclencheurs (la clé reste
    simple : un compte du cabinet lié à la société écrit dans son journal) ; sans auteur (l'éditeur ou le système).
  - « Chargé sans déclencheurs » : le cas s'écrit après `ALTER TABLE … DISABLE TRIGGER <garde>` pour chaque garde
    nommée de `cahier/2` qui répondrait avant la règle éprouvée, dans la transaction du test (annulée à la fin), sous
    le compte propriétaire des tables, celui des migrations de la CI ; jamais `session_replication_role = replica`,
    qui suspendrait aussi les clés étrangères (déclencheurs internes de PostgreSQL).
- **Geste** : `INSERT` ou `UPDATE` de `journal_audit` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23503` (`foreign_key_violation`), la contrainte
    `journal_audit_auteur_id_foreign` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération
    n’a pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base
    inchangée (lignes de `journal_audit` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : Les cas du fournisseur de données qui mettent en jeu une autre société, un autre
  établissement ou un compte d'ailleurs sont ses variantes : un auteur d'une autre société, chargé sans déclencheurs
  (la clé reste simple : un compte du cabinet lié à la société écrit dans son journal). Aucun refus ne nomme la ligne
  de l'autre société.

## Clés vers une table de la société

### `tests/Feature/Tenancy/ClesDeLaSocieteTest` · `test_journal_audit_auteur_id_foreign`

- **Lot** : L05.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `journal_audit.journal_audit_auteur_id_foreign`
  - `cahier/2` · `journal_audit.journal_audit_auteur_de_la_societe_ou_de_son_cabinet`
  - `CLAUDE.md` · Clés : en base, toute référence d'une table
  - `CLAUDE.md` · Chaque société est strictement isolée des autres, et
  - `isolation-et-lectures.md` · journal d'audit, vérifications, identifiants de connexion ;
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; pour chaque cas, une
    ligne valide de `journal_audit` (sa fabrique), qui ne diffère que par la colonne éprouvée.
  - Cas : un auteur qui n'existe pas ; un auteur de la société ; un auteur d'une autre société, chargé sans
    déclencheurs (la clé reste simple : un compte du cabinet lié à la société écrit dans son journal) ; sans auteur
    (l'éditeur ou le système).
  - Cette clé est l'une des quatorze clés simples vers `users` que `cahier/2` déclare (un compte du cabinet lié écrit
    au journal du client) : `ReglesDIsolation::CLES_SIMPLES_VERS_USERS` la nomme avec son déclencheur
    `journal_audit_auteur_de_la_societe_ou_de_son_cabinet` ; dès L46, le cabinet C lié à A, avec son compte CP.
- **Geste** : écrire chaque cas par une requête SQL directe, hors des actions et des scopes : la colonne éprouvée de
  `journal_audit` vise une ligne de `users` de A, puis la même ligne de B (et, vers un établissement, celle de A2 pour
  une ligne de A1).
- **Résultat attendu** :
  - Un auteur qui n'existe pas : SQLSTATE `23503`, la contrainte `journal_audit_auteur_id_foreign`.
  - Un compte de B pour une entrée de A : SQLSTATE `P0001`, la règle
    `journal_audit_auteur_de_la_societe_ou_de_son_cabinet` (la clé simple laisse passer, le déclencheur refuse) ; base
    inchangée.
  - Un compte de A : écrit. Dès L46, un compte CP du cabinet C lié à A : écrit ; un compte d'un cabinet qui n'est pas
    lié à A : refusé par le déclencheur.
  - Chargé sans sa garde (`ALTER TABLE journal_audit DISABLE TRIGGER …` dans la transaction du test), le compte de B
    passe la clé simple : la vérification de nuit le trouve (« Comptes cités »), voir
    `tests/Feature/Tenancy/VerifierIsolationTest` ·
    `test_compte_d_une_autre_societe_dans_une_cle_simple_declaree_trouve`.
- **Variantes d'isolation** : Ce test est lui-même la variante d'isolation de la clé : société B contre société A.

## Règles de la base

### `tests/Feature/Audit/ReglesDeLaBase/EntreeAuditTest` · `test_journal_audit_societe_id_etablissement_id_foreign`

- **Lot** : L05.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `journal_audit.journal_audit_societe_id_etablissement_id_foreign`
  - `CLAUDE.md` · Clés : en base, toute référence d'une table
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : l'établissement d'une autre société ; un établissement
    qui n'existe pas.
  - Cas permis : un établissement de la société.
- **Geste** : `INSERT` ou `UPDATE` de `journal_audit` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23503` (`foreign_key_violation`), la contrainte
    `journal_audit_societe_id_etablissement_id_foreign` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` («
    Cette opération n’a pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE
    à l'écran ; base inchangée (lignes de `journal_audit` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : Les cas du fournisseur de données qui mettent en jeu une autre société, un autre
  établissement ou un compte d'ailleurs sont ses variantes : l'établissement d'une autre société. Aucun refus ne nomme
  la ligne de l'autre société.

## Clés vers une table de la société

### `tests/Feature/Tenancy/ClesDeLaSocieteTest` · `test_journal_audit_societe_id_etablissement_id_foreign`

- **Lot** : L05.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `journal_audit.journal_audit_societe_id_etablissement_id_foreign`
  - `CLAUDE.md` · Clés : en base, toute référence d'une table
  - `CLAUDE.md` · Chaque société est strictement isolée des autres, et
  - `isolation-et-lectures.md` · journal d'audit, vérifications, identifiants de connexion ;
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; pour chaque cas, une
    ligne valide de `journal_audit` (sa fabrique), qui ne diffère que par la colonne éprouvée.
  - Cas : l'établissement d'une autre société ; un établissement qui n'existe pas ; un établissement de la société.
- **Geste** : écrire chaque cas par une requête SQL directe, hors des actions et des scopes : la colonne éprouvée de
  `journal_audit` vise une ligne de `etablissements` de A, puis la même ligne de B (et, vers un établissement, celle
  de A2 pour une ligne de A1).
- **Résultat attendu** :
  - La ligne d'une autre société (et, vers un établissement, d'un autre établissement de la même société quand la clé
    porte `etablissement_id`) : `QueryException`, SQLSTATE `23503`, la contrainte
    `journal_audit_societe_id_etablissement_id_foreign` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` («
    Cette opération n’a pas pu être enregistrée. Rien n’a été modifié. ») ; base inchangée.
  - La ligne de sa propre société : écrite.
- **Variantes d'isolation** : Ce test est lui-même la variante d'isolation de la clé : société B contre société A, A2
  contre A1.

## Règles de la base

### `tests/Feature/Audit/ReglesDeLaBase/EntreeAuditTest` · `test_journal_audit_effacement_apres_expiration_delete`

- **Lot** : L05.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `journal_audit.journal_audit_effacement_apres_expiration_delete`
  - `caisse-et-clotures.md` · les entrées d'audit de gestion des accès (après
  - `emails-audit-fichiers.md` · Il est en ajout seul, chaîné par établissement
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : une entrée sans date d'expiration ; une entrée qui expire
    une milliseconde après maintenant ; une entrée de vérification d'une société active ; une entrée de vérification
    d'une société résiliée, encore gardée une milliseconde ; une entrée d'une autre catégorie d'une société résiliée
    dont la vérification n'est plus gardée.
  - Cas permis : une entrée expirée ; une entrée qui expire à cet instant ; une entrée de vérification d'une société
    résiliée, gardée jusqu'à cet instant ; une entrée de vérification d'une société révoquée dont la vérification
    n'est plus gardée.
- **Geste** : `DELETE FROM journal_audit` d'une ligne de chaque cas, par une requête SQL directe (`DB::statement`),
  hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `P0001` (`raise_exception`), la règle
    `journal_audit_effacement_apres_expiration_delete` nommée comme contrainte de l'erreur (`RAISE … USING
    CONSTRAINT`, que `RefusDeLaBase` lit) ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a pas pu
    être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base inchangée
    (lignes de `journal_audit` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
  - Les tests du geste qui la touchent : `tests/Feature/Audit/EffacementDesEntreesTest` ·
    `test_effacement_a_l_expiration_pas_une_milliseconde_avant`.
- **Variantes d'isolation** : Les cas du fournisseur de données qui mettent en jeu une autre société, un autre
  établissement ou un compte d'ailleurs sont ses variantes : une entrée d'une autre catégorie d'une société résiliée
  dont la vérification n'est plus gardée. Aucun refus ne nomme la ligne de l'autre société.

### `tests/Feature/Audit/ReglesDeLaBase/EntreeAuditTest` · `test_journal_audit_effacement_apres_expiration_truncate`

- **Lot** : L05.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `journal_audit.journal_audit_effacement_apres_expiration_truncate`
  - `emails-audit-fichiers.md` · Il est en ajout seul, chaîné par établissement
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas permis : une insertion n'est pas un vidage.
- **Geste** : lire `pg_trigger` pour `journal_audit_effacement_apres_expiration_truncate` (déclencheur `BEFORE
  TRUNCATE`, `FOR EACH STATEMENT`, activé) ; puis `TRUNCATE journal_audit CASCADE` par une requête SQL directe dans la
  transaction du test.
- **Résultat attendu** :
  - Le déclencheur existe, activé (`tgenabled = 'O'`), avant le vidage, au niveau de l'instruction.
  - `TRUNCATE journal_audit CASCADE` : `QueryException`, SQLSTATE `P0001`, la règle
    `journal_audit_effacement_apres_expiration_truncate` nommée comme contrainte de l'erreur ; sans `CASCADE`,
    PostgreSQL refuse d'abord par `0A000` quand une table cite `journal_audit` : les deux refus laissent la table
    entière.
  - `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a pas pu être enregistrée. Rien n’a été modifié.
    »).
  - Base inchangée : lignes de la table et des tables qui la citent comptées avant et après.
- **Variantes d'isolation** : sans objet : un vidage porte sur toute la table, toutes sociétés confondues ; il est
  refusé pour toutes.

### `tests/Feature/Audit/ReglesDeLaBase/EntreeAuditTest` · `test_journal_audit_effacement_apres_expiration_update`

- **Lot** : L05.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `journal_audit.journal_audit_effacement_apres_expiration_update`
  - `emails-audit-fichiers.md` · Il est en ajout seul, chaîné par établissement
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : une entrée modifiée ; une entrée expirée modifiée.
  - Cas permis : une insertion n'est pas une modification.
- **Geste** : `UPDATE journal_audit` de chaque colonne de chaque cas, par une requête SQL directe (`DB::statement`),
  hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `P0001` (`raise_exception`), la règle
    `journal_audit_effacement_apres_expiration_update` nommée comme contrainte de l'erreur (`RAISE … USING
    CONSTRAINT`, que `RefusDeLaBase` lit) ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a pas pu
    être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base inchangée
    (lignes de `journal_audit` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : le même essai sur une ligne de B est refusé de même ; le refus ne dit rien de la ligne
  visée.

### `tests/Feature/Audit/ReglesDeLaBase/EntreeAuditTest` · `test_journal_audit_auteur_de_la_societe_ou_de_son_cabinet`

- **Lot** : L05.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `journal_audit.journal_audit_auteur_de_la_societe_ou_de_son_cabinet`
  - `CLAUDE.md` · Clés : en base, toute référence d'une table
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : un membre d'un cabinet qui ne suit pas la société ; le
    propriétaire d'une autre société ; un membre d'une autre société dans une entrée d'établissement.
  - Cas permis : un compte de la société ; l'expert-comptable déclaré de la société ; sans auteur (l'éditeur ou un
    traitement).
- **Geste** : `INSERT` ou `UPDATE` de `journal_audit` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `P0001` (`raise_exception`), la règle
    `journal_audit_auteur_de_la_societe_ou_de_son_cabinet` nommée comme contrainte de l'erreur (`RAISE … USING
    CONSTRAINT`, que `RefusDeLaBase` lit) ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a pas pu
    être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base inchangée
    (lignes de `journal_audit` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : Les cas du fournisseur de données qui mettent en jeu une autre société, un autre
  établissement ou un compte d'ailleurs sont ses variantes : un membre d'un cabinet qui ne suit pas la société ; le
  propriétaire d'une autre société ; un membre d'une autre société dans une entrée d'établissement. Aucun refus ne
  nomme la ligne de l'autre société.

### `tests/Feature/Audit/ReglesDeLaBase/TeteJournalAuditTest` · `test_tetes_journal_audit_pkey`

- **Lot** : L05.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `tetes_journal_audit.tetes_journal_audit_pkey`
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : une tête chargée avec l'id d'une autre.
  - Cas permis : une tête chargée avec un id libre.
- **Geste** : `INSERT INTO tetes_journal_audit` avec l'id donné (`OVERRIDING SYSTEM VALUE` pour une colonne identité),
  par une requête SQL directe (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23505` (`unique_violation`), la contrainte
    `tetes_journal_audit_pkey` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a pas
    pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base
    inchangée (lignes de `tetes_journal_audit` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : Les cas du fournisseur de données qui mettent en jeu une autre société, un autre
  établissement ou un compte d'ailleurs sont ses variantes : une tête chargée avec l'id d'une autre. Aucun refus ne
  nomme la ligne de l'autre société.

### `tests/Feature/Audit/ReglesDeLaBase/TeteJournalAuditTest` · `test_tetes_journal_audit_etablissement`

- **Lot** : L05.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `tetes_journal_audit.tetes_journal_audit_etablissement`
  - `emails-audit-fichiers.md` · Il est en ajout seul, chaîné par établissement
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : une seconde tête pour la même catégorie du même
    établissement.
  - Cas permis : la même catégorie dans un autre établissement ; une autre catégorie du même établissement.
- **Geste** : `INSERT` ou `UPDATE` de `tetes_journal_audit` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23505` (`unique_violation`), la contrainte
    `tetes_journal_audit_etablissement` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération
    n’a pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base
    inchangée (lignes de `tetes_journal_audit` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : Les cas du fournisseur de données qui mettent en jeu une autre société, un autre
  établissement ou un compte d'ailleurs sont ses variantes : la même catégorie dans un autre établissement. Aucun
  refus ne nomme la ligne de l'autre société.

### `tests/Feature/Audit/ReglesDeLaBase/TeteJournalAuditTest` · `test_tetes_journal_audit_societe`

- **Lot** : L05.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `tetes_journal_audit.tetes_journal_audit_societe`
  - `emails-audit-fichiers.md` · Il est en ajout seul, chaîné par établissement
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : une seconde tête pour la même catégorie de la société.
  - Cas permis : la même catégorie dans une autre société ; la même catégorie dans un établissement de la société ;
    une autre catégorie de la société.
- **Geste** : `INSERT` ou `UPDATE` de `tetes_journal_audit` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23505` (`unique_violation`), la contrainte
    `tetes_journal_audit_societe` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a
    pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base
    inchangée (lignes de `tetes_journal_audit` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : Les cas du fournisseur de données qui mettent en jeu une autre société, un autre
  établissement ou un compte d'ailleurs sont ses variantes : la même catégorie dans une autre société. Aucun refus ne
  nomme la ligne de l'autre société.

### `tests/Feature/Audit/ReglesDeLaBase/TeteJournalAuditTest` · `test_tetes_journal_audit_societe_id_foreign`

- **Lot** : L05.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `tetes_journal_audit.tetes_journal_audit_societe_id_foreign`
  - `CLAUDE.md` · Clés : en base, toute référence d'une table
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : une société qui n'existe pas.
  - Cas permis : une société qui existe.
- **Geste** : `INSERT` ou `UPDATE` de `tetes_journal_audit` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23503` (`foreign_key_violation`), la contrainte
    `tetes_journal_audit_societe_id_foreign` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette
    opération n’a pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à
    l'écran ; base inchangée (lignes de `tetes_journal_audit` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : sans objet : la règle ne lit que la ligne écrite et sa propre société.

### `tests/Feature/Audit/ReglesDeLaBase/TeteJournalAuditTest` · `test_tetes_journal_audit_societe_id_etablissement_id_foreign`

- **Lot** : L05.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `tetes_journal_audit.tetes_journal_audit_societe_id_etablissement_id_foreign`
  - `CLAUDE.md` · Clés : en base, toute référence d'une table
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : l'établissement d'une autre société ; un établissement
    qui n'existe pas.
  - Cas permis : un établissement de la société.
- **Geste** : `INSERT` ou `UPDATE` de `tetes_journal_audit` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23503` (`foreign_key_violation`), la contrainte
    `tetes_journal_audit_societe_id_etablissement_id_foreign` dans l'erreur ; `RefusDeLaBase` rend
    `refus.base.structure` (« Cette opération n’a pas pu être enregistrée. Rien n’a été modifié. »), sans nom de
    règle, de table ni de SQLSTATE à l'écran ; base inchangée (lignes de `tetes_journal_audit` et des tables qu'écrit
    le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : Les cas du fournisseur de données qui mettent en jeu une autre société, un autre
  établissement ou un compte d'ailleurs sont ses variantes : l'établissement d'une autre société. Aucun refus ne nomme
  la ligne de l'autre société.

## Clés vers une table de la société

### `tests/Feature/Tenancy/ClesDeLaSocieteTest` · `test_tetes_journal_audit_societe_id_etablissement_id_foreign`

- **Lot** : L05.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `tetes_journal_audit.tetes_journal_audit_societe_id_etablissement_id_foreign`
  - `CLAUDE.md` · Clés : en base, toute référence d'une table
  - `CLAUDE.md` · Chaque société est strictement isolée des autres, et
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; pour chaque cas, une
    ligne valide de `tetes_journal_audit` (sa fabrique), qui ne diffère que par la colonne éprouvée.
  - Cas : l'établissement d'une autre société ; un établissement qui n'existe pas ; un établissement de la société.
- **Geste** : écrire chaque cas par une requête SQL directe, hors des actions et des scopes : la colonne éprouvée de
  `tetes_journal_audit` vise une ligne de `etablissements` de A, puis la même ligne de B (et, vers un établissement,
  celle de A2 pour une ligne de A1).
- **Résultat attendu** :
  - La ligne d'une autre société (et, vers un établissement, d'un autre établissement de la même société quand la clé
    porte `etablissement_id`) : `QueryException`, SQLSTATE `23503`, la contrainte
    `tetes_journal_audit_societe_id_etablissement_id_foreign` dans l'erreur ; `RefusDeLaBase` rend
    `refus.base.structure` (« Cette opération n’a pas pu être enregistrée. Rien n’a été modifié. ») ; base inchangée.
  - La ligne de sa propre société : écrite.
- **Variantes d'isolation** : Ce test est lui-même la variante d'isolation de la clé : société B contre société A, A2
  contre A1.

## Règles de la base

### `tests/Feature/Audit/ReglesDeLaBase/TeteJournalAuditTest` · `test_tetes_journal_audit_sans_suppression_delete`

- **Lot** : L05.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `tetes_journal_audit.tetes_journal_audit_sans_suppression_delete`
  - `CLAUDE.md` · Une facture émise ne change plus jamais et
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : la suppression de la tête d'un établissement ; la
    suppression de la tête de la société.
  - Cas permis : la tête avancée d'une entrée, qui garde la ligne.
- **Geste** : `DELETE FROM tetes_journal_audit` d'une ligne de chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `P0001` (`raise_exception`), la règle
    `tetes_journal_audit_sans_suppression_delete` nommée comme contrainte de l'erreur (`RAISE … USING CONSTRAINT`, que
    `RefusDeLaBase` lit) ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a pas pu être enregistrée.
    Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base inchangée (lignes de
    `tetes_journal_audit` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : le même essai sur une ligne de B est refusé de même ; le refus ne dit rien de la ligne
  visée.

### `tests/Feature/Audit/ReglesDeLaBase/TeteJournalAuditTest` · `test_tetes_journal_audit_sans_suppression_truncate`

- **Lot** : L05.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `tetes_journal_audit.tetes_journal_audit_sans_suppression_truncate`
  - `CLAUDE.md` · Une facture émise ne change plus jamais et
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : le vidage de la table.
  - Cas permis : une insertion n'est pas un vidage.
- **Geste** : lire `pg_trigger` pour `tetes_journal_audit_sans_suppression_truncate` (déclencheur `BEFORE TRUNCATE`,
  `FOR EACH STATEMENT`, activé) ; puis `TRUNCATE tetes_journal_audit CASCADE` par une requête SQL directe dans la
  transaction du test.
- **Résultat attendu** :
  - Le déclencheur existe, activé (`tgenabled = 'O'`), avant le vidage, au niveau de l'instruction.
  - `TRUNCATE tetes_journal_audit CASCADE` : `QueryException`, SQLSTATE `P0001`, la règle
    `tetes_journal_audit_sans_suppression_truncate` nommée comme contrainte de l'erreur ; sans `CASCADE`, PostgreSQL
    refuse d'abord par `0A000` quand une table cite `tetes_journal_audit` : les deux refus laissent la table entière.
  - `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a pas pu être enregistrée. Rien n’a été modifié.
    »).
  - Base inchangée : lignes de la table et des tables qui la citent comptées avant et après.
- **Variantes d'isolation** : sans objet : un vidage porte sur toute la table, toutes sociétés confondues ; il est
  refusé pour toutes.

### `tests/Feature/Audit/ReglesDeLaBase/TraceAuditTest` · `test_traces_audit_pkey`

- **Lot** : L05 (création de la table) ; le lot du geste qui écrira la colonne ajoute son test de geste.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `traces_audit.traces_audit_pkey`
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : une seconde trace pour la même entrée.
  - Cas permis : la trace d'une entrée qui n'en a pas.
- **Geste** : `INSERT INTO traces_audit` avec l'id donné (`OVERRIDING SYSTEM VALUE` pour une colonne identité), par
  une requête SQL directe (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23505` (`unique_violation`), la contrainte `traces_audit_pkey`
    dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a pas pu être enregistrée. Rien
    n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base inchangée (lignes de
    `traces_audit` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : sans objet : la règle ne lit que la ligne écrite et sa propre société.

### `tests/Feature/Audit/ReglesDeLaBase/TraceAuditTest` · `test_traces_audit_societe_id_foreign`

- **Lot** : L05 (création de la table) ; le lot du geste qui écrira la colonne ajoute son test de geste.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `traces_audit.traces_audit_societe_id_foreign`
  - `CLAUDE.md` · Clés : en base, toute référence d'une table
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : une société qui n'existe pas.
  - Cas permis : la société de l'entrée.
- **Geste** : `INSERT` ou `UPDATE` de `traces_audit` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23503` (`foreign_key_violation`), la contrainte
    `traces_audit_societe_id_foreign` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération
    n’a pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base
    inchangée (lignes de `traces_audit` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : sans objet : la règle ne lit que la ligne écrite et sa propre société.

### `tests/Feature/Audit/ReglesDeLaBase/TraceAuditTest` · `test_traces_audit_societe_id_entree_audit_id_foreign`

- **Lot** : L05 (création de la table) ; le lot du geste qui écrira la colonne ajoute son test de geste.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `traces_audit.traces_audit_societe_id_entree_audit_id_foreign`
  - `CLAUDE.md` · Clés : en base, toute référence d'une table
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : l'entrée d'une autre société ; une entrée qui n'existe
    pas ; la suppression d'une entrée expirée qui a encore sa trace.
  - Cas permis : une entrée de la société ; la suppression d'une entrée expirée après celle de sa trace.
- **Geste** : `INSERT` ou `UPDATE` de `traces_audit` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23503` (`foreign_key_violation`), la contrainte
    `traces_audit_societe_id_entree_audit_id_foreign` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` («
    Cette opération n’a pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE
    à l'écran ; base inchangée (lignes de `traces_audit` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : Les cas du fournisseur de données qui mettent en jeu une autre société, un autre
  établissement ou un compte d'ailleurs sont ses variantes : l'entrée d'une autre société. Aucun refus ne nomme la
  ligne de l'autre société.

## Clés vers une table de la société

### `tests/Feature/Tenancy/ClesDeLaSocieteTest` · `test_traces_audit_societe_id_entree_audit_id_foreign`

- **Lot** : L05.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `traces_audit.traces_audit_societe_id_entree_audit_id_foreign`
  - `CLAUDE.md` · Clés : en base, toute référence d'une table
  - `CLAUDE.md` · Chaque société est strictement isolée des autres, et
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; pour chaque cas, une
    ligne valide de `traces_audit` (sa fabrique), qui ne diffère que par la colonne éprouvée.
  - Cas : l'entrée d'une autre société ; une entrée qui n'existe pas ; la suppression d'une entrée expirée qui a
    encore sa trace ; une entrée de la société ; la suppression d'une entrée expirée après celle de sa trace.
- **Geste** : écrire chaque cas par une requête SQL directe, hors des actions et des scopes : la colonne éprouvée de
  `traces_audit` vise une ligne de `users` de A, puis la même ligne de B (et, vers un établissement, celle de A2 pour
  une ligne de A1).
- **Résultat attendu** :
  - La ligne d'une autre société (et, vers un établissement, d'un autre établissement de la même société quand la clé
    porte `etablissement_id`) : `QueryException`, SQLSTATE `23503`, la contrainte
    `traces_audit_societe_id_entree_audit_id_foreign` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` («
    Cette opération n’a pas pu être enregistrée. Rien n’a été modifié. ») ; base inchangée.
  - La ligne de sa propre société : écrite.
- **Variantes d'isolation** : Ce test est lui-même la variante d'isolation de la clé : société B contre société A.

## Règles de la base

### `tests/Feature/Audit/ReglesDeLaBase/TraceAuditTest` · `test_traces_audit_effacement_apres_expiration_delete`

- **Lot** : L05.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `traces_audit.traces_audit_effacement_apres_expiration_delete`
  - `caisse-et-clotures.md` · les traces techniques (adresse IP et navigateur, après
  - `emails-audit-fichiers.md` · L'adresse IP et le navigateur, du journal d'audit
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : une trace qui n'a pas expiré ; une trace qui expire une
    milliseconde après maintenant.
  - Cas permis : une trace qui expire à cet instant ; une trace expirée.
- **Geste** : `DELETE FROM traces_audit` d'une ligne de chaque cas, par une requête SQL directe (`DB::statement`),
  hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `P0001` (`raise_exception`), la règle
    `traces_audit_effacement_apres_expiration_delete` nommée comme contrainte de l'erreur (`RAISE … USING CONSTRAINT`,
    que `RefusDeLaBase` lit) ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a pas pu être
    enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base inchangée
    (lignes de `traces_audit` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
  - Les tests du geste qui la touchent : `tests/Feature/Audit/EffacementDesTracesTest` ·
    `test_trace_effacee_au_bout_d_un_an_jour_pour_jour`.
- **Variantes d'isolation** : le même essai sur une ligne de B est refusé de même ; le refus ne dit rien de la ligne
  visée.

### `tests/Feature/Audit/ReglesDeLaBase/TraceAuditTest` · `test_traces_audit_effacement_apres_expiration_truncate`

- **Lot** : L05.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `traces_audit.traces_audit_effacement_apres_expiration_truncate`
  - `emails-audit-fichiers.md` · L'adresse IP et le navigateur, du journal d'audit
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : le vidage de la table.
  - Cas permis : une insertion n'est pas un vidage.
- **Geste** : lire `pg_trigger` pour `traces_audit_effacement_apres_expiration_truncate` (déclencheur `BEFORE
  TRUNCATE`, `FOR EACH STATEMENT`, activé) ; puis `TRUNCATE traces_audit CASCADE` par une requête SQL directe dans la
  transaction du test.
- **Résultat attendu** :
  - Le déclencheur existe, activé (`tgenabled = 'O'`), avant le vidage, au niveau de l'instruction.
  - `TRUNCATE traces_audit CASCADE` : `QueryException`, SQLSTATE `P0001`, la règle
    `traces_audit_effacement_apres_expiration_truncate` nommée comme contrainte de l'erreur ; sans `CASCADE`,
    PostgreSQL refuse d'abord par `0A000` quand une table cite `traces_audit` : les deux refus laissent la table
    entière.
  - `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a pas pu être enregistrée. Rien n’a été modifié.
    »).
  - Base inchangée : lignes de la table et des tables qui la citent comptées avant et après.
- **Variantes d'isolation** : sans objet : un vidage porte sur toute la table, toutes sociétés confondues ; il est
  refusé pour toutes.

### `tests/Feature/Audit/ReglesDeLaBase/TraceAuditTest` · `test_traces_audit_effacement_apres_expiration_update`

- **Lot** : L05.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `traces_audit.traces_audit_effacement_apres_expiration_update`
  - `emails-audit-fichiers.md` · L'adresse IP et le navigateur, du journal d'audit
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : une trace modifiée ; l'expiration d'une trace avancée.
  - Cas permis : une insertion n'est pas une modification.
- **Geste** : `UPDATE traces_audit` de chaque colonne de chaque cas, par une requête SQL directe (`DB::statement`),
  hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `P0001` (`raise_exception`), la règle
    `traces_audit_effacement_apres_expiration_update` nommée comme contrainte de l'erreur (`RAISE … USING CONSTRAINT`,
    que `RefusDeLaBase` lit) ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a pas pu être
    enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base inchangée
    (lignes de `traces_audit` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : le même essai sur une ligne de B est refusé de même ; le refus ne dit rien de la ligne
  visée.

### `tests/Feature/Tenancy/ReglesDeLaBase/ActionTraiteeTest` · `test_actions_traitees_pkey`

- **Lot** : L08.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `actions_traitees.actions_traitees_pkey`
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : une action chargée avec l'id d'une autre.
  - Cas permis : une action chargée avec un id libre.
- **Geste** : `INSERT INTO actions_traitees` avec l'id donné (`OVERRIDING SYSTEM VALUE` pour une colonne identité),
  par une requête SQL directe (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23505` (`unique_violation`), la contrainte `actions_traitees_pkey`
    dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a pas pu être enregistrée. Rien
    n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base inchangée (lignes de
    `actions_traitees` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : Les cas du fournisseur de données qui mettent en jeu une autre société, un autre
  établissement ou un compte d'ailleurs sont ses variantes : une action chargée avec l'id d'une autre. Aucun refus ne
  nomme la ligne de l'autre société.

### `tests/Feature/Tenancy/ReglesDeLaBase/ActionTraiteeTest` · `test_actions_traitees_etablissement_id_jeton_unique`

- **Lot** : L08.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `actions_traitees.actions_traitees_etablissement_id_jeton_unique`
  - `paiements-et-avoirs.md` · Une demande répétée après une réponse perdue renvoie
  - `paiements-et-avoirs.md` · Le même jeton avec une demande différente est
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : le jeton d'une action déjà traitée dans l'établissement ;
    le même jeton pour une autre action dans l'établissement.
  - Cas permis : un jeton neuf ; le même jeton dans un autre établissement de la société ; le même jeton dans un
    établissement d'une autre société.
- **Geste** : `INSERT` ou `UPDATE` de `actions_traitees` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23505` (`unique_violation`), la contrainte
    `actions_traitees_etablissement_id_jeton_unique` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` («
    Cette opération n’a pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE
    à l'écran ; base inchangée (lignes de `actions_traitees` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
  - Le geste refuse avant la base avec `refus.jeton.autre_demande` (« Cette demande a déjà été envoyée avec un autre
    contenu. Rechargez la page. ») : `tests/Feature/Tenancy/DemandesRepeteesTest` ·
    `test_jeton_d_un_etablissement_libre_dans_un_autre` ; `tests/Feature/Tenancy/DemandesRepeteesConcurrenceTest` ·
    `test_deux_demandes_au_meme_jeton_n_ecrivent_qu_une_fois` ;
    `tests/Feature/Tenancy/DemandesRepeteesConcurrenceTest` ·
    `test_deux_demandes_au_meme_jeton_n_ecrivent_qu_une_fois`.
- **Variantes d'isolation** : Les cas du fournisseur de données qui mettent en jeu une autre société, un autre
  établissement ou un compte d'ailleurs sont ses variantes : le même jeton dans un autre établissement de la société ;
  le même jeton dans un établissement d'une autre société. Aucun refus ne nomme la ligne de l'autre société.

### `tests/Feature/Tenancy/ReglesDeLaBase/ActionTraiteeTest` · `test_actions_traitees_societe_id_etablissement_id_foreign`

- **Lot** : L08.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `actions_traitees.actions_traitees_societe_id_etablissement_id_foreign`
  - `CLAUDE.md` · Clés : en base, toute référence d'une table
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : l'établissement d'une autre société ; un établissement
    qui n'existe pas ; une société qui n'existe pas.
  - Cas permis : un établissement de la société ; un autre établissement de la société.
- **Geste** : `INSERT` ou `UPDATE` de `actions_traitees` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23503` (`foreign_key_violation`), la contrainte
    `actions_traitees_societe_id_etablissement_id_foreign` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure`
    (« Cette opération n’a pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de
    SQLSTATE à l'écran ; base inchangée (lignes de `actions_traitees` et des tables qu'écrit le cas comptées avant et
    après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : Les cas du fournisseur de données qui mettent en jeu une autre société, un autre
  établissement ou un compte d'ailleurs sont ses variantes : l'établissement d'une autre société ; un autre
  établissement de la société. Aucun refus ne nomme la ligne de l'autre société.

## Clés vers une table de la société

### `tests/Feature/Tenancy/ClesDeLaSocieteTest` · `test_actions_traitees_societe_id_etablissement_id_foreign`

- **Lot** : L08.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `actions_traitees.actions_traitees_societe_id_etablissement_id_foreign`
  - `CLAUDE.md` · Clés : en base, toute référence d'une table
  - `CLAUDE.md` · Chaque société est strictement isolée des autres, et
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; pour chaque cas, une
    ligne valide de `actions_traitees` (sa fabrique), qui ne diffère que par la colonne éprouvée.
  - Cas : l'établissement d'une autre société ; un établissement qui n'existe pas ; une société qui n'existe pas ; un
    établissement de la société ; un autre établissement de la société.
- **Geste** : écrire chaque cas par une requête SQL directe, hors des actions et des scopes : la colonne éprouvée de
  `actions_traitees` vise une ligne de `etablissements` de A, puis la même ligne de B (et, vers un établissement,
  celle de A2 pour une ligne de A1).
- **Résultat attendu** :
  - La ligne d'une autre société (et, vers un établissement, d'un autre établissement de la même société quand la clé
    porte `etablissement_id`) : `QueryException`, SQLSTATE `23503`, la contrainte
    `actions_traitees_societe_id_etablissement_id_foreign` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure`
    (« Cette opération n’a pas pu être enregistrée. Rien n’a été modifié. ») ; base inchangée.
  - La ligne de sa propre société : écrite.
- **Variantes d'isolation** : Ce test est lui-même la variante d'isolation de la clé : société B contre société A, A2
  contre A1.

## Règles de la base

### `tests/Feature/Tenancy/ReglesDeLaBase/ActionTraiteeTest` · `test_actions_traitees_societe_id_user_id_foreign`

- **Lot** : L08.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `actions_traitees.actions_traitees_societe_id_user_id_foreign`
  - `CLAUDE.md` · Clés : en base, toute référence d'une table
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : un compte qui n'existe pas ; le compte d'une autre
    société ; un membre d'un cabinet.
  - Cas permis : un compte de la société ; le compte d'une autre société dans son établissement.
- **Geste** : `INSERT` ou `UPDATE` de `actions_traitees` qui écrit chaque cas, par une requête SQL directe
  (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23503` (`foreign_key_violation`), la contrainte
    `actions_traitees_societe_id_user_id_foreign` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette
    opération n’a pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à
    l'écran ; base inchangée (lignes de `actions_traitees` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : Les cas du fournisseur de données qui mettent en jeu une autre société, un autre
  établissement ou un compte d'ailleurs sont ses variantes : le compte d'une autre société ; un membre d'un cabinet ;
  le compte d'une autre société dans son établissement. Aucun refus ne nomme la ligne de l'autre société.

## Clés vers une table de la société

### `tests/Feature/Tenancy/ClesDeLaSocieteTest` · `test_actions_traitees_societe_id_user_id_foreign`

- **Lot** : L08.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `actions_traitees.actions_traitees_societe_id_user_id_foreign`
  - `CLAUDE.md` · Clés : en base, toute référence d'une table
  - `CLAUDE.md` · Chaque société est strictement isolée des autres, et
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; pour chaque cas, une
    ligne valide de `actions_traitees` (sa fabrique), qui ne diffère que par la colonne éprouvée.
  - Cas : un compte qui n'existe pas ; le compte d'une autre société ; un membre d'un cabinet ; un compte de la
    société ; le compte d'une autre société dans son établissement.
- **Geste** : écrire chaque cas par une requête SQL directe, hors des actions et des scopes : la colonne éprouvée de
  `actions_traitees` vise une ligne de `users` de A, puis la même ligne de B (et, vers un établissement, celle de A2
  pour une ligne de A1).
- **Résultat attendu** :
  - La ligne d'une autre société (et, vers un établissement, d'un autre établissement de la même société quand la clé
    porte `etablissement_id`) : `QueryException`, SQLSTATE `23503`, la contrainte
    `actions_traitees_societe_id_user_id_foreign` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette
    opération n’a pas pu être enregistrée. Rien n’a été modifié. ») ; base inchangée.
  - La ligne de sa propre société : écrite.
- **Variantes d'isolation** : Ce test est lui-même la variante d'isolation de la clé : société B contre société A.

## Règles de la base

### `tests/Feature/Tenancy/ReglesDeLaBase/ActionTraiteeDeLaSocieteTest` · `test_actions_traitees_de_la_societe_pkey`

- **Lot** : L34 (lot de la table dans `cahier/5` et `cahier/6`) ; la table sert dès L12 (jeton de `compte.creer` et
  d'`administrateur.creer`) : sa création est avancée au socle (décision du coordinateur du 08/12/2026), que
  `cahier/5` reporte en fin de module 1 ; ce lot suit alors le lot de création qu'il donne.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `actions_traitees_de_la_societe.actions_traitees_de_la_societe_pkey`
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : une action chargée avec l'id d'une autre.
  - Cas permis : une action chargée avec un id libre.
- **Geste** : `INSERT INTO actions_traitees_de_la_societe` avec l'id donné (`OVERRIDING SYSTEM VALUE` pour une colonne
  identité), par une requête SQL directe (`DB::statement`), hors des actions et des scopes, sous le compte de
  l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23505` (`unique_violation`), la contrainte
    `actions_traitees_de_la_societe_pkey` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette
    opération n’a pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à
    l'écran ; base inchangée (lignes de `actions_traitees_de_la_societe` et des tables qu'écrit le cas comptées avant
    et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : Les cas du fournisseur de données qui mettent en jeu une autre société, un autre
  établissement ou un compte d'ailleurs sont ses variantes : une action chargée avec l'id d'une autre. Aucun refus ne
  nomme la ligne de l'autre société.

### `tests/Feature/Tenancy/ReglesDeLaBase/ActionTraiteeDeLaSocieteTest` · `test_actions_traitees_de_la_societe_societe_id_jeton_unique`

- **Lot** : L34 (lot de la table dans `cahier/5` et `cahier/6`) ; la table sert dès L12 (jeton de `compte.creer` et
  d'`administrateur.creer`) : sa création est avancée au socle (décision du coordinateur du 08/12/2026), que
  `cahier/5` reporte en fin de module 1 ; ce lot suit alors le lot de création qu'il donne.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `actions_traitees_de_la_societe.actions_traitees_de_la_societe_societe_id_jeton_unique`
  - `paiements-et-avoirs.md` · Une demande répétée après une réponse perdue renvoie
  - `paiements-et-avoirs.md` · Le même jeton avec une demande différente est
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : le jeton d'une action déjà traitée dans la société ; le
    même jeton pour une autre action de la société.
  - Cas permis : un jeton neuf ; le même jeton dans une autre société ; le jeton d'une action d'un établissement de la
    société.
- **Geste** : `INSERT` ou `UPDATE` de `actions_traitees_de_la_societe` qui écrit chaque cas, par une requête SQL
  directe (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23505` (`unique_violation`), la contrainte
    `actions_traitees_de_la_societe_societe_id_jeton_unique` dans l'erreur ; `RefusDeLaBase` rend
    `refus.base.structure` (« Cette opération n’a pas pu être enregistrée. Rien n’a été modifié. »), sans nom de
    règle, de table ni de SQLSTATE à l'écran ; base inchangée (lignes de `actions_traitees_de_la_societe` et des
    tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
  - Le geste refuse avant la base avec `refus.jeton.autre_demande` (« Cette demande a déjà été envoyée avec un autre
    contenu. Rechargez la page. ») : `tests/Feature/Tenancy/DemandesRepeteesTest` ·
    `test_jeton_d_une_societe_libre_dans_une_autre` ; `tests/Feature/Tenancy/DemandesRepeteesConcurrenceTest` ·
    `test_deux_demandes_au_meme_jeton_n_ecrivent_qu_une_fois` ;
    `tests/Feature/Tenancy/DemandesRepeteesConcurrenceTest` ·
    `test_deux_demandes_au_meme_jeton_n_ecrivent_qu_une_fois`.
- **Variantes d'isolation** : Les cas du fournisseur de données qui mettent en jeu une autre société, un autre
  établissement ou un compte d'ailleurs sont ses variantes : le même jeton dans une autre société. Aucun refus ne
  nomme la ligne de l'autre société.

### `tests/Feature/Tenancy/ReglesDeLaBase/ActionTraiteeDeLaSocieteTest` · `test_actions_traitees_de_la_societe_societe_id_foreign`

- **Lot** : L34 (lot de la table dans `cahier/5` et `cahier/6`) ; la table sert dès L12 (jeton de `compte.creer` et
  d'`administrateur.creer`) : sa création est avancée au socle (décision du coordinateur du 08/12/2026), que
  `cahier/5` reporte en fin de module 1 ; ce lot suit alors le lot de création qu'il donne.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `actions_traitees_de_la_societe.actions_traitees_de_la_societe_societe_id_foreign`
  - `CLAUDE.md` · Clés : en base, toute référence d'une table
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : une société qui n'existe pas.
  - Cas permis : une société qui existe.
- **Geste** : `INSERT` ou `UPDATE` de `actions_traitees_de_la_societe` qui écrit chaque cas, par une requête SQL
  directe (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23503` (`foreign_key_violation`), la contrainte
    `actions_traitees_de_la_societe_societe_id_foreign` dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` («
    Cette opération n’a pas pu être enregistrée. Rien n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE
    à l'écran ; base inchangée (lignes de `actions_traitees_de_la_societe` et des tables qu'écrit le cas comptées
    avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : sans objet : la règle ne lit que la ligne écrite et sa propre société.

### `tests/Feature/Tenancy/ReglesDeLaBase/ActionTraiteeDeLaSocieteTest` · `test_actions_traitees_de_la_societe_societe_id_user_id_foreign`

- **Lot** : L34 (lot de la table dans `cahier/5` et `cahier/6`) ; la table sert dès L12 (jeton de `compte.creer` et
  d'`administrateur.creer`) : sa création est avancée au socle (décision du coordinateur du 08/12/2026), que
  `cahier/5` reporte en fin de module 1 ; ce lot suit alors le lot de création qu'il donne.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `actions_traitees_de_la_societe.actions_traitees_de_la_societe_societe_id_user_id_foreign`
  - `CLAUDE.md` · Clés : en base, toute référence d'une table
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : un compte qui n'existe pas ; le compte d'une autre
    société ; un membre d'un cabinet ; le compte d'une autre société posé ensuite.
  - Cas permis : un compte de la société ; le compte d'une autre société dans sa société.
- **Geste** : `INSERT` ou `UPDATE` de `actions_traitees_de_la_societe` qui écrit chaque cas, par une requête SQL
  directe (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23503` (`foreign_key_violation`), la contrainte
    `actions_traitees_de_la_societe_societe_id_user_id_foreign` dans l'erreur ; `RefusDeLaBase` rend
    `refus.base.structure` (« Cette opération n’a pas pu être enregistrée. Rien n’a été modifié. »), sans nom de
    règle, de table ni de SQLSTATE à l'écran ; base inchangée (lignes de `actions_traitees_de_la_societe` et des
    tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : Les cas du fournisseur de données qui mettent en jeu une autre société, un autre
  établissement ou un compte d'ailleurs sont ses variantes : le compte d'une autre société ; un membre d'un cabinet ;
  le compte d'une autre société posé ensuite ; le compte d'une autre société dans sa société. Aucun refus ne nomme la
  ligne de l'autre société.

## Clés vers une table de la société

### `tests/Feature/Tenancy/ClesDeLaSocieteTest` · `test_actions_traitees_de_la_societe_societe_id_user_id_foreign`

- **Lot** : L34.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `actions_traitees_de_la_societe.actions_traitees_de_la_societe_societe_id_user_id_foreign`
  - `CLAUDE.md` · Clés : en base, toute référence d'une table
  - `CLAUDE.md` · Chaque société est strictement isolée des autres, et
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; pour chaque cas, une
    ligne valide de `actions_traitees_de_la_societe` (sa fabrique), qui ne diffère que par la colonne éprouvée.
  - Cas : un compte qui n'existe pas ; le compte d'une autre société ; un membre d'un cabinet ; le compte d'une autre
    société posé ensuite ; un compte de la société ; le compte d'une autre société dans sa société.
- **Geste** : écrire chaque cas par une requête SQL directe, hors des actions et des scopes : la colonne éprouvée de
  `actions_traitees_de_la_societe` vise une ligne de `users` de A, puis la même ligne de B (et, vers un établissement,
  celle de A2 pour une ligne de A1).
- **Résultat attendu** :
  - La ligne d'une autre société (et, vers un établissement, d'un autre établissement de la même société quand la clé
    porte `etablissement_id`) : `QueryException`, SQLSTATE `23503`, la contrainte
    `actions_traitees_de_la_societe_societe_id_user_id_foreign` dans l'erreur ; `RefusDeLaBase` rend
    `refus.base.structure` (« Cette opération n’a pas pu être enregistrée. Rien n’a été modifié. ») ; base inchangée.
  - La ligne de sa propre société : écrite.
- **Variantes d'isolation** : Ce test est lui-même la variante d'isolation de la clé : société B contre société A.

## Règles de la base

### `tests/Feature/Notifications/ReglesDeLaBase/NotificationTest` · `test_notifications_pkey`

- **Lot** : L08.
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `notifications.notifications_pkey`
- **Données de départ** :
  - `JeuDIsolation` : A « Atelier Morel » (A1 « Morel Lyon », principal, et A2 « Morel Fort-de-France »), B «
    Boulangerie Lebrun » (B1 « Lebrun Nantes »), les comptes P, AT, AS, R, V, O de A et P de B ; horloge à
    `Tests\TestCase::INSTANT_DE_DEPART`.
  - Cas refusés (fournisseur de données, un cas par ligne) : l'identifiant d'une autre notification ; l'identifiant
    d'une autre notification écrit en majuscules.
  - Cas permis : un identifiant neuf ; un identifiant neuf pour le même destinataire et le même texte.
- **Geste** : `INSERT INTO notifications` avec l'id donné (`OVERRIDING SYSTEM VALUE` pour une colonne identité), par
  une requête SQL directe (`DB::statement`), hors des actions et des scopes, sous le compte de l'application.
- **Résultat attendu** :
  - Chaque cas refusé : `QueryException`, SQLSTATE `23505` (`unique_violation`), la contrainte `notifications_pkey`
    dans l'erreur ; `RefusDeLaBase` rend `refus.base.structure` (« Cette opération n’a pas pu être enregistrée. Rien
    n’a été modifié. »), sans nom de règle, de table ni de SQLSTATE à l'écran ; base inchangée (lignes de
    `notifications` et des tables qu'écrit le cas comptées avant et après).
  - Chaque cas permis : la ligne est écrite et se relit telle quelle ; rien d'autre ne change.
- **Variantes d'isolation** : Les cas du fournisseur de données qui mettent en jeu une autre société, un autre
  établissement ou un compte d'ailleurs sont ses variantes : l'identifiant d'une autre notification ; l'identifiant
  d'une autre notification écrit en majuscules. Aucun refus ne nomme la ligne de l'autre société.

## Gestes, actions et contrôles

### `tests/Feature/Authorization/CreerUnCompteTest` · `test_proprietaire_cree_un_vendeur_et_un_observateur`

- **Lot** : L12 ; L46 ajoute la variante du cabinet ; L50 celle de l'expert-comptable déclaré.
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Vendeurs et observateurs : seuls le propriétaire et
  - `comptes-et-equipe.md` · Pour eux, le rôle n'est qu'un modèle qui
  - `comptes-et-equipe.md` · Premier mot de passe : un compte créé
  - `comptes-et-equipe.md` · Comptes et équipe : un compte appartient pour
  - `comptes-et-equipe.md` · Une personne qui travaille dans plusieurs établissements de
  - `comptes-et-equipe.md` · L'historique garde le nom de chaque personne tel
  - `comptes-et-equipe.md` · Le propriétaire est prévenu de chaque compte qu'il
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
  - Cas : vendeur et observateur de A1 sans cases saisies (le modèle du rôle), puis avec des cases saisies ; un
    vendeur de A2 créé par P dans l'espace de la société.
- **Geste** : P appelle `POST /app/{etablissement}/equipe` (panneau de l'établissement) ou `POST
  /societe/{societe}/comptes` (espace de la société), avec l'en-tête du jeton de la demande (rôle `vendeur`, puis
  `observateur`, nom « Denis Roux »).
- **Résultat attendu** :
  - Un compte `users` de A (`role_societe = membre`, `cree_par` = P, `mot_de_passe_est_l_identifiant` vrai, mot de
    passe haché égal à l'identifiant) ; une ligne `identifiants` (8 chiffres, l'établissement visé) ; une affectation
    (rôle, établissement, `nomme_par` = P) ; les cases du modèle du rôle, ou celles saisies.
  - Une entrée `membre_cree` au journal d'audit, dans la chaîne de l'établissement, avec le nom, le rôle et les cases
    ; le nom de l'auteur figé tel qu'il est au moment du geste.
  - La réponse ne porte que l'identifiant, le rôle, le nom (lu sur la ligne du compte) et l'uuid de l'établissement ;
    la confirmation `confirmation.compte.creer.vendeur` (« Vendeur Denis Roux créé. Son identifiant est <identifiant>
    ; c’est aussi son premier mot de passe, à lui remettre en main propre. ») donne l'identifiant à remettre en main
    propre ; aucun e-mail ne part.
  - Aucune notification au propriétaire pour un compte qu'il crée lui-même (il en est l'auteur : la confirmation le
    prévient).
- **Variantes d'isolation** :
  - Autre société : P de B vise l'établissement de A par son uuid : `page.introuvable` (« Page introuvable. »), HTTP
    404, la même réponse qu'un uuid qui n'existe pas ; rien de A n'est écrit ni lu.
  - Autre établissement : P crée dans A2 depuis le panneau de A1 : l'établissement visé est celui de la session du
    panneau ; depuis l'espace de la société, A2 est permis à P.
  - Compte d'un cabinet (L46 ajoute la variante) : CP et CS du cabinet C, lié à A, tentent la création sur une ligne
    de A depuis l'espace du cabinet : `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse qu'un uuid
    qui n'existe pas ; aucun compte d'un cabinet n'ouvre l'espace de la société ni un établissement de A.
  - Expert-comptable déclaré (L50 ajoute la variante) : EC de B tente la création dans l'espace de la société de B :
    une ligne hors de sa portée rend `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse qu'un uuid
    qui n'existe pas ; dans sa portée, le refus d'autorisation du geste ; rien de B n'est écrit.

### `tests/Feature/Authorization/CreerUnCompteTest` · `test_responsable_cree_un_vendeur_de_son_etablissement`

- **Lot** : L12 ; L46 ajoute la variante du cabinet ; L50 celle de l'expert-comptable déclaré.
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Vendeurs et observateurs : seuls le propriétaire et
  - `comptes-et-equipe.md` · Un responsable gère (crée, coche, modifie, suspend, réactive,
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
- **Geste** : R appelle `POST /app/{etablissement}/equipe` (panneau de l'établissement) ou `POST
  /societe/{societe}/comptes` (espace de la société), avec l'en-tête du jeton de la demande dans le panneau de A1
  (rôle `vendeur`, cases du modèle, puis cases saisies parmi les siennes).
- **Résultat attendu** :
  - Le compte, son identifiant, son affectation à A1 et ses cases sont écrits ; `cree_par` = R ; entrée `membre_cree`
    au journal d'audit de A1.
  - Aucune notification au propriétaire (`compte_cree_par_un_administrateur` ne part que pour un administrateur).
- **Variantes d'isolation** :
  - Autre établissement : R (responsable de A1), sur l'établissement de A2 : `page.introuvable` (« Page introuvable.
    »), HTTP 404, la même réponse qu'un uuid qui n'existe pas, avant tout contrôle d'autorisation ; rien ne dit que la
    ligne existe.
  - Autre société : R de B vise l'établissement de A par son uuid : `page.introuvable` (« Page introuvable. »), HTTP
    404, la même réponse qu'un uuid qui n'existe pas ; rien de A n'est écrit ni lu.
  - Autres comptes : V et O de A1 : `refus.autorisation` (autorisation `equipe.vendeurs_observateurs`, « Votre compte
    n’a pas l’autorisation « Gérer les vendeurs et les observateurs de l’établissement ». »), HTTP 403 ; AT et AS
    (sans être responsables de A1) : `refus.autorisation` (autorisation `equipe.vendeurs_observateurs`, « Votre compte
    n’a pas l’autorisation « Gérer les vendeurs et les observateurs de l’établissement ». »), HTTP 403.
  - Compte d'un cabinet (L46 ajoute la variante) : CP et CS du cabinet C, lié à A, tentent la création sur une ligne
    de A depuis l'espace du cabinet : `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse qu'un uuid
    qui n'existe pas ; aucun compte d'un cabinet n'ouvre l'espace de la société ni un établissement de A.

### `tests/Feature/Authorization/CreerUnCompteTest` · `test_qui_cree_quel_role`

- **Lot** : L12 ; L46 ajoute la variante du cabinet ; L50 celle de l'expert-comptable déclaré.
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Administrateurs : seul le propriétaire les crée et
  - `comptes-et-equipe.md` · Il ne crée ni ne gère jamais les
  - `comptes-et-equipe.md` · Il ne nomme et ne retire les responsables
  - `comptes-et-equipe.md` · Il ne crée, ne nomme ni ne retire
  - `comptes-et-equipe.md` · Vendeurs et observateurs : seuls le propriétaire et
  - `comptes-et-equipe.md` · Compte de membre : un compte de responsable,
  - `comptes-et-equipe.md` · Un responsable gère (crée, coche, modifie, suspend, réactive,
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
  - Matrice (fournisseur de données) : auteur × rôle créé (responsable, vendeur, observateur) × établissement (A1,
    A2).
- **Geste** : chaque auteur appelle `POST /app/{etablissement}/equipe` (panneau de l'établissement) ou `POST
  /societe/{societe}/comptes` (espace de la société), avec l'en-tête du jeton de la demande.
- **Résultat attendu** :
  - Responsable : P le crée partout ; AT et AS le créent dans leur portée seulement s'ils ont
    `societe.responsables.nommer` ; sans elle, `refus.autorisation` (autorisation `societe.responsables.nommer`, «
    Votre compte n’a pas l’autorisation « Responsables : nommer et retirer les responsables de ses établissements,
    créer leur compte et leur redonner l’accès (un responsable a tous les droits de son établissement) ». »), HTTP 403
    ; R, V, O : `refus.autorisation` (autorisation `societe.responsables.nommer`, « Votre compte n’a pas
    l’autorisation « Responsables : nommer et retirer les responsables de ses établissements, créer leur compte et
    leur redonner l’accès (un responsable a tous les droits de son établissement) ». »), HTTP 403.
  - Vendeur ou observateur : P partout ; R dans A1 ; AT, AS, V, O : `refus.autorisation` (autorisation
    `equipe.vendeurs_observateurs`, « Votre compte n’a pas l’autorisation « Gérer les vendeurs et les observateurs de
    l’établissement ». »), HTTP 403.
  - Chaque refus : base inchangée (`users`, `identifiants`, `affectations`, `autorisations_affectations`,
    `journal_audit` et `actions_traitees_de_la_societe` comptées avant et après), et le jeton n'est pas consommé (une
    demande permise au même jeton passe ensuite).
- **Variantes d'isolation** :
  - Autre établissement : AS et R, sur l'établissement de A2 : `page.introuvable` (« Page introuvable. »), HTTP 404,
    la même réponse qu'un uuid qui n'existe pas, avant tout contrôle d'autorisation ; rien ne dit que la ligne existe.
  - Autre société : P de B vise l'établissement de A par son uuid : `page.introuvable` (« Page introuvable. »), HTTP
    404, la même réponse qu'un uuid qui n'existe pas ; rien de A n'est écrit ni lu.
  - Autorisation retirée : AT sans `societe.responsables.nommer` : `refus.autorisation` (autorisation
    `societe.responsables.nommer`, « Votre compte n’a pas l’autorisation « Responsables : nommer et retirer les
    responsables de ses établissements, créer leur compte et leur redonner l’accès (un responsable a tous les droits
    de son établissement) ». »), HTTP 403 ; base inchangée.
  - Autorisation retirée : AS sans `societe.responsables.nommer` : `refus.autorisation` (autorisation
    `societe.responsables.nommer`, « Votre compte n’a pas l’autorisation « Responsables : nommer et retirer les
    responsables de ses établissements, créer leur compte et leur redonner l’accès (un responsable a tous les droits
    de son établissement) ». »), HTTP 403 ; base inchangée.
  - Compte d'un cabinet (L46 ajoute la variante) : CP et CS du cabinet C, lié à A, tentent la création sur une ligne
    de A depuis l'espace du cabinet : `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse qu'un uuid
    qui n'existe pas ; aucun compte d'un cabinet n'ouvre l'espace de la société ni un établissement de A.
  - Expert-comptable déclaré (L50 ajoute la variante) : EC de B tente la création dans l'espace de la société de B :
    une ligne hors de sa portée rend `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse qu'un uuid
    qui n'existe pas ; dans sa portée, le refus d'autorisation du geste ; rien de B n'est écrit.

### `tests/Feature/Authorization/CreerUnCompteTest` · `test_responsable_cree_par_un_administrateur_previent_le_proprietaire`

- **Lot** : L12 ; L46 ajoute la variante du cabinet ; L50 celle de l'expert-comptable déclaré.
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Le propriétaire est prévenu de chaque compte qu'il
  - `comptes-et-equipe.md` · Il ne nomme et ne retire les responsables
  - `isolation-et-lectures.md` · les destinataires des notifications ;
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; AT avec `societe.responsables.nommer`.
- **Geste** : AT crée un responsable de A1 par `POST /app/{etablissement}/equipe` (panneau de l'établissement) ou
  `POST /societe/{societe}/comptes` (espace de la société), avec l'en-tête du jeton de la demande.
- **Résultat attendu** :
  - Le compte est créé ; une notification `compte_cree_par_un_administrateur` est écrite pour P seul (destinataire lu
    dans la société, `isolation-et-lectures.md`, « les destinataires des notifications »), avec le nom du compte,
    celui de AT et celui de A1 ; aucune pour AS, R, V, O ni pour un compte de B.
- **Variantes d'isolation** :
  - Autre société : un administrateur de B vise l'établissement de A par son uuid : `page.introuvable` (« Page
    introuvable. »), HTTP 404, la même réponse qu'un uuid qui n'existe pas ; rien de A n'est écrit ni lu.
  - Le propriétaire de B ne reçoit rien.
  - Compte d'un cabinet (L46 ajoute la variante) : CP et CS du cabinet C, lié à A, tentent la création sur une ligne
    de A depuis l'espace du cabinet : `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse qu'un uuid
    qui n'existe pas ; aucun compte d'un cabinet n'ouvre l'espace de la société ni un établissement de A.

### `tests/Feature/Authorization/CreerUnCompteTest` · `test_cases_saisies_controlees_pour_le_role_et_l_etablissement`

- **Lot** : L12
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Le propriétaire coche toutes les autorisations, y compris
  - `comptes-et-equipe.md` · « Tableau de bord : voir les graphiques
  - `comptes-et-equipe.md` · « Charges : ajouter », autorisation de la
  - `comptes-et-equipe.md` · « Charges : déposer mes notes de frais
  - `societe-et-etablissements.md` · Les autorisations d'établissement se rangent en deux familles,
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; A1 sans « Revente d'articles » pour le cas des cases
    d'articles, A2 avec.
- **Geste** : P puis R appellent `POST /app/{etablissement}/equipe` (panneau de l'établissement) ou `POST
  /societe/{societe}/comptes` (espace de la société), avec l'en-tête du jeton de la demande avec des cases saisies.
- **Résultat attendu** :
  - Une case d'articles dans un établissement sans « Revente d'articles », ou « Livre de police : inscrire un rachat »
    sans « Objets d'occasion » : `refus.autorisations.sans_objet_ici` (« Cette autorisation n’a pas de sens dans cet
    établissement, qui n’a pas coché l’activité qu’elle suppose. »).
  - Un responsable avec une case autre que les trois du propriétaire : `refus.autorisations.responsable_sans_case` («
    Un responsable a toutes les autorisations de son établissement : seules celles du propriétaire se cochent pour
    lui. »).
  - Un vendeur ou un observateur avec « Tableau de bord : voir les graphiques » ou « Charges : ajouter » :
    `refus.autorisations.jamais_au_vendeur` (« Les graphiques du tableau de bord et l’ajout de charges ne se cochent
    jamais à un vendeur ni à un observateur. »).
  - Un observateur avec « Charges : déposer mes notes de frais » :
    `refus.autorisations.notes_de_frais_de_l_observateur` (« Un observateur ne dépose pas de notes de frais. »).
  - Une clé de case qui n'est pas au référentiel : saisie forgée, `ErreurTechnique` journalisée, alerte
    `refus.base.structure` (« Cette opération n’a pas pu être enregistrée. Rien n’a été modifié. »), HTTP 422.
  - Chaque refus : base inchangée (`users`, `identifiants`, `affectations`, `autorisations_affectations`,
    `journal_audit` et `actions_traitees_de_la_societe` comptées avant et après).
- **Variantes d'isolation** :
  - Autre établissement : R, sur l'établissement de A2 : `page.introuvable` (« Page introuvable. »), HTTP 404, la même
    réponse qu'un uuid qui n'existe pas, avant tout contrôle d'autorisation ; rien ne dit que la ligne existe.
  - sans objet pour une autre société : les cases ne disent rien d'elle.

### `tests/Feature/Authorization/CreerUnCompteTest` · `test_cases_d_un_responsable_cochees_par_le_proprietaire_seul`

- **Lot** : L12
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Le propriétaire coche toutes les autorisations, y compris
  - `comptes-et-equipe.md` · Il ne nomme et ne retire les responsables
  - `comptes-et-equipe.md` · Il ne crée, ne nomme ni ne retire
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; AT avec `societe.responsables.nommer`.
- **Geste** : AT crée un responsable de A1 avec « Télécharger les documents » cochée, par `POST
  /app/{etablissement}/equipe` (panneau de l'établissement) ou `POST /societe/{societe}/comptes` (espace de la
  société), avec l'en-tête du jeton de la demande ; puis sans case.
- **Résultat attendu** :
  - Avec une case : `refus.autorisation` (autorisation `proprietaire`, « Votre compte n’a pas l’autorisation «
    Propriétaire de la société ». »), HTTP 403 ; base inchangée (`users`, `identifiants`, `affectations`,
    `autorisations_affectations`, `journal_audit` et `actions_traitees_de_la_societe` comptées avant et après).
  - Sans case : le responsable est créé, sans aucune case (il a tous les droits de son établissement sans case).
- **Variantes d'isolation** :
  - Autre établissement : AS, sur l'établissement de A2 : `page.introuvable` (« Page introuvable. »), HTTP 404, la
    même réponse qu'un uuid qui n'existe pas, avant tout contrôle d'autorisation ; rien ne dit que la ligne existe.

### `tests/Feature/Authorization/CreerUnCompteTest` · `test_responsable_ne_donne_que_ses_propres_cases`

- **Lot** : L12
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Un responsable gère (crée, coche, modifie, suspend, réactive,
  - `comptes-et-equipe.md` · Vendeurs et observateurs : seuls le propriétaire et
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; R sans « Documents : télécharger les documents par période »
    (case du propriétaire que P ne lui a pas cochée) ; A1 avec « Objets d'occasion ».
- **Geste** : R crée un vendeur de A1 par `POST /app/{etablissement}/equipe` (panneau de l'établissement) ou `POST
  /societe/{societe}/comptes` (espace de la société), avec l'en-tête du jeton de la demande avec « Documents :
  télécharger les documents par période », puis avec « Livre de police : inscrire un rachat » (qu'un responsable ne
  coche jamais).
- **Résultat attendu** :
  - Chaque fois : `refus.autorisations.au_dela_des_siennes` (« Un responsable ne coche que les autorisations qu’il a
    lui-même. ») ; base inchangée (`users`, `identifiants`, `affectations`, `autorisations_affectations`,
    `journal_audit` et `actions_traitees_de_la_societe` comptées avant et après).
- **Variantes d'isolation** :
  - Autre établissement : R, sur l'établissement de A2 : `page.introuvable` (« Page introuvable. »), HTTP 404, la même
    réponse qu'un uuid qui n'existe pas, avant tout contrôle d'autorisation ; rien ne dit que la ligne existe.

### `tests/Feature/Authorization/CreerUnCompteTest` · `test_etablissement_ferme_refuse`

- **Lot** : L12
- **Groupe** : aucun.
- **Règles protégées** :
  - `societe-et-etablissements.md` · Société ou établissement suspendu, fermé, résilié ou révoqué
  - `comptes-et-equipe.md` · Les comptes d'un établissement cédé ou fermé définitivement
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; A2 fermé temporairement (`ferme('temporaire')`), puis pour
    cessation.
- **Geste** : P crée un vendeur de A2 par `POST /app/{etablissement}/equipe` (panneau de l'établissement) ou `POST
  /societe/{societe}/comptes` (espace de la société), avec l'en-tête du jeton de la demande (espace de la société).
- **Résultat attendu** :
  - `refus.comptes.etablissement_ferme` (« Cet établissement est fermé : son équipe ne change plus. ») ; base
    inchangée (`users`, `identifiants`, `affectations`, `autorisations_affectations`, `journal_audit` et
    `actions_traitees_de_la_societe` comptées avant et après).
- **Variantes d'isolation** :
  - Autre société : P de B vise l'établissement fermé de A par son uuid : `page.introuvable` (« Page introuvable. »),
    HTTP 404, la même réponse qu'un uuid qui n'existe pas ; rien de A n'est écrit ni lu.

### `tests/Feature/Authorization/CreerUnCompteTest` · `test_personne_qui_rejoint_une_autre_societe_recoit_un_nouveau_compte`

- **Lot** : L12
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Une personne qui rejoint une autre société y
  - `comptes-et-equipe.md` · Comptes et équipe : un compte appartient pour
  - `comptes-et-equipe.md` · Identifiant de connexion : chaque compte, propriétaire compris,
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; V de A1, nommé « Denis Roux », est suspendu par P.
- **Geste** : P de B crée dans B1 un vendeur au même nom par `POST /app/{etablissement}/equipe` (panneau de
  l'établissement) ou `POST /societe/{societe}/comptes` (espace de la société), avec l'en-tête du jeton de la demande.
- **Résultat attendu** :
  - Un nouveau compte de B, avec un nouvel identifiant (jamais celui de V) ; le compte V reste dans A, suspendu, avec
    son historique ; rien ne relie les deux comptes ; aucun écran de B ne montre V.
- **Variantes d'isolation** :
  - Ce test est lui-même la variante : rien de A ne se lit ni ne change depuis B.

### `tests/Feature/Authorization/CreerUnCompteTest` · `test_nom_obligatoire_de_255_caracteres_au_plus`

- **Lot** : L12
- **Groupe** : aucun.
- **Règles protégées** :
  - `ecrans.md` · Écrans : une erreur métier s'affiche partout en
  - `cahier/2` · `users.users_nom_non_vide`
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
  - Cas refusés : nom vide ; fait d'espaces ; fait seulement d'espaces insécables (U+00A0), d'espaces fines insécables
    (U+202F) ou d'espaces de chiffre (U+2007) ; 256 caractères. Cas permis : 1 caractère visible ; 255 caractères ; un
    nom qui contient une espace insécable entre deux mots.
- **Geste** : P appelle `POST /app/{etablissement}/equipe` (panneau de l'établissement) ou `POST
  /societe/{societe}/comptes` (espace de la société), avec l'en-tête du jeton de la demande avec chaque nom.
- **Résultat attendu** :
  - Chaque cas refusé : `refus.comptes.nom_obligatoire` (« Le nom est obligatoire. ») ; base inchangée (`users`,
    `identifiants`, `affectations`, `autorisations_affectations`, `journal_audit` et `actions_traitees_de_la_societe`
    comptées avant et après).
  - Le contrôle « aucun caractère visible » est une expression qui ne dépend pas de la locale (`[[:space:]]` ne suffit
    pas ; décision du coordinateur du 08/12/2026) ; la règle de la base `users_nom_non_vide` refuse les mêmes noms
    (voir `tests/Feature/Authorization/ReglesDeLaBase/UserTest` · `test_users_nom_non_vide`).
  - Chaque cas permis : le compte est créé avec le nom tel quel, sans espaces de début ni de fin.
- **Variantes d'isolation** : sans objet : la saisie ne dit rien d'une autre société.

### `tests/Feature/Authorization/CreerUnCompteTest` · `test_aucun_membre_dans_un_cabinet`

- **Lot** : L12
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Compte de membre : un compte de responsable,
  - `cahier/2` · `users.users_role_coherent_avec_les_droits`
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; une société K de type « Cabinet d'expertise comptable »
    (`Societe::factory()->cabinet()`), son établissement K1 et son propriétaire PK.
- **Geste** : PK appelle `POST /app/{etablissement}/equipe` (panneau de l'établissement) ou `POST
  /societe/{societe}/comptes` (espace de la société), avec l'en-tête du jeton de la demande (rôle `vendeur`, puis
  `responsable`, `observateur`) dans K1.
- **Résultat attendu** :
  - Chaque rôle : `refus.comptes.pas_de_membre_dans_un_cabinet` (« Un cabinet d’expertise comptable n’a ni
    responsable, ni vendeur, ni observateur. ») ; base inchangée (`users`, `identifiants`, `affectations`,
    `autorisations_affectations`, `journal_audit` et `actions_traitees_de_la_societe` comptées avant et après).
  - L'équipe d'un cabinet se compose de membres du cabinet (L46).
- **Variantes d'isolation** :
  - Autre société : PK (cabinet K) vise A1 par son uuid : `page.introuvable` (« Page introuvable. »), HTTP 404, la
    même réponse qu'un uuid qui n'existe pas ; rien n'est créé.

### `tests/Feature/Authorization/CreerUnCompteTest` · `test_rejeu_rend_l_identifiant_a_qui_le_lit`

- **Lot** : L12
- **Groupe** : aucun.
- **Règles protégées** :
  - `paiements-et-avoirs.md` · Une demande répétée après une réponse perdue renvoie
  - `comptes-et-equipe.md` · Il ne se montre qu'à la personne, au
  - `comptes-et-equipe.md` · Une demande de création répétée après une réponse
  - `paiements-et-avoirs.md` · Demandes répétées : chaque émission, vente à la
  - `CLAUDE.md` · Chaque émission, vente à la caisse, émission de
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; AT avec `societe.responsables.nommer`.
  - Cas : une demande de création traitée, sa réponse perdue, puis la même demande (même jeton, même contenu, même
    compte) par P (vendeur de A1), par R (vendeur de A1), par AT (responsable de A1 qu'il a créé) ; R a créé un
    vendeur que P a nommé responsable depuis, puis R rejoue.
- **Geste** : rejouer `POST /app/{etablissement}/equipe` (panneau de l'établissement) ou `POST
  /societe/{societe}/comptes` (espace de la société), avec l'en-tête du jeton de la demande avec le même jeton.
- **Résultat attendu** :
  - P, R pour son vendeur, AT pour son responsable : la même réponse qu'à la première demande (identifiant, rôle
    d'aujourd'hui, nom relu sur la ligne du compte, uuid de l'établissement), sans rien écrire (`users`,
    `identifiants`, `affectations`, journal d'audit et séquences comptés avant et après).
  - R après la nomination de son ancien vendeur : `page.introuvable` (« Page introuvable. »), HTTP 404, la même
    réponse qu'un uuid qui n'existe pas ; l'identifiant, qui est aussi le premier mot de passe, ne sort jamais par le
    rejeu hors de la vue de celui qui rejoue.
  - Le rejeu passe d'abord les mêmes contrôles de portée et d'autorisation qu'une demande neuve.
- **Variantes d'isolation** :
  - Autre société : P de B envoie le même jeton dans B : une demande neuve de B, rien de A n'est rendu.
  - Autre compte : un autre compte de A envoie le même jeton et le même contenu : `refus.jeton.autre_demande` (« Cette
    demande a déjà été envoyée avec un autre contenu. Rechargez la page. ») ; il ne reçoit rien de la première
    réponse, ni l'identifiant.
  - Compte d'un cabinet (L46 ajoute la variante) : CP et CS du cabinet C, lié à A, tentent le rejeu sur une ligne de A
    depuis l'espace du cabinet : `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse qu'un uuid qui
    n'existe pas ; aucun compte d'un cabinet n'ouvre l'espace de la société ni un établissement de A.

### `tests/Feature/Authorization/CreerUnCompteTest` · `test_meme_jeton_autre_contenu_refuse`

- **Lot** : L12
- **Groupe** : aucun.
- **Règles protégées** :
  - `paiements-et-avoirs.md` · Le même jeton avec une demande différente est
  - `cahier/2` · `identifiants.identifiants_societe_id_jeton_de_creation_unique`
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; une création traitée au jeton J.
- **Geste** : P rappelle `POST /app/{etablissement}/equipe` (panneau de l'établissement) ou `POST
  /societe/{societe}/comptes` (espace de la société), avec l'en-tête du jeton de la demande avec J et un autre nom,
  puis un autre rôle.
- **Résultat attendu** :
  - `refus.jeton.autre_demande` (« Cette demande a déjà été envoyée avec un autre contenu. Rechargez la page. ») ;
    base inchangée (`users`, `identifiants`, `affectations`, `autorisations_affectations`, `journal_audit` et
    `actions_traitees_de_la_societe` comptées avant et après).
- **Variantes d'isolation** :
  - Le même jeton J dans B (P de B) : une demande neuve, permise (le jeton est unique dans la société).

### `tests/Feature/Authorization/CreerUnCompteConcurrenceTest` · `test_demande_repetee_ne_cree_qu_un_compte`

- **Lot** : L12
- **Groupe** : `concurrence`.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Une demande de création répétée après une réponse
  - `paiements-et-avoirs.md` · Une demande répétée après une réponse perdue renvoie
  - `cahier/2` · `identifiants.identifiants_societe_id_jeton_de_creation_unique`
  - `cahier/2` · `actions_traitees_de_la_societe.actions_traitees_de_la_societe_societe_id_jeton_unique`
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; `DatabaseMigrations` ; deux connexions réelles à PostgreSQL.
- **Geste** : deux processus envoient en même temps la même demande de `POST /app/{etablissement}/equipe` (panneau de
  l'établissement) ou `POST /societe/{societe}/comptes` (espace de la société), avec l'en-tête du jeton de la demande
  (même jeton, même contenu, même compte P).
- **Résultat attendu** :
  - Un seul compte, un seul identifiant, une seule affectation, une seule entrée au journal ; l'une des deux réponses
    est la création, l'autre le résultat enregistré (même identifiant) ou l'attente de la première, jamais une erreur
    technique ni un second compte.
- **Variantes d'isolation** :
  - La même course dans A et dans B au même jeton : deux comptes, un par société.

### `tests/Feature/Authorization/CreerUnAdministrateurTest` · `test_proprietaire_cree_un_administrateur_de_tous_les_etablissements`

- **Lot** : L12 ; L46 ajoute la variante du cabinet ; L50 celle de l'expert-comptable déclaré.
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Administrateurs : seul le propriétaire les crée et
  - `comptes-et-equipe.md` · Le propriétaire est prévenu de chaque compte qu'il
  - `comptes-et-equipe.md` · Premier mot de passe : un compte créé
  - `comptes-et-equipe.md` · Pour un vendeur ou un observateur, ce mot
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
- **Geste** : P appelle `POST /societe/{societe}/administrateurs` (espace de la société), avec le jeton de la demande
  (nom « Lucie Fontaine », portée « tous », autorisations de la société par défaut).
- **Résultat attendu** :
  - Un compte `administrateur` de A, son identifiant, une seule affectation sans établissement (`etablissement_id`
    vide : tous les établissements, présents et futurs), l'autorisation `societe.etablissements.gerer` (le défaut) ;
    premier mot de passe : l'identifiant, à changer à la première connexion ; entrée au journal d'audit.
  - Réponse : l'identifiant et le nom, rien d'autre ; `confirmation.administrateur.creer` (« Administrateur Lucie
    Fontaine créé. Son identifiant est <identifiant> ; c’est aussi son premier mot de passe, à lui remettre en main
    propre. »).
- **Variantes d'isolation** :
  - Autre société : P de B appelle la route de création d'un administrateur avec l'uuid de A : `page.introuvable` («
    Page introuvable. »), HTTP 404, la même réponse qu'un uuid qui n'existe pas ; rien n'est créé.
  - Compte d'un cabinet (L46 ajoute la variante) : CP et CS du cabinet C, lié à A, tentent la création d'un
    administrateur sur une ligne de A depuis l'espace du cabinet : `page.introuvable` (« Page introuvable. »), HTTP
    404, la même réponse qu'un uuid qui n'existe pas ; aucun compte d'un cabinet n'ouvre l'espace de la société ni un
    établissement de A.
  - Expert-comptable déclaré (L50 ajoute la variante) : EC de B tente la création d'un administrateur dans l'espace de
    la société de B : une ligne hors de sa portée rend `page.introuvable` (« Page introuvable. »), HTTP 404, la même
    réponse qu'un uuid qui n'existe pas ; dans sa portée, le refus d'autorisation du geste ; rien de B n'est écrit.

### `tests/Feature/Authorization/CreerUnAdministrateurTest` · `test_administrateur_d_une_selection`

- **Lot** : L12
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Administrateurs : seul le propriétaire les crée et
  - `isolation-et-lectures.md` · la liste et le tableau de bord des
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
- **Geste** : P appelle `POST /societe/{societe}/administrateurs` (espace de la société), avec le jeton de la demande
  avec la sélection {A1}, puis {A1, A2}.
- **Résultat attendu** :
  - Une affectation par établissement choisi, sans rôle ; l'administrateur n'ouvre que ces établissements ; la liste
    des établissements et des membres de l'espace de la société ne lui montre que sa portée.
- **Variantes d'isolation** :
  - Autre société : P de A met l'uuid de B1 dans la sélection : `page.introuvable` (« Page introuvable. »), HTTP 404,
    la même réponse qu'un uuid qui n'existe pas ; rien n'est créé, rien de B n'est lu.

### `tests/Feature/Authorization/CreerUnAdministrateurTest` · `test_seul_le_proprietaire_cree_un_administrateur`

- **Lot** : L12 ; L46 ajoute la variante du cabinet ; L50 celle de l'expert-comptable déclaré.
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Administrateurs : seul le propriétaire les crée et
  - `comptes-et-equipe.md` · Il n'a jamais les droits de la société
  - `comptes-et-equipe.md` · Gestes réservés au propriétaire : connecter la plateforme
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
- **Geste** : AT, AS, R, V, O appellent `POST /societe/{societe}/administrateurs` (espace de la société), avec le
  jeton de la demande.
- **Résultat attendu** :
  - AT et AS : `refus.autorisation` (autorisation `proprietaire`, « Votre compte n’a pas l’autorisation « Propriétaire
    de la société ». »), HTTP 403 ; R, V, O, qui n'ont pas l'espace de la société : `page.pas_ouverte` (« Cette page
    n’est pas ouverte à votre compte. »), HTTP 403 ; base inchangée.
- **Variantes d'isolation** :
  - Compte d'un cabinet (L46 ajoute la variante) : CP et CS du cabinet C, lié à A, tentent la création d'un
    administrateur sur une ligne de A depuis l'espace du cabinet : `page.introuvable` (« Page introuvable. »), HTTP
    404, la même réponse qu'un uuid qui n'existe pas ; aucun compte d'un cabinet n'ouvre l'espace de la société ni un
    établissement de A.
  - Expert-comptable déclaré (L50 ajoute la variante) : EC de B tente la création d'un administrateur dans l'espace de
    la société de B : une ligne hors de sa portée rend `page.introuvable` (« Page introuvable. »), HTTP 404, la même
    réponse qu'un uuid qui n'existe pas ; dans sa portée, le refus d'autorisation du geste ; rien de B n'est écrit.

### `tests/Feature/Authorization/CreerUnAdministrateurTest` · `test_portee_sans_etablissement`

- **Lot** : L12
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Administrateurs : seul le propriétaire les crée et
  - `cahier/2` · `users.users_administrateur_avec_une_portee`
  - `cahier/2` · `affectations.affectations_portee_de_l_administrateur`
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
- **Geste** : P appelle `POST /societe/{societe}/administrateurs` (espace de la société), avec le jeton de la demande
  avec une sélection vide.
- **Résultat attendu** :
  - `refus.administrateurs.portee_vide` (« Choisissez au moins un établissement. ») ; aucun compte ni identifiant
    créé.
  - Défense en base : la même écriture sans le précontrôle est refusée par le déclencheur différé
    `users_administrateur_avec_une_portee` à la validation (voir son test de `ReglesDeLaBase`).
- **Variantes d'isolation** : sans objet : la saisie ne dit rien d'une autre société.

### `tests/Feature/Authorization/CreerUnAdministrateurTest` · `test_parametres_de_la_societe_seulement_avec_l_acces_a_tous`

- **Lot** : L12
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Administrateurs : seul le propriétaire les crée et
  - `cahier/2` · `autorisations_societe.autorisations_societe_parametres_avec_tous`
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
- **Geste** : P appelle `POST /societe/{societe}/administrateurs` (espace de la société), avec le jeton de la demande
  avec la sélection {A1} et `societe.parametres.gerer`, puis la portée « tous » et la même autorisation.
- **Résultat attendu** :
  - Sélection : `refus.administrateurs.parametres_avec_tous` (« Seul un administrateur de tous les établissements peut
    gérer les paramètres de la société. ») ; rien n'est créé.
  - Tous : créé, avec l'autorisation.
- **Variantes d'isolation** : sans objet : la saisie ne dit rien d'une autre société.

### `tests/Feature/Authorization/CreerUnAdministrateurTest` · `test_aucun_administrateur_dans_un_cabinet`

- **Lot** : L12
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Administrateurs : seul le propriétaire les crée et
  - `comptes-et-equipe.md` · Compte de membre : un compte de responsable,
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; une société K de type cabinet et son propriétaire PK.
- **Geste** : PK appelle `POST /societe/{societe}/administrateurs` (espace de la société), avec le jeton de la
  demande.
- **Résultat attendu** :
  - `refus.administrateurs.pas_dans_un_cabinet` (« Un cabinet d’expertise comptable n’a pas d’administrateur. ») ;
    rien n'est créé.
- **Variantes d'isolation** : sans objet : K n'a aucune donnée de A.

### `tests/Feature/Authorization/CreerUnAdministrateurTest` · `test_nom_obligatoire`

- **Lot** : L12
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Administrateurs : seul le propriétaire les crée et
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
  - Cas : nom vide, fait d'espaces, fait seulement d'espaces insécables (U+00A0, U+202F, U+2007), 256 caractères ;
    permis : 255 caractères.
- **Geste** : P appelle `POST /societe/{societe}/administrateurs` (espace de la société), avec le jeton de la demande
  avec chaque nom.
- **Résultat attendu** :
  - Chaque cas refusé : `refus.comptes.nom_obligatoire` (« Le nom est obligatoire. ») ; rien n'est créé. Le cas permis
    crée le compte.
- **Variantes d'isolation** : sans objet : la saisie ne dit rien d'une autre société.

### `tests/Feature/Authorization/CreerUnAdministrateurTest` · `test_rejeu_et_autre_contenu`

- **Lot** : L12
- **Groupe** : aucun.
- **Règles protégées** :
  - `paiements-et-avoirs.md` · Une demande répétée après une réponse perdue renvoie
  - `paiements-et-avoirs.md` · Le même jeton avec une demande différente est
  - `paiements-et-avoirs.md` · Les autres gestes sont protégés par leur état
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; une création d'administrateur traitée au jeton J, réponse
    perdue.
- **Geste** : P rejoue `POST /societe/{societe}/administrateurs` (espace de la société), avec le jeton de la demande
  avec J et le même contenu, puis avec J et un autre nom.
- **Résultat attendu** :
  - Même contenu : la même réponse (identifiant, nom), rien n'est écrit.
  - Autre contenu : `refus.jeton.autre_demande` (« Cette demande a déjà été envoyée avec un autre contenu. Rechargez
    la page. ») ; rien n'est écrit.
- **Variantes d'isolation** :
  - AT rejoue J : `refus.autorisation` (autorisation `proprietaire`, « Votre compte n’a pas l’autorisation «
    Propriétaire de la société ». »), HTTP 403 (le rejeu passe les contrôles d'une demande neuve).
  - Autre société : P de B envoie, dans B, une demande au même jeton que J : c'est une demande neuve de B, traitée
    comme telle ; rien de A n'est lu ni rejoué.

### `tests/Feature/Authorization/PorteeDUnAdministrateurTest` · `test_seul_le_proprietaire_change_la_portee`

- **Lot** : L12 ; L46 ajoute la variante du cabinet ; L50 celle de l'expert-comptable déclaré.
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Administrateurs : seul le propriétaire les crée et
  - `comptes-et-equipe.md` · Personne ne modifie ses propres droits ni ceux
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
- **Geste** : P change la portée de AS ({A1} vers {A1, A2}) par `PUT
  /societe/{societe}/administrateurs/{compte}/portee` ; AT tente la même chose.
- **Résultat attendu** :
  - P : la portée change, `confirmation.administrateur.portee` (« Les établissements de l’administrateur sont
    enregistrés. ») ; entrée au journal d'audit avec l'ancienne et la nouvelle portée.
  - AT : `refus.autorisation` (autorisation `proprietaire`, « Votre compte n’a pas l’autorisation « Propriétaire de la
    société ». »), HTTP 403 ; AS sur lui-même : `refus.comptes.ni_soi_ni_le_proprietaire` (« Ce geste ne vise ni votre
    propre compte, ni celui du propriétaire. »).
- **Variantes d'isolation** :
  - Autre société : P de B vise le compte AS de A par son uuid : `page.introuvable` (« Page introuvable. »), HTTP 404,
    la même réponse qu'un uuid qui n'existe pas ; rien de A n'est écrit ni lu.
  - Compte d'un cabinet (L46 ajoute la variante) : CP et CS du cabinet C, lié à A, tentent le changement de portée sur
    une ligne de A depuis l'espace du cabinet : `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse
    qu'un uuid qui n'existe pas ; aucun compte d'un cabinet n'ouvre l'espace de la société ni un établissement de A.
  - Expert-comptable déclaré (L50 ajoute la variante) : EC de B tente le changement de portée dans l'espace de la
    société de B : une ligne hors de sa portée rend `page.introuvable` (« Page introuvable. »), HTTP 404, la même
    réponse qu'un uuid qui n'existe pas ; dans sa portée, le refus d'autorisation du geste ; rien de B n'est écrit.

### `tests/Feature/Authorization/PorteeDUnAdministrateurTest` · `test_compte_qui_n_est_pas_administrateur`

- **Lot** : L12
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Administrateurs : seul le propriétaire les crée et
  - `cahier/2` · `autorisations_societe.autorisations_societe_administrateur_seul`
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
- **Geste** : P appelle `PUT /societe/{societe}/administrateurs/{compte}/portee` sur R, puis sur V.
- **Résultat attendu** :
  - `refus.administrateurs.pas_un_administrateur` (« Ce compte n’est pas un administrateur. ») ; rien ne change.
- **Variantes d'isolation** :
  - Autre société : P de B vise le compte de A par son uuid : `page.introuvable` (« Page introuvable. »), HTTP 404, la
    même réponse qu'un uuid qui n'existe pas ; rien de A n'est écrit ni lu.

### `tests/Feature/Authorization/PorteeDUnAdministrateurTest` · `test_portee_sans_etablissement`

- **Lot** : L12
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Administrateurs : seul le propriétaire les crée et
  - `cahier/2` · `affectations.affectations_portee_de_l_administrateur`
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
- **Geste** : P appelle `PUT /societe/{societe}/administrateurs/{compte}/portee` sur AS avec une sélection vide.
- **Résultat attendu** :
  - `refus.administrateurs.portee_vide` (« Choisissez au moins un établissement. ») ; la portée de AS reste {A1}.
- **Variantes d'isolation** : sans objet : la saisie ne dit rien d'une autre société.

### `tests/Feature/Authorization/PorteeDUnAdministrateurTest` · `test_changement_de_portee_supprime_puis_insere`

- **Lot** : L12
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Administrateurs : seul le propriétaire les crée et
  - `cahier/2` · `affectations.affectations_user_id_etablissement_id_unique`
  - `cahier/2` · `affectations.affectations_etablissement_jamais_change`
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
- **Geste** : P change la portée de AS de {A1} à {A2}, puis à {A1, A2}, par `PUT
  /societe/{societe}/administrateurs/{compte}/portee`.
- **Résultat attendu** :
  - Les affectations de la portée d'avant sont supprimées et celles de la nouvelle insérées, jamais déplacées
    (`affectations_etablissement_jamais_change` n'est jamais atteinte) ; aucune paire (compte, établissement) en
    double ; AS n'ouvre plus A1 à la requête suivante.
- **Variantes d'isolation** :
  - Autre société : P de B vise le compte AS de A par son uuid : `page.introuvable` (« Page introuvable. »), HTTP 404,
    la même réponse qu'un uuid qui n'existe pas ; rien de A n'est écrit ni lu.

### `tests/Feature/Authorization/PorteeDUnAdministrateurTest` · `test_tous_les_etablissements_en_une_affectation`

- **Lot** : L12
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Administrateurs : seul le propriétaire les crée et
  - `cahier/2` · `affectations.affectations_une_globale`
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
- **Geste** : P passe AS à « tous » par `PUT /societe/{societe}/administrateurs/{compte}/portee`, puis de nouveau à «
  tous ».
- **Résultat attendu** :
  - Une seule affectation sans établissement ; la seconde demande ne crée rien de plus (état déjà atteint, sans
    seconde affectation globale).
- **Variantes d'isolation** : sans objet : la portée ne lit que la société de A.

### `tests/Feature/Authorization/PorteeDUnAdministrateurTest` · `test_sans_l_acces_a_tous_les_parametres_de_la_societe_partent`

- **Lot** : L12
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Administrateurs : seul le propriétaire les crée et
  - `cahier/2` · `autorisations_societe.autorisations_societe_parametres_avec_tous`
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; AT avec `societe.parametres.gerer`.
- **Geste** : P passe AT de « tous » à {A1} par `PUT /societe/{societe}/administrateurs/{compte}/portee`.
- **Résultat attendu** :
  - Dans la même transaction, `societe.parametres.gerer` est retirée à AT ; les autres autorisations de la société
    restent ; entrée au journal d'audit qui nomme l'autorisation retirée.
- **Variantes d'isolation** : sans objet : la portée ne lit que la société de A.

### `tests/Feature/Authorization/PorteeDUnAdministrateurTest` · `test_portee_modifiable_dans_un_etablissement_ferme`

- **Lot** : L12
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Administrateurs : seul le propriétaire les crée et
  - `comptes-et-equipe.md` · Les comptes d'un établissement cédé ou fermé définitivement
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; A2 fermé temporairement.
- **Geste** : P ajoute A2 à la portée de AS par `PUT /societe/{societe}/administrateurs/{compte}/portee`, puis l'en
  retire.
- **Résultat attendu** :
  - Les deux changements passent : la portée d'un administrateur reste modifiable dans un établissement fermé (seules
    les affectations avec un rôle sont gardées par `affectations_dans_un_etablissement_ouvert` ; décision du
    coordinateur du 08/12/2026).
- **Variantes d'isolation** :
  - Autre société : P de B vise l'établissement fermé de A par son uuid : `page.introuvable` (« Page introuvable. »),
    HTTP 404, la même réponse qu'un uuid qui n'existe pas ; rien de A n'est écrit ni lu.

### `tests/Feature/Authorization/ModifierUnCompteTest` · `test_vendeur_devient_observateur_et_inversement`

- **Lot** : L12 ; L46 ajoute la variante du cabinet ; L50 celle de l'expert-comptable déclaré.
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Changement de rôle : il garde le compte,
  - `comptes-et-equipe.md` · Il s'inscrit au journal d'audit avec l'ancien et
  - `comptes-et-equipe.md` · Vendeurs et observateurs : seuls le propriétaire et
  - `comptes-et-equipe.md` · Pour eux, le rôle n'est qu'un modèle qui
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
- **Geste** : R passe V à `observateur` par `PUT /app/{etablissement}/equipe/{compte}/role` ou `PUT
  /societe/{societe}/comptes/{compte}/role`, puis le repasse à `vendeur` ; P fait de même.
- **Résultat attendu** :
  - Le compte, son identifiant et son historique restent ; l'affectation change de rôle ; les cases « jamais au
    vendeur » et, pour un observateur, « Charges : déposer mes notes de frais » sont retirées dans le même geste ;
    entrée au journal d'audit avec l'ancien et le nouveau rôle, la date et l'auteur ; `confirmation.compte.modifier`
    (« Le rôle du compte est modifié. »).
- **Variantes d'isolation** :
  - Autre établissement : R, sur le compte V2 de A2 : `page.introuvable` (« Page introuvable. »), HTTP 404, la même
    réponse qu'un uuid qui n'existe pas, avant tout contrôle d'autorisation ; rien ne dit que la ligne existe.
  - Autre société : P de B vise le compte V de A par son uuid : `page.introuvable` (« Page introuvable. »), HTTP 404,
    la même réponse qu'un uuid qui n'existe pas ; rien de A n'est écrit ni lu.
  - AT, AS : `refus.autorisation` (autorisation `equipe.vendeurs_observateurs`, « Votre compte n’a pas l’autorisation
    « Gérer les vendeurs et les observateurs de l’établissement ». »), HTTP 403 ; V et O : `refus.autorisation`
    (autorisation `equipe.vendeurs_observateurs`, « Votre compte n’a pas l’autorisation « Gérer les vendeurs et les
    observateurs de l’établissement ». »), HTTP 403.
  - Compte d'un cabinet (L46 ajoute la variante) : CP et CS du cabinet C, lié à A, tentent le changement de rôle sur
    une ligne de A depuis l'espace du cabinet : `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse
    qu'un uuid qui n'existe pas ; aucun compte d'un cabinet n'ouvre l'espace de la société ni un établissement de A.

### `tests/Feature/Authorization/ModifierUnCompteTest` · `test_seul_le_proprietaire_change_un_responsable_ou_un_administrateur`

- **Lot** : L12 ; L46 ajoute la variante du cabinet ; L50 celle de l'expert-comptable déclaré.
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Administrateurs : seul le propriétaire les crée et
  - `comptes-et-equipe.md` · Il ne suspend, ne réactive ni ne rétrograde
  - `comptes-et-equipe.md` · Il ne crée, ne nomme ni ne retire
  - `comptes-et-equipe.md` · Changement de rôle : il garde le compte,
  - `comptes-et-equipe.md` · Un vendeur devient responsable de son établissement ou
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
  - Cas : R → vendeur, R → observateur, V → administrateur, AS → vendeur (dans A1, l'établissement de son
    identifiant).
- **Geste** : P, puis AT, puis R appellent `PUT /app/{etablissement}/equipe/{compte}/role` ou `PUT
  /societe/{societe}/comptes/{compte}/role` pour chaque cas.
- **Résultat attendu** :
  - P : chaque changement passe ; l'administrateur devenu membre l'est dans l'établissement de son identifiant ; le
    vendeur devenu administrateur reçoit une portée choisie par P.
  - AT et R : `refus.autorisation` (autorisation `proprietaire`, « Votre compte n’a pas l’autorisation « Propriétaire
    de la société ». »), HTTP 403 ; base inchangée.
- **Variantes d'isolation** :
  - Autre société : P de B vise le compte de A par son uuid : `page.introuvable` (« Page introuvable. »), HTTP 404, la
    même réponse qu'un uuid qui n'existe pas ; rien de A n'est écrit ni lu.
  - Compte d'un cabinet (L46 ajoute la variante) : CP et CS du cabinet C, lié à A, tentent le changement de rôle sur
    une ligne de A depuis l'espace du cabinet : `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse
    qu'un uuid qui n'existe pas ; aucun compte d'un cabinet n'ouvre l'espace de la société ni un établissement de A.
  - Expert-comptable déclaré (L50 ajoute la variante) : EC de B tente le changement de rôle dans l'espace de la
    société de B : une ligne hors de sa portée rend `page.introuvable` (« Page introuvable. »), HTTP 404, la même
    réponse qu'un uuid qui n'existe pas ; dans sa portée, le refus d'autorisation du geste ; rien de B n'est écrit.

### `tests/Feature/Authorization/ModifierUnCompteTest` · `test_changement_de_role_garde_le_compte_et_s_inscrit_au_journal`

- **Lot** : L12
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Changement de rôle : il garde le compte,
  - `comptes-et-equipe.md` · Il s'inscrit au journal d'audit avec l'ancien et
  - `comptes-et-equipe.md` · Identifiant de connexion : chaque compte, propriétaire compris,
  - `comptes-et-equipe.md` · L'historique garde le nom de chaque personne tel
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; V a déjà des ventes de démonstration au journal d'audit
    (entrées de A1 à son nom).
- **Geste** : P passe V à `observateur` par `PUT /app/{etablissement}/equipe/{compte}/role` ou `PUT
  /societe/{societe}/comptes/{compte}/role`, puis renomme V.
- **Résultat attendu** :
  - Même `users.id`, même identifiant, mêmes entrées au journal à son ancien nom ; une entrée nouvelle avec l'ancien
    et le nouveau rôle, la date (UTC) et l'auteur ; le nom gardé par chaque entrée est celui du moment du geste.
- **Variantes d'isolation** :
  - Autre société : P de B vise le compte V de A par son uuid : `page.introuvable` (« Page introuvable. »), HTTP 404,
    la même réponse qu'un uuid qui n'existe pas ; rien de A n'est écrit ni lu.

### `tests/Feature/Authorization/ModifierUnCompteTest` · `test_changement_de_role_retire_ce_qui_ne_va_plus`

- **Lot** : L12
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Pour eux, le rôle n'est qu'un modèle qui
  - `comptes-et-equipe.md` · « Charges : déposer mes notes de frais
  - `cahier/2` · `affectations.affectations_coherentes_avec_le_role`
  - `cahier/2` · `users.users_role_coherent_avec_les_droits`
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; V a « Charges : déposer mes notes de frais » ; AS a
    `societe.responsables.nommer`.
- **Geste** : P passe V à `observateur` puis AS à `vendeur` (dans A1) par `PUT
  /app/{etablissement}/equipe/{compte}/role` ou `PUT /societe/{societe}/comptes/{compte}/role`.
- **Résultat attendu** :
  - V : la case des notes de frais part dans le même geste ; aucune case « jamais à l'observateur » ne reste.
  - AS : ses autorisations de la société et ses affectations sans rôle partent ; il garde son compte et son
    identifiant ; la base n'est jamais atteinte (les déclencheurs `affectations_coherentes_avec_le_role` et
    `users_role_coherent_avec_les_droits` refuseraient l'état intermédiaire).
- **Variantes d'isolation** :
  - Autre société : P de B vise le compte de A par son uuid : `page.introuvable` (« Page introuvable. »), HTTP 404, la
    même réponse qu'un uuid qui n'existe pas ; rien de A n'est écrit ni lu.

### `tests/Feature/Authorization/ModifierUnCompteTest` · `test_membre_reste_dans_l_etablissement_de_son_identifiant`

- **Lot** : L12
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Compte de membre : un compte de responsable,
  - `comptes-et-equipe.md` · Un vendeur devient responsable de son établissement ou
  - `cahier/2` · `affectations.affectations_un_etablissement_par_membre`
  - `cahier/2` · `identifiants.garde_identifiants`
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; l'identifiant de AS porte l'établissement A1.
- **Geste** : P passe AS à `vendeur` en visant A2 par `PUT /app/{etablissement}/equipe/{compte}/role` ou `PUT
  /societe/{societe}/comptes/{compte}/role`, puis en visant A1.
- **Résultat attendu** :
  - A2 : `refus.comptes.etablissement_de_l_identifiant` (« Un compte reste dans l’établissement de son identifiant. »)
    ; rien ne change.
  - A1 : AS devient vendeur de A1, une seule affectation avec un rôle.
- **Variantes d'isolation** :
  - Autre société : P de A passe AS à `vendeur` en visant B1 par son uuid : `page.introuvable` (« Page introuvable.
    »), HTTP 404, la même réponse qu'un uuid qui n'existe pas ; rien ne change.

### `tests/Feature/Authorization/ModifierUnCompteTest` · `test_meme_role`

- **Lot** : L12
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Changement de rôle : il garde le compte,
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
- **Geste** : P passe V à `vendeur` par `PUT /app/{etablissement}/equipe/{compte}/role` ou `PUT
  /societe/{societe}/comptes/{compte}/role`.
- **Résultat attendu** :
  - `refus.comptes.meme_role` (« Ce compte a déjà ce rôle. ») ; aucune entrée au journal.
- **Variantes d'isolation** :
  - Autre société : P de B vise le compte V de A par son uuid : `page.introuvable` (« Page introuvable. »), HTTP 404,
    la même réponse qu'un uuid qui n'existe pas ; rien de A n'est écrit ni lu.

### `tests/Feature/Authorization/ModifierUnCompteTest` · `test_responsable_par_son_geste`

- **Lot** : L12
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Un vendeur devient responsable de son établissement ou
  - `comptes-et-equipe.md` · Sa nomination prend effet aussitôt ; le propriétaire
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
- **Geste** : P passe V à `responsable` par `PUT /app/{etablissement}/equipe/{compte}/role` ou `PUT
  /societe/{societe}/comptes/{compte}/role`.
- **Résultat attendu** :
  - `refus.comptes.nommer_par_son_geste` (« Un vendeur ou un observateur devient responsable par « Nommer responsable
    ». ») ; un membre devient responsable par « Nommer responsable », qui garde l'état d'avant (voir
    `NommerUnResponsableTest`).
- **Variantes d'isolation** : sans objet : le refus ne lit que le compte visé.

### `tests/Feature/Authorization/ModifierUnCompteTest` · `test_role_de_l_expert_comptable_fixe`

- **Lot** : L50 (le compte de l'expert-comptable déclaré naît en L50).
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Changement de rôle : il garde le compte,
  - `cahier/2` · `users.users_expert_comptable_de_sa_declaration`
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; EC de B.
- **Geste** : P de B passe EC à `administrateur` par `PUT /app/{etablissement}/equipe/{compte}/role` ou `PUT
  /societe/{societe}/comptes/{compte}/role`.
- **Résultat attendu** :
  - `refus.comptes.role_fixe` (« Le rôle de ce compte ne se change pas. ») ; rien ne change.
- **Variantes d'isolation** :
  - Autre société : P de A change le rôle du compte EC de B par son uuid : `page.introuvable` (« Page introuvable. »),
    HTTP 404, la même réponse qu'un uuid qui n'existe pas ; rien de B n'est écrit ni lu.

### `tests/Feature/Authorization/ModifierUnCompteTest` · `test_role_inconnu_saisie_forgee`

- **Lot** : L12
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Changement de rôle : il garde le compte,
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
- **Geste** : P envoie `role = gerant` par `PUT /app/{etablissement}/equipe/{compte}/role` ou `PUT
  /societe/{societe}/comptes/{compte}/role`.
- **Résultat attendu** :
  - `ErreurTechnique` journalisée (saisie forgée), alerte `refus.base.structure` (« Cette opération n’a pas pu être
    enregistrée. Rien n’a été modifié. »), HTTP 422 ; rien ne change.
- **Variantes d'isolation** : sans objet : la saisie ne dit rien d'une autre société.

### `tests/Feature/Authorization/ModifierUnCompteTest` · `test_equipe_d_un_etablissement_ferme_ne_change_plus`

- **Lot** : L12
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Les comptes d'un établissement cédé ou fermé définitivement
  - `societe-et-etablissements.md` · Société ou établissement suspendu, fermé, résilié ou révoqué
  - `cahier/2` · `affectations.affectations_dans_un_etablissement_ouvert`
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; A2 avec R2 et V2, fermé temporairement, puis pour cessation.
- **Geste** : P passe V2 à `observateur` par `PUT /app/{etablissement}/equipe/{compte}/role` ou `PUT
  /societe/{societe}/comptes/{compte}/role`.
- **Résultat attendu** :
  - `refus.comptes.etablissement_ferme` (« Cet établissement est fermé : son équipe ne change plus. ») ; les comptes
    de A2 sont gardés tels quels.
- **Variantes d'isolation** :
  - Autre société : P de B vise le compte V2 de A par son uuid : `page.introuvable` (« Page introuvable. »), HTTP 404,
    la même réponse qu'un uuid qui n'existe pas ; rien de A n'est écrit ni lu.

### `tests/Feature/Authorization/ModifierUnCompteTest` · `test_vendeur_ne_devient_pas_administrateur_dans_un_etablissement_ferme`

- **Lot** : L12
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Un vendeur devient responsable de son établissement ou
  - `comptes-et-equipe.md` · Les comptes d'un établissement cédé ou fermé définitivement
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; A2 fermé temporairement, avec V2.
- **Geste** : P passe V2 à `administrateur` (portée {A1}) par `PUT /app/{etablissement}/equipe/{compte}/role` ou `PUT
  /societe/{societe}/comptes/{compte}/role`.
- **Résultat attendu** :
  - `refus.comptes.etablissement_ferme` (« Cet établissement est fermé : son équipe ne change plus. ») ; V2 reste
    vendeur de A2 (décision du coordinateur du 08/12/2026).
- **Variantes d'isolation** :
  - Autre société : P de B vise le compte V2 de A par son uuid : `page.introuvable` (« Page introuvable. »), HTTP 404,
    la même réponse qu'un uuid qui n'existe pas ; rien de A n'est écrit ni lu.

### `tests/Feature/Authorization/ChangerLeStatutDUnCompteTest` · `test_suspendre_reactiver_retirer_reintegrer`

- **Lot** : L12 ; L46 ajoute la variante du cabinet ; L50 celle de l'expert-comptable déclaré.
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Suspension et retrait : la suspension ou le
  - `comptes-et-equipe.md` · Un compte retiré garde son rôle et son
  - `comptes-et-equipe.md` · Retirer un compte de son établissement le retire
  - `comptes-et-equipe.md` · Un responsable gère (crée, coche, modifie, suspend, réactive,
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
- **Geste** : R suspend V, le réactive, le retire, le réintègre par `POST
  /app/{etablissement}/equipe/{compte}/<suspendre|reactiver|retirer|reintegrer>` ou sa route de l'espace de la
  société.
- **Résultat attendu** :
  - Chaque transition écrit le statut, `statut_change_par` = R et une entrée au journal d'audit ; suspendre et retirer
    ferment toutes les sessions de V (`numero_des_sessions` + 1, `remember_token` vide) ; réactiver et réintégrer ne
    les rouvrent pas ; retirer V de A1 le retire de la société ; le compte retiré garde son rôle et son établissement
    ; chaque confirmation du catalogue (`confirmation.compte.suspendre`, `…reactiver`, `…retirer`, `…reintegrer`).
- **Variantes d'isolation** :
  - Autre établissement : R, sur le compte V2 de A2 : `page.introuvable` (« Page introuvable. »), HTTP 404, la même
    réponse qu'un uuid qui n'existe pas, avant tout contrôle d'autorisation ; rien ne dit que la ligne existe.
  - Autre société : P de B vise le compte V de A par son uuid : `page.introuvable` (« Page introuvable. »), HTTP 404,
    la même réponse qu'un uuid qui n'existe pas ; rien de A n'est écrit ni lu.
  - Compte d'un cabinet (L46 ajoute la variante) : CP et CS du cabinet C, lié à A, tentent le changement de statut sur
    une ligne de A depuis l'espace du cabinet : `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse
    qu'un uuid qui n'existe pas ; aucun compte d'un cabinet n'ouvre l'espace de la société ni un établissement de A.
  - Expert-comptable déclaré (L50 ajoute la variante) : EC de B tente le changement de statut dans l'espace de la
    société de B : une ligne hors de sa portée rend `page.introuvable` (« Page introuvable. »), HTTP 404, la même
    réponse qu'un uuid qui n'existe pas ; dans sa portée, le refus d'autorisation du geste ; rien de B n'est écrit.

### `tests/Feature/Authorization/ChangerLeStatutDUnCompteTest` · `test_qui_change_le_statut_de_qui`

- **Lot** : L12 ; L46 ajoute la variante du cabinet ; L50 celle de l'expert-comptable déclaré.
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Il ne suspend, ne réactive ni ne rétrograde
  - `comptes-et-equipe.md` · Il ne crée, ne nomme ni ne retire
  - `comptes-et-equipe.md` · Un responsable gère (crée, coche, modifie, suspend, réactive,
  - `comptes-et-equipe.md` · Administrateurs : seul le propriétaire les crée et
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; AT avec `societe.responsables.nommer`, AS sans.
  - Matrice : auteur (P, AT, AS, R, V) × cible (R, V, O, AS) × geste (suspendre, réactiver, retirer, réintégrer).
- **Geste** : chaque auteur appelle `POST
  /app/{etablissement}/equipe/{compte}/<suspendre|reactiver|retirer|reintegrer>` ou sa route de l'espace de la
  société.
- **Résultat attendu** :
  - P : tout. R : V et O seulement ; sur un responsable ou un administrateur : `refus.autorisation` (autorisation
    `proprietaire`, « Votre compte n’a pas l’autorisation « Propriétaire de la société ». »), HTTP 403.
  - AT : retirer ou réintégrer R (dans sa portée), avec `societe.responsables.nommer` ; suspendre, réactiver R :
    `refus.autorisation` (autorisation `proprietaire`, « Votre compte n’a pas l’autorisation « Propriétaire de la
    société ». »), HTTP 403 ; V et O : `refus.autorisation` (autorisation `equipe.vendeurs_observateurs`, « Votre
    compte n’a pas l’autorisation « Gérer les vendeurs et les observateurs de l’établissement ». »), HTTP 403.
  - AS sans `societe.responsables.nommer` : retirer R : `refus.autorisation` (autorisation
    `societe.responsables.nommer`, « Votre compte n’a pas l’autorisation « Responsables : nommer et retirer les
    responsables de ses établissements, créer leur compte et leur redonner l’accès (un responsable a tous les droits
    de son établissement) ». »), HTTP 403.
  - V et O : `refus.autorisation` (autorisation `equipe.vendeurs_observateurs`, « Votre compte n’a pas l’autorisation
    « Gérer les vendeurs et les observateurs de l’établissement ». »), HTTP 403.
  - Chaque refus : base inchangée, sessions intactes.
- **Variantes d'isolation** :
  - Autre établissement : AS, sur le compte R2 de A2 : `page.introuvable` (« Page introuvable. »), HTTP 404, la même
    réponse qu'un uuid qui n'existe pas, avant tout contrôle d'autorisation ; rien ne dit que la ligne existe.
  - Autre société : P de B vise le compte de A par son uuid : `page.introuvable` (« Page introuvable. »), HTTP 404, la
    même réponse qu'un uuid qui n'existe pas ; rien de A n'est écrit ni lu.
  - Autorisation retirée : AT sans `societe.responsables.nommer` : `refus.autorisation` (autorisation
    `societe.responsables.nommer`, « Votre compte n’a pas l’autorisation « Responsables : nommer et retirer les
    responsables de ses établissements, créer leur compte et leur redonner l’accès (un responsable a tous les droits
    de son établissement) ». »), HTTP 403 ; base inchangée.
  - Compte d'un cabinet (L46 ajoute la variante) : CP et CS du cabinet C, lié à A, tentent le changement de statut sur
    une ligne de A depuis l'espace du cabinet : `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse
    qu'un uuid qui n'existe pas ; aucun compte d'un cabinet n'ouvre l'espace de la société ni un établissement de A.

### `tests/Feature/Authorization/ChangerLeStatutDUnCompteTest` · `test_decision_du_proprietaire_changee_par_lui_seul`

- **Lot** : L12
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Suspension et retrait : la suspension ou le
  - `comptes-et-equipe.md` · Personne ne modifie ses propres droits ni ceux
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; V suspendu par P (`parLeProprietaire()`).
- **Geste** : R réactive V par `POST /app/{etablissement}/equipe/{compte}/<suspendre|reactiver|retirer|reintegrer>` ou
  sa route de l'espace de la société ; puis P.
- **Résultat attendu** :
  - R : `refus.comptes.decision_du_proprietaire` (« Le propriétaire a décidé du statut de ce compte : lui seul peut le
    changer. ») ; P : V redevient actif.
- **Variantes d'isolation** :
  - Autre société : P de B vise le compte V de A par son uuid : `page.introuvable` (« Page introuvable. »), HTTP 404,
    la même réponse qu'un uuid qui n'existe pas ; rien de A n'est écrit ni lu.

### `tests/Feature/Authorization/ChangerLeStatutDUnCompteTest` · `test_ni_soi_ni_le_proprietaire`

- **Lot** : L12
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Personne ne modifie ses propres droits ni ceux
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
- **Geste** : R se suspend lui-même ; AT suspend P ; R redonne l'accès à P, par `POST
  /app/{etablissement}/equipe/{compte}/<suspendre|reactiver|retirer|reintegrer>` ou sa route de l'espace de la
  société.
- **Résultat attendu** :
  - Chaque fois : `refus.comptes.ni_soi_ni_le_proprietaire` (« Ce geste ne vise ni votre propre compte, ni celui du
    propriétaire. ») ; rien ne change.
- **Variantes d'isolation** : sans objet : le refus ne lit que le compte visé et l'auteur.

### `tests/Feature/Authorization/ChangerLeStatutDUnCompteTest` · `test_compte_deja_retire`

- **Lot** : L12
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Un compte retiré garde son rôle et son
  - `paiements-et-avoirs.md` · Les autres gestes sont protégés par leur état
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; V retiré.
- **Geste** : P suspend V, puis le retire de nouveau, puis lui redonne l'accès, par `POST
  /app/{etablissement}/equipe/{compte}/<suspendre|reactiver|retirer|reintegrer>` ou sa route de l'espace de la
  société.
- **Résultat attendu** :
  - Chaque fois : `refus.comptes.deja_retire` (« Ce compte est retiré. ») ; une demande répétée ne fait rien de plus.
- **Variantes d'isolation** :
  - Autre société : P de B vise le compte V de A par son uuid : `page.introuvable` (« Page introuvable. »), HTTP 404,
    la même réponse qu'un uuid qui n'existe pas ; rien de A n'est écrit ni lu.

### `tests/Feature/Authorization/ChangerLeStatutDUnCompteTest` · `test_suspendre_un_compte_qui_n_est_pas_actif`

- **Lot** : L12
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Suspension et retrait : la suspension ou le
  - `paiements-et-avoirs.md` · Les autres gestes sont protégés par leur état
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; V suspendu.
- **Geste** : P suspend V de nouveau par `POST
  /app/{etablissement}/equipe/{compte}/<suspendre|reactiver|retirer|reintegrer>` ou sa route de l'espace de la
  société.
- **Résultat attendu** :
  - `refus.comptes.pas_actif` (« Ce compte n’est pas actif. ») ; rien ne change, aucune entrée au journal.
- **Variantes d'isolation** :
  - Autre société : P de B vise le compte V de A par son uuid : `page.introuvable` (« Page introuvable. »), HTTP 404,
    la même réponse qu'un uuid qui n'existe pas ; rien de A n'est écrit ni lu.

### `tests/Feature/Authorization/ChangerLeStatutDUnCompteTest` · `test_reactiver_un_compte_qui_n_est_pas_suspendu`

- **Lot** : L12
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Suspension et retrait : la suspension ou le
  - `paiements-et-avoirs.md` · Les autres gestes sont protégés par leur état
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
- **Geste** : P réactive V (actif) par `POST
  /app/{etablissement}/equipe/{compte}/<suspendre|reactiver|retirer|reintegrer>` ou sa route de l'espace de la
  société.
- **Résultat attendu** :
  - `refus.comptes.pas_suspendu` (« Ce compte n’est pas suspendu. ») ; rien ne change.
- **Variantes d'isolation** :
  - Autre société : P de B vise le compte V de A par son uuid : `page.introuvable` (« Page introuvable. »), HTTP 404,
    la même réponse qu'un uuid qui n'existe pas ; rien de A n'est écrit ni lu.

### `tests/Feature/Authorization/ChangerLeStatutDUnCompteTest` · `test_reintegrer_un_compte_qui_n_est_pas_retire`

- **Lot** : L12
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Un compte retiré garde son rôle et son
  - `paiements-et-avoirs.md` · Les autres gestes sont protégés par leur état
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
- **Geste** : P réintègre V (actif) par `POST
  /app/{etablissement}/equipe/{compte}/<suspendre|reactiver|retirer|reintegrer>` ou sa route de l'espace de la
  société.
- **Résultat attendu** :
  - `refus.comptes.pas_retire` (« Ce compte n’est pas retiré. ») ; rien ne change.
- **Variantes d'isolation** :
  - Autre société : P de B vise le compte V de A par son uuid : `page.introuvable` (« Page introuvable. »), HTTP 404,
    la même réponse qu'un uuid qui n'existe pas ; rien de A n'est écrit ni lu.

### `tests/Feature/Authorization/ChangerLeStatutDUnCompteTest` · `test_reintegrer_suit_les_regles_de_la_creation`

- **Lot** : L12
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Un compte retiré garde son rôle et son
  - `comptes-et-equipe.md` · Les comptes d'un établissement cédé ou fermé définitivement
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; V2 retiré ; puis A2 fermé ; R retiré.
- **Geste** : R2 réintègre V2 ; P réintègre V2 après la fermeture de A2 ; AS (sans `societe.responsables.nommer`)
  réintègre R, par `POST /app/{etablissement}/equipe/{compte}/<suspendre|reactiver|retirer|reintegrer>` ou sa route de
  l'espace de la société.
- **Résultat attendu** :
  - R2 : V2 redevient actif. A2 fermé : `refus.comptes.etablissement_ferme` (« Cet établissement est fermé : son
    équipe ne change plus. »). AS : `refus.autorisation` (autorisation `societe.responsables.nommer`, « Votre compte
    n’a pas l’autorisation « Responsables : nommer et retirer les responsables de ses établissements, créer leur
    compte et leur redonner l’accès (un responsable a tous les droits de son établissement) ». »), HTTP 403.
- **Variantes d'isolation** :
  - Autre établissement : R, sur le compte V2 de A2 : `page.introuvable` (« Page introuvable. »), HTTP 404, la même
    réponse qu'un uuid qui n'existe pas, avant tout contrôle d'autorisation ; rien ne dit que la ligne existe.

### `tests/Feature/Authorization/RedonnerLAccesTest` · `test_absent_le_mot_de_passe_redevient_l_identifiant`

- **Lot** : L12 ; L46 ajoute la variante du cabinet ; L50 celle de l'expert-comptable déclaré.
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Accès perdu : il se redonne par le
  - `comptes-et-equipe.md` · La personne présente tape elle-même son nouveau mot
  - `comptes-et-equipe.md` · Chaque renouvellement ferme toutes les sessions du compte,
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
- **Geste** : R redonne l'accès à V, absent, par `POST /app/{etablissement}/equipe/{compte}/acces` ou sa route de
  l'espace de la société (mot de passe tapé par la personne présente, ou « absente »).
- **Résultat attendu** :
  - Le mot de passe de V redevient son identifiant (`mot_de_passe_est_l_identifiant` vrai), toutes ses sessions se
    ferment, `acces_redonne_par` = R, entrée au journal d'audit, `confirmation.compte.redonner_acces.absent` («
    L’accès de V est redonné : son mot de passe est de nouveau son identifiant, :identifiant, et toutes ses sessions
    sont fermées. ») ; une notification `acces_redonne` pour P (l'auteur n'est pas le propriétaire) ; à sa connexion
    suivante, V voit que son accès a été redonné.
- **Variantes d'isolation** :
  - Autre établissement : R, sur le compte V2 de A2 : `page.introuvable` (« Page introuvable. »), HTTP 404, la même
    réponse qu'un uuid qui n'existe pas, avant tout contrôle d'autorisation ; rien ne dit que la ligne existe.
  - Autre société : P de B vise le compte V de A par son uuid : `page.introuvable` (« Page introuvable. »), HTTP 404,
    la même réponse qu'un uuid qui n'existe pas ; rien de A n'est écrit ni lu.
  - Compte d'un cabinet (L46 ajoute la variante) : CP et CS du cabinet C, lié à A, tentent le renouvellement de
    l'accès sur une ligne de A depuis l'espace du cabinet : `page.introuvable` (« Page introuvable. »), HTTP 404, la
    même réponse qu'un uuid qui n'existe pas ; aucun compte d'un cabinet n'ouvre l'espace de la société ni un
    établissement de A.
  - Expert-comptable déclaré (L50 ajoute la variante) : EC de B tente le renouvellement de l'accès dans l'espace de la
    société de B : une ligne hors de sa portée rend `page.introuvable` (« Page introuvable. »), HTTP 404, la même
    réponse qu'un uuid qui n'existe pas ; dans sa portée, le refus d'autorisation du geste ; rien de B n'est écrit.

### `tests/Feature/Authorization/RedonnerLAccesTest` · `test_present_choisit_son_mot_de_passe`

- **Lot** : L12
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · La personne présente tape elle-même son nouveau mot
  - `comptes-et-equipe.md` · Pour un vendeur ou un observateur, ce mot
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
- **Geste** : P redonne l'accès à O, présent, qui tape « Lyon-Comptoir-27 » sur l'écran de P, par `POST
  /app/{etablissement}/equipe/{compte}/acces` ou sa route de l'espace de la société (mot de passe tapé par la personne
  présente, ou « absente »).
- **Résultat attendu** :
  - Le mot de passe choisi passe les règles du mot de passe (`MotDePasseTest`) ; il est haché, jamais montré ni
    journalisé ; les sessions de O se ferment ; `confirmation.compte.redonner_acces.present` (« L’accès de O est
    redonné avec le mot de passe choisi devant vous ; toutes ses sessions sont fermées. ») ; aucune notification
    (l'auteur est le propriétaire).
- **Variantes d'isolation** :
  - Autre société : P de B vise le compte O de A par son uuid : `page.introuvable` (« Page introuvable. »), HTTP 404,
    la même réponse qu'un uuid qui n'existe pas ; rien de A n'est écrit ni lu.

### `tests/Feature/Authorization/RedonnerLAccesTest` · `test_qui_redonne_l_acces_a_qui`

- **Lot** : L12 ; L46 ajoute la variante du cabinet ; L50 celle de l'expert-comptable déclaré.
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Accès perdu : il se redonne par le
  - `comptes-et-equipe.md` · Il ne crée ni ne gère jamais les
  - `comptes-et-equipe.md` · Il ne nomme et ne retire les responsables
  - `comptes-et-equipe.md` · Administrateurs : seul le propriétaire les crée et
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; AT avec `societe.acces.redonner` et
    `societe.responsables.nommer` ; AS avec `societe.acces.redonner` seule.
  - Matrice : auteur (P, AT, AS, R, V) × cible (R, V, O, AS).
- **Geste** : chaque auteur appelle `POST /app/{etablissement}/equipe/{compte}/acces` ou sa route de l'espace de la
  société (mot de passe tapé par la personne présente, ou « absente »).
- **Résultat attendu** :
  - P : tout compte. R : V et O de A1 ; R sur AS : `refus.autorisation` (autorisation `proprietaire`, « Votre compte
    n’a pas l’autorisation « Propriétaire de la société ». »), HTTP 403.
  - AT, AS : V et O de leur portée avec `societe.acces.redonner` ; R avec `societe.responsables.nommer` ; AS sur R :
    `refus.autorisation` (autorisation `societe.responsables.nommer`, « Votre compte n’a pas l’autorisation «
    Responsables : nommer et retirer les responsables de ses établissements, créer leur compte et leur redonner
    l’accès (un responsable a tous les droits de son établissement) ». »), HTTP 403 ; un administrateur sur un autre :
    `refus.autorisation` (autorisation `proprietaire`, « Votre compte n’a pas l’autorisation « Propriétaire de la
    société ». »), HTTP 403.
  - V sur O : `refus.autorisation` (autorisation `equipe.vendeurs_observateurs`, « Votre compte n’a pas l’autorisation
    « Gérer les vendeurs et les observateurs de l’établissement ». »), HTTP 403.
- **Variantes d'isolation** :
  - Autre établissement : AS, sur le compte V2 de A2 : `page.introuvable` (« Page introuvable. »), HTTP 404, la même
    réponse qu'un uuid qui n'existe pas, avant tout contrôle d'autorisation ; rien ne dit que la ligne existe.
  - Autre société : P de B vise le compte de A par son uuid : `page.introuvable` (« Page introuvable. »), HTTP 404, la
    même réponse qu'un uuid qui n'existe pas ; rien de A n'est écrit ni lu.
  - Autorisation retirée : AS sans `societe.acces.redonner` : `refus.autorisation` (autorisation
    `societe.acces.redonner`, « Votre compte n’a pas l’autorisation « Accès : redonner l’accès aux vendeurs et aux
    observateurs de ses établissements (la personne présente choisit son mot de passe ; absente, il redevient son
    identifiant) ». »), HTTP 403 ; base inchangée.
  - Autorisation retirée : AT sans `societe.responsables.nommer`, sur R : `refus.autorisation` (autorisation
    `societe.responsables.nommer`, « Votre compte n’a pas l’autorisation « Responsables : nommer et retirer les
    responsables de ses établissements, créer leur compte et leur redonner l’accès (un responsable a tous les droits
    de son établissement) ». »), HTTP 403 ; base inchangée.
  - Compte d'un cabinet (L46 ajoute la variante) : CP et CS du cabinet C, lié à A, tentent le renouvellement de
    l'accès sur une ligne de A depuis l'espace du cabinet : `page.introuvable` (« Page introuvable. »), HTTP 404, la
    même réponse qu'un uuid qui n'existe pas ; aucun compte d'un cabinet n'ouvre l'espace de la société ni un
    établissement de A.

### `tests/Feature/Authorization/RedonnerLAccesTest` · `test_acces_du_proprietaire_ne_se_redonne_pas_ici`

- **Lot** : L12
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Personne ne redonne l'accès du propriétaire : il
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
- **Geste** : AT redonne l'accès à P par `POST /app/{etablissement}/equipe/{compte}/acces` ou sa route de l'espace de
  la société (mot de passe tapé par la personne présente, ou « absente »).
- **Résultat attendu** :
  - `refus.comptes.acces_du_proprietaire` (« L’accès du propriétaire ne se redonne pas ici. ») ; le propriétaire
    retrouve son accès par « Mot de passe oublié » (L07) ; rien ne change.
- **Variantes d'isolation** : sans objet : le refus ne lit que le compte visé.

### `tests/Feature/Authorization/RedonnerLAccesTest` · `test_mot_de_passe_choisi_en_presence_seulement`

- **Lot** : L46 (le membre du cabinet naît en L46) ; L12 écrit le geste.
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · La personne présente tape elle-même son nouveau mot
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; le cabinet C, son propriétaire CP et son membre CC.
- **Geste** : CP redonne l'accès à CC, absent, par `POST /app/{etablissement}/equipe/{compte}/acces` ou sa route de
  l'espace de la société (mot de passe tapé par la personne présente, ou « absente ») (espace du cabinet).
- **Résultat attendu** :
  - `refus.comptes.present_obligatoire` (« L’accès de ce compte se redonne seulement en sa présence, avec un mot de
    passe qu’il choisit. ») ; le mot de passe d'un membre du cabinet ne redevient jamais son identifiant ; présent, CC
    tape le sien et l'accès est redonné.
- **Variantes d'isolation** :
  - Autre société : P de A vise le compte CC de A par son uuid : `page.introuvable` (« Page introuvable. »), HTTP 404,
    la même réponse qu'un uuid qui n'existe pas ; rien de A n'est écrit ni lu.

### `tests/Feature/Authorization/RedonnerLAccesTest` · `test_acces_de_l_expert_comptable_par_un_lien_de_7_jours`

- **Lot** : L50 (le compte de l'expert-comptable déclaré naît en L50).
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Exception voulue, un compte d'expert-comptable de la société
  - `comptes-et-equipe.md` · Il ne se montre qu'à la personne, au
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; EC de B ; horloge à `2027-03-15T10:00:00+01:00`.
- **Geste** : P de B redonne l'accès à EC par `POST /app/{etablissement}/equipe/{compte}/acces` ou sa route de
  l'espace de la société (mot de passe tapé par la personne présente, ou « absente »).
- **Résultat attendu** :
  - Aucun mot de passe n'est remis à l'identifiant : un lien valable 7 jours part à l'adresse de EC ; il marche le 7e
    jour à la même heure moins une seconde et plus après ; EC découvre son identifiant sur la page du lien, une fois
    son mot de passe choisi ; ni l'e-mail ni le journal d'audit ne portent l'identifiant.
- **Variantes d'isolation** :
  - Autre société : P de A vise le compte EC de A par son uuid : `page.introuvable` (« Page introuvable. »), HTTP 404,
    la même réponse qu'un uuid qui n'existe pas ; rien de A n'est écrit ni lu.

### `tests/Feature/Authorization/NommerUnResponsableTest` · `test_proprietaire_nomme_un_vendeur_responsable`

- **Lot** : L12 ; L46 ajoute la variante du cabinet ; L50 celle de l'expert-comptable déclaré.
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Responsables : un établissement peut en avoir plusieurs,
  - `comptes-et-equipe.md` · Un responsable a tous les droits dans son
  - `comptes-et-equipe.md` · Un vendeur devient responsable de son établissement ou
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; V a « Télécharger les documents » (case du propriétaire) et
    des cases de vente.
- **Geste** : P nomme V responsable de A1 par `POST /app/{etablissement}/equipe/{compte}/nommer-responsable` ou sa
  route de l'espace de la société.
- **Résultat attendu** :
  - V devient responsable de A1, même compte et même identifiant ; il garde les seules cases du propriétaire ; aucune
    nomination en attente (P est l'auteur) ; entrée au journal d'audit ; `confirmation.compte.nommer_responsable` («
    Le compte est nommé responsable de l’établissement. »).
- **Variantes d'isolation** :
  - Autre établissement : AS, sur le compte V2 de A2 : `page.introuvable` (« Page introuvable. »), HTTP 404, la même
    réponse qu'un uuid qui n'existe pas, avant tout contrôle d'autorisation ; rien ne dit que la ligne existe.
  - Autre société : P de B vise le compte V de A par son uuid : `page.introuvable` (« Page introuvable. »), HTTP 404,
    la même réponse qu'un uuid qui n'existe pas ; rien de A n'est écrit ni lu.
  - Compte d'un cabinet (L46 ajoute la variante) : CP et CS du cabinet C, lié à A, tentent la nomination sur une ligne
    de A depuis l'espace du cabinet : `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse qu'un uuid
    qui n'existe pas ; aucun compte d'un cabinet n'ouvre l'espace de la société ni un établissement de A.
  - Expert-comptable déclaré (L50 ajoute la variante) : EC de B tente la nomination dans l'espace de la société de B :
    une ligne hors de sa portée rend `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse qu'un uuid
    qui n'existe pas ; dans sa portée, le refus d'autorisation du geste ; rien de B n'est écrit.

### `tests/Feature/Authorization/NommerUnResponsableTest` · `test_administrateur_autorise_nomme_et_previent_le_proprietaire`

- **Lot** : L12
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Il ne crée ni ne gère jamais les
  - `comptes-et-equipe.md` · Il ne nomme et ne retire les responsables
  - `comptes-et-equipe.md` · Sa nomination prend effet aussitôt ; le propriétaire
  - `isolation-et-lectures.md` · les destinataires des notifications ;
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; AT avec `societe.responsables.nommer`.
- **Geste** : AT nomme V responsable de A1 par `POST /app/{etablissement}/equipe/{compte}/nommer-responsable` ou sa
  route de l'espace de la société.
- **Résultat attendu** :
  - La nomination prend effet aussitôt ; l'état d'avant (`avant_la_nomination` : rôle et cases) est gardé ; une
    notification `nomination_par_un_administrateur` pour P seul ; la nomination reste en attente de la décision de P
    (annuler ou garder).
- **Variantes d'isolation** :
  - Autorisation retirée : AT sans `societe.responsables.nommer` : `refus.autorisation` (autorisation
    `societe.responsables.nommer`, « Votre compte n’a pas l’autorisation « Responsables : nommer et retirer les
    responsables de ses établissements, créer leur compte et leur redonner l’accès (un responsable a tous les droits
    de son établissement) ». »), HTTP 403 ; base inchangée.
  - Autre établissement : AS (portée {A1}), sur le compte V2 de A2 : `page.introuvable` (« Page introuvable. »), HTTP
    404, la même réponse qu'un uuid qui n'existe pas, avant tout contrôle d'autorisation ; rien ne dit que la ligne
    existe.

### `tests/Feature/Authorization/NommerUnResponsableTest` · `test_qui_nomme_un_responsable`

- **Lot** : L12
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Il ne nomme et ne retire les responsables
  - `comptes-et-equipe.md` · Il ne crée, ne nomme ni ne retire
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
- **Geste** : R, V, O nomment V (ou O) responsable par `POST /app/{etablissement}/equipe/{compte}/nommer-responsable`
  ou sa route de l'espace de la société.
- **Résultat attendu** :
  - Chaque fois : `refus.autorisation` (autorisation `societe.responsables.nommer`, « Votre compte n’a pas
    l’autorisation « Responsables : nommer et retirer les responsables de ses établissements, créer leur compte et
    leur redonner l’accès (un responsable a tous les droits de son établissement) ». »), HTTP 403 ; rien ne change.
- **Variantes d'isolation** :
  - Autre société : P de B vise le compte V de A par son uuid : `page.introuvable` (« Page introuvable. »), HTTP 404,
    la même réponse qu'un uuid qui n'existe pas ; rien de A n'est écrit ni lu.

### `tests/Feature/Authorization/NommerUnResponsableTest` · `test_seul_un_membre_est_nomme`

- **Lot** : L12
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Responsables : un établissement peut en avoir plusieurs,
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
- **Geste** : P nomme AS responsable par `POST /app/{etablissement}/equipe/{compte}/nommer-responsable` ou sa route de
  l'espace de la société.
- **Résultat attendu** :
  - `refus.comptes.pas_un_membre` (« Seul un compte d’un établissement peut être nommé responsable. ») ; rien ne
    change.
- **Variantes d'isolation** : sans objet : le refus ne lit que le compte visé.

### `tests/Feature/Authorization/NommerUnResponsableTest` · `test_deja_responsable`

- **Lot** : L12
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Responsables : un établissement peut en avoir plusieurs,
  - `paiements-et-avoirs.md` · Les autres gestes sont protégés par leur état
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
- **Geste** : P nomme R responsable par `POST /app/{etablissement}/equipe/{compte}/nommer-responsable` ou sa route de
  l'espace de la société.
- **Résultat attendu** :
  - `refus.comptes.deja_responsable` (« Ce compte est déjà responsable de son établissement. ») ; rien ne change.
- **Variantes d'isolation** :
  - Autre société : P de B vise le compte R de A par son uuid : `page.introuvable` (« Page introuvable. »), HTTP 404,
    la même réponse qu'un uuid qui n'existe pas ; rien de A n'est écrit ni lu.

### `tests/Feature/Authorization/NommerUnResponsableTest` · `test_compte_qui_n_est_pas_actif`

- **Lot** : L12
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Responsables : un établissement peut en avoir plusieurs,
  - `comptes-et-equipe.md` · Suspension et retrait : la suspension ou le
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; V suspendu ; O retiré.
- **Geste** : P nomme V, puis O, responsable par `POST /app/{etablissement}/equipe/{compte}/nommer-responsable` ou sa
  route de l'espace de la société.
- **Résultat attendu** :
  - Chaque fois : `refus.comptes.pas_actif` (« Ce compte n’est pas actif. ») ; rien ne change.
- **Variantes d'isolation** :
  - Autre société : P de B vise le compte V de A par son uuid : `page.introuvable` (« Page introuvable. »), HTTP 404,
    la même réponse qu'un uuid qui n'existe pas ; rien de A n'est écrit ni lu.

### `tests/Feature/Authorization/NommerUnResponsableTest` · `test_etablissement_ferme_refuse`

- **Lot** : L12
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Responsables : un établissement peut en avoir plusieurs,
  - `comptes-et-equipe.md` · Les comptes d'un établissement cédé ou fermé définitivement
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; A2 fermé, avec V2.
- **Geste** : P nomme V2 responsable par `POST /app/{etablissement}/equipe/{compte}/nommer-responsable` ou sa route de
  l'espace de la société.
- **Résultat attendu** :
  - `refus.comptes.etablissement_ferme` (« Cet établissement est fermé : son équipe ne change plus. ») ; rien ne
    change.
- **Variantes d'isolation** :
  - Autre société : P de B vise le compte V2 de A par son uuid : `page.introuvable` (« Page introuvable. »), HTTP 404,
    la même réponse qu'un uuid qui n'existe pas ; rien de A n'est écrit ni lu.

### `tests/Feature/Authorization/NommerUnResponsableTest` · `test_aucune_nomination_en_attente`

- **Lot** : L12
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Sa nomination prend effet aussitôt ; le propriétaire
  - `paiements-et-avoirs.md` · Les autres gestes sont protégés par leur état
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; V nommé responsable par P (rien n'attend) ; puis O nommé par
    AT, nomination déjà gardée.
- **Geste** : P appelle `POST /societe/{societe}/comptes/{compte}/annuler-la-nomination` pour V, puis pour O.
- **Résultat attendu** :
  - Chaque fois : `refus.comptes.aucune_nomination_en_attente` (« Aucune nomination de ce compte n’attend votre
    décision. ») ; rien ne change.
- **Variantes d'isolation** :
  - Autre société : P de B vise le compte V de A par son uuid : `page.introuvable` (« Page introuvable. »), HTTP 404,
    la même réponse qu'un uuid qui n'existe pas ; rien de A n'est écrit ni lu.

### `tests/Feature/Authorization/AnnulerUneNominationTest` · `test_proprietaire_annule_et_le_compte_retrouve_son_etat`

- **Lot** : L12
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Sa nomination prend effet aussitôt ; le propriétaire
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; V nommé responsable de A1 par AT (`avant_la_nomination`
    gardé).
- **Geste** : P appelle `POST /societe/{societe}/comptes/{compte}/annuler-la-nomination`.
- **Résultat attendu** :
  - V redevient vendeur, avec exactement les cases d'avant ; la nomination n'attend plus ; entrée au journal d'audit ;
    `confirmation.compte.annuler_nomination` (« La nomination est annulée : le compte retrouve son rôle et ses
    autorisations d’avant. »).
  - Attend l'écran de la maquette : l'« À faire » du tableau de bord (décision du coordinateur du 08/12/2026) ; le
    test en navigateur de ce geste vient avec cet écran.
- **Variantes d'isolation** :
  - Autre société : P de B vise le compte V de A par son uuid : `page.introuvable` (« Page introuvable. »), HTTP 404,
    la même réponse qu'un uuid qui n'existe pas ; rien de A n'est écrit ni lu.
  - Compte d'un cabinet (L46 ajoute la variante) : CP et CS du cabinet C, lié à A, tentent l'annulation sur une ligne
    de A depuis l'espace du cabinet : `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse qu'un uuid
    qui n'existe pas ; aucun compte d'un cabinet n'ouvre l'espace de la société ni un établissement de A.

### `tests/Feature/Authorization/AnnulerUneNominationTest` · `test_garder_la_nomination`

- **Lot** : L12
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Sa nomination prend effet aussitôt ; le propriétaire
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; V nommé responsable de A1 par AT.
- **Geste** : P appelle `POST /societe/{societe}/comptes/{compte}/garder-la-nomination`.
- **Résultat attendu** :
  - V reste responsable ; l'état d'avant s'efface ; la nomination n'attend plus ; entrée au journal d'audit ;
    `confirmation.compte.garder_nomination` (« La nomination est gardée. »).
  - Attend l'écran de la maquette : l'« À faire » du tableau de bord ; le test « nomination gardée » en navigateur
    revient avec lui.
- **Variantes d'isolation** :
  - Autre société : P de B vise le compte V de A par son uuid : `page.introuvable` (« Page introuvable. »), HTTP 404,
    la même réponse qu'un uuid qui n'existe pas ; rien de A n'est écrit ni lu.
  - Compte d'un cabinet (L46 ajoute la variante) : CP et CS du cabinet C, lié à A, tentent le geste sur une ligne de A
    depuis l'espace du cabinet : `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse qu'un uuid qui
    n'existe pas ; aucun compte d'un cabinet n'ouvre l'espace de la société ni un établissement de A.

### `tests/Feature/Authorization/AnnulerUneNominationTest` · `test_seul_le_proprietaire_ou_l_auteur_annule`

- **Lot** : L12
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Sa nomination prend effet aussitôt ; le propriétaire
  - `comptes-et-equipe.md` · Il ne nomme et ne retire les responsables
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; V nommé responsable de A1 par AT ; AS avec
    `societe.responsables.nommer`.
- **Geste** : AS, R, puis AT annulent ; AS et AT gardent la nomination.
- **Résultat attendu** :
  - Annuler : AS et R : `refus.autorisation` (autorisation `proprietaire`, « Votre compte n’a pas l’autorisation «
    Propriétaire de la société ». »), HTTP 403 ; AT (l'auteur de la nomination) : permis.
  - Garder : AS et AT : `refus.autorisation` (autorisation `proprietaire`, « Votre compte n’a pas l’autorisation «
    Propriétaire de la société ». »), HTTP 403 ; seul P garde.
  - A2 fermé entre-temps pour une nomination dans A2 : `refus.comptes.etablissement_ferme` (« Cet établissement est
    fermé : son équipe ne change plus. »).
- **Variantes d'isolation** :
  - Autre établissement : AS, sur le compte V2 de A2 : `page.introuvable` (« Page introuvable. »), HTTP 404, la même
    réponse qu'un uuid qui n'existe pas, avant tout contrôle d'autorisation ; rien ne dit que la ligne existe.

### `tests/Feature/Authorization/TransmettreLaProprieteTest` · `test_transmission_par_un_lien_de_24_heures`

- **Lot** : L12
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Transmission de la propriété : le propriétaire la
  - `comptes-et-equipe.md` · Un lien part à cette adresse, valable 24
  - `isolation-et-lectures.md` · ses déclarations du crédit de TVA, ses transmissions
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; P a redonné son mot de passe ; horloge à
    `2027-03-15T10:00:00+01:00`.
- **Geste** : P transmet la propriété à AT depuis l'espace de la société ; AT suit le lien, connecté, à 24 heures
  moins une seconde ; un autre essai à 24 heures et une seconde.
- **Résultat attendu** :
  - Le lien part à l'adresse de connexion de AT ; rien ne change avant qu'AT le suive ; à 24 h − 1 s, la propriété
    passe ; à 24 h + 1 s, le lien est expiré et rien ne change ; la transmission est une donnée de la société
    (`BelongsToSociete`).
  - Attend l'écran de la maquette : acceptation de la transmission de la propriété (S139).
- **Variantes d'isolation** :
  - Autre société : P de B, connecté, suit le lien de transmission de A : `page.introuvable` (« Page introuvable. »),
    HTTP 404, la même réponse qu'un uuid qui n'existe pas ; seul AT, destinataire du lien, le suit ; rien ne change.
  - Compte d'un cabinet (L46 ajoute la variante) : CP et CS du cabinet C, lié à A, tentent la transmission sur une
    ligne de A depuis l'espace du cabinet : `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse
    qu'un uuid qui n'existe pas ; aucun compte d'un cabinet n'ouvre l'espace de la société ni un établissement de A.

### `tests/Feature/Authorization/TransmettreLaProprieteTest` · `test_un_seul_proprietaire_apres_la_transmission`

- **Lot** : L12
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Transmission de la propriété : le propriétaire la
  - `comptes-et-equipe.md` · L'ancien propriétaire devient administrateur, avec toutes les autorisations
  - `comptes-et-equipe.md` · Propriétaire : une société a un seul propriétaire,
  - `cahier/2` · `users.users_un_proprietaire_par_societe`
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; une transmission de P à AT, lien suivi.
- **Geste** : AT suit le lien.
- **Résultat attendu** :
  - Dans la même transaction : AT devient propriétaire, P devient administrateur de tous les établissements avec
    toutes les autorisations d'établissement sauf celles de vente et toutes celles de la société ; un seul
    propriétaire à chaque instant (l'unicité `users_un_proprietaire_par_societe` n'est jamais atteinte) ; entrée au
    journal d'audit.
  - Attend l'écran de la maquette : acceptation de la transmission de la propriété (S139).
- **Variantes d'isolation** :
  - La société B garde son propriétaire ; rien de B ne change.

### `tests/Feature/Authorization/TransmettreLaProprieteTest` · `test_transmission_attend_les_caisses_fermees`

- **Lot** : L24 (caisses personnelles) ; L12 écrit la transmission.
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Elle attend que toutes les caisses personnelles du
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; P a une caisse personnelle ouverte dans A1.
- **Geste** : P transmet la propriété à AT ; puis P ferme sa caisse et transmet.
- **Résultat attendu** :
  - Caisse ouverte : la transmission est refusée par le message que le module 6 ajoute au catalogue ; caisse fermée :
    elle passe et chaque « Je vends moi-même ici » de P se décoche ; le nouveau propriétaire la coche lui-même.
  - Attend l'écran de la maquette : acceptation de la transmission de la propriété (S139).
- **Variantes d'isolation** : sans objet : la caisse lue est celle de P dans A.

### `tests/Feature/Authorization/TransmettreLaProprieteTest` · `test_jamais_avec_un_mot_de_passe_egal_a_l_identifiant`

- **Lot** : L12
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Personne ne devient propriétaire avec un mot de
  - `comptes-et-equipe.md` · Transmission de la propriété : le propriétaire la
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; AT dont le mot de passe est encore son identifiant.
- **Geste** : P transmet la propriété à AT ; AT suit le lien.
- **Résultat attendu** :
  - La propriété ne passe pas tant que le mot de passe de AT est son identifiant : AT doit d'abord le changer ; rien
    ne change.
  - Attend l'écran de la maquette : acceptation de la transmission de la propriété (S139).
- **Variantes d'isolation** : sans objet : la règle ne lit que le compte d'AT.

### `tests/Feature/Authorization/TransmettreLaProprieteTest` · `test_propriete_d_un_cabinet_transmise_a_un_membre_du_cabinet`

- **Lot** : L47
- **Groupe** : aucun.
- **Règles protégées** :
  - `cabinets.md` · La propriété d'un cabinet se transmet comme celle
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; le cabinet C, son propriétaire CP, son membre actif CC.
- **Geste** : CP transmet la propriété du cabinet à CC ; CC suit le lien.
- **Résultat attendu** :
  - CC devient propriétaire du cabinet aux mêmes conditions qu'un administrateur ; CP devient membre du cabinet, garde
    ses rôles, reçoit la consultation de chaque dossier où il n'en a aucun et, dans les établissements du cabinet,
    toutes les autorisations d'établissement sauf celles de vente.
  - Attend l'écran de la maquette : acceptation de la transmission de la propriété (S139).
- **Variantes d'isolation** :
  - Autre société : P de A vise le lien de transmission de A par son uuid : `page.introuvable` (« Page introuvable.
    »), HTTP 404, la même réponse qu'un uuid qui n'existe pas ; rien de A n'est écrit ni lu.

### `tests/Feature/Authorization/IdentifiantDeConnexionTest` · `test_huit_chiffres_tires_au_hasard_jamais_redonnes`

- **Lot** : L04
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Identifiant de connexion : chaque compte, propriétaire compris,
  - `comptes-et-equipe.md` · Il se lit dans le profil et ne
  - `cahier/2` · `identifiants.identifiants_forme`
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; un générateur aléatoire injecté
    (`App\Domain\Comptes\TirageDIdentifiant`) dont le test fixe la suite des tirages.
- **Geste** : créer dix comptes ; fixer un tirage qui retombe sur l'identifiant d'un compte retiré ; changer le rôle
  d'un compte ; lire l'identifiant dans le profil.
- **Résultat attendu** :
  - Chaque identifiant a 8 chiffres, vient du générateur (jamais d'un compteur ni de la demande) ; un tirage déjà
    pris, même par un compte retiré, est retiré et tiré de nouveau ; l'identifiant ne change pas avec le rôle ; il se
    lit dans le profil et aucun formulaire ne le modifie.
- **Variantes d'isolation** :
  - Un identifiant d'un compte de B n'est jamais redonné à A (unicité dans tout PILIQI), et le refus de tirage ne dit
    rien de B.

### `tests/Feature/Authorization/IdentifiantDeConnexionConcurrenceTest` · `test_deux_tirages_du_meme_identifiant`

- **Lot** : L04
- **Groupe** : `concurrence`.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Identifiant de connexion : chaque compte, propriétaire compris,
  - `cahier/2` · `identifiants.identifiants_identifiant_unique`
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; `DatabaseMigrations` ; le générateur des deux processus fixé
    pour tirer le même identifiant, puis un autre.
- **Geste** : deux processus créent chacun un compte en même temps.
- **Résultat attendu** :
  - Deux comptes, deux identifiants distincts : celui qui perd l'unicité `identifiants_identifiant_unique` tire de
    nouveau dans sa transaction ; aucune erreur technique.
- **Variantes d'isolation** :
  - Un processus dans A, l'autre dans B : même résultat ; aucun ne voit l'autre.

### `tests/Feature/Authorization/IdentifiantDeConnexionTest` · `test_identifiant_montre_seulement_a_qui_le_lit`

- **Lot** : L12
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Il ne se montre qu'à la personne, au
  - `comptes-et-equipe.md` · Un responsable gère (crée, coche, modifie, suspend, réactive,
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
- **Geste** : chaque compte ouvre « Équipe de l'établissement » de A1, son profil et la fiche de V, R, AS dans «
  Comptes » ; lire la réponse HTML et JSON.
- **Résultat attendu** :
  - Chacun voit le sien (profil, sa carte, sa fiche) ; P voit tous ceux de A ; R voit ceux de V et de O, pas celui
    d'AS ni d'un autre responsable ; AT et AS ne voient que le leur : aucun autre identifiant à l'écran ni dans la
    réponse (pas même masqué dans le HTML), hors la confirmation de « Afficher l'identifiant »
    (`AfficherLIdentifiantTest`) ; un expert-comptable de la société ne découvre le sien que sur la page du lien de
    son mot de passe, une fois ce mot de passe choisi.
  - Aucun identifiant dans un document, un e-mail, le journal d'audit ni un journal technique (lus après le geste).
- **Variantes d'isolation** :
  - Autre établissement : R, sur la fiche de V2 de A2 : `page.introuvable` (« Page introuvable. »), HTTP 404, la même
    réponse qu'un uuid qui n'existe pas, avant tout contrôle d'autorisation ; rien ne dit que la ligne existe.
  - Autre société : P de B vise la fiche de V de A par son uuid : `page.introuvable` (« Page introuvable. »), HTTP
    404, la même réponse qu'un uuid qui n'existe pas ; rien de A n'est écrit ni lu.
  - Autre compte : V ne lit pas l'identifiant de O, ni à l'écran ni dans la réponse HTML ou JSON.

### `tests/Feature/Authorization/IdentifiantDeConnexionTest` · `test_recherche_nom_ou_identifiant_ne_trouve_que_ce_que_le_lecteur_lit`

- **Lot** : L12
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Il ne se montre qu'à la personne, au
  - `comptes-et-equipe.md` · La recherche d'un compte par son identifiant ne
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
- **Geste** : R, puis AT, puis P tapent l'identifiant exact de V, puis celui d'AS, puis le leur, dans « Nom ou
  identifiant » de l'équipe et de « Comptes » ; AT recommence après avoir demandé à voir l'identifiant de V.
- **Résultat attendu** :
  - R trouve V par son identifiant ; R ne trouve pas AS par le sien (aucune ligne, comme un identifiant absent) ; AT
    ne trouve par un identifiant que lui-même, ni V ni AS, même après sa demande de voir celui de V (la demande montre
    l'identifiant une fois, sans le lui faire lire ensuite) ; P trouve V et AS ; la recherche ne laisse deviner aucun
    identifiant qu'elle ne montre pas (décision du coordinateur du 08/12/2026).
- **Variantes d'isolation** :
  - Autre société : P de A tape l'identifiant de P de B : aucune ligne, comme un identifiant absent ; rien ne laisse
    deviner que ce compte existe.

### `tests/Feature/Authorization/IdentifiantDeConnexionTest` · `test_administrateur_voit_l_identifiant_par_un_geste_inscrit`

- **Lot** : L12 ; L46 ajoute la variante du cabinet ; L50 celle de l'expert-comptable déclaré.
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Il ne se montre qu'à la personne, au
  - `comptes-et-equipe.md` · Un administrateur ne demande à voir que l'identifiant
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; AT avec `societe.acces.redonner`.
- **Geste** : AT crée le compte V3, redonne l'accès à O absent, puis demande à voir l'identifiant de V par `POST
  /societe/{societe}/comptes/{compte}/identifiant` (espace de la société ; route proposée par ce cahier, que
  `cahier/5` ne place pas encore) ; puis cherche l'identifiant de V par tout autre chemin.
- **Résultat attendu** :
  - L'identifiant est montré à AT par chacun de ces trois gestes, dans leur seule confirmation, et chacun s'inscrit au
    journal d'audit de A1 (`membre_cree`, `acces_redonne`, `identifiant_affiche`), sans l'identifiant lui-même.
  - Il n'est montré à un administrateur par aucun autre chemin : ni la liste « Comptes », ni la fiche avant ou après
    le geste, ni l'équipe, ni une réponse JSON, ni le HTML masqué.
  - R, depuis le panneau de A1, qui appelle la route du geste : `page.pas_ouverte` (« Cette page n’est pas ouverte à
    votre compte. »), HTTP 403 (R lit déjà ceux de V et de O, et n'a pas l'espace de la société).
- **Variantes d'isolation** :
  - Autre établissement : AS, sur la fiche de V2 de A2 : `page.introuvable` (« Page introuvable. »), HTTP 404, la même
    réponse qu'un uuid qui n'existe pas, avant tout contrôle d'autorisation ; rien ne dit que la ligne existe.
  - Autre société : P de B vise la fiche de V de A par son uuid : `page.introuvable` (« Page introuvable. »), HTTP
    404, la même réponse qu'un uuid qui n'existe pas ; rien de A n'est écrit ni lu.
  - Compte d'un cabinet (L46 ajoute la variante) : CP et CS du cabinet C, lié à A, tentent « Afficher l'identifiant »
    sur une ligne de A depuis l'espace du cabinet : `page.introuvable` (« Page introuvable. »), HTTP 404, la même
    réponse qu'un uuid qui n'existe pas ; aucun compte d'un cabinet n'ouvre l'espace de la société ni un établissement
    de A.
  - Expert-comptable déclaré (L50 ajoute la variante) : EC de B demande l'identifiant d'un vendeur de B par la même
    route : `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse qu'un uuid qui n'existe pas ; le
    sien : `refus.comptes.identifiant_deja_lu` (« Cet identifiant se lit déjà sur la fiche du compte. ») ; rien n'est
    inscrit au journal de B.

### `tests/Feature/Authorization/AfficherLIdentifiantTest` · `test_un_administrateur_le_demande_inscrit_au_journal_sans_la_valeur`

- **Lot** : L12 ; L46 ajoute la variante du cabinet ; L50 celle de l'expert-comptable déclaré.
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Il ne se montre qu'à la personne, au
  - `comptes-et-equipe.md` · Un administrateur ne demande à voir que l'identifiant
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; le mot de passe de O choisi
    (`mot_de_passe_est_l_identifiant` faux), comme celui de R.
- **Geste** : AS demande à voir l'identifiant de O par `POST /societe/{societe}/comptes/{compte}/identifiant` (espace
  de la société ; route proposée par ce cahier, que `cahier/5` ne place pas encore) ; AT celui de R ; AT celui de O
  deux fois ; P retire O, puis AT redemande le sien.
- **Résultat attendu** :
  - Chaque fois : la réponse et la confirmation `confirmation.compte.afficher_identifiant` (« Identifiant de <nom> :
    <identifiant>. Votre demande est inscrite au journal d’audit. ») portent le nom et l'identifiant, rien d'autre ;
    une entrée `identifiant_affiche` au journal d'audit de A1 (catégorie `acces`, auteur, compte visé, établissement
    du compte, sans valeur avant ni après) ; deux demandes, deux entrées ; un compte retiré se demande comme un autre.
  - Le mot de passe de O choisi : aucune notification ; l'identifiant n'apparaît ni dans `journal_audit`, ni dans
    `traces_audit`, ni dans `notifications`, ni dans le journal technique (`Log::spy`), ni dans aucun e-mail
    (`Mail::fake`, rien d'envoyé).
  - Le geste ne porte pas de jeton : chaque demande s'inscrit (il n'écrit qu'au journal d'audit et, le cas échéant,
    une notification).
- **Variantes d'isolation** :
  - Compte d'un cabinet (L46 ajoute la variante) : CP et CS du cabinet C, lié à A, tentent « Afficher l'identifiant »
    sur une ligne de A depuis l'espace du cabinet : `page.introuvable` (« Page introuvable. »), HTTP 404, la même
    réponse qu'un uuid qui n'existe pas ; aucun compte d'un cabinet n'ouvre l'espace de la société ni un établissement
    de A.
  - Expert-comptable déclaré (L50 ajoute la variante) : EC de B demande l'identifiant d'un vendeur de B par la même
    route : `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse qu'un uuid qui n'existe pas ; le
    sien : `refus.comptes.identifiant_deja_lu` (« Cet identifiant se lit déjà sur la fiche du compte. ») ; rien n'est
    inscrit au journal de B.

### `tests/Feature/Authorization/AfficherLIdentifiantTest` · `test_le_proprietaire_est_prevenu_quand_le_mot_de_passe_est_encore_l_identifiant`

- **Lot** : L12
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Il ne se montre qu'à la personne, au
  - `comptes-et-equipe.md` · Un administrateur ne demande à voir que l'identifiant
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; V jamais connecté, son mot de passe encore son identifiant ;
    O avec un mot de passe choisi.
- **Geste** : AT demande à voir l'identifiant de V par `POST /societe/{societe}/comptes/{compte}/identifiant` (espace
  de la société ; route proposée par ce cahier, que `cahier/5` ne place pas encore), puis celui de O.
- **Résultat attendu** :
  - V : une notification `notification.identifiant_affiche` à P seul, de paramètres `{nom, auteur}` seulement
    (`notification.identifiant_affiche` (« <auteur> a affiché l’identifiant de <nom>, dont le mot de passe est encore
    l’identifiant. »)) ; la notification ne porte pas l'identifiant ; `mot_de_passe_est_l_identifiant` de V reste
    vrai.
  - O : aucune notification.
  - Dans les deux cas, l'identifiant n'apparaît ni dans `journal_audit`, ni dans `traces_audit`, ni dans
    `notifications`, ni dans le journal technique (`Log::spy`), ni dans aucun e-mail (`Mail::fake`, rien d'envoyé).
- **Variantes d'isolation** :
  - Autre compte : ni AT, ni AS, ni V, ni R ne reçoivent la notification ; P de B n'en reçoit aucune.

### `tests/Feature/Authorization/AfficherLIdentifiantTest` · `test_identifiant_deja_lu`

- **Lot** : L12 ; L50 ajoute le cas de l'expert-comptable déclaré.
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Il ne se montre qu'à la personne, au
  - `comptes-et-equipe.md` · Un administrateur ne demande à voir que l'identifiant
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; dès L50, EC de B.
- **Geste** : Par `POST /societe/{societe}/comptes/{compte}/identifiant` (espace de la société ; route proposée par ce
  cahier, que `cahier/5` ne place pas encore) : AT demande le sien ; AS le sien ; P demande celui de V, puis celui de
  AT ; EC de B demande le sien.
- **Résultat attendu** :
  - Chaque fois : `refus.comptes.identifiant_deja_lu` (« Cet identifiant se lit déjà sur la fiche du compte. »), HTTP
    422 ; rien n'est inscrit au journal, aucune notification ; qui lit déjà l'identifiant n'a rien à demander.
- **Variantes d'isolation** : sans objet : le refus ne vise que des comptes que le demandeur lit déjà.

### `tests/Feature/Authorization/AfficherLIdentifiantTest` · `test_hors_de_la_portee_introuvable`

- **Lot** : L12 ; L46 ajoute la variante du cabinet ; L50 celle de l'expert-comptable déclaré.
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Il ne se montre qu'à la personne, au
  - `comptes-et-equipe.md` · Un administrateur ne demande à voir que l'identifiant
  - `comptes-et-equipe.md` · Un responsable gère (crée, coche, modifie, suspend, réactive,
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; dès L50, EC de B.
- **Geste** : Par `POST /societe/{societe}/comptes/{compte}/identifiant` (espace de la société ; route proposée par ce
  cahier, que `cahier/5` ne place pas encore) : AT demande l'identifiant de AS (un autre administrateur), puis de P ;
  AS celui de V2 (A2, hors de sa portée) ; AT celui de V de B ; AT l'`id` interne de V à la place de son uuid ; EC de
  B celui d'un vendeur de B ; puis R, depuis le panneau de A1, celui de V ; puis un visiteur sans session.
- **Résultat attendu** :
  - AS, P, V2, V de B, l'`id` interne, EC : `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse
    qu'un uuid qui n'existe pas ; rien n'est inscrit au journal, aucune notification ; la réponse ne dit pas si le
    compte existe.
  - R depuis le panneau : `page.pas_ouverte` (« Cette page n’est pas ouverte à votre compte. »), HTTP 403 ; le geste
    ne vit que dans l'espace de la société.
  - Le visiteur sans session : renvoyé à la connexion, rien n'est inscrit.
- **Variantes d'isolation** :
  - Autre établissement : AS, sur l'identifiant de V2 de A2 : `page.introuvable` (« Page introuvable. »), HTTP 404, la
    même réponse qu'un uuid qui n'existe pas, avant tout contrôle d'autorisation ; rien ne dit que la ligne existe.
  - Autre société : P de B vise l'identifiant de V de A par son uuid : `page.introuvable` (« Page introuvable. »),
    HTTP 404, la même réponse qu'un uuid qui n'existe pas ; rien de A n'est écrit ni lu.
  - Compte d'un cabinet (L46 ajoute la variante) : CP et CS du cabinet C, lié à A, tentent « Afficher l'identifiant »
    sur une ligne de A depuis l'espace du cabinet : `page.introuvable` (« Page introuvable. »), HTTP 404, la même
    réponse qu'un uuid qui n'existe pas ; aucun compte d'un cabinet n'ouvre l'espace de la société ni un établissement
    de A.
  - Expert-comptable déclaré (L50 ajoute la variante) : EC de B demande l'identifiant d'un vendeur de B par la même
    route : `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse qu'un uuid qui n'existe pas ; le
    sien : `refus.comptes.identifiant_deja_lu` (« Cet identifiant se lit déjà sur la fiche du compte. ») ; rien n'est
    inscrit au journal de B.

### `tests/Feature/Authorization/MotDePasseTest` · `test_au_moins_8_caracteres`

- **Lot** : L07
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Pour un vendeur ou un observateur, ce mot
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
  - Cas : 7 caractères (refusé) ; 8 caractères (permis).
- **Geste** : V change son mot de passe dans son profil ; P redonne l'accès à O présent avec chaque mot de passe.
- **Résultat attendu** :
  - 7 : `refus.mot_de_passe.trop_court` (« Le mot de passe doit compter au moins 8 caractères. ») ; 8 : accepté ; rien
    n'est écrit au refus.
- **Variantes d'isolation** : sans objet : le mot de passe ne dit rien d'une autre société.

### `tests/Feature/Authorization/MotDePasseTest` · `test_ni_l_identifiant_ni_le_contenir`

- **Lot** : L07
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Pour un vendeur ou un observateur, ce mot
  - `comptes-et-equipe.md` · Personne ne devient propriétaire avec un mot de
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
  - Cas : l'identifiant lui-même ; l'identifiant entouré de lettres ; l'identifiant à l'envers (permis).
- **Geste** : V choisit chaque mot de passe dans son profil.
- **Résultat attendu** :
  - Les deux premiers : `refus.mot_de_passe.identifiant` (« Le mot de passe ne doit être ni votre identifiant, ni le
    contenir. ») ; le troisième passe.
- **Variantes d'isolation** : sans objet : le contrôle ne lit que le compte qui choisit.

### `tests/Feature/Authorization/MotDePasseTest` · `test_pas_un_seul_caractere_repete`

- **Lot** : L07
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Pour un vendeur ou un observateur, ce mot
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
  - Cas : « aaaaaaaa » ; « aaaaaaab » (permis).
- **Geste** : V choisit chaque mot de passe dans son profil.
- **Résultat attendu** :
  - « aaaaaaaa » : `refus.mot_de_passe.repete` (« Le mot de passe ne doit pas être un seul caractère répété. ») ; «
    aaaaaaab » : accepté.
- **Variantes d'isolation** : sans objet : le mot de passe ne dit rien d'une autre société.

### `tests/Feature/Authorization/MotDePasseTest` · `test_pas_une_suite_de_chiffres`

- **Lot** : L07
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Pour un vendeur ou un observateur, ce mot
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
  - Cas : « 12345678 » ; « 87654321 » ; « 12345679 » (permis).
- **Geste** : V choisit chaque mot de passe dans son profil.
- **Résultat attendu** :
  - Les deux suites : `refus.mot_de_passe.suite` (« Le mot de passe ne doit pas être une suite de chiffres. ») ; «
    12345679 » : accepté.
- **Variantes d'isolation** : sans objet : le mot de passe ne dit rien d'une autre société.

### `tests/Feature/Authorization/MotDePasseRedemandeTest` · `test_mot_de_passe_incorrect`

- **Lot** : L07
- **Groupe** : aucun.
- **Règles protégées** :
  - `societe-et-etablissements.md` · La société ferme elle-même un établissement et le
  - `comptes-et-equipe.md` · « Je vends moi-même ici » : il
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
- **Geste** : P ferme A2, rouvre A2, coche « Je vends moi-même ici » dans A2, chaque fois avec un mot de passe faux,
  puis le bon.
- **Résultat attendu** :
  - Mot de passe faux : `refus.mot_de_passe.incorrect` (« Le mot de passe est incorrect. ») ; rien n'est écrit ;
    l'essai compte dans la limite de débit de la connexion. Le bon : le geste passe.
- **Variantes d'isolation** :
  - Autre compte : P tape le mot de passe de AT : `refus.mot_de_passe.incorrect` (« Le mot de passe est incorrect. »)
    ; le mot de passe redemandé est toujours celui de l'auteur du geste.
  - Autre société : P de B vise l'établissement de A par son uuid : `page.introuvable` (« Page introuvable. »), HTTP
    404, la même réponse qu'un uuid qui n'existe pas ; rien de A n'est écrit ni lu.

### `tests/Feature/Authorization/PremierMotDePasseTest` · `test_premier_mot_de_passe_est_l_identifiant_jamais_envoye`

- **Lot** : L07 ; L12 écrit la création.
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Premier mot de passe : un compte créé
  - `comptes-et-equipe.md` · À sa première connexion, une alerte conseille à
  - `comptes-et-equipe.md` · Le propriétaire est prévenu de la première connexion
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; `Mail::fake()`.
- **Geste** : P crée V2 ; V2 se connecte avec son identifiant comme mot de passe, depuis un poste reconnu de A2.
- **Résultat attendu** :
  - Aucun e-mail ne porte l'identifiant ni le mot de passe ; à la première connexion, une alerte conseille de le
    changer ; le profil le rappelle tant qu'il n'est pas changé et l'équipe l'indique (« Mot de passe : encore son
    identifiant ») au propriétaire et au responsable ; P est prévenu de la première connexion (notification).
  - Attend l'écran de la maquette : connexion, profil, mot de passe oublié, premier mot de passe (S139).
- **Variantes d'isolation** :
  - Autre compte : O et V ne lisent jamais l'état du mot de passe de V2 ; seuls P et R2 lisent « Mot de passe : encore
    son identifiant », et le profil de V2 n'est lu que par V2.
  - Autre société : P de B ne reçoit aucune notification de la première connexion de V2.

### `tests/Feature/Authorization/PremierMotDePasseTest` · `test_identifiant_pour_mot_de_passe_seulement_sur_un_poste_reconnu`

- **Lot** : L07
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Tant que le mot de passe d'un compte
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; un poste reconnu de A1 ; un poste inconnu.
- **Geste** : V, dont le mot de passe est encore son identifiant, se connecte depuis le poste reconnu, puis depuis le
  poste inconnu.
- **Résultat attendu** :
  - Poste reconnu : connecté. Poste inconnu : `refus.connexion.impossible` (« Ce compte ne peut pas se connecter. »),
    sans dire pourquoi ; une fois le mot de passe changé, le poste inconnu est permis.
  - Attend l'écran de la maquette : connexion, profil, mot de passe oublié, premier mot de passe (S139).
- **Variantes d'isolation** :
  - Un poste reconnu de A2 ou de B1 ne vaut pas pour V : refusé de même.

### `tests/Feature/Authorization/PremierMotDePasseTest` · `test_mot_de_passe_du_vendeur_n_expire_pas`

- **Lot** : L07
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Pour un vendeur ou un observateur, ce mot
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; horloge avancée de 400 jours.
- **Geste** : V se connecte avec le mot de passe qu'il a choisi il y a 400 jours ; AT se connecte de même.
- **Résultat attendu** :
  - V : connecté, sans demande de changement. AT : le changement lui est demandé selon la règle des mots de passe des
    responsables et des administrateurs (`comptes-et-equipe.md`).
- **Variantes d'isolation** : sans objet : la règle ne lit que le compte qui se connecte.

### `tests/Feature/Authorization/ConnexionTest` · `test_compte_absent_ou_suspendu_meme_reponse`

- **Lot** : L07
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Suspension et retrait : la suspension ou le
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; V suspendu ; O retiré.
- **Geste** : `POST /connexion` avec un identifiant qui n'existe pas, celui de V, celui de O, puis un bon identifiant
  et un mauvais mot de passe.
- **Résultat attendu** :
  - Chaque fois : `refus.connexion.impossible` (« Ce compte ne peut pas se connecter. »), même statut HTTP, même
    corps, même durée de réponse à la tolérance du hachage près ; rien ne dit si le compte existe.
- **Variantes d'isolation** :
  - L'identifiant de P de B avec le mot de passe de P de A : la même réponse.

### `tests/Feature/Authorization/ConnexionTest` · `test_limite_de_debit_des_essais_de_connexion`

- **Lot** : L07
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Suspension et retrait : la suspension ou le
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; le limiteur de débit de Laravel sur la connexion, par
    identifiant et par adresse IP.
- **Geste** : envoyer des essais faux à la suite pour V, puis depuis une même adresse pour plusieurs identifiants.
- **Résultat attendu** :
  - Au-delà de la limite, la réponse est HTTP 429 avec le délai d'attente, même pour un identifiant qui n'existe pas ;
    le bon mot de passe est aussi refusé tant que le délai court ; le compteur repart après le délai.
- **Variantes d'isolation** :
  - Les essais faux sur V n'empêchent pas P de B de se connecter depuis une autre adresse.

### `tests/Feature/Authorization/ConnexionTest` · `test_deconnexion_ferme_la_session`

- **Lot** : L07
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Suspension et retrait : la suspension ou le
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
- **Geste** : V se connecte, puis `POST /deconnexion`.
- **Résultat attendu** :
  - La session est invalidée, son jeton CSRF régénéré ; `confirmation.deconnexion` (« Vous êtes déconnecté. ») ; la
    page suivante renvoie à la connexion.
- **Variantes d'isolation** :
  - Autre compte : O et P, connectés en même temps, gardent leur session ; seule celle de V est fermée.

### `tests/Feature/Authorization/FermetureDesSessionsTest` · `test_suspension_retrait_et_acces_redonne_ferment_les_sessions`

- **Lot** : L12
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Suspension et retrait : la suspension ou le
  - `comptes-et-equipe.md` · Chaque renouvellement ferme toutes les sessions du compte,
  - `cahier/2` · `users.users_sessions_fermees_sans_retour`
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; V connecté sur deux navigateurs, avec « Se souvenir de moi
    ».
- **Geste** : P suspend V ; le réactive ; V se reconnecte ; P lui redonne l'accès ; P le retire.
- **Résultat attendu** :
  - Chaque geste qui ferme augmente `numero_des_sessions` de un et vide `remember_token` ; la réactivation ne rend pas
    les sessions fermées ; la base refuse qu'un numéro redescende (voir `UserTest` ·
    `test_users_sessions_fermees_sans_retour`).
- **Variantes d'isolation** :
  - Autre société : P de B vise le compte V de A par son uuid : `page.introuvable` (« Page introuvable. »), HTTP 404,
    la même réponse qu'un uuid qui n'existe pas ; rien de A n'est écrit ni lu.

### `tests/Feature/Authorization/FermetureDesSessionsTest` · `test_session_au_numero_perime_deconnectee_a_la_requete_suivante`

- **Lot** : L07
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Suspension et retrait : la suspension ou le
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; V connecté.
- **Geste** : augmenter `numero_des_sessions` de V (par la suspension), puis V envoie une requête.
- **Résultat attendu** :
  - La requête suivante compare le numéro de la session Laravel à celui du compte : déconnecté, renvoyé à la
    connexion, rien n'est écrit par la requête ; le cookie « Se souvenir de moi » ne reconnecte pas.
- **Variantes d'isolation** :
  - Autre compte : O, connecté en même temps, garde sa session ; seul le numéro de V a changé.

### `tests/Feature/Authorization/SessionEtTransactionTest` · `test_la_session_ne_change_qu_apres_la_validation`

- **Lot** : L06 (place que `cahier/5` ne donne pas encore ; voir le rapport).
- **Groupe** : aucun.
- **Règles protégées** :
  - `isolation-et-lectures.md` · Une référence vers une ligne qu'un compte ne
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
- **Geste** : P ouvre l'espace de A1 (`espace.ouvrir`) ; un écouteur bloque la validation de la transaction ; une
  seconde requête de la même session lit la session pendant ce temps.
- **Résultat attendu** :
  - Tant que la transaction n'est pas validée, la seconde requête lit l'espace d'avant ; après la validation, le
    nouvel espace.
- **Variantes d'isolation** : sans objet : la session ne porte que le compte P.

### `tests/Feature/Authorization/SessionEtTransactionTest` · `test_une_transaction_annulee_garde_la_session_d_avant`

- **Lot** : L06
- **Groupe** : aucun.
- **Règles protégées** :
  - `isolation-et-lectures.md` · Une référence vers une ligne qu'un compte ne
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
- **Geste** : P ouvre l'espace de A1 dans une transaction qu'une erreur forcée annule après l'écriture de la session.
- **Résultat attendu** :
  - La session garde l'espace d'avant ; aucune trace du nouvel espace.
- **Variantes d'isolation** : sans objet : la session ne porte que le compte P.

### `tests/Feature/Authorization/DroitsDansLaTransactionConcurrenceTest` · `test_case_decochee_entre_le_controle_et_l_ecriture_refuse`

- **Lot** : L11 (premier geste à case : modifier les paramètres de l'établissement) ; chaque lot y ajoute un geste qui
  lit une case.
- **Groupe** : `concurrence`.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Personne ne modifie ses propres droits ni ceux
  - `comptes-et-equipe.md` · Vendeurs et observateurs : seuls le propriétaire et
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; `DatabaseMigrations` ; deux connexions réelles ; V a la case
    `parametres.gerer` (« Paramètres de l'établissement »).
- **Geste** : V modifie le téléphone de A1 dans son panneau ; entre son contrôle d'autorisation et son écriture, P
  décoche la case dans une autre connexion (verrou posé par le test).
- **Résultat attendu** :
  - Le geste de V relit la case dans sa transaction (`SELECT … FOR SHARE` sur la ligne d'autorisation) :
    `refus.autorisation` (autorisation `parametres.gerer`, « Votre compte n’a pas l’autorisation « Paramètres de
    l’établissement : coordonnées, références d’acheteur, échéance et mentions des factures ». »), HTTP 403 ; rien
    n'est écrit.
- **Variantes d'isolation** :
  - La même course dans B ne touche pas A.

### `tests/Feature/Authorization/DroitsDansLaTransactionConcurrenceTest` · `test_compte_suspendu_entre_le_controle_et_l_ecriture_refuse`

- **Lot** : L04
- **Groupe** : `concurrence`.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Suspension et retrait : la suspension ou le
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; `DatabaseMigrations` ; deux connexions réelles.
- **Geste** : V lance un geste ; entre son contrôle et son écriture, P suspend V dans une autre connexion.
- **Résultat attendu** :
  - Le geste relit le compte et le numéro des sessions dans sa transaction : refusé, V déconnecté ; rien n'est écrit.
- **Variantes d'isolation** :
  - La même course dans B ne touche pas A.

### `tests/Feature/Authorization/CocherLesAutorisationsTest` · `test_proprietaire_coche_et_decoche_les_cases_d_un_vendeur`

- **Lot** : L04 ; L46 ajoute la variante du cabinet ; L50 celle de l'expert-comptable déclaré.
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Vendeurs et observateurs : seuls le propriétaire et
  - `comptes-et-equipe.md` · Le propriétaire coche toutes les autorisations, y compris
  - `comptes-et-equipe.md` · Pour eux, le rôle n'est qu'un modèle qui
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
- **Geste** : P coche puis décoche des cases de V et de O par `PUT /app/{etablissement}/equipe/{compte}/autorisations`
  (panneau de l'établissement) ou `PUT /societe/{societe}/comptes/{compte}/autorisations` (espace de la société).
- **Résultat attendu** :
  - Les cases cochées sont écrites, les décochées supprimées, en un geste ; une entrée `droits_modifies` au journal
    d'audit de A1 avec les cases avant et après ; `confirmation.autorisations.cocher` (« Les autorisations sont
    enregistrées. »).
  - Le propriétaire coche toutes les cases, y compris celles de vente ; le rôle n'est qu'un modèle qui précoche.
- **Variantes d'isolation** :
  - Autre établissement : R, sur le compte V2 de A2 : `page.introuvable` (« Page introuvable. »), HTTP 404, la même
    réponse qu'un uuid qui n'existe pas, avant tout contrôle d'autorisation ; rien ne dit que la ligne existe.
  - Autre société : P de B vise le compte V de A par son uuid : `page.introuvable` (« Page introuvable. »), HTTP 404,
    la même réponse qu'un uuid qui n'existe pas ; rien de A n'est écrit ni lu.
  - Compte d'un cabinet (L46 ajoute la variante) : CP et CS du cabinet C, lié à A, tentent la modification des cases
    sur une ligne de A depuis l'espace du cabinet : `page.introuvable` (« Page introuvable. »), HTTP 404, la même
    réponse qu'un uuid qui n'existe pas ; aucun compte d'un cabinet n'ouvre l'espace de la société ni un établissement
    de A.
  - Expert-comptable déclaré (L50 ajoute la variante) : EC de B tente la modification des cases dans l'espace de la
    société de B : une ligne hors de sa portée rend `page.introuvable` (« Page introuvable. »), HTTP 404, la même
    réponse qu'un uuid qui n'existe pas ; dans sa portée, le refus d'autorisation du geste ; rien de B n'est écrit.

### `tests/Feature/Authorization/CocherLesAutorisationsTest` · `test_qui_coche_quoi`

- **Lot** : L04 ; L46 ajoute la variante du cabinet ; L50 celle de l'expert-comptable déclaré.
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Vendeurs et observateurs : seuls le propriétaire et
  - `comptes-et-equipe.md` · Un responsable gère (crée, coche, modifie, suspend, réactive,
  - `comptes-et-equipe.md` · Il ne crée ni ne gère jamais les
  - `comptes-et-equipe.md` · Il n'a jamais les droits de la société
  - `comptes-et-equipe.md` · Il ne crée, ne nomme ni ne retire
  - `comptes-et-equipe.md` · « Livre de police : inscrire un rachat
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; A1 avec « Objets d'occasion ».
  - Matrice : auteur (P, AT, AS, R, V, O) × compte visé (R, V, O, AS, AT) × case (une case commune, « Livre de police
    : inscrire un rachat », une case de la société).
- **Geste** : chaque auteur appelle `PUT /app/{etablissement}/equipe/{compte}/autorisations` (panneau de
  l'établissement) ou `PUT /societe/{societe}/comptes/{compte}/autorisations` (espace de la société).
- **Résultat attendu** :
  - Vendeur ou observateur : P ; R dans A1, ses propres cases seulement ; un administrateur avec l'accès à tous
    seulement pour « Livre de police : inscrire un rachat » ; tout autre auteur : `refus.autorisation` (autorisation
    `equipe.vendeurs_observateurs`, « Votre compte n’a pas l’autorisation « Gérer les vendeurs et les observateurs de
    l’établissement ». »), HTTP 403.
  - Responsable ou administrateur : P seul, sinon `refus.autorisation` (autorisation `proprietaire`, « Votre compte
    n’a pas l’autorisation « Propriétaire de la société ». »), HTTP 403 ; une case qui n'a pas de sens dans
    l'établissement : `refus.autorisations.sans_objet_ici` (« Cette autorisation n’a pas de sens dans cet
    établissement, qui n’a pas coché l’activité qu’elle suppose. »).
  - Cases de la société : seulement à un administrateur.
  - Chaque refus : base inchangée (`autorisations_affectations`, `autorisations_societe` et `journal_audit` comptées
    avant et après).
- **Variantes d'isolation** :
  - Autre établissement : R et AS, sur le compte V2 de A2 : `page.introuvable` (« Page introuvable. »), HTTP 404, la
    même réponse qu'un uuid qui n'existe pas, avant tout contrôle d'autorisation ; rien ne dit que la ligne existe.
  - Autre société : P de B vise le compte V de A par son uuid : `page.introuvable` (« Page introuvable. »), HTTP 404,
    la même réponse qu'un uuid qui n'existe pas ; rien de A n'est écrit ni lu.
  - Autorisation retirée : AT sans l'accès à tous (portée {A1}) : `refus.autorisation` (autorisation
    `equipe.vendeurs_observateurs`, « Votre compte n’a pas l’autorisation « Gérer les vendeurs et les observateurs de
    l’établissement ». »), HTTP 403 pour le livre de police ; base inchangée.
  - Compte d'un cabinet (L46 ajoute la variante) : CP et CS du cabinet C, lié à A, tentent la modification des cases
    sur une ligne de A depuis l'espace du cabinet : `page.introuvable` (« Page introuvable. »), HTTP 404, la même
    réponse qu'un uuid qui n'existe pas ; aucun compte d'un cabinet n'ouvre l'espace de la société ni un établissement
    de A.
  - Expert-comptable déclaré (L50 ajoute la variante) : EC de B tente la modification des cases dans l'espace de la
    société de B : une ligne hors de sa portée rend `page.introuvable` (« Page introuvable. »), HTTP 404, la même
    réponse qu'un uuid qui n'existe pas ; dans sa portée, le refus d'autorisation du geste ; rien de B n'est écrit.

### `tests/Feature/Authorization/CocherLesAutorisationsTest` · `test_responsable_ne_coche_que_ses_propres_cases`

- **Lot** : L04
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Un responsable gère (crée, coche, modifie, suspend, réactive,
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; R sans « Documents : télécharger les documents par période
    (ZIP ou CSV) ».
- **Geste** : R coche à V « Documents : télécharger les documents par période (ZIP ou CSV) », puis « Livre de police :
  inscrire un rachat », par `PUT /app/{etablissement}/equipe/{compte}/autorisations` (panneau de l'établissement) ou
  `PUT /societe/{societe}/comptes/{compte}/autorisations` (espace de la société).
- **Résultat attendu** :
  - Chaque fois : `refus.autorisations.au_dela_des_siennes` (« Un responsable ne coche que les autorisations qu’il a
    lui-même. ») ; base inchangée (`autorisations_affectations`, `autorisations_societe` et `journal_audit` comptées
    avant et après).
- **Variantes d'isolation** :
  - Autre établissement : R, sur le compte V2 de A2 : `page.introuvable` (« Page introuvable. »), HTTP 404, la même
    réponse qu'un uuid qui n'existe pas, avant tout contrôle d'autorisation ; rien ne dit que la ligne existe.

### `tests/Feature/Authorization/CocherLesAutorisationsTest` · `test_responsable_seulement_les_cases_du_proprietaire`

- **Lot** : L04
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Un responsable a tous les droits dans son
  - `cahier/2` · `autorisations_affectations.autorisations_affectations_sans_responsable`
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
- **Geste** : P coche à R « Prix de vente : régler le barème automatique », puis « Documents : télécharger les
  documents par période (ZIP ou CSV) », par `PUT /app/{etablissement}/equipe/{compte}/autorisations` (panneau de
  l'établissement) ou `PUT /societe/{societe}/comptes/{compte}/autorisations` (espace de la société).
- **Résultat attendu** :
  - La première : `refus.autorisations.responsable_sans_case` (« Un responsable a toutes les autorisations de son
    établissement : seules celles du propriétaire se cochent pour lui. ») ; la seconde (une des trois cases du
    propriétaire) : cochée.
- **Variantes d'isolation** : sans objet : les cases ne lisent que le compte visé.

### `tests/Feature/Authorization/CocherLesAutorisationsTest` · `test_cases_jamais_au_vendeur_ni_a_l_observateur`

- **Lot** : L04
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · « Tableau de bord : voir les graphiques
  - `comptes-et-equipe.md` · « Charges : ajouter », autorisation de la
  - `comptes-et-equipe.md` · « Charges : déposer mes notes de frais
  - `cahier/2` · `affectations.affectations_coherentes_avec_le_role`
  - `cahier/2` · `autorisations_affectations.autorisations_affectations_sans_responsable`
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
- **Geste** : P coche à V « Tableau de bord : voir les graphiques », puis « Charges : ajouter (déposer leurs pièces et
  écrire leurs chiffres, sans les valider) » ; à O « Charges : déposer mes notes de frais », par `PUT
  /app/{etablissement}/equipe/{compte}/autorisations` (panneau de l'établissement) ou `PUT
  /societe/{societe}/comptes/{compte}/autorisations` (espace de la société).
- **Résultat attendu** :
  - Les deux premières : `refus.autorisations.jamais_au_vendeur` (« Les graphiques du tableau de bord et l’ajout de
    charges ne se cochent jamais à un vendeur ni à un observateur. ») ; la troisième :
    `refus.autorisations.notes_de_frais_de_l_observateur` (« Un observateur ne dépose pas de notes de frais. ») ; base
    inchangée (`autorisations_affectations`, `autorisations_societe` et `journal_audit` comptées avant et après).
- **Variantes d'isolation** : sans objet : les cases ne lisent que le compte visé.

### `tests/Feature/Authorization/CocherLesAutorisationsTest` · `test_case_d_articles_sans_revente_d_articles`

- **Lot** : L04 ; L11 ajoute les activités.
- **Groupe** : aucun.
- **Règles protégées** :
  - `societe-et-etablissements.md` · Les autorisations d'établissement se rangent en deux familles,
  - `cahier/2` · `autorisations_affectations.autorisations_d_articles_seulement_avec_des_articles`
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; A1 sans « Revente d'articles » ; A2 avec.
- **Geste** : P coche à V une case de la famille « articles », puis la même à V2, par `PUT
  /app/{etablissement}/equipe/{compte}/autorisations` (panneau de l'établissement) ou `PUT
  /societe/{societe}/comptes/{compte}/autorisations` (espace de la société).
- **Résultat attendu** :
  - V (A1) : `refus.autorisations.sans_objet_ici` (« Cette autorisation n’a pas de sens dans cet établissement, qui
    n’a pas coché l’activité qu’elle suppose. ») ; V2 (A2) : cochée.
- **Variantes d'isolation** :
  - La case cochée à V2 ne vaut que dans A2 : V ne l'a pas dans A1.

### `tests/Feature/Authorization/CocherLesAutorisationsTest` · `test_recocher_n_ajoute_que_ce_qui_manque`

- **Lot** : L04
- **Groupe** : aucun.
- **Règles protégées** :
  - `paiements-et-avoirs.md` · Les autres gestes sont protégés par leur état
  - `cahier/2` · `autorisations_affectations.autorisations_affectations_pkey`
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; V a déjà trois cases.
- **Geste** : P renvoie la même liste, puis la même plus une case, par `PUT
  /app/{etablissement}/equipe/{compte}/autorisations` (panneau de l'établissement) ou `PUT
  /societe/{societe}/comptes/{compte}/autorisations` (espace de la société).
- **Résultat attendu** :
  - La même liste : rien n'est écrit (pas de doublon, pas d'entrée au journal) ; plus une case : seule la case
    manquante est insérée (`autorisations_affectations_pkey` n'est jamais atteinte).
- **Variantes d'isolation** : sans objet : les cases ne lisent que le compte visé.

### `tests/Feature/Authorization/CocherLesAutorisationsTest` · `test_autorisation_de_societe_jamais_en_double`

- **Lot** : L12
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Administrateurs : seul le propriétaire les crée et
  - `cahier/2` · `autorisations_societe.autorisations_societe_pkey`
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; AT a `societe.etablissements.gerer`.
- **Geste** : P renvoie `societe.etablissements.gerer` à AT, puis la retire, par `PUT
  /app/{etablissement}/equipe/{compte}/autorisations` (panneau de l'établissement) ou `PUT
  /societe/{societe}/comptes/{compte}/autorisations` (espace de la société).
- **Résultat attendu** :
  - Rien n'est écrit au renvoi ; le retrait supprime la ligne ; entrée au journal d'audit.
- **Variantes d'isolation** :
  - Autre société : P de B vise le compte AT de A par son uuid : `page.introuvable` (« Page introuvable. »), HTTP 404,
    la même réponse qu'un uuid qui n'existe pas ; rien de A n'est écrit ni lu.

### `tests/Feature/Authorization/CocherLesAutorisationsTest` · `test_ni_ses_propres_droits_ni_ceux_du_proprietaire`

- **Lot** : L04
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Personne ne modifie ses propres droits ni ceux
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
- **Geste** : R coche ses propres cases ; AT coche celles de P, par `PUT
  /app/{etablissement}/equipe/{compte}/autorisations` (panneau de l'établissement) ou `PUT
  /societe/{societe}/comptes/{compte}/autorisations` (espace de la société).
- **Résultat attendu** :
  - R sur lui-même : `refus.comptes.ni_soi_ni_le_proprietaire` (« Ce geste ne vise ni votre propre compte, ni celui du
    propriétaire. ») ; P visé : même refus ; base inchangée (`autorisations_affectations`, `autorisations_societe` et
    `journal_audit` comptées avant et après).
- **Variantes d'isolation** : sans objet : le refus ne lit que le compte visé et l'auteur.

### `tests/Feature/Authorization/CocherLesAutorisationsTest` · `test_expert_comptable_sans_autorisations`

- **Lot** : L50
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Ni l'un ni l'autre ne valide jamais une
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; EC de B.
- **Geste** : P de B coche une case à EC par `PUT /app/{etablissement}/equipe/{compte}/autorisations` (panneau de
  l'établissement) ou `PUT /societe/{societe}/comptes/{compte}/autorisations` (espace de la société).
- **Résultat attendu** :
  - `refus.autorisations.compte_sans_autorisations` (« Ce compte n’a pas d’autorisations à cocher. ») ; rien n'est
    écrit.
- **Variantes d'isolation** :
  - Autre société : P de A coche une case au compte EC de B par son uuid : `page.introuvable` (« Page introuvable. »),
    HTTP 404, la même réponse qu'un uuid qui n'existe pas ; rien de B n'est écrit ni lu.

### `tests/Feature/Authorization/CocherLesAutorisationsTest` · `test_modele_du_role_precoche`

- **Lot** : L04 ; L21 ajoute la case des preuves d'exonération ; L34 celle des notes de frais.
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Pour eux, le rôle n'est qu'un modèle qui
  - `comptes-et-equipe.md` · « Charges : déposer mes notes de frais
  - `territoires-et-ventes-hors-de-france.md` · Noter ces preuves, comme le n° du bordereau
  - `territoires-et-ventes-hors-de-france.md` · Le propriétaire et les responsables de l'établissement l'ont
  - `comptes-et-equipe.md` · « Tableau de bord : voir les graphiques
  - `comptes-et-equipe.md` · « Charges : ajouter », autorisation de la
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
- **Geste** : lire le modèle de chaque rôle (`ModeleDuRole::pour($role, $etablissement)`) ; créer un vendeur, un
  observateur et un administrateur sans cases saisies.
- **Résultat attendu** :
  - Vendeur : les cases de vente et « Charges : déposer mes notes de frais » précochées ; « Noter les preuves
    d'exonération et les bordereaux de détaxe » précochée pour le vendeur et l'administrateur, jamais pour
    l'observateur ; « Tableau de bord : voir les graphiques » et « Charges : ajouter » jamais précochées ; chaque case
    précochée reste décochable par qui coche.
- **Variantes d'isolation** : sans objet : le modèle ne lit que l'établissement visé.

### `tests/Feature/Authorization/CocherLesAutorisationsTest` · `test_cases_du_proprietaire_cochees_par_lui_seul`

- **Lot** : L04 ; L29 et L34 ajoutent les écrans qui les lisent.
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · « Tableau de bord : voir les graphiques
  - `comptes-et-equipe.md` · « Charges : ajouter », autorisation de la
  - `comptes-et-equipe.md` · Ni l'un ni l'autre ne valide jamais une
  - `comptes-et-equipe.md` · Le propriétaire coche toutes les autorisations, y compris
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
- **Geste** : R, puis AT, puis P cochent « Tableau de bord : voir les graphiques » et « Charges : ajouter (déposer
  leurs pièces et écrire leurs chiffres, sans les valider) » à AS par `PUT
  /app/{etablissement}/equipe/{compte}/autorisations` (panneau de l'établissement) ou `PUT
  /societe/{societe}/comptes/{compte}/autorisations` (espace de la société).
- **Résultat attendu** :
  - R et AT : `refus.autorisation` (autorisation `proprietaire`, « Votre compte n’a pas l’autorisation « Propriétaire
    de la société ». »), HTTP 403 ; P : cochées ; aucun compte de la société ne reçoit « Charges : voir, ajouter,
    saisir et valider », absente du référentiel des comptes de la société (réservée au cabinet lié et à
    l'expert-comptable déclaré, L34, L49, L50).
- **Variantes d'isolation** :
  - Autre société : P de B vise le compte AS de A par son uuid : `page.introuvable` (« Page introuvable. »), HTTP 404,
    la même réponse qu'un uuid qui n'existe pas ; rien de A n'est écrit ni lu.

### `tests/Feature/Authorization/CocherLesAutorisationsTest` · `test_articles_fabriques_et_livre_de_police`

- **Lot** : L04 ; L15 lit « Articles fabriqués » ; L42 le livre de police.
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · « Articles fabriqués : créer et modifier »,
  - `comptes-et-equipe.md` · « Livre de police : inscrire un rachat
  - `societe-et-etablissements.md` · Les autorisations d'établissement se rangent en deux familles,
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; A1 sans activité ; A2 avec « Revente d'articles » et «
    Objets d'occasion » ; AT a l'accès à tous.
- **Geste** : P coche « Articles fabriqués : créer et modifier » à V ; AT coche « Livre de police : inscrire un rachat
  » à V2 ; R2 tente la même case, par `PUT /app/{etablissement}/equipe/{compte}/autorisations` (panneau de
  l'établissement) ou `PUT /societe/{societe}/comptes/{compte}/autorisations` (espace de la société).
- **Résultat attendu** :
  - « Articles fabriqués : créer et modifier » se coche dans tout établissement, sans case d'activité ; le livre de
    police se coche par P, un responsable autorisé ou un administrateur avec l'accès à tous, jamais précoché ; R2,
    responsable : `refus.autorisations.au_dela_des_siennes` (« Un responsable ne coche que les autorisations qu’il a
    lui-même. ») (un responsable ne coche jamais le livre de police).
- **Variantes d'isolation** :
  - Autre établissement : AS (portée {A1}), sur le compte V2 de A2 : `page.introuvable` (« Page introuvable. »), HTTP
    404, la même réponse qu'un uuid qui n'existe pas, avant tout contrôle d'autorisation ; rien ne dit que la ligne
    existe.

### `tests/Feature/Authorization/DroitsDesRolesTest` · `test_proprietaire_a_tous_les_droits_sous_les_regles_communes`

- **Lot** : L04 ; L22 ajoute la contre-passation, L11 la lecture seule.
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Propriétaire : une société a un seul propriétaire,
  - `comptes-et-equipe.md` · Il contre-passe un paiement saisi par erreur, le
  - `comptes-et-equipe.md` · Les règles qui valent pour tous (lecture seule,
  - `comptes-et-equipe.md` · Le propriétaire coche toutes les autorisations, y compris
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; A2 fermé ; A non validée dans une variante (`nonValidee()`).
- **Geste** : lire les droits de P (`Droits::de($compte)->peut(...)`) pour chaque case et chaque autorisation de la
  société dans A1 et A2 ; tenter un geste d'écriture de A2 fermé ; dès L22, P contre-passe un paiement.
- **Résultat attendu** :
  - P a toutes les autorisations, celles de vente comprises, qu'il n'exerce que là où il a coché « Je vends moi-même
    ici » ; les règles communes s'appliquent à lui : A2 fermé est en lecture seule pour lui aussi
    (`refus.etablissements.ferme` (« Cet établissement est fermé. »)), aucune opération commerciale avant la
    validation de la société ; il contre-passe un paiement, le bon paiement étant enregistré par un compte autorisé à
    vendre.
- **Variantes d'isolation** :
  - Autre société : P de A ouvre B1 par son uuid : `page.introuvable` (« Page introuvable. »), HTTP 404, la même
    réponse qu'un uuid qui n'existe pas ; aucun droit de P ne vaut hors de A.

### `tests/Feature/Authorization/DroitsDesRolesTest` · `test_administrateur_ne_vend_que_si_on_lui_coche_la_vente`

- **Lot** : L04 ; L21 et L22 ajoutent les gestes de vente.
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Il ne vend pas, sauf si le propriétaire
  - `comptes-et-equipe.md` · S'il y est autorisé, il contre-passe un paiement
  - `tableau-de-bord.md` · Vendeurs : les ventes sont faites par les
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; AS sans case de vente, puis avec « Créer et émettre une
    facture » cochée par P.
- **Geste** : lire `Droits::de(AS)->peut('facture.emettre', A1)` ; dès L21, AS émet une facture.
- **Résultat attendu** :
  - Sans la case : faux, et le geste rend `refus.autorisation` (autorisation `facture.emettre`, « Votre compte n’a pas
    l’autorisation « Factures : émettre ». »), HTTP 403 ; avec : vrai, la facture s'émet ; les vendeurs du tableau de
    bord sont les responsables, les vendeurs, et un administrateur ou un observateur seulement si on lui a coché la
    vente.
- **Variantes d'isolation** :
  - Autre établissement : AS, sur A2 de A2 : `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse
    qu'un uuid qui n'existe pas, avant tout contrôle d'autorisation ; rien ne dit que la ligne existe.

### `tests/Feature/Authorization/DroitsDesRolesTest` · `test_responsable_a_tous_les_droits_de_son_etablissement_jamais_de_la_societe`

- **Lot** : L04 ; L12
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Un responsable a tous les droits dans son
  - `comptes-et-equipe.md` · Il n'a jamais les droits de la société
  - `comptes-et-equipe.md` · Il ne crée, ne nomme ni ne retire
  - `comptes-et-equipe.md` · Gestes réservés au propriétaire : connecter la plateforme
  - `isolation-et-lectures.md` · Espace d'administration, pour le propriétaire et, dans sa
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
- **Geste** : lire les droits de R dans A1, dans A2 et pour chaque autorisation de la société ; R ouvre l'espace de la
  société et la page du journal d'audit.
- **Résultat attendu** :
  - Dans A1 : toutes les cases sans case cochée (sauf les trois du propriétaire) ; dans A2 : aucune ; aucune
    autorisation de la société ; l'espace de la société : `page.pas_ouverte` (« Cette page n’est pas ouverte à votre
    compte. »), HTTP 403.
- **Variantes d'isolation** :
  - Autre établissement : R, sur A2 de A2 : `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse
    qu'un uuid qui n'existe pas, avant tout contrôle d'autorisation ; rien ne dit que la ligne existe.

### `tests/Feature/Authorization/GestesDuProprietaireTest` · `test_gestes_reserves_au_proprietaire`

- **Lot** : L05 (journal d'audit) ; L11 ajoute la cession, L12 la transmission, L26 les attestations, L38 la
  plateforme agréée, L35 l'accord sur une déclaration.
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Gestes réservés au propriétaire : connecter la plateforme
  - `comptes-et-equipe.md` · Il n'a jamais les droits de la société
  - `comptes-et-equipe.md` · Attestations : signer les attestations dans l'application reste
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; AT avec toutes les autorisations de la société.
- **Geste** : AT, puis P, appellent chaque geste réservé au propriétaire : consulter le journal d'audit (et chaque
  geste que les lots suivants ajoutent à la liste `GestesDuProprietaire::LISTE`).
- **Résultat attendu** :
  - AT : `refus.autorisation` (autorisation `proprietaire`, « Votre compte n’a pas l’autorisation « Propriétaire de la
    société ». »), HTTP 403 pour chacun, quelles que soient ses autorisations ; P : permis ; la liste du test est
    celle de `comptes-et-equipe.md`, « Gestes réservés au propriétaire », mot pour mot.
- **Variantes d'isolation** :
  - Compte d'un cabinet (L46 ajoute la variante) : CP et CS du cabinet C, lié à A, tentent chaque geste sur une ligne
    de A depuis l'espace du cabinet : `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse qu'un uuid
    qui n'existe pas ; aucun compte d'un cabinet n'ouvre l'espace de la société ni un établissement de A.
  - Expert-comptable déclaré (L50 ajoute la variante) : EC de B tente chaque geste dans l'espace de la société de B :
    une ligne hors de sa portée rend `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse qu'un uuid
    qui n'existe pas ; dans sa portée, le refus d'autorisation du geste ; rien de B n'est écrit.

### `tests/Feature/Authorization/AttestationsTest` · `test_signer_reserve_au_proprietaire_qui_a_valide_la_societe`

- **Lot** : L26
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Attestations : signer les attestations dans l'application reste
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; A validée par P (code du courrier saisi par P).
- **Geste** : P, puis AT, signent l'attestation de A dans l'application ; puis P de B, qui n'a pas validé B lui-même.
- **Résultat attendu** :
  - P : signée ; AT : `refus.autorisation` (autorisation `proprietaire`, « Votre compte n’a pas l’autorisation «
    Propriétaire de la société ». »), HTTP 403 ; un propriétaire qui n'a pas validé la société : refusé par le message
    que le module 6 ajoute au catalogue.
- **Variantes d'isolation** :
  - Autre société : P de B vise l'attestation de A par son uuid : `page.introuvable` (« Page introuvable. »), HTTP
    404, la même réponse qu'un uuid qui n'existe pas ; rien de A n'est écrit ni lu.

### `tests/Feature/Authorization/FigeLeNomDeSesAuteursTest` · `test_nom_tel_qu_au_moment_du_geste`

- **Lot** : L04 ; chaque lot qui cite un compte ajoute sa table.
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · L'historique garde le nom de chaque personne tel
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
- **Geste** : R crée V (« Denis Roux ») ; P renomme R ; lire l'entrée du journal et `users.cree_par`.
- **Résultat attendu** :
  - L'entrée garde le nom de R d'avant le renommage ; chaque table qui cite un compte (`FigeLeNomDeSesAuteurs`) garde
    le nom du moment du geste.
- **Variantes d'isolation** : sans objet : le nom figé est celui d'un compte de la société de la ligne.

### `tests/Feature/Authorization/AutorisationsDesGestesTest` · `test_geste_sans_son_autorisation_refuse`

- **Lot** : L04 ; chaque lot ajoute ses gestes au fournisseur de données.
- **Groupe** : aucun.
- **Règles protégées** :
  - `demonstration.md` · Ses règles sont celles de PILIQI : chaque
  - `ecrans.md` · Écrans : une erreur métier s'affiche partout en
  - `CLAUDE.md` · Une erreur métier s'affiche partout en alerte claire,
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
  - Fournisseur de données : chaque geste du module 1 et l'autorisation qu'il demande (la matrice de `gestes.test.js`
    de la maquette, « matrice : … »), `compte.afficher_identifiant` compris (permis à AT et AS pour un membre de leur
    portée, `refus.comptes.identifiant_deja_lu` à P, la page introuvable à tout autre compte de la société) ; pour
    chacun, un compte dans la portée qui n'a que cette autorisation en moins.
- **Geste** : le compte appelle la route du geste.
- **Résultat attendu** :
  - Chaque fois : `refus.autorisation` (« Votre compte n’a pas l’autorisation « <libellé de l'autorisation du geste>
    ». »), HTTP 403, l'autorisation nommée par son libellé du catalogue ou du référentiel, en alerte française ; rien
    n'est écrit ; le même compte avec l'autorisation réussit.
- **Variantes d'isolation** :
  - Un compte hors de la portée : `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse qu'un uuid qui
    n'existe pas avant le contrôle d'autorisation (ordre des refus).

### `tests/Feature/Authorization/EspacesDesGestesTest` · `test_geste_hors_de_son_espace_refuse`

- **Lot** : L06 ; chaque lot ajoute ses gestes.
- **Groupe** : aucun.
- **Règles protégées** :
  - `ecrans.md` · Un écran de l'espace courant que le compte
  - `ecrans.md` · Le menu de l'espace de la société ne
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
  - Fournisseur de données : chaque geste du module 1 et ses espaces (`compte.creer` : société et établissement ;
    `administrateur.creer` : société ; `etablissement.creer` : société et cabinet ; `compte.afficher_identifiant` :
    société seule ; …).
- **Geste** : appeler chaque geste depuis un espace qui n'est pas le sien (une route d'un autre panneau).
- **Résultat attendu** :
  - Chaque fois : `page.pas_ouverte` (« Cette page n’est pas ouverte à votre compte. »), HTTP 403 ; rien n'est écrit.
- **Variantes d'isolation** :
  - Compte d'un cabinet (L46 ajoute la variante) : CP et CS du cabinet C, lié à A, tentent un geste de la société sur
    une ligne de A depuis l'espace du cabinet : `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse
    qu'un uuid qui n'existe pas ; aucun compte d'un cabinet n'ouvre l'espace de la société ni un établissement de A.
  - Expert-comptable déclaré (L50 ajoute la variante) : EC de B tente un geste d'un établissement dans l'espace de la
    société de B : une ligne hors de sa portée rend `page.introuvable` (« Page introuvable. »), HTTP 404, la même
    réponse qu'un uuid qui n'existe pas ; dans sa portée, le refus d'autorisation du geste ; rien de B n'est écrit.

### `tests/Feature/Authorization/OuvrirUnEspaceTest` · `test_ouvre_les_espaces_du_compte`

- **Lot** : L06 ; L46 ajoute la variante du cabinet ; L50 celle de l'expert-comptable déclaré.
- **Groupe** : aucun.
- **Règles protégées** :
  - `isolation-et-lectures.md` · Espace d'administration, pour le propriétaire et, dans sa
  - `isolation-et-lectures.md` · la liste et le tableau de bord des
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
- **Geste** : chaque compte appelle `espace.ouvrir` (société, puis A1, puis A2).
- **Résultat attendu** :
  - P et AT : société, A1, A2 ; AS : société, A1 ; R, V, O : A1 seulement ; la session porte l'espace et
    l'établissement choisis.
- **Variantes d'isolation** :
  - Autre société : P de B ouvre A1 par son uuid : `page.introuvable` (« Page introuvable. »), HTTP 404, la même
    réponse qu'un uuid qui n'existe pas ; la session ne change pas.
  - Compte d'un cabinet (L46 ajoute la variante) : CP et CS du cabinet C, lié à A, tentent l'ouverture d'un espace de
    A sur une ligne de A depuis l'espace du cabinet : `page.introuvable` (« Page introuvable. »), HTTP 404, la même
    réponse qu'un uuid qui n'existe pas ; aucun compte d'un cabinet n'ouvre l'espace de la société ni un établissement
    de A.
  - Expert-comptable déclaré (L50 ajoute la variante) : EC de B tente l'ouverture d'un établissement de B dans
    l'espace de la société de B : une ligne hors de sa portée rend `page.introuvable` (« Page introuvable. »), HTTP
    404, la même réponse qu'un uuid qui n'existe pas ; dans sa portée, le refus d'autorisation du geste ; rien de B
    n'est écrit.

### `tests/Feature/Authorization/OuvrirUnEspaceTest` · `test_etablissement_non_ouvrable_introuvable`

- **Lot** : L06
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · Aucun écran ni aucun message du panneau d'un
  - `isolation-et-lectures.md` · Une donnée d'un établissement qui dit quelque chose
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
- **Geste** : AS ouvre A2 ; R ouvre A2 ; P de B ouvre A1 ; un uuid qui n'existe pas ; l'`id` de A1 à la place de son
  uuid.
- **Résultat attendu** :
  - Chaque fois : `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse qu'un uuid qui n'existe pas ;
    la session ne change pas ; la réponse ne dit rien de l'établissement.
- **Variantes d'isolation** :
  - Ce test est lui-même la variante : autre établissement, autre société, ligne absente, mauvais désignateur.

### `tests/Feature/Authorization/OuvrirUnEspaceTest` · `test_espace_qui_n_est_pas_celui_du_compte`

- **Lot** : L06
- **Groupe** : aucun.
- **Règles protégées** :
  - `ecrans.md` · Un écran de l'espace courant que le compte
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
- **Geste** : R, V et O ouvrent l'espace de la société ; P de A ouvre l'espace d'un cabinet.
- **Résultat attendu** :
  - Chaque fois : `page.pas_ouverte` (« Cette page n’est pas ouverte à votre compte. »), HTTP 403 ; la session ne
    change pas.
- **Variantes d'isolation** : sans objet : l'espace ne lit que le compte connecté.

### `tests/Feature/Tenancy/PorteeDesGestesTest` · `test_ligne_hors_de_la_portee_introuvable`

- **Lot** : L06 ; chaque lot ajoute ses gestes.
- **Groupe** : aucun.
- **Règles protégées** :
  - `isolation-et-lectures.md` · Une référence vers une ligne qu'un compte ne
  - `CLAUDE.md` · Aucun écran ni aucun message du panneau d'un
  - `isolation-et-lectures.md` · Chaque société est strictement isolée des autres, et
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
  - Fournisseur de données : chaque geste du module 1 qui vise une ligne (compte, établissement, notification ;
    `compte.afficher_identifiant` compris), avec quatre désignations : une ligne de B, une ligne de A2 pour AS, un
    uuid absent, l'`id` de la ligne.
- **Geste** : appeler la route du geste avec chaque désignation.
- **Résultat attendu** :
  - Chaque fois : `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse qu'un uuid qui n'existe pas,
    avant tout contrôle d'autorisation et toute écriture ; aucune réponse ne porte l'`id` d'une ligne ni ne dit à qui
    elle appartient.
- **Variantes d'isolation** :
  - Ce test est lui-même la variante : chaque désignation est une variante d'isolation.

### `tests/Feature/Authorization/GestesSansJetonTest` · `test_geste_repete_protege_par_son_etat`

- **Lot** : L12 ; L11 ajoute les gestes des établissements.
- **Groupe** : aucun.
- **Règles protégées** :
  - `paiements-et-avoirs.md` · Les autres gestes sont protégés par leur état
  - `paiements-et-avoirs.md` · Une demande répétée après une réponse perdue renvoie
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
  - Fournisseur de données : chaque geste du module 1 sans jeton et l'état qui le protège (suspendre : `pas_actif` ;
    réactiver : `pas_suspendu` ; retirer : `deja_retire` ; réintégrer : `pas_retire` ; rôle : `meme_role` ; nommer :
    `deja_responsable` ; annuler : `aucune_nomination_en_attente` ; fermer : `deja_ferme` ; rouvrir : `pas_ferme` ;
    cases et portée : rien de plus à écrire).
- **Geste** : envoyer deux fois de suite la même demande du geste, la première réponse perdue.
- **Résultat attendu** :
  - La seconde demande rend le refus de son état, ou ne change rien ; jamais deux écritures, deux entrées au journal
    ni deux notifications.
  - Seule exception : `compte.afficher_identifiant`, qui n'écrit qu'au journal d'audit : chaque demande est une
    nouvelle demande de voir l'identifiant, deux demandes donnent deux entrées `identifiant_affiche` (et deux
    notifications au propriétaire tant que le mot de passe est encore l'identifiant).
- **Variantes d'isolation** : sans objet : chaque demande ne lit que sa propre ligne.

### `tests/Feature/Authorization/GestesProposesTest` · `test_chaque_geste_propose_est_accepte`

- **Lot** : L11 (gestes sur un établissement et dans la société) ; L12 (gestes sur un compte) ; chaque lot ajoute ses
  gestes.
- **Groupe** : aucun.
- **Règles protégées** :
  - `ecrans.md` · Le menu de l'espace de la société ne
  - `demonstration.md` · Ses règles sont celles de PILIQI : chaque
  - `ecrans.md` · Un écran de l'espace courant que le compte
  - `comptes-et-equipe.md` · Il ne se montre qu'à la personne, au
  - `isolation-et-lectures.md` · Une donnée d'un établissement qui dit quelque chose
- **Données de départ** :
  - `JeuDesEcransDuModule1` (« Données du module 1 ») : chaque compte des données fictives du module 1 dans chacun de
    ses espaces (une session par compte et par espace ; celles du compte suspendu et du compte retiré ne tiennent pas)
    ; pour chaque société, une entrée active du répertoire libre dans PILIQI (`Http::fake`).
  - Les gestes proposés sont ceux que la policy commune aux écrans et aux routes (L04, L06) rend pour la session : sur
    un compte (« Nommer responsable », « Redonner l'accès », « Suspendre », « Réactiver », « Retirer », « Réintégrer
    », le passage de vendeur à observateur et inversement (« Rôle et autorisations »), « Afficher l'identifiant », les
    cases quand au moins une se change pour l'auteur) ; sur un établissement (créer un vendeur, un observateur, un
    responsable, fermer, rouvrir, « Je vends moi-même ici », activités, nom, code, voie, complément et code postal
    d'un établissement en diffusion partielle) ; dans la société (créer un établissement, créer un administrateur).
- **Geste** : pour chaque session, chaque compte et chaque établissement de sa société, puis un compte et un
  établissement d'une autre société : lire les gestes proposés (les boutons et les entrées des menus ⋯ que la page
  rend), puis appeler la route de chaque geste proposé avec une saisie valable (le mot de passe de la session, le
  motif `temporaire`, le même nom, les mêmes activités, la même case recochée).
- **Résultat attendu** :
  - Chaque geste proposé est accepté par le serveur ; chaque geste accepté était proposé ; chaque geste a, sur ces
    données, au moins une tentative acceptée et une refusée.
  - « Afficher l'identifiant » n'est proposé qu'à un administrateur, sur un compte de membre de sa portée, dans
    l'espace de la société ; à P, à la personne elle-même et à R (pour ses vendeurs et ses observateurs), qui lisent
    l'identifiant, jamais.
  - Aucun écran ne déduit un droit du nom d'un rôle : la recherche dans `resources/` et `app/` ne trouve aucune
    condition d'affichage sur un rôle, seulement l'appel de la policy.
- **Variantes d'isolation** :
  - Autre société : un compte et un établissement d'une autre société ne donnent aucun geste, et leur route rend
    `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse qu'un uuid qui n'existe pas.
  - Autre établissement : AS ne se voit proposer aucun geste sur un compte ni un établissement de A2.

### `tests/Feature/Authorization/GestesProposesTest` · `test_chaque_geste_refuse_est_cache`

- **Lot** : L11 (gestes sur un établissement et dans la société) ; L12 (gestes sur un compte) ; chaque lot ajoute ses
  gestes.
- **Groupe** : aucun.
- **Règles protégées** :
  - `ecrans.md` · Le menu de l'espace de la société ne
  - `demonstration.md` · Ses règles sont celles de PILIQI : chaque
  - `ecrans.md` · Un écran de l'espace courant que le compte
  - `comptes-et-equipe.md` · Autorisé à créer les établissements (avec l'accès à
  - `societe-et-etablissements.md` · Il a un code court, unique dans la
- **Données de départ** :
  - Le même jeu ; L. Ferrand (administrateur de `FDF` seul, avec `societe.acces.redonner` et
    `societe.etablissements.gerer`, sans l'accès à tous) reçoit en plus `societe.responsables.nommer`.
- **Geste** : pour chaque session, chaque compte et chaque établissement : appeler la route de chaque geste que la
  page ne propose pas, avec la même saisie valable ; puis lire les pages de L. Ferrand ; puis lire les gestes d'un
  compte, d'un établissement et de la société sans session.
- **Résultat attendu** :
  - Chaque geste que la page ne propose pas est refusé par le serveur (refus d'autorisation, refus de l'état, page
    introuvable ou page pas ouverte), rien n'étant écrit ; la page ne le rend ni caché ni grisé dans le HTML.
  - L. Ferrand : sur `FDF`, seulement la création d'un compte de responsable, la fermeture et le nom ; ni le code ni
    les activités (l'accès à tous manque) ; sur `LYO`, hors de sa portée, aucun geste ; dans la société, pas « Créer
    un établissement » ; chacun de ces gestes cachés est refusé par sa route.
  - « Créer un administrateur » n'est proposé qu'au propriétaire d'une société de type « Entreprise » ; L. Fontaine
    (administrateur) ne l'a pas, et sa route le refuse : `refus.autorisation` (autorisation `proprietaire`, « Votre
    compte n’a pas l’autorisation « Propriétaire de la société ». »), HTTP 403.
  - Sans session : aucun geste sur un compte, un établissement ni dans la société ; chaque route renvoie à la
    connexion.
- **Variantes d'isolation** :
  - Ce test est lui-même la variante : chaque compte de chaque société des données fictives, sur les lignes de sa
    société, de ses établissements et d'une autre société.

### `tests/Feature/Authorization/GestesProposesTest` · `test_afficher_un_ecran_n_ecrit_rien`

- **Lot** : L11 ; chaque lot ajoute ses écrans.
- **Groupe** : aucun.
- **Règles protégées** :
  - `ecrans.md` · Afficher un écran ou proposer un geste n'écrit
  - `ecrans.md` · Un écran de l'espace courant que le compte
  - `CLAUDE.md` · 8. Écrans et gestes : pas de maquette,
- **Données de départ** :
  - `JeuDesEcransDuModule1` (« Données du module 1 ») ; chaque compte dans chacun de ses espaces.
- **Geste** : ouvrir chaque page du module 1 (« Comptes », fiche d'un compte, « Établissements », fiche d'un
  établissement, création d'un établissement, journal d'audit) pour chaque compte, sur chaque compte et chaque
  établissement de sa société, et sur un compte et un établissement d'une autre société.
- **Résultat attendu** :
  - L'empreinte de toute la base (nombre de lignes et contenu de chaque table) est la même avant et après.
  - La policy n'écrit jamais : une écriture dans une policy lève une exception, journalisée, et la page rend une
    erreur technique, jamais une écriture silencieuse.
- **Variantes d'isolation** :
  - Chaque compte de chaque société, sur ses lignes et sur celles d'une autre société : aucune page ne change la base,
    qu'elle s'ouvre, soit refusée ou introuvable.

### `tests/Feature/Authorization/ReferentielDesAutorisationsTest` · `test_referentiels_ecrits_par_leur_migration`

- **Lot** : L04
- **Groupe** : aucun.
- **Règles protégées** :
  - `societe-et-etablissements.md` · Les autorisations d'établissement se rangent en deux familles,
  - `cahier/2` · `referentiel_autorisations_etablissement.referentiel_autorisations_etablissement_famille_connue`
- **Données de départ** :
  - La base migrée ; `App\Domain\Comptes\PermissionRegistry`.
- **Geste** : lire les deux référentiels en base et les constantes de `PermissionRegistry`.
- **Résultat attendu** :
  - Chaque constante a sa ligne, chaque ligne sa constante ; les familles « articles » et « commune » seules ; aucune
    chaîne d'autorisation écrite hors de `PermissionRegistry` (recherche dans `app/`) ; les libellés sont ceux de la
    maquette (`referentiels.js`), recopiés dans `tests/Fixtures/maquette/`.
- **Variantes d'isolation** : sans objet : un référentiel n'a pas de société.

### `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_proprietaire_cree_un_etablissement_lu_au_repertoire`

- **Lot** : L11 ; L46 ajoute la variante du cabinet ; L50 celle de l'expert-comptable déclaré.
- **Groupe** : aucun.
- **Règles protégées** :
  - `societe-et-etablissements.md` · Création des autres établissements :
  - `societe-et-etablissements.md` · Ils se créent dans l'espace d'administration de la
  - `societe-et-etablissements.md` · À la création, PILIQI propose la liste des
  - `societe-et-etablissements.md` · Le SIRET, à clé de contrôle valide, actif
  - `societe-et-etablissements.md` · Chaque nouvel établissement, changement de SIRET ou réouverture
  - `societe-et-etablissements.md` · PILIQI lit et garde le code d'activité de
  - `societe-et-etablissements.md` · Chacun garde sa caisse, ses stocks, ses ventes,
  - `societe-et-etablissements.md` · Il a un code court, unique dans la
  - `cahier/2` · `etablissements.etablissements_code_activite_et_nomenclature`
  - `cahier/2` · `etablissements.etablissements_adresse_du_repertoire`
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; A validée ; le répertoire Sirene répondu par `Http::fake` («
    Données du module 1 ») avec l'entrée active « CAVE FERRAND » (…00038 sous le SIREN de A : « 5 place des Terreaux
    », 69001, Lyon, commune 69381, 47.25Z en NAF rév. 2).
- **Geste** : P choisit la tuile de cette entrée et appelle `POST /societe/{societe}/etablissements` (espace de la
  société ; `POST /cabinet/etablissements` dans un cabinet) ; le client n'envoie que le SIRET (tapé dans « Saisir un
  NIC » ou celui d'une tuile), le nom, le code, les activités, l'e-mail, « Je vends moi-même ici » avec le mot de
  passe, et, en diffusion partielle seulement, la voie, le complément d'adresse et le code postal (ici : nom « Cave
  Ferrand · Terreaux », code `cav`, « Revente d'articles », e-mail « Terreaux@Exemple.fr »).
- **Résultat attendu** :
  - Un établissement de A : SIRET = SIREN de A + NIC 00038 ; adresse « 5 place des Terreaux », complément vide, code
    postal 69001, commune 69381, ville « Lyon », territoire `metropole`, code d'activité `47.25Z` et nomenclature
    `naf_rev2`, `diffusion_partielle` faux, tous recopiés de l'entrée que le serveur lit à l'API, jamais de la demande
    ; `etablissement_verifie_le` à l'instant du geste (UTC) ; `est_etablissement_principal` faux (A en a déjà un) ;
    nom et code saisis, le code écrit `CAV` ; l'e-mail écrit en minuscules ; activités cochées ; barème, délais de
    relance, délai de paiement et mentions par défaut de PILIQI.
  - Une ligne `sirets_etablissements` (le SIRET réservé) ; une période d'activité ouverte (A validée) ; une entrée
    `etablissement_cree` au journal d'audit de A (nom, code, SIRET, territoire, diffusion partielle, activités, « Je
    vends moi-même ici ») ; `confirmation.etablissement.creer` (« Établissement Cave Ferrand · Terreaux créé. »).
  - Le répertoire : une seule requête à l'API Sirene, pour ce SIRET (`Http::assertSentCount(1)`), aucune autre requête
    (`Http::preventStrayRequests()`).
- **Variantes d'isolation** :
  - Autre société : P de B tape le NIC 00038 : le SIRET composé porte le SIREN de B, sans entrée au répertoire
    (réponse « non trouvé ») : `refus.etablissements.siret_inconnu_au_repertoire` (« Ce SIRET est inconnu au
    répertoire Sirene de l’INSEE : l’établissement ne peut être ni créé ni rouvert dans PILIQI. À la création,
    vérifiez le NIC saisi. ») ; l'entrée de A n'est jamais demandée pour B.
  - Compte d'un cabinet (L46 ajoute la variante) : CP et CS du cabinet C, lié à A, tentent la création d'un
    établissement de A sur une ligne de A depuis l'espace du cabinet : `page.introuvable` (« Page introuvable. »),
    HTTP 404, la même réponse qu'un uuid qui n'existe pas ; aucun compte d'un cabinet n'ouvre l'espace de la société
    ni un établissement de A.
  - Expert-comptable déclaré (L50 ajoute la variante) : EC de B tente la création d'un établissement de B dans
    l'espace de la société de B : une ligne hors de sa portée rend `page.introuvable` (« Page introuvable. »), HTTP
    404, la même réponse qu'un uuid qui n'existe pas ; dans sa portée, le refus d'autorisation du geste ; rien de B
    n'est écrit.

### `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_champs_du_repertoire_refuses_de_l_ecran`

- **Lot** : L11
- **Groupe** : aucun.
- **Règles protégées** :
  - `societe-et-etablissements.md` · À la création, PILIQI propose la liste des
  - `societe-et-etablissements.md` · Il se lit au code de la commune
  - `societe-et-etablissements.md` · PILIQI lit et garde le code d'activité de
  - `societe-et-etablissements.md` · Le SIRET, à clé de contrôle valide, actif
  - `cahier/2` · `etablissements.etablissements_adresse_du_repertoire`
  - `cahier/2` · `etablissements.etablissements_territoire_connu`
  - `cahier/2` · `etablissements.etablissements_code_activite_et_nomenclature`
  - `cahier/2` · `etablissements.etablissements_territoire_figee`
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; le répertoire Sirene répondu par `Http::fake` (« Données du
    module 1 ») avec l'entrée active « CAVE FERRAND » (…00038 sous le SIREN de A : « 5 place des Terreaux », 69001,
    Lyon, commune 69381, 47.25Z en NAF rév. 2) et l'entrée active en diffusion partielle (…00095 : ni enseigne, ni
    voie, ni complément, ni code postal ; commune 69266, Villeurbanne ; 47.11G en NAF 2025).
- **Geste** : P appelle `POST /societe/{societe}/etablissements` (espace de la société ; `POST
  /cabinet/etablissements` dans un cabinet) pour chacune des deux entrées en ajoutant à la demande, un champ à la fois
  puis tous ensemble : `code_commune = 97801`, `ville = Marigot`, `territoire = saint_martin`, `pays = MF`,
  `diffusion_partielle` (vrai pour CAVE FERRAND, faux pour l'entrée en diffusion partielle), `code_activite = 69.20Y`,
  `nomenclature_activite = naf_2025`, `etablissement_verifie_le` à une date passée, `etat = actif`, `enseigne =
  ENSEIGNE INVENTÉE`, `est_etablissement_principal = true`, `siren` d'un autre SIREN (le code postal n'y est pas : il
  se tape en diffusion partielle, et hors diffusion partielle `test_adresse_du_repertoire_hors_diffusion_partielle` le
  refuse ; le champ `repertoire` est éprouvé par `test_entree_du_repertoire_envoyee_par_l_ecran_refusee`).
- **Résultat attendu** :
  - Chaque champ, avec ou sans diffusion partielle : refusée comme une saisie forgée (`ErreurTechnique` journalisée
    avec le nom du champ, alerte `refus.base.structure` (« Cette opération n’a pas pu être enregistrée. Rien n’a été
    modifié. »), HTTP 422), rien n'étant écrit ; aucun établissement de Lyon ou de Villeurbanne ne devient un
    établissement de Saint-Martin, hors TVA, ni d'une autre activité, ni « vérifié », ni principal par la demande ;
    base inchangée (`etablissements`, `sirets_etablissements`, `periodes_activite`, `affectations`,
    `autorisations_affectations` et `journal_audit` comptées avant et après).
  - Aucune requête à l'API Sirene (`Http::assertNothingSent()`) : la saisie forgée se refuse avant toute lecture.
  - La même demande sans ces champs crée l'établissement avec les seules valeurs de l'entrée (test précédent).
- **Variantes d'isolation** : sans objet : la saisie forgée ne lit que la société de la session.

### `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_adresse_du_repertoire_hors_diffusion_partielle`

- **Lot** : L11
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `etablissements.etablissements_adresse_du_repertoire`
  - `societe-et-etablissements.md` · À la création, PILIQI propose la liste des
  - `societe-et-etablissements.md` · Un établissement en diffusion partielle (adresse exacte cachée
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; le répertoire Sirene répondu par `Http::fake` (« Données du
    module 1 ») avec l'entrée active « CAVE FERRAND » (…00038 sous le SIREN de A : « 5 place des Terreaux », 69001,
    Lyon, commune 69381, 47.25Z en NAF rév. 2).
- **Geste** : P appelle `POST /societe/{societe}/etablissements` (espace de la société ; `POST
  /cabinet/etablissements` dans un cabinet) pour cette entrée avec une voie tapée (« 1 rue Inventée »), puis avec un
  complément tapé (« Bâtiment B »), puis avec les deux vides (chaînes vides), puis avec un code postal tapé (« 69001
  », celui du répertoire, puis « 69002 »).
- **Résultat attendu** :
  - Voie, complément ou code postal tapé, même vide, même le code postal du répertoire :
    `refus.etablissements.adresse_du_repertoire` (« L’adresse, la commune et le code postal de l’établissement sont
    ceux du répertoire Sirene : ils ne se modifient pas ici. Un déménagement passe par un changement de SIRET. ») ;
    base inchangée (`etablissements`, `sirets_etablissements`, `periodes_activite`, `affectations`,
    `autorisations_affectations` et `journal_audit` comptées avant et après) ; aucune ligne n'est réservée.
  - La même demande sans ces deux champs : créée avec l'adresse de l'entrée (« 5 place des Terreaux », complément
    vide).
- **Variantes d'isolation** : sans objet : l'adresse ne lit que l'entrée du SIRET demandé.

### `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_siret_inconnu_au_repertoire`

- **Lot** : L11
- **Groupe** : aucun.
- **Règles protégées** :
  - `societe-et-etablissements.md` · Le SIRET, à clé de contrôle valide, actif
  - `societe-et-etablissements.md` · Chaque nouvel établissement, changement de SIRET ou réouverture
  - `societe-et-etablissements.md` · Un établissement en diffusion partielle (adresse exacte cachée
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; le répertoire Sirene répondu par `Http::fake` (« Données du
    module 1 ») sans entrée pour un NIC dont le SIRET a une clé juste (l'API répond « non trouvé »).
- **Geste** : P tape ce NIC dans « Saisir un NIC » et appelle `POST /societe/{societe}/etablissements` (espace de la
  société ; `POST /cabinet/etablissements` dans un cabinet) (la demande avec un champ `repertoire` forgé est reprise
  par `test_entree_du_repertoire_envoyee_par_l_ecran_refusee`).
- **Résultat attendu** :
  - Une fois : `refus.etablissements.siret_inconnu_au_repertoire` (« Ce SIRET est inconnu au répertoire Sirene de
    l’INSEE : l’établissement ne peut être ni créé ni rouvert dans PILIQI. À la création, vérifiez le NIC saisi. ») ;
    base inchangée (`etablissements`, `sirets_etablissements`, `periodes_activite`, `affectations`,
    `autorisations_affectations` et `journal_audit` comptées avant et après) ; aucune ligne n'est réservée ; une seule
    requête à l'API Sirene, pour ce SIRET (`Http::assertSentCount(1)`), aucune autre requête
    (`Http::preventStrayRequests()`).
  - Le refus ne dit rien d'autre : ni nom, ni adresse, ni autre société.
- **Variantes d'isolation** :
  - Autre société : P de A tape le NIC d'un établissement de B (autre SIREN) : le SIRET composé avec le SIREN de A n'a
    pas d'entrée, même refus ; rien de B n'est lu ni dit.

### `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_siret_ferme_au_repertoire`

- **Lot** : L11
- **Groupe** : aucun.
- **Règles protégées** :
  - `societe-et-etablissements.md` · Le SIRET, à clé de contrôle valide, actif
  - `societe-et-etablissements.md` · Chaque nouvel établissement, changement de SIRET ou réouverture
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; le répertoire Sirene répondu par `Http::fake` (« Données du
    module 1 ») avec l'entrée fermée (…00087 : « FERRAND CROIX-ROUSSE », 3 place de la Croix-Rousse, 69004 Lyon,
    commune 69384).
- **Geste** : P tape le NIC 00087 dans « Saisir un NIC » et appelle `POST /societe/{societe}/etablissements` (espace
  de la société ; `POST /cabinet/etablissements` dans un cabinet).
- **Résultat attendu** :
  - `refus.etablissements.siret_ferme_au_repertoire` (« Cet établissement est fermé au répertoire Sirene de l’INSEE :
    il ne peut être ni créé ni rouvert dans PILIQI. ») ; base inchangée (`etablissements`, `sirets_etablissements`,
    `periodes_activite`, `affectations`, `autorisations_affectations` et `journal_audit` comptées avant et après) ;
    aucune ligne n'est réservée ; une seule requête à l'API Sirene, pour ce SIRET (`Http::assertSentCount(1)`), aucune
    autre requête (`Http::preventStrayRequests()`) ; l'écran ne propose jamais une entrée fermée en tuile.
- **Variantes d'isolation** : sans objet : le répertoire ne se lit que pour le SIREN de la société de la session.

### `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_controles_de_piliqi_avant_la_lecture_du_repertoire`

- **Lot** : L11
- **Groupe** : aucun.
- **Règles protégées** :
  - `societe-et-etablissements.md` · À la création, PILIQI propose la liste des
  - `societe-et-etablissements.md` · Le SIRET, à clé de contrôle valide, actif
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; le répertoire Sirene répondu par `Http::fake` (« Données du
    module 1 ») ; `Http::preventStrayRequests()`.
- **Geste** : `POST /societe/{societe}/etablissements` (espace de la société ; `POST /cabinet/etablissements` dans un
  cabinet), un cas par ligne : AS (sans l'accès à tous) ; AS sans « Établissements : créer…, modifier, fermer et
  rouvrir » ; SIRET de 13 chiffres ; clé fausse ; SIRET d'un autre SIREN ; SIRET déjà pris ; SIRET réservé ; société
  suspendue ; nom vide ; code d'une lettre ; « Je vends moi-même ici » sans mot de passe, puis avec un faux ; AT qui
  coche « Je vends moi-même ici » ; nom vide avec un SIRET inconnu, puis avec un SIRET fermé au répertoire.
- **Résultat attendu** :
  - Chaque cas, son refus : `refus.autorisation` (autorisation `acces_a_tous_les_etablissements`, « Votre compte n’a
    pas l’autorisation « Accès à tous les établissements de la société ». »), HTTP 403 (AS) ; `refus.autorisation`
    (autorisation `societe.etablissements.gerer`, « Votre compte n’a pas l’autorisation « Établissements : créer (avec
    tous les établissements), modifier, fermer et rouvrir ». »), HTTP 403 (AS sans la case) ;
    `refus.etablissements.siret_invalide` (« Ce SIRET n’est pas valide. ») (13 chiffres, clé fausse) ;
    `refus.etablissements.siret_hors_du_siren` (« Ce SIRET n’est pas un établissement de votre société : il ne
    commence pas par son SIREN. ») ; `refus.etablissements.etablissements_siret_par_societe` (« Un établissement de la
    société a déjà ce SIRET. ») ; `refus.etablissements.siret_reserve` (le SIRET réservé) ; `refus.societe.pas_active`
    (« La société n’est pas active. ») ; `refus.etablissements.nom_obligatoire` (« Le nom de l’établissement est
    obligatoire. ») (nom vide, avec un SIRET inconnu ou fermé aussi) ; `refus.etablissements.code_invalide` (« Le code
    de l’établissement compte de 2 à 10 lettres ou chiffres. ») ; `refus.mot_de_passe.incorrect` (« Le mot de passe
    est incorrect. ») (sans mot de passe, faux mot de passe) ; `refus.autorisation` (autorisation `proprietaire`, «
    Votre compte n’a pas l’autorisation « Propriétaire de la société ». »), HTTP 403 (AT).
  - Chaque fois : aucune requête à l'API Sirene (`Http::assertNothingSent()`) ; base inchangée (`etablissements`,
    `sirets_etablissements`, `periodes_activite`, `affectations`, `autorisations_affectations` et `journal_audit`
    comptées avant et après).
  - Une création acceptée, une refusée par le répertoire (SIRET fermé, inconnu) ou par une règle de la base : une
    seule requête (`Http::assertSentCount(1)`).
- **Variantes d'isolation** :
  - Autre société : P de A tape le NIC d'un établissement de B : le SIRET se compose avec le SIREN de A ; une requête
    part, pour ce SIRET composé, qui est inconnu (`refus.etablissements.siret_inconnu_au_repertoire` (« Ce SIRET est
    inconnu au répertoire Sirene de l’INSEE : l’établissement ne peut être ni créé ni rouvert dans PILIQI. À la
    création, vérifiez le NIC saisi. »)) ; aucune requête pour un SIRET de B, rien de B n'est lu ni dit.
  - Compte d'un cabinet (L46) : `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse qu'un uuid qui
    n'existe pas, avant toute requête.

### `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_entree_du_repertoire_envoyee_par_l_ecran_refusee`

- **Lot** : L11
- **Groupe** : aucun.
- **Règles protégées** :
  - `societe-et-etablissements.md` · À la création, PILIQI propose la liste des
  - `societe-et-etablissements.md` · La liste des établissements du répertoire ne se
  - `cahier/2` · `etablissements.etablissements_adresse_du_repertoire`
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; `Http::fake` avec l'entrée active « CAVE FERRAND » (…00038
    sous le SIREN de A : « 5 place des Terreaux », 69001, Lyon, commune 69381, 47.25Z en NAF rév. 2), l'entrée active
    en diffusion partielle (…00095 : ni enseigne, ni voie, ni complément, ni code postal ; commune 69266, Villeurbanne
    ; 47.11G en NAF 2025), l'entrée fermée (…00087 : « FERRAND CROIX-ROUSSE », 3 place de la Croix-Rousse, 69004 Lyon,
    commune 69384) et un SIRET inconnu.
- **Geste** : P appelle `POST /societe/{societe}/etablissements` (espace de la société ; `POST
  /cabinet/etablissements` dans un cabinet) avec un champ `repertoire` forgé (« 1 rue Inventée », 97150, commune
  97801, Marigot, 69.20Y en NAF 2025, actif), pour chacun des quatre SIRET ; puis avec `repertoire` à `null`.
- **Résultat attendu** :
  - Chaque fois, saisie forgée : `ErreurTechnique` journalisée avec « champ inconnu : repertoire », alerte
    `refus.base.structure` (« Cette opération n’a pas pu être enregistrée. Rien n’a été modifié. »), HTTP 422.
  - Aucune requête à l'API Sirene (`Http::assertNothingSent()`) ; base inchangée (`etablissements`,
    `sirets_etablissements`, `periodes_activite`, `affectations`, `autorisations_affectations` et `journal_audit`
    comptées avant et après).
- **Variantes d'isolation** : sans objet : la saisie forgée ne lit que la société de la session.

### `tests/Feature/Tenancy/RepertoireSireneTest` · `test_la_liste_du_repertoire_seulement_a_qui_cree_un_etablissement_de_sa_societe`

- **Lot** : L11
- **Groupe** : aucun.
- **Règles protégées** :
  - `societe-et-etablissements.md` · À la création, PILIQI propose la liste des
  - `societe-et-etablissements.md` · La liste des établissements du répertoire ne se
  - `isolation-et-lectures.md` · Chaque société est strictement isolée des autres, et
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; `Http::fake` pour le SIREN de A et pour celui de B.
- **Geste** : la page « Créer un établissement » (`GET /societe/{societe}/etablissements/creer`), qui lit la liste du
  répertoire, ouverte par P, AT, AS, R, V et O de A, et par P de B ; puis la même page avec un paramètre `siren`
  (celui de B) ajouté à la demande ; puis sans session.
- **Résultat attendu** :
  - P et AT de A : une seule requête à l'API Sirene, pour le SIREN de A ; la liste n'a que ses établissements actifs.
  - AS, R, V et O : `page.pas_ouverte` (« Cette page n’est pas ouverte à votre compte. »), HTTP 403 ; aucune requête.
  - Avec le paramètre `siren` : la liste est vide et aucune requête ne part, pour aucun SIREN (comme la maquette : un
    argument ne rend rien).
  - Sans session : renvoi à la connexion, aucune requête.
- **Variantes d'isolation** :
  - Autre société : P de B ne reçoit que la liste de B ; rien de A n'est lu.
  - Compte d'un cabinet (L46) et expert-comptable déclaré (L50) : aucune requête pour la société du client.

### `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_verification_datee_seulement_par_une_entree_active`

- **Lot** : L11
- **Groupe** : aucun.
- **Règles protégées** :
  - `societe-et-etablissements.md` · Le SIRET, à clé de contrôle valide, actif
  - `societe-et-etablissements.md` · Chaque nouvel établissement, changement de SIRET ou réouverture
  - `societe-et-etablissements.md` · Le premier contrôle concluant fixe le territoire de
  - `societe-et-etablissements.md` · Un établissement en diffusion partielle (adresse exacte cachée
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; le répertoire Sirene répondu par `Http::fake` (« Données du
    module 1 ») avec l'entrée active « CAVE FERRAND » (…00038 sous le SIREN de A : « 5 place des Terreaux », 69001,
    Lyon, commune 69381, 47.25Z en NAF rév. 2), l'entrée active en diffusion partielle (…00095 : ni enseigne, ni voie,
    ni complément, ni code postal ; commune 69266, Villeurbanne ; 47.11G en NAF 2025), l'entrée fermée (…00087 : «
    FERRAND CROIX-ROUSSE », 3 place de la Croix-Rousse, 69004 Lyon, commune 69384), et un NIC sans entrée.
- **Geste** : P crée par `POST /societe/{societe}/etablissements` (espace de la société ; `POST
  /cabinet/etablissements` dans un cabinet) un établissement pour chaque entrée et pour le NIC sans entrée.
- **Résultat attendu** :
  - Entrée active, et entrée active en diffusion partielle : `etablissement_verifie_le` à l'instant du geste, le
    territoire fixé par ce premier contrôle concluant.
  - Entrée fermée et NIC sans entrée : refusés (tests précédents) ; aucun chemin ne pose `etablissement_verifie_le`
    sans une lecture du répertoire qui rend une entrée active (recherche dans `app/` : la colonne ne s'écrit que dans
    le service du contrôle au répertoire).
- **Variantes d'isolation** : sans objet : la date ne lit que l'établissement créé.

### `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_seuls_le_proprietaire_et_un_administrateur_avec_l_acces_a_tous_creent`

- **Lot** : L11 ; L46 ajoute la variante du cabinet ; L50 celle de l'expert-comptable déclaré.
- **Groupe** : aucun.
- **Règles protégées** :
  - `societe-et-etablissements.md` · Ils se créent dans l'espace d'administration de la
  - `comptes-et-equipe.md` · Autorisé à créer les établissements (avec l'accès à
  - `societe-et-etablissements.md` · Il a un code court, unique dans la
  - `comptes-et-equipe.md` · Il n'a jamais les droits de la société
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; AS avec « Établissements : créer…, modifier, fermer et
    rouvrir » dans sa portée {A1} ; le répertoire Sirene répondu par `Http::fake` (« Données du module 1 ») avec
    l'entrée active « CAVE FERRAND » (…00038 sous le SIREN de A : « 5 place des Terreaux », 69001, Lyon, commune
    69381, 47.25Z en NAF rév. 2).
- **Geste** : P, AT, AS, R, V et O appellent `POST /societe/{societe}/etablissements` (espace de la société ; `POST
  /cabinet/etablissements` dans un cabinet).
- **Résultat attendu** :
  - P et AT (avec « Établissements : créer (avec tous les établissements), modifier, fermer et rouvrir » et l'accès à
    tous) : créé.
  - AS : `refus.autorisation` (autorisation `acces_a_tous_les_etablissements`, « Votre compte n’a pas l’autorisation «
    Accès à tous les établissements de la société ». »), HTTP 403 ; R, V et O, qui n'ont pas l'espace de la société :
    `page.pas_ouverte` (« Cette page n’est pas ouverte à votre compte. »), HTTP 403 ; base inchangée
    (`etablissements`, `sirets_etablissements`, `periodes_activite`, `affectations`, `autorisations_affectations` et
    `journal_audit` comptées avant et après) ; pour chaque refus, aucune requête à l'API Sirene
    (`Http::assertNothingSent()`) : l'autorisation se contrôle avant la lecture du répertoire.
- **Variantes d'isolation** :
  - Autorisation retirée : AT sans « Établissements : créer (avec tous les établissements), modifier, fermer et
    rouvrir » : `refus.autorisation` (autorisation `societe.etablissements.gerer`, « Votre compte n’a pas
    l’autorisation « Établissements : créer (avec tous les établissements), modifier, fermer et rouvrir ». »), HTTP
    403 ; base inchangée.
  - Autorisation retirée : AT sans l'accès à tous (portée {A1, A2}) : `refus.autorisation` (autorisation
    `acces_a_tous_les_etablissements`, « Votre compte n’a pas l’autorisation « Accès à tous les établissements de la
    société ». »), HTTP 403 ; base inchangée.
  - Compte d'un cabinet (L46 ajoute la variante) : CP et CS du cabinet C, lié à A, tentent la création d'un
    établissement de A sur une ligne de A depuis l'espace du cabinet : `page.introuvable` (« Page introuvable. »),
    HTTP 404, la même réponse qu'un uuid qui n'existe pas ; aucun compte d'un cabinet n'ouvre l'espace de la société
    ni un établissement de A.
  - Expert-comptable déclaré (L50 ajoute la variante) : EC de B tente la création d'un établissement de B dans
    l'espace de la société de B : une ligne hors de sa portée rend `page.introuvable` (« Page introuvable. »), HTTP
    404, la même réponse qu'un uuid qui n'existe pas ; dans sa portée, le refus d'autorisation du geste ; rien de B
    n'est écrit.

### `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_siret_invalide`

- **Lot** : L11
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `etablissements.etablissements_siret_forme`
  - `societe-et-etablissements.md` · Le SIRET, à clé de contrôle valide, actif
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
  - Cas : un NIC de 4 chiffres ; un NIC avec une lettre ; un NIC dont le SIRET a une clé de Luhn fausse ; « 000 38 »
    (espaces retirés : permis si la clé est juste).
- **Geste** : P tape chaque NIC et appelle `POST /societe/{societe}/etablissements` (espace de la société ; `POST
  /cabinet/etablissements` dans un cabinet).
- **Résultat attendu** :
  - Les trois premiers : `refus.etablissements.siret_invalide` (« Ce SIRET n’est pas valide. »), avant toute lecture
    du répertoire (aucune requête à l'API Sirene (`Http::assertNothingSent()`)) ; base inchangée (`etablissements`,
    `sirets_etablissements`, `periodes_activite`, `affectations`, `autorisations_affectations` et `journal_audit`
    comptées avant et après).
  - Le dernier : les espaces sont retirés, le SIRET est lu au répertoire et l'établissement créé si son entrée est
    active.
- **Variantes d'isolation** : sans objet : la forme ne lit rien d'une autre société.

### `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_siret_hors_du_siren`

- **Lot** : L11
- **Groupe** : aucun.
- **Règles protégées** :
  - `societe-et-etablissements.md` · Ils se créent dans l'espace d'administration de la
  - `societe-et-etablissements.md` · Aucun établissement ne rejoint une société par la
  - `cahier/2` · `etablissements.etablissements_siret_du_siren`
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
- **Geste** : P colle dans « Saisir un NIC » un SIRET entier de 14 chiffres d'un autre SIREN (celui de B), puis le
  SIRET entier de CAVE FERRAND (…00038, SIREN de A) ; puis ajoute à la demande un champ `siren` d'un autre SIREN, par
  `POST /societe/{societe}/etablissements` (espace de la société ; `POST /cabinet/etablissements` dans un cabinet).
- **Résultat attendu** :
  - SIRET d'un autre SIREN : `refus.etablissements.siret_hors_du_siren` (« Ce SIRET n’est pas un établissement de
    votre société : il ne commence pas par son SIREN. »), avant toute lecture du répertoire (aucune requête à l'API
    Sirene (`Http::assertNothingSent()`)) ; SIRET entier de A : lu comme son NIC, l'établissement créé.
  - Un `siren` ajouté à la demande : refusée comme une saisie forgée (`ErreurTechnique` journalisée avec le nom du
    champ, alerte `refus.base.structure` (« Cette opération n’a pas pu être enregistrée. Rien n’a été modifié. »),
    HTTP 422), rien n'étant écrit ; le SIREN de la société n'est jamais remplacé, et aucun établissement ne rejoint A
    par la saisie d'un SIREN.
- **Variantes d'isolation** :
  - Le refus ne dit pas que ce SIRET est celui de B, ni que B existe.

### `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_siret_deja_dans_la_societe`

- **Lot** : L11
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `etablissements.etablissements_siret_par_societe`
  - `societe-et-etablissements.md` · Le SIRET, à clé de contrôle valide, actif
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
- **Geste** : P tape le NIC de A1 et appelle `POST /societe/{societe}/etablissements` (espace de la société ; `POST
  /cabinet/etablissements` dans un cabinet).
- **Résultat attendu** :
  - `refus.etablissements.etablissements_siret_par_societe` (« Un établissement de la société a déjà ce SIRET. ») ;
    base inchangée (`etablissements`, `sirets_etablissements`, `periodes_activite`, `affectations`,
    `autorisations_affectations` et `journal_audit` comptées avant et après).
  - Le même SIRET reste permis dans une autre société pour la règle `etablissements_siret_par_societe` (c'est
    `sirets_etablissements_siret_reserve` qui le refuse à toute autre société).
- **Variantes d'isolation** :
  - Autre établissement : AS, qui ne voit pas A2, ne crée aucun établissement (l'accès à tous est exigé) : le refus
    qui vise un SIRET porté par A2 n'est montré qu'à un compte qui voit tous les établissements.

### `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_siret_reserve_a_l_historique`

- **Lot** : L11
- **Groupe** : aucun.
- **Règles protégées** :
  - `societe-et-etablissements.md` · Une société et un établissement ne se suppriment
  - `cahier/2` · `sirets_etablissements.sirets_etablissements_siret_reserve`
  - `societe-et-etablissements.md` · Un changement de SIRET (déménagement) se fait par
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; une ligne `sirets_etablissements` de A1 pour un ancien SIRET
    (…00020 n'étant plus porté), non libérée.
- **Geste** : P tape le NIC de cet ancien SIRET et appelle `POST /societe/{societe}/etablissements` (espace de la
  société ; `POST /cabinet/etablissements` dans un cabinet).
- **Résultat attendu** :
  - `refus.etablissements.siret_reserve` (« Ce SIRET reste réservé à l’historique de l’établissement « Morel Lyon » de
    la société. ») ; base inchangée (`etablissements`, `sirets_etablissements`, `periodes_activite`, `affectations`,
    `autorisations_affectations` et `journal_audit` comptées avant et après) ; la création demandant l'accès à tous
    les établissements, le nom cité est lu par un compte qui les voit tous.
- **Variantes d'isolation** : sans objet : la réservation lue est celle de la société de la session.

### `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_siret_reserve_par_une_autre_societe_refuse_sans_rien_dire`

- **Lot** : L11 ; la réservation par une autre société naît de la clôture d'une inscription, au module 2 de la
  maquette (L09).
- **Groupe** : aucun.
- **Règles protégées** :
  - `societe-et-etablissements.md` · Une société et un établissement ne se suppriment
  - `cahier/2` · `sirets_etablissements.sirets_etablissements_siret_reserve`
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; un SIRET de A réservé par une ligne `sirets_etablissements`
    de B (inscription close de B).
- **Geste** : P tape son NIC et appelle `POST /societe/{societe}/etablissements` (espace de la société ; `POST
  /cabinet/etablissements` dans un cabinet).
- **Résultat attendu** :
  - Refus par l'unicité `sirets_etablissements_siret_reserve`, avec le message que le module 2 ajoute au catalogue
    (Entrée : sa clé et son texte) : il ne dit rien de B (ni nom, ni SIREN, ni existence d'une autre société) ; base
    inchangée (`etablissements`, `sirets_etablissements`, `periodes_activite`, `affectations`,
    `autorisations_affectations` et `journal_audit` comptées avant et après).
- **Variantes d'isolation** :
  - Ce test est lui-même la variante : la réservation d'une autre société ne se révèle jamais.

### `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_nom_obligatoire_de_150_caracteres_au_plus`

- **Lot** : L11
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `etablissements.etablissements_nom_non_vide`
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
  - Cas : vide ; trois espaces ; seulement U+00A0, seulement U+202F, seulement U+2007 ; 150 caractères ; 151
    caractères ; « Cave  Terreaux » entouré d'espaces.
- **Geste** : P appelle `POST /societe/{societe}/etablissements` (espace de la société ; `POST
  /cabinet/etablissements` dans un cabinet) avec chaque nom.
- **Résultat attendu** :
  - Vide, espaces, espaces insécables seuls (expression qui ne dépend pas de la locale, décision du coordinateur du
    08/12/2026), 151 caractères : `refus.etablissements.nom_obligatoire` (« Le nom de l’établissement est obligatoire.
    ») ; 150 caractères : permis ; le nom est écrit rogné.
- **Variantes d'isolation** : sans objet : le nom ne lit rien d'une autre société.

### `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_code_de_2_a_10_lettres_ou_chiffres`

- **Lot** : L11
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `etablissements.etablissements_code_forme`
  - `societe-et-etablissements.md` · Il a un code court, unique dans la
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
  - Cas : « C » ; « CA » ; « CAVE123456 » ; « CAVE1234567 » ; « CA-1 » ; « cav » ; «  cav  ».
- **Geste** : P appelle `POST /societe/{societe}/etablissements` (espace de la société ; `POST
  /cabinet/etablissements` dans un cabinet) avec chaque code.
- **Résultat attendu** :
  - « C », « CAVE1234567 », « CA-1 » : `refus.etablissements.code_invalide` (« Le code de l’établissement compte de 2
    à 10 lettres ou chiffres. ») ; « CA » et « CAVE123456 » : permis ; « cav » et «  cav  » écrits « CAV ».
- **Variantes d'isolation** : sans objet : la forme ne lit rien d'une autre société.

### `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_code_deja_pris_dans_la_societe`

- **Lot** : L11
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `etablissements.etablissements_societe_id_code_unique`
  - `societe-et-etablissements.md` · Il a un code court, unique dans la
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
- **Geste** : P appelle `POST /societe/{societe}/etablissements` (espace de la société ; `POST
  /cabinet/etablissements` dans un cabinet) avec le code `lyo` (celui de A1, en minuscules).
- **Résultat attendu** :
  - `refus.etablissements.etablissements_societe_id_code_unique` (« Un établissement de la société a déjà ce code. »)
    (la base refuse l'écriture ; rien n'est écrit) ; le même code dans B reste permis.
- **Variantes d'isolation** :
  - Autre société : P de B crée un établissement de code `LYO` : permis, et rien ne dit que A l'a pris.

### `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_objets_d_occasion_sans_revente_d_articles`

- **Lot** : L11
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `etablissements.etablissements_occasion_avec_articles`
  - `societe-et-etablissements.md` · « Objets d'occasion », qui exige « Revente
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; le répertoire Sirene répondu par `Http::fake` (« Données du
    module 1 ») avec l'entrée active « CAVE FERRAND » (…00038 sous le SIREN de A : « 5 place des Terreaux », 69001,
    Lyon, commune 69381, 47.25Z en NAF rév. 2).
- **Geste** : P coche « Objets d'occasion » sans « Revente d'articles » à l'étape 2 et appelle `POST
  /societe/{societe}/etablissements` (espace de la société ; `POST /cabinet/etablissements` dans un cabinet) (écran
  C4).
- **Résultat attendu** :
  - `refus.etablissements.etablissements_occasion_avec_articles` (« « Objets d’occasion » demande aussi « Revente
    d’articles ». ») (la base refuse l'écriture) ; base inchangée (`etablissements`, `sirets_etablissements`,
    `periodes_activite`, `affectations`, `autorisations_affectations` et `journal_audit` comptées avant et après) ;
    avec les deux cases : permis.
- **Variantes d'isolation** : sans objet : les activités ne lisent que l'établissement créé.

### `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_code_postal_de_5_chiffres`

- **Lot** : L11
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `etablissements.etablissements_code_postal_forme`
  - `societe-et-etablissements.md` · À la création, PILIQI propose la liste des
  - `societe-et-etablissements.md` · Un établissement en diffusion partielle (adresse exacte cachée
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; le répertoire Sirene répondu par `Http::fake` (« Données du
    module 1 ») avec une entrée active de code postal « 6900 » (4 chiffres, commune 69381), une de code postal « 00100
    », une de code postal « 01000 » (commune 01053), l'entrée active « CAVE FERRAND » (…00038 sous le SIREN de A : « 5
    place des Terreaux », 69001, Lyon, commune 69381, 47.25Z en NAF rév. 2) et l'entrée active en diffusion partielle
    (…00095 : ni enseigne, ni voie, ni complément, ni code postal ; commune 69266, Villeurbanne ; 47.11G en NAF 2025).
- **Geste** : P crée par `POST /societe/{societe}/etablissements` (espace de la société ; `POST
  /cabinet/etablissements` dans un cabinet) l'établissement de chaque entrée ; puis ajoute `code_postal = 69001` à la
  demande de CAVE FERRAND.
- **Résultat attendu** :
  - « 6900 » et « 00100 » : `refus.etablissements.code_postal_invalide` (« Le code postal compte 5 chiffres. »)
    (PILIQI contrôle ce que le répertoire lui rend) ; base inchangée (`etablissements`, `sirets_etablissements`,
    `periodes_activite`, `affectations`, `autorisations_affectations` et `journal_audit` comptées avant et après).
  - « 01000 » : permis ; CAVE FERRAND : le code postal 69001 de l'entrée ; diffusion partielle : aucun code postal (le
    répertoire ne le diffuse pas), la colonne reste vide.
  - Le code postal ajouté à la demande, même égal à celui de l'entrée : refusée comme une saisie forgée
    (`ErreurTechnique` journalisée avec le nom du champ, alerte `refus.base.structure` (« Cette opération n’a pas pu
    être enregistrée. Rien n’a été modifié. »), HTTP 422), rien n'étant écrit.
- **Variantes d'isolation** : sans objet : le code postal ne lit que l'entrée du SIRET demandé.

### `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_code_de_commune_invalide`

- **Lot** : L11
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `etablissements.etablissements_code_commune_forme`
  - `societe-et-etablissements.md` · Il se lit au code de la commune
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; le répertoire Sirene répondu par `Http::fake` (« Données du
    module 1 ») avec une entrée de commune « 6938 », une de commune « 2a004 » (Ajaccio, code postal 20000), une sans
    commune (code postal 69001), l'entrée active « CAVE FERRAND » (…00038 sous le SIREN de A : « 5 place des Terreaux
    », 69001, Lyon, commune 69381, 47.25Z en NAF rév. 2) et l'entrée active en diffusion partielle (…00095 : ni
    enseigne, ni voie, ni complément, ni code postal ; commune 69266, Villeurbanne ; 47.11G en NAF 2025).
- **Geste** : P crée par `POST /societe/{societe}/etablissements` (espace de la société ; `POST
  /cabinet/etablissements` dans un cabinet) l'établissement de chaque entrée ; puis ajoute `code_commune = 97801` à la
  demande de CAVE FERRAND.
- **Résultat attendu** :
  - « 6938 » : `refus.etablissements.commune_invalide` (« Le code de la commune n’est pas valide. ») ; « 2a004 » :
    écrite « 2A004 », territoire `corse` ; sans commune : la commune reste vide, le territoire lu au code postal
    (`metropole`) ; CAVE FERRAND : 69381 ; diffusion partielle : 69266, la commune du répertoire.
  - La commune ajoutée à la demande : refusée comme une saisie forgée (`ErreurTechnique` journalisée avec le nom du
    champ, alerte `refus.base.structure` (« Cette opération n’a pas pu être enregistrée. Rien n’a été modifié. »),
    HTTP 422), rien n'étant écrit.
- **Variantes d'isolation** : sans objet : la commune ne lit que l'entrée du SIRET demandé.

### `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_commune_et_code_postal_du_meme_territoire`

- **Lot** : L11
- **Groupe** : aucun.
- **Règles protégées** :
  - `societe-et-etablissements.md` · Il se lit au code de la commune
  - `cahier/2` · `etablissements.etablissements_territoire_connu`
  - `cahier/2` · `etablissements.etablissements_territoire_figee`
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; le répertoire Sirene répondu par `Http::fake` (« Données du
    module 1 ») avec une entrée de commune 97801 et de code postal 97200 (incohérente), une de commune 2A004 et de
    code postal 69001, une de commune 97801 et de code postal 97150, l'entrée active en diffusion partielle (…00095 :
    ni enseigne, ni voie, ni complément, ni code postal ; commune 69266, Villeurbanne ; 47.11G en NAF 2025), et une
    entrée en diffusion partielle de Saint-Martin (commune 97801, sans code postal).
- **Geste** : P crée par `POST /societe/{societe}/etablissements` (espace de la société ; `POST
  /cabinet/etablissements` dans un cabinet) l'établissement de chaque entrée ; l'entrée en diffusion partielle …00095
  avec le code postal tapé 97200, puis 20000, puis 69100, puis 13001 ; l'entrée en diffusion partielle de Saint-Martin
  avec le code postal tapé 97150, puis 97100.
- **Résultat attendu** :
  - Les deux premières : `refus.etablissements.commune_et_code_postal` (« Le code postal n’est pas dans le même
    territoire que la commune de l’établissement au répertoire Sirene. ») ; base inchangée (`etablissements`,
    `sirets_etablissements`, `periodes_activite`, `affectations`, `autorisations_affectations` et `journal_audit`
    comptées avant et après) ; aucun territoire n'est deviné.
  - 97801 et 97150 : permis, territoire `saint_martin` (97150 commence comme un code de la Guadeloupe, et se compare
    en entier).
  - Diffusion partielle …00095 (commune 69266) : 97200 et 20000 refusés par le même message, rien n'est écrit ; 69100
    et 13001 permis, territoire `metropole`, le code postal tapé gardé.
  - Diffusion partielle de Saint-Martin (commune 97801) : 97150 permis, territoire `saint_martin` ; 97100 refusé par
    le même message.
- **Variantes d'isolation** : sans objet : le territoire ne lit que l'entrée du SIRET demandé.

### `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_territoire_hors_de_piliqi`

- **Lot** : L11
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `etablissements.etablissements_territoire_connu`
  - `societe-et-etablissements.md` · Les entreprises de Nouvelle-Calédonie, de Polynésie française et
  - `societe-et-etablissements.md` · Territoires :
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; le répertoire Sirene répondu par `Http::fake` (« Données du
    module 1 ») avec une entrée de commune 98xxx (code postal 98000, Monaco), une de code postal 98800 sans commune
    (Nouvelle-Calédonie), et une de commune 98735 (Polynésie).
- **Geste** : P crée par `POST /societe/{societe}/etablissements` (espace de la société ; `POST
  /cabinet/etablissements` dans un cabinet) l'établissement de chaque entrée ; puis ouvre le récapitulatif de l'étape
  4.
- **Résultat attendu** :
  - Chaque fois : `refus.etablissements.territoire_hors_de_piliqi` (« PILIQI ne couvre pas ce territoire. ») ; base
    inchangée (`etablissements`, `sirets_etablissements`, `periodes_activite`, `affectations`,
    `autorisations_affectations` et `journal_audit` comptées avant et après).
  - Le récapitulatif ne dit jamais « Métropole » pour un code postal ou une commune 98 (décision du coordinateur du
    08/12/2026) : il dit « Hors des territoires de PILIQI ».
- **Variantes d'isolation** : sans objet : le territoire ne lit que l'entrée du SIRET demandé.

### `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_ville_obligatoire`

- **Lot** : L11
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `etablissements.etablissements_ville_non_vide`
  - `societe-et-etablissements.md` · Un établissement en diffusion partielle (adresse exacte cachée
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; le répertoire Sirene répondu par `Http::fake` (« Données du
    module 1 ») avec une entrée sans libellé de commune, une au libellé de 100 caractères, une de 101, l'entrée active
    « CAVE FERRAND » (…00038 sous le SIREN de A : « 5 place des Terreaux », 69001, Lyon, commune 69381, 47.25Z en NAF
    rév. 2) et l'entrée active en diffusion partielle (…00095 : ni enseigne, ni voie, ni complément, ni code postal ;
    commune 69266, Villeurbanne ; 47.11G en NAF 2025).
- **Geste** : P crée par `POST /societe/{societe}/etablissements` (espace de la société ; `POST
  /cabinet/etablissements` dans un cabinet) l'établissement de chaque entrée ; puis ajoute `ville = Marigot` à la
  demande de chacune des deux dernières.
- **Résultat attendu** :
  - Sans libellé ou de 101 caractères : `refus.etablissements.ville_obligatoire` (« La ville est obligatoire. ») ; 100
    caractères : permis ; la ville est celle de l'entrée, en diffusion partielle aussi (« Villeurbanne »).
  - La ville ajoutée à la demande : refusée comme une saisie forgée (`ErreurTechnique` journalisée avec le nom du
    champ, alerte `refus.base.structure` (« Cette opération n’a pas pu être enregistrée. Rien n’a été modifié. »),
    HTTP 422), rien n'étant écrit.
- **Variantes d'isolation** : sans objet : la ville ne lit que l'entrée du SIRET demandé.

### `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_diffusion_partielle_seuls_la_voie_le_complement_et_le_code_postal_se_tapent`

- **Lot** : L11
- **Groupe** : aucun.
- **Règles protégées** :
  - `societe-et-etablissements.md` · Un établissement en diffusion partielle (adresse exacte cachée
  - `societe-et-etablissements.md` · À la création, PILIQI propose la liste des
  - `societe-et-etablissements.md` · Il se lit au code de la commune
  - `cahier/2` · `etablissements.etablissements_adresse_du_repertoire`
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; le répertoire Sirene répondu par `Http::fake` (« Données du
    module 1 ») avec l'entrée active en diffusion partielle (…00095 : ni enseigne, ni voie, ni complément, ni code
    postal ; commune 69266, Villeurbanne ; 47.11G en NAF 2025).
- **Geste** : P tape le NIC 00095, tape la voie « 3 rue Francis de Pressensé », le complément « Au fond de la cour »
  et le code postal 69100, et appelle `POST /societe/{societe}/etablissements` (espace de la société ; `POST
  /cabinet/etablissements` dans un cabinet) ; puis la même demande sans voie, ni complément, ni code postal ; puis
  avec une voie de 255, puis de 256 caractères, et un complément de 256 ; puis la même demande avec une ville, puis
  une commune, ajoutée.
- **Résultat attendu** :
  - Voie, complément et code postal tapés : gardés ; commune 69266, ville « Villeurbanne », territoire `metropole`,
    lus à l'entrée ; code d'activité `47.11G`, nomenclature `naf_2025` ; `diffusion_partielle` vrai, lu à l'entrée et
    jamais à la demande ; `etablissement_verifie_le` à l'instant du geste.
  - Sans voie, ni complément, ni code postal : créé, l'adresse et le code postal vides.
  - 255 caractères : gardée ; 256 : `refus.etablissements.adresse_invalide` (« L’adresse compte au plus 255
    caractères. ») ; base inchangée (`etablissements`, `sirets_etablissements`, `periodes_activite`, `affectations`,
    `autorisations_affectations` et `journal_audit` comptées avant et après).
  - La ville ou la commune ajoutée à la demande : refusée comme une saisie forgée (`ErreurTechnique` journalisée avec
    le nom du champ, alerte `refus.base.structure` (« Cette opération n’a pas pu être enregistrée. Rien n’a été
    modifié. »), HTTP 422), rien n'étant écrit.
- **Variantes d'isolation** : sans objet : la diffusion partielle ne lit que l'entrée du SIRET demandé.

### `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_premier_etablissement_principal_et_periode_si_la_societe_est_validee`

- **Lot** : L11
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `etablissements.etablissements_un_principal_par_societe`
  - `societe-et-etablissements.md` · Chacun garde sa caisse, ses stocks, ses ventes,
  - `societe-et-etablissements.md` · La société ferme elle-même un établissement et le
  - `isolation-et-lectures.md` · Une donnée d'un établissement qui dit quelque chose
  - `cahier/2` · `periodes_activite.periodes_activite_une_ouverte`
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; une société N non validée (`nonValidee()`) sans
    établissement ; le répertoire Sirene répondu par `Http::fake` (« Données du module 1 ») avec deux entrées de N.
- **Geste** : P de N crée deux établissements par `POST /societe/{societe}/etablissements` (espace de la société ;
  `POST /cabinet/etablissements` dans un cabinet) ; P de A en crée un.
- **Résultat attendu** :
  - Le premier établissement de N est le principal, le second non ; le nouvel établissement de A ne l'est pas ; aucun
    geste du module 1 ne change le principal.
  - N non validée : aucune période d'activité ; A validée : une période ouverte.
  - La réponse et la liste ne montrent « Établissement principal » qu'à P et à un administrateur qui a accès à tous ;
    pour AS, R, V, O la donnée sort vide.
- **Variantes d'isolation** : sans objet : la création ne lit que la société de la session.

### `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_guyane_et_mayotte_disent_que_l_octroi_de_mer_n_est_pas_calcule`

- **Lot** : L11
- **Groupe** : aucun.
- **Règles protégées** :
  - `societe-et-etablissements.md` · Guyane et Mayotte entrent dans PILIQI : la
  - `territoires-et-ventes-hors-de-france.md` · Guyane et Mayotte (décision du 08/12/2026) : la
  - `societe-et-etablissements.md` · octroi de mer en Guyane et à Mayotte
  - `societe-et-etablissements.md` · Les territoires de la TVA sont la métropole,
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; le répertoire Sirene répondu par `Http::fake` (« Données du
    module 1 ») avec une entrée de Cayenne (commune 97302) et une de Mamoudzou (97611) sous le SIREN de A.
- **Geste** : P crée chaque établissement par `POST /societe/{societe}/etablissements` (espace de la société ; `POST
  /cabinet/etablissements` dans un cabinet) (écran `A-creation-guyane`).
- **Résultat attendu** :
  - Territoire `guyane`, puis `mayotte` ; la réponse porte l'avertissement
    `avertissement.etablissements.octroi_de_mer_non_calcule` (« La TVA n’existe pas dans ce territoire, et PILIQI ne
    calcule pas l’octroi de mer de cet établissement. »), affiché à l'étape 1 et au récapitulatif ; un établissement
    de métropole n'en porte aucun.
- **Variantes d'isolation** : sans objet : l'avertissement ne lit que l'établissement créé.

### `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_proprietaire_coche_je_vends_moi_meme_ici_a_la_creation`

- **Lot** : L11
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · « Je vends moi-même ici » : il
  - `caisse-et-clotures.md` · Le propriétaire qui a coché « Je vends
  - `CLAUDE.md` · Le propriétaire ne vend que dans les établissements
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; le répertoire Sirene répondu par `Http::fake` (« Données du
    module 1 ») avec l'entrée active « CAVE FERRAND » (…00038 sous le SIREN de A : « 5 place des Terreaux », 69001,
    Lyon, commune 69381, 47.25Z en NAF rév. 2).
- **Geste** : P coche « Je vends moi-même ici » à l'étape 3 (« Votre vente ») avec son mot de passe, par `POST
  /societe/{societe}/etablissements` (espace de la société ; `POST /cabinet/etablissements` dans un cabinet) ; puis
  avec un mauvais mot de passe ; AT envoie `proprietaire_vend = true`.
- **Résultat attendu** :
  - P avec son mot de passe : `proprietaire_vend` vrai, inscrit au journal d'audit avec la création.
  - Mauvais mot de passe : `refus.mot_de_passe.incorrect` (« Le mot de passe est incorrect. ») (écran C2) ; base
    inchangée (`etablissements`, `sirets_etablissements`, `periodes_activite`, `affectations`,
    `autorisations_affectations` et `journal_audit` comptées avant et après).
  - AT : `refus.autorisation` (autorisation `proprietaire`, « Votre compte n’a pas l’autorisation « Propriétaire de la
    société ». »), HTTP 403 ; la case n'est jamais cochée par un autre que le propriétaire, pour lui-même.
- **Variantes d'isolation** :
  - Compte d'un cabinet (L46 ajoute la variante) : CP et CS du cabinet C, lié à A, tentent la case « Je vends moi-même
    ici » d'un établissement de A sur une ligne de A depuis l'espace du cabinet : `page.introuvable` (« Page
    introuvable. »), HTTP 404, la même réponse qu'un uuid qui n'existe pas ; aucun compte d'un cabinet n'ouvre
    l'espace de la société ni un établissement de A.

### `tests/Feature/Tenancy/CreerUnEtablissementConcurrenceTest` · `test_deux_creations_du_meme_code`

- **Lot** : L11
- **Groupe** : `concurrence`.
- **Règles protégées** :
  - `cahier/2` · `etablissements.etablissements_societe_id_code_unique`
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; `DatabaseMigrations` ; le répertoire Sirene répondu par
    `Http::fake` (« Données du module 1 ») avec deux entrées libres de A.
- **Geste** : deux processus créent en même temps deux établissements de A avec le même code `CAV`.
- **Résultat attendu** :
  - L'un est créé ; l'autre reçoit `refus.etablissements.etablissements_societe_id_code_unique` (« Un établissement de
    la société a déjà ce code. ») (unicité de la base, SQLSTATE 23505), rien n'étant écrit pour lui ; aucune erreur
    technique.
- **Variantes d'isolation** :
  - Un processus dans A, l'autre dans B, même code : les deux sont créés.

### `tests/Feature/Tenancy/CreerUnEtablissementConcurrenceTest` · `test_deux_creations_du_meme_siret`

- **Lot** : L11
- **Groupe** : `concurrence`.
- **Règles protégées** :
  - `cahier/2` · `etablissements.etablissements_siret_par_societe`
  - `cahier/2` · `sirets_etablissements.sirets_etablissements_siret_reserve`
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; `DatabaseMigrations` ; le répertoire Sirene répondu par
    `Http::fake` (« Données du module 1 ») avec l'entrée active « CAVE FERRAND » (…00038 sous le SIREN de A : « 5
    place des Terreaux », 69001, Lyon, commune 69381, 47.25Z en NAF rév. 2).
- **Geste** : deux processus créent en même temps l'établissement de la même entrée de A.
- **Résultat attendu** :
  - Un seul établissement et une seule réservation ; l'autre processus reçoit
    `refus.etablissements.etablissements_siret_par_societe` (« Un établissement de la société a déjà ce SIRET. ») ;
    aucune erreur technique.
- **Variantes d'isolation** :
  - Deux sociétés et le même SIRET n'arrivent pas : le SIRET contient le SIREN de la société de la session.

### `tests/Feature/Tenancy/CreerUnEtablissementConcurrenceTest` · `test_deux_premiers_etablissements_en_meme_temps`

- **Lot** : L03 ; L09 l'éprouve à l'inscription, L11 à la création.
- **Groupe** : `concurrence`.
- **Règles protégées** :
  - `cahier/2` · `etablissements.etablissements_un_principal_par_societe`
- **Données de départ** :
  - Une société N sans établissement ; `DatabaseMigrations` ; le répertoire Sirene répondu par `Http::fake` (« Données
    du module 1 ») avec deux entrées de N.
- **Geste** : deux processus créent en même temps chacun le premier établissement de N.
- **Résultat attendu** :
  - Un seul principal : l'unicité partielle `etablissements_un_principal_par_societe` force l'ordre ; le second
    processus relit et crée un établissement non principal, ou reçoit `refus.base.structure` (« Cette opération n’a
    pas pu être enregistrée. Rien n’a été modifié. ») sans rien écrire ; jamais deux principaux ni aucun.
- **Variantes d'isolation** :
  - Deux sociétés qui créent leur premier établissement en même temps : chacune a le sien.

### `tests/Feature/Tenancy/ModifierUnEtablissementTest` · `test_parametres_dans_le_panneau_et_dans_l_espace_de_la_societe`

- **Lot** : L11 ; L46 ajoute la variante du cabinet ; L50 celle de l'expert-comptable déclaré.
- **Groupe** : aucun.
- **Règles protégées** :
  - `societe-et-etablissements.md` · Chacun garde sa caisse, ses stocks, ses ventes,
  - `emails-audit-fichiers.md` · Journal d'audit : les opérations importantes (factures, paiements,
  - `cahier/2` · `etablissements.etablissements_ferme_en_lecture_seule`
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
- **Geste** : R modifie l'e-mail, le téléphone, le délai de paiement, les mentions et les relances de A1 par `PATCH
  /app/{etablissement}/parametres` (panneau de l'établissement) ; P, puis AT, modifient le nom de A1 par `PATCH
  /societe/{societe}/etablissements/{etablissement}` (espace de la société).
- **Résultat attendu** :
  - Chaque fois : les champs changés écrits, les autres intacts ; une entrée `parametres_de_l_etablissement_modifies`
    ou `etablissement_modifie` au journal d'audit avec la valeur avant et après de chaque champ ;
    `confirmation.etablissement.modifier` (« Les informations de l’établissement sont enregistrées. ») ; une demande
    sans changement n'écrit rien.
- **Variantes d'isolation** :
  - Autre établissement : R par le panneau, AS par l'espace de la société, sur la fiche de A2 : `page.introuvable` («
    Page introuvable. »), HTTP 404, la même réponse qu'un uuid qui n'existe pas, avant tout contrôle d'autorisation ;
    rien ne dit que la ligne existe.
  - Autre société : P de B vise la fiche d'un établissement de A par son uuid : `page.introuvable` (« Page
    introuvable. »), HTTP 404, la même réponse qu'un uuid qui n'existe pas ; rien de A n'est écrit ni lu.
  - Compte d'un cabinet (L46 ajoute la variante) : CP et CS du cabinet C, lié à A, tentent la modification de A1 sur
    une ligne de A depuis l'espace du cabinet : `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse
    qu'un uuid qui n'existe pas ; aucun compte d'un cabinet n'ouvre l'espace de la société ni un établissement de A.
  - Expert-comptable déclaré (L50 ajoute la variante) : EC de B tente la modification d'un établissement de B dans
    l'espace de la société de B : une ligne hors de sa portée rend `page.introuvable` (« Page introuvable. »), HTTP
    404, la même réponse qu'un uuid qui n'existe pas ; dans sa portée, le refus d'autorisation du geste ; rien de B
    n'est écrit.

### `tests/Feature/Tenancy/ModifierUnEtablissementTest` · `test_qui_modifie_quoi`

- **Lot** : L11 ; L46 ajoute la variante du cabinet ; L50 celle de l'expert-comptable déclaré.
- **Groupe** : aucun.
- **Règles protégées** :
  - `societe-et-etablissements.md` · Il a un code court, unique dans la
  - `comptes-et-equipe.md` · Il n'a jamais les droits de la société
  - `comptes-et-equipe.md` · Autorisé à créer les établissements (avec l'accès à
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; AS avec « Établissements : créer…, modifier, fermer et
    rouvrir » dans sa portée {A1}.
- **Geste** : P, AT, AS, R, V et O modifient les paramètres de A1 par `PATCH /app/{etablissement}/parametres` (panneau
  de l'établissement), puis son nom et son code par `PATCH /societe/{societe}/etablissements/{etablissement}` (espace
  de la société).
- **Résultat attendu** :
  - Panneau : R et tout compte avec « Paramètres de l'établissement : coordonnées, références d'acheteur, échéance et
    mentions des factures » : permis ; V et O sans la case : `refus.autorisation` (autorisation `parametres.gerer`, «
    Votre compte n’a pas l’autorisation « Paramètres de l’établissement : coordonnées, références d’acheteur, échéance
    et mentions des factures ». »), HTTP 403 ; un nom ou un code envoyé par le panneau : `refus.autorisation`
    (autorisation `societe.etablissements.gerer`, « Votre compte n’a pas l’autorisation « Établissements : créer (avec
    tous les établissements), modifier, fermer et rouvrir ». »), HTTP 403.
  - Espace de la société : le nom par P, AT et AS ; le code par P et AT seuls ; AS qui envoie un code, pris ou libre :
    le même `refus.autorisation` (autorisation `acces_a_tous_les_etablissements`, « Votre compte n’a pas
    l’autorisation « Accès à tous les établissements de la société ». »), HTTP 403, pour que l'unicité du code ne se
    révèle jamais.
- **Variantes d'isolation** :
  - Autorisation retirée : V sans « Paramètres de l'établissement… » (cochée puis décochée) : `refus.autorisation`
    (autorisation `parametres.gerer`, « Votre compte n’a pas l’autorisation « Paramètres de l’établissement :
    coordonnées, références d’acheteur, échéance et mentions des factures ». »), HTTP 403 ; base inchangée.
  - Autorisation retirée : AT sans « Établissements : créer…, modifier, fermer et rouvrir » : `refus.autorisation`
    (autorisation `societe.etablissements.gerer`, « Votre compte n’a pas l’autorisation « Établissements : créer (avec
    tous les établissements), modifier, fermer et rouvrir ». »), HTTP 403 ; base inchangée.
  - Compte d'un cabinet (L46 ajoute la variante) : CP et CS du cabinet C, lié à A, tentent la modification de A1 sur
    une ligne de A depuis l'espace du cabinet : `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse
    qu'un uuid qui n'existe pas ; aucun compte d'un cabinet n'ouvre l'espace de la société ni un établissement de A.
  - Expert-comptable déclaré (L50 ajoute la variante) : EC de B tente la modification d'un établissement de B dans
    l'espace de la société de B : une ligne hors de sa portée rend `page.introuvable` (« Page introuvable. »), HTTP
    404, la même réponse qu'un uuid qui n'existe pas ; dans sa portée, le refus d'autorisation du geste ; rien de B
    n'est écrit.

### `tests/Feature/Tenancy/ModifierUnEtablissementTest` · `test_code_d_un_autre_etablissement`

- **Lot** : L11
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `etablissements.etablissements_societe_id_code_unique`
  - `societe-et-etablissements.md` · Il a un code court, unique dans la
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
- **Geste** : P donne à A2 le code `lyo` par `PATCH /societe/{societe}/etablissements/{etablissement}` (espace de la
  société).
- **Résultat attendu** :
  - `refus.etablissements.etablissements_societe_id_code_unique` (« Un établissement de la société a déjà ce code. »)
    ; A2 garde `FDF`.
- **Variantes d'isolation** :
  - AS envoie pour A1 le code `FDF` (pris) puis `ZZZ` (libre) : le même refus `refus.autorisation` (autorisation
    `acces_a_tous_les_etablissements`, « Votre compte n’a pas l’autorisation « Accès à tous les établissements de la
    société ». »), HTTP 403 les deux fois ; rien ne dit que `FDF` existe.

### `tests/Feature/Tenancy/ModifierUnEtablissementTest` · `test_code_definitif_des_le_premier_document`

- **Lot** : L11 ; L21 ajoute le premier document numéroté.
- **Groupe** : aucun.
- **Règles protégées** :
  - `societe-et-etablissements.md` · Il a un code court, unique dans la
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; dès L21, une facture numérotée de A1.
- **Geste** : P change le code de A1 par `PATCH /societe/{societe}/etablissements/{etablissement}` (espace de la
  société), avant puis après la première facture.
- **Résultat attendu** :
  - Avant : permis, et l'aperçu des numéros (`FAC-LYO-2027-…`) suit le nouveau code ; après : refusé, le code
    verrouillé sur la fiche (écran C3), par le message que L21 ajoute au catalogue (Entrée : sa clé et son texte).
- **Variantes d'isolation** : sans objet : le code ne lit que l'établissement visé.

### `tests/Feature/Tenancy/ModifierUnEtablissementTest` · `test_adresse_du_repertoire_hors_diffusion_partielle`

- **Lot** : L11
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `etablissements.etablissements_adresse_du_repertoire`
  - `societe-et-etablissements.md` · À la création, PILIQI propose la liste des
  - `societe-et-etablissements.md` · Un changement de SIRET (déménagement) se fait par
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; A1 hors diffusion partielle.
- **Geste** : P envoie par `PATCH /societe/{societe}/etablissements/{etablissement}` (espace de la société) une
  nouvelle adresse, puis un complément, un code postal, une commune, une ville ; R les envoie par le panneau.
- **Résultat attendu** :
  - Chaque fois : `refus.etablissements.adresse_du_repertoire` (« L’adresse, la commune et le code postal de
    l’établissement sont ceux du répertoire Sirene : ils ne se modifient pas ici. Un déménagement passe par un
    changement de SIRET. ») ; A1 inchangé ; la fiche les montre en lecture seule, avec la bulle de ce message.
  - En diffusion partielle, la voie, le complément et le code postal se modifient :
    `tests/Feature/Tenancy/ModifierUnEtablissementTest` · `test_diffusion_partielle_voie_complement_et_code_postal`.
- **Variantes d'isolation** :
  - Autre établissement : R, sur la fiche de A2 : `page.introuvable` (« Page introuvable. »), HTTP 404, la même
    réponse qu'un uuid qui n'existe pas, avant tout contrôle d'autorisation ; rien ne dit que la ligne existe.

### `tests/Feature/Tenancy/ModifierUnEtablissementTest` · `test_diffusion_partielle_voie_complement_et_code_postal`

- **Lot** : L11 ; L46 ajoute la variante du cabinet ; L50 celle de l'expert-comptable déclaré.
- **Groupe** : aucun.
- **Règles protégées** :
  - `societe-et-etablissements.md` · Un établissement en diffusion partielle (adresse exacte cachée
  - `societe-et-etablissements.md` · À la création, PILIQI propose la liste des
  - `cahier/2` · `etablissements.etablissements_adresse_du_repertoire`
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; A3 créé en diffusion partielle (…00095, commune 69266,
    Villeurbanne), code postal 69100.
- **Geste** : par `PATCH /societe/{societe}/etablissements/{etablissement}` (espace de la société) : P envoie la voie
  « 10 rue des Capucins », un complément vide et le code postal 69120 ; AT, la voie « 4 rue Neuve » ; puis la ville «
  Lyon », la commune 69381, la commune 69266 (la même), une ville vide.
- **Résultat attendu** :
  - Voie, complément et code postal gardés ; une entrée `etablissement_modifie` au journal d'audit par geste, avec
    chaque valeur avant et après.
  - Commune, ville, même inchangées, ou vides : `refus.etablissements.commune_du_repertoire` (« La commune et la ville
    de l’établissement sont celles du répertoire Sirene : elles ne changent qu’avec son SIRET. Un déménagement dans
    une autre commune passe par un changement de SIRET. ») ; A3 inchangé.
  - La fiche montre le formulaire des trois champs (voie, complément, code postal) à P et à AT, la commune en lecture
    seule.
- **Variantes d'isolation** :
  - Autre établissement : AS (sélection sans A3) et R de A1 : `page.introuvable` (« Page introuvable. »), HTTP 404, la
    même réponse qu'un uuid qui n'existe pas ; rien ne dit que A3 existe.
  - Autre société : P de B : `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse qu'un uuid qui
    n'existe pas.
  - Compte sans la case : un administrateur de tous les établissements sans « Établissements : créer…, modifier,
    fermer et rouvrir » voit la fiche sans formulaire ; sa demande rend `refus.autorisation` (autorisation
    `societe.etablissements.gerer`, « Votre compte n’a pas l’autorisation « Établissements : créer (avec tous les
    établissements), modifier, fermer et rouvrir ». »), HTTP 403.
  - Établissement fermé : ni formulaire, ni écriture.
  - Compte d'un cabinet (L46) et expert-comptable déclaré (L50) : `page.introuvable` (« Page introuvable. »), HTTP
    404, la même réponse qu'un uuid qui n'existe pas.

### `tests/Feature/Tenancy/ModifierUnEtablissementTest` · `test_adresse_de_255_caracteres_au_plus`

- **Lot** : L11
- **Groupe** : aucun.
- **Règles protégées** :
  - `societe-et-etablissements.md` · Un établissement en diffusion partielle (adresse exacte cachée
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; A1 en diffusion partielle (`diffusionPartielle()`).
- **Geste** : P envoie par `PATCH /societe/{societe}/etablissements/{etablissement}` (espace de la société) une ligne
  de rue de 255, puis de 256 caractères ; un complément de 256.
- **Résultat attendu** :
  - 255 : gardée ; 256 : `refus.etablissements.adresse_invalide` (« L’adresse compte au plus 255 caractères. ») ; A1
    garde l'adresse d'avant.
- **Variantes d'isolation** : sans objet : l'adresse ne lit que l'établissement visé.

### `tests/Feature/Tenancy/ModifierUnEtablissementTest` · `test_demenagement_dans_un_autre_territoire`

- **Lot** : L11
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `etablissements.etablissements_territoire_figee`
  - `cahier/2` · `etablissements.etablissements_adresse_du_repertoire`
  - `societe-et-etablissements.md` · Un établissement en diffusion partielle (adresse exacte cachée
  - `societe-et-etablissements.md` · Un changement de SIRET (déménagement) se fait par
  - `societe-et-etablissements.md` · Le premier contrôle concluant fixe le territoire de
  - `societe-et-etablissements.md` · Il se lit au code de la commune
  - `societe-et-etablissements.md` · Tant qu'aucun document de l'établissement n'est numéroté, l'éditeur
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; A1 en diffusion partielle (`diffusionPartielle()`), commune
    69381, code postal 69001, ville « Lyon », territoire `metropole`.
- **Geste** : P envoie par `PATCH /societe/{societe}/etablissements/{etablissement}` (espace de la société) le code
  postal 97150 et la commune 97801 (Saint-Martin) ; puis la commune 97801 seule (le code postal 69001 gardé) ; puis le
  code postal 69002, la commune 69382 et la ville « Lyon » ; puis le code postal seul, la commune 69381 gardée :
  97150, puis 20000, puis 69002 ; R envoie le code postal 97150 et la commune 97801 par le panneau.
- **Résultat attendu** :
  - 97150 et 97801, par P comme par R : `refus.etablissements.commune_du_repertoire` (« La commune et la ville de
    l’établissement sont celles du répertoire Sirene : elles ne changent qu’avec son SIRET. Un déménagement dans une
    autre commune passe par un changement de SIRET. ») ; A1 inchangé, territoire `metropole` ; la base refuse aussi
    l'écriture d'un autre territoire (`etablissements_territoire_figee`).
  - 97801 seule : `refus.etablissements.commune_du_repertoire` (« La commune et la ville de l’établissement sont
    celles du répertoire Sirene : elles ne changent qu’avec son SIRET. Un déménagement dans une autre commune passe
    par un changement de SIRET. ») ; A1 inchangé.
  - 69002, 69382 et « Lyon », même territoire : `refus.etablissements.commune_du_repertoire` (« La commune et la ville
    de l’établissement sont celles du répertoire Sirene : elles ne changent qu’avec son SIRET. Un déménagement dans
    une autre commune passe par un changement de SIRET. ») ; A1 inchangé (la commune ne change qu'avec le SIRET).
  - Le code postal 97150 seul (commune 69381 gardée) : `refus.etablissements.commune_et_code_postal` (« Le code postal
    n’est pas dans le même territoire que la commune de l’établissement au répertoire Sirene. ») ; le code postal
    20000 seul : le même refus ; le code postal 69002 seul : gardé, une entrée `etablissement_modifie` au journal
    d'audit avec l'ancien et le nouveau code postal.
  - Hors diffusion partielle, les mêmes envois : `refus.etablissements.adresse_du_repertoire` (« L’adresse, la commune
    et le code postal de l’établissement sont ceux du répertoire Sirene : ils ne se modifient pas ici. Un déménagement
    passe par un changement de SIRET. ») (`test_adresse_du_repertoire_hors_diffusion_partielle`).
- **Variantes d'isolation** : sans objet : le territoire ne lit que l'établissement visé.

### `tests/Feature/Tenancy/ModifierUnEtablissementTest` · `test_email_invalide`

- **Lot** : L11
- **Groupe** : aucun.
- **Règles protégées** :
  - `societe-et-etablissements.md` · Chacun garde sa caisse, ses stocks, ses ventes,
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
  - Cas : « contact » ; « contact@ » ; « a b@exemple.fr » ; 151 caractères ; « Contact@Exemple.FR ».
- **Geste** : R envoie chaque e-mail par `PATCH /app/{etablissement}/parametres` (panneau de l'établissement).
- **Résultat attendu** :
  - Les quatre premiers : `refus.etablissements.email_invalide` (« L’adresse e-mail n’est pas valide. ») ; le dernier
    : écrit en minuscules ; un e-mail vide efface l'adresse.
- **Variantes d'isolation** : sans objet : l'e-mail ne lit que l'établissement visé.

### `tests/Feature/Tenancy/ModifierUnEtablissementTest` · `test_telephone_invalide`

- **Lot** : L11
- **Groupe** : aucun.
- **Règles protégées** :
  - `societe-et-etablissements.md` · Chacun garde sa caisse, ses stocks, ses ventes,
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
  - Cas : 5 caractères ; « 04 AB 12 » ; 6 caractères ; « +590 590 12 34 56 » ; 31 caractères.
- **Geste** : R envoie chaque numéro par `PATCH /app/{etablissement}/parametres` (panneau de l'établissement).
- **Résultat attendu** :
  - 5 caractères, lettres, 31 caractères : `refus.etablissements.telephone_invalide` (« Le numéro de téléphone n’est
    pas valide. ») ; 6 caractères et le numéro international : gardés.
- **Variantes d'isolation** : sans objet : le téléphone ne lit que l'établissement visé.

### `tests/Feature/Tenancy/ModifierUnEtablissementTest` · `test_delai_de_paiement_aux_bornes`

- **Lot** : L11
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `etablissements.etablissements_delai_paiement_jours_de_0_a_60`
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
  - Cas : -1 ; 0 ; 60 ; 61 ; 30,5 ; « 30 » (texte).
- **Geste** : R envoie chaque délai par `PATCH /app/{etablissement}/parametres` (panneau de l'établissement).
- **Résultat attendu** :
  - -1, 61, 30,5 et le texte : `refus.etablissements.delai_de_paiement` (« Le délai de paiement est de 0 à 60 jours.
    ») ; 0 et 60 : gardés.
- **Variantes d'isolation** : sans objet : le délai ne lit que l'établissement visé.

### `tests/Feature/Tenancy/ModifierUnEtablissementTest` · `test_delais_de_relance_aux_bornes`

- **Lot** : L11
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `etablissements.etablissements_delais_relance_forme`
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
  - Cas : [] ; [7] ; [7, 15, 30, 45, 60] ; [7, 15, 30, 45, 60, 90] ; [0] ; [365] ; [366] ; [15, 15] ; [30, 15].
- **Geste** : R envoie chaque liste par `PATCH /app/{etablissement}/parametres` (panneau de l'établissement).
- **Résultat attendu** :
  - [], six délais, [0], [366], [15, 15], [30, 15] : `refus.etablissements.delais_de_relance` (« Indiquez de 1 à 5
    délais de relance, de 1 à 365 jours, chacun plus long que le précédent. ») ; [7], cinq délais croissants, [365] :
    gardés.
- **Variantes d'isolation** : sans objet : les relances ne lisent que l'établissement visé.

### `tests/Feature/Tenancy/ModifierUnEtablissementTest` · `test_mention_obligatoire_de_500_caracteres_au_plus`

- **Lot** : L11
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `etablissements.etablissements_mentions_non_vides`
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
  - Cas, pour chacune des trois mentions (pénalités, indemnité, escompte) : vide ; espaces ; espaces insécables seuls
    ; 500 caractères ; 501 caractères.
- **Geste** : R envoie chaque mention par `PATCH /app/{etablissement}/parametres` (panneau de l'établissement).
- **Résultat attendu** :
  - Vide, espaces, espaces insécables, 501 : `refus.etablissements.mention_obligatoire` (« Cette mention est
    obligatoire et compte au plus 500 caractères. ») ; 500 : gardée.
- **Variantes d'isolation** : sans objet : les mentions ne lisent que l'établissement visé.

### `tests/Feature/Tenancy/ModifierUnEtablissementTest` · `test_etablissement_ferme_en_lecture_seule`

- **Lot** : L11
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `etablissements.etablissements_ferme_en_lecture_seule`
  - `societe-et-etablissements.md` · Société ou établissement suspendu, fermé, résilié ou révoqué
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; A2 fermé temporairement.
- **Geste** : P modifie le nom de A2 par `PATCH /societe/{societe}/etablissements/{etablissement}` (espace de la
  société) ; R2 en modifie l'e-mail par `PATCH /app/{etablissement}/parametres` (panneau de l'établissement).
- **Résultat attendu** :
  - Chaque fois : `refus.etablissements.ferme` (« Cet établissement est fermé. ») ; A2 inchangé ; sa fiche et ses
    paramètres se consultent en lecture seule.
- **Variantes d'isolation** :
  - Autre établissement : R, sur la fiche de A2 : `page.introuvable` (« Page introuvable. »), HTTP 404, la même
    réponse qu'un uuid qui n'existe pas, avant tout contrôle d'autorisation ; rien ne dit que la ligne existe.

### `tests/Feature/Tenancy/ModifierUnEtablissementTest` · `test_champ_inconnu_saisie_forgee`

- **Lot** : L11
- **Groupe** : aucun.
- **Règles protégées** :
  - `societe-et-etablissements.md` · Chacun garde sa caisse, ses stocks, ses ventes,
  - `societe-et-etablissements.md` · À la création, PILIQI propose la liste des
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
- **Geste** : P envoie par `PATCH /societe/{societe}/etablissements/{etablissement}` (espace de la société) un champ
  `territoire`, `siret`, `statut`, `est_etablissement_principal`, `etablissement_verifie_le`, `diffusion_partielle`,
  `code_activite` ou `nomenclature_activite`.
- **Résultat attendu** :
  - Chaque fois : refusée comme une saisie forgée (`ErreurTechnique` journalisée avec le nom du champ, alerte
    `refus.base.structure` (« Cette opération n’a pas pu être enregistrée. Rien n’a été modifié. »), HTTP 422), rien
    n'étant écrit ; aucun de ces champs ne se modifie par ce geste.
- **Variantes d'isolation** : sans objet : la saisie forgée ne lit que l'établissement visé.

### `tests/Feature/Tenancy/CocherLesActivitesTest` · `test_proprietaire_et_administrateur_avec_l_acces_a_tous_cochent`

- **Lot** : L11 ; L46 ajoute la variante du cabinet ; L50 celle de l'expert-comptable déclaré.
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Autorisé à créer les établissements (avec l'accès à
  - `societe-et-etablissements.md` · Activités de l'établissement (décision du 08/12/2026) : six
  - `societe-et-etablissements.md` · Elles se cochent à la création de l'établissement,
  - `emails-audit-fichiers.md` · Journal d'audit : les opérations importantes (factures, paiements,
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; AS avec « Établissements : créer…, modifier, fermer et
    rouvrir » dans sa portée {A1}.
- **Geste** : P coche « Location » pour A1 par `PUT /societe/{societe}/etablissements/{etablissement}/activites` ; AT
  décoche « Location » ; AS, puis R, cochent « Hébergement » (écran C5 pour un administrateur d'une sélection).
- **Résultat attendu** :
  - P et AT : enregistré, une entrée `activites_modifiees` au journal d'audit de A1 (avant et après),
    `confirmation.etablissement.activites` (« Les activités de l’établissement sont enregistrées. »).
  - AS : `refus.autorisation` (autorisation `acces_a_tous_les_etablissements`, « Votre compte n’a pas l’autorisation «
    Accès à tous les établissements de la société ». »), HTTP 403 (ses tuiles sont en lecture, sans « Enregistrer les
    activités ») ; R, qui n'a pas l'espace de la société : `page.pas_ouverte` (« Cette page n’est pas ouverte à votre
    compte. »), HTTP 403 ; un responsable ne coche jamais les activités.
- **Variantes d'isolation** :
  - Autorisation retirée : AT sans « Établissements : créer…, modifier, fermer et rouvrir » : `refus.autorisation`
    (autorisation `societe.etablissements.gerer`, « Votre compte n’a pas l’autorisation « Établissements : créer (avec
    tous les établissements), modifier, fermer et rouvrir ». »), HTTP 403 ; base inchangée.
  - Autorisation retirée : AT sans l'accès à tous : `refus.autorisation` (autorisation
    `acces_a_tous_les_etablissements`, « Votre compte n’a pas l’autorisation « Accès à tous les établissements de la
    société ». »), HTTP 403 ; base inchangée.
  - Autre société : P de B vise la fiche d'un établissement de A par son uuid : `page.introuvable` (« Page
    introuvable. »), HTTP 404, la même réponse qu'un uuid qui n'existe pas ; rien de A n'est écrit ni lu.
  - Compte d'un cabinet (L46 ajoute la variante) : CP et CS du cabinet C, lié à A, tentent les activités de A1 sur une
    ligne de A depuis l'espace du cabinet : `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse
    qu'un uuid qui n'existe pas ; aucun compte d'un cabinet n'ouvre l'espace de la société ni un établissement de A.
  - Expert-comptable déclaré (L50 ajoute la variante) : EC de B tente les activités d'un établissement de B dans
    l'espace de la société de B : une ligne hors de sa portée rend `page.introuvable` (« Page introuvable. »), HTTP
    404, la même réponse qu'un uuid qui n'existe pas ; dans sa portée, le refus d'autorisation du geste ; rien de B
    n'est écrit.

### `tests/Feature/Tenancy/CocherLesActivitesTest` · `test_aucune_activite_permise`

- **Lot** : L11
- **Groupe** : aucun.
- **Règles protégées** :
  - `societe-et-etablissements.md` · Activités de l'établissement (décision du 08/12/2026) : six
  - `societe-et-etablissements.md` · Ce qu'a tout établissement, sans case : services
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; A1 avec « Revente d'articles » seule.
- **Geste** : P décoche « Revente d'articles » par `PUT /societe/{societe}/etablissements/{etablissement}/activites`,
  puis confirme la fenêtre du retrait.
- **Résultat attendu** :
  - A1 n'a plus aucune activité : permis (décision du coordinateur du 08/12/2026) ; A1 garde tout ce qu'a un
    établissement sans case (services, articles fabriqués sans stock, devis, factures, caisse, équipe…).
- **Variantes d'isolation** : sans objet : les activités ne lisent que l'établissement visé.

### `tests/Feature/Tenancy/CocherLesActivitesTest` · `test_objets_d_occasion_sans_revente_d_articles`

- **Lot** : L11
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `etablissements.etablissements_occasion_avec_articles`
  - `societe-et-etablissements.md` · « Objets d'occasion », qui exige « Revente
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; A1 avec « Revente d'articles » et « Objets d'occasion ».
- **Geste** : P envoie par `PUT /societe/{societe}/etablissements/{etablissement}/activites` « Objets d'occasion »
  cochée sans « Revente d'articles ».
- **Résultat attendu** :
  - `refus.etablissements.etablissements_occasion_avec_articles` (« « Objets d’occasion » demande aussi « Revente
    d’articles ». ») (la base refuse l'écriture) ; A1 et ses autorisations inchangés.
- **Variantes d'isolation** : sans objet : les activités ne lisent que l'établissement visé.

### `tests/Feature/Tenancy/CocherLesActivitesTest` · `test_decocher_retire_les_cases_sans_objet`

- **Lot** : L11
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `etablissements.etablissements_activites_gardees_par_les_autorisations`
  - `societe-et-etablissements.md` · Elles se cochent à la création de l'établissement,
  - `societe-et-etablissements.md` · « Revente d'articles » : produits suivis en
  - `societe-et-etablissements.md` · « Objets d'occasion », qui exige « Revente
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; A1 et A2 avec « Revente d'articles », A1 seul avec « Objets
    d'occasion » ; V avec « Produits : voir » et « Livre de police : inscrire un rachat » ; O avec quatre cases de la
    famille articles ; AT avec toutes ses cases permises, dont le livre de police.
- **Geste** : P décoche « Objets d'occasion » de A1 par `PUT
  /societe/{societe}/etablissements/{etablissement}/activites` ; puis « Revente d'articles » de A1.
- **Résultat attendu** :
  - « Objets d'occasion » : le livre de police est retiré à V et, A1 étant le seul établissement de A qui la coche, à
    l'affectation à tous les établissements d'AT ; les autres cases restent.
  - « Revente d'articles » : les cases de la famille articles sont retirées des affectations de A1 (V : 1, O : 4) ; A2
    la coche encore : l'affectation à tous d'AT garde les siennes.
  - Retrait et décoche dans la même transaction ; le journal d'audit compte les cases retirées ; cocher de nouveau
    l'activité ne les redonne pas.
- **Variantes d'isolation** :
  - Autre établissement : les affectations de V2 et de R2 dans A2 ne changent jamais ; autre société : les cases des
    comptes de B ne changent jamais.

### `tests/Feature/Tenancy/CocherLesActivitesTest` · `test_etablissement_ferme`

- **Lot** : L11
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `etablissements.etablissements_ferme_en_lecture_seule`
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; A2 fermé temporairement.
- **Geste** : P coche « Location » pour A2 par `PUT /societe/{societe}/etablissements/{etablissement}/activites`.
- **Résultat attendu** :
  - `refus.etablissements.ferme` (« Cet établissement est fermé. ») ; A2 inchangé.
- **Variantes d'isolation** : sans objet : les activités ne lisent que l'établissement visé.

### `tests/Feature/Tenancy/CocherLesActivitesTest` · `test_activite_gardee_par_ses_documents`

- **Lot** : L17 ; L21, L30 à L33 et L42 ajoutent les documents de chaque activité.
- **Groupe** : aucun.
- **Règles protégées** :
  - `societe-et-etablissements.md` · Elles se cochent à la création de l'établissement,
  - `cahier/2` · `etablissements.etablissements_activite_gardee_par_ses_documents`
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; dès L17, une facture d'achat de A1 (« Revente d'articles »).
- **Geste** : P décoche « Revente d'articles » de A1 par `PUT
  /societe/{societe}/etablissements/{etablissement}/activites`.
- **Résultat attendu** :
  - Refusé par la base (déclencheur `etablissements_activite_gardee_par_ses_documents`), avec le message que la
    maquette ajoute au catalogue quand le module met le refus en service (C3, décision du coordinateur du 08/12/2026 ;
    Entrée : sa clé) ; la tuile est verrouillée, « Utilisée par des documents ».
- **Variantes d'isolation** : sans objet : les documents lus sont ceux de l'établissement visé.

### `tests/Feature/Tenancy/CocherLesActivitesTest` · `test_six_cases_et_ce_qu_elles_ouvrent`

- **Lot** : L11 ; L15, L17, L30 à L33 et L42 ajoutent les écrans de chaque activité.
- **Groupe** : aucun.
- **Règles protégées** :
  - `societe-et-etablissements.md` · Établissements, toutes les entreprises de France (décision du
  - `societe-et-etablissements.md` · Toute société, quel que soit son métier, fait
  - `societe-et-etablissements.md` · Les deux types de société et les six
  - `societe-et-etablissements.md` · Activités de l'établissement (décision du 08/12/2026) : six
  - `societe-et-etablissements.md` · Les six cases :
  - `societe-et-etablissements.md` · « Revente d'articles » : produits suivis en
  - `societe-et-etablissements.md` · « Restauration » : « Sur place »
  - `societe-et-etablissements.md` · « Hébergement » : nuitées, taxe de séjour,
  - `societe-et-etablissements.md` · « Chantiers » : chantiers, factures de situation,
  - `societe-et-etablissements.md` · « Location » : contrats de location à
  - `societe-et-etablissements.md` · Ce qu'a tout établissement, sans case : services
  - `societe-et-etablissements.md` · Un établissement qui n'a pas coché « Revente
  - `ecrans.md` · Le menu et la palette d'un établissement ne
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; A1 sans aucune activité, puis avec chacune des six cochée
    seule.
- **Geste** : lire le menu et la palette de A1 pour chaque activité, et `Activites::de(A1)`.
- **Résultat attendu** :
  - Les six cases sont « Revente d'articles », « Objets d'occasion », « Restauration », « Hébergement », « Chantiers »
    et « Location », proposées d'après le code d'activité ; chacune n'ouvre que ses écrans ; ce qu'a tout
    établissement est là sans case ; un établissement sans « Revente d'articles » n'a ni stock, ni achats de
    marchandises, ni écran des fournisseurs.
- **Variantes d'isolation** :
  - Autre établissement : R, sur le menu de A2 : `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse
    qu'un uuid qui n'existe pas, avant tout contrôle d'autorisation ; rien ne dit que la ligne existe. Le menu de A1
    ne lit que les activités de A1.

### `tests/Feature/Tenancy/JeVendsMoiMemeIciTest` · `test_proprietaire_coche_et_decoche_avec_son_mot_de_passe`

- **Lot** : L04 ; L11 ajoute l'écran ; L24 la caisse ouverte.
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · « Je vends moi-même ici » : il
  - `caisse-et-clotures.md` · Le propriétaire qui a coché « Je vends
  - `CLAUDE.md` · Le propriétaire ne vend que dans les établissements
  - `emails-audit-fichiers.md` · Journal d'audit : les opérations importantes (factures, paiements,
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; P vend dans A1, pas dans A2.
- **Geste** : P coche la case pour A2 par `PUT /app/{etablissement}/equipe/je-vends-moi-meme-ici` (« Équipe de
  l'établissement »), avec son mot de passe (écran `B-cocher-je-vends`) ; puis la décoche ; puis avec un mauvais mot
  de passe.
- **Résultat attendu** :
  - Cochée : `proprietaire_vend` vrai, `confirmation.etablissement.proprietaire_vend.coche` (« « Je vends moi-même ici
    » est cochée : vous vendez dans cet établissement. ») ; décochée :
    `confirmation.etablissement.proprietaire_vend.decoche` (« « Je vends moi-même ici » est décochée : vous ne vendez
    plus dans cet établissement. ») ; chaque geste au journal d'audit et au journal des événements de A2.
  - Mauvais mot de passe : `refus.mot_de_passe.incorrect` (« Le mot de passe est incorrect. ») (écran C2), A2
    inchangé.
  - Dès L24 : décocher quand sa caisse personnelle y est ouverte est refusé (C1, message ajouté au catalogue avec la
    caisse ; Entrée : sa clé).
- **Variantes d'isolation** :
  - Autre société : P de B vise la fiche d'un établissement de A par son uuid : `page.introuvable` (« Page
    introuvable. »), HTTP 404, la même réponse qu'un uuid qui n'existe pas ; rien de A n'est écrit ni lu.
  - Compte d'un cabinet (L46 ajoute la variante) : CP et CS du cabinet C, lié à A, tentent la case de A1 sur une ligne
    de A depuis l'espace du cabinet : `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse qu'un uuid
    qui n'existe pas ; aucun compte d'un cabinet n'ouvre l'espace de la société ni un établissement de A.
  - Expert-comptable déclaré (L50 ajoute la variante) : EC de B tente la case d'un établissement de B dans l'espace de
    la société de B : une ligne hors de sa portée rend `page.introuvable` (« Page introuvable. »), HTTP 404, la même
    réponse qu'un uuid qui n'existe pas ; dans sa portée, le refus d'autorisation du geste ; rien de B n'est écrit.

### `tests/Feature/Tenancy/JeVendsMoiMemeIciTest` · `test_seul_le_proprietaire_pour_lui_meme`

- **Lot** : L04 ; L11
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · « Je vends moi-même ici » : il
  - `comptes-et-equipe.md` · Il n'a jamais les droits de la société
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
- **Geste** : AT, AS, R, V, O appellent `PUT /app/{etablissement}/equipe/je-vends-moi-meme-ici` (« Équipe de
  l'établissement ») pour A1.
- **Résultat attendu** :
  - Chaque fois : `refus.autorisation` (autorisation `proprietaire`, « Votre compte n’a pas l’autorisation «
    Propriétaire de la société ». »), HTTP 403 ; A1 inchangé ; « Votre vente » de la fiche et de la création ne se
    montre qu'au propriétaire.
- **Variantes d'isolation** :
  - Autre établissement : AS, sur la fiche de A2 : `page.introuvable` (« Page introuvable. »), HTTP 404, la même
    réponse qu'un uuid qui n'existe pas, avant tout contrôle d'autorisation ; rien ne dit que la ligne existe.

### `tests/Feature/Tenancy/JeVendsMoiMemeIciTest` · `test_case_dans_un_etablissement_ferme`

- **Lot** : L04 ; L11
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `etablissements.etablissements_ferme_en_lecture_seule`
  - `societe-et-etablissements.md` · Dans une société suspendue, résiliée ou révoquée, fermer
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; A2 fermé temporairement, la case cochée.
- **Geste** : P coche la case de A2 fermé ; puis la décoche, par `PUT
  /app/{etablissement}/equipe/je-vends-moi-meme-ici` (« Équipe de l'établissement »).
- **Résultat attendu** :
  - Cocher : `refus.etablissements.ferme` (« Cet établissement est fermé. ») ; décocher : permis (la base le permet).
- **Variantes d'isolation** : sans objet : la case ne lit que l'établissement visé.

### `tests/Feature/Tenancy/JeVendsMoiMemeIciTest` · `test_la_case_ouvre_la_vente_au_proprietaire_dans_cet_etablissement_seul`

- **Lot** : L04 ; L21, L22 et L24 ajoutent les refus de la base (vente, encaissement, caisse personnelle).
- **Groupe** : aucun.
- **Règles protégées** :
  - `caisse-et-clotures.md` · Le propriétaire qui a coché « Je vends
  - `comptes-et-equipe.md` · Dans un établissement où elle n'est pas cochée,
  - `paiements-et-avoirs.md` · Qui encaisse :
  - `paiements-et-avoirs.md` · Un compte autorisé à vendre dans l'établissement, le
  - `CLAUDE.md` · Le propriétaire ne vend que dans les établissements
  - `tableau-de-bord.md` · Vendeurs : les ventes sont faites par les
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; P vend dans A1, pas dans A2.
- **Geste** : lire `Droits::de(P)->peutVendre(A1)`, `peutVendre(A2)`, `peutEncaisser(...)` ; lire la liste des
  vendeurs du tableau de bord de A1 et de A2 ; dès L21, P émet une facture dans A2.
- **Résultat attendu** :
  - A1 : P vend, encaisse, a une caisse personnelle à son nom ; ses ventes comptent comme celles de tout vendeur.
  - A2 : aucune vente, aucun encaissement, aucun bon d'avoir, aucune caisse ; dès L21 la base refuse sa facture dans
    A2, la case n'étant pas cochée au moment de la vente (le test de la base est décrit avec son module).
- **Variantes d'isolation** :
  - Compte d'un cabinet (L46 ajoute la variante) : CP et CS du cabinet C, lié à A, tentent une vente dans A1 sur une
    ligne de A depuis l'espace du cabinet : `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse
    qu'un uuid qui n'existe pas ; aucun compte d'un cabinet n'ouvre l'espace de la société ni un établissement de A.
    La base refuse toute vente d'un compte d'un cabinet dans un établissement d'un client.
  - Expert-comptable déclaré (L50 ajoute la variante) : EC de B tente une vente dans un établissement de B dans
    l'espace de la société de B : une ligne hors de sa portée rend `page.introuvable` (« Page introuvable. »), HTTP
    404, la même réponse qu'un uuid qui n'existe pas ; dans sa portée, le refus d'autorisation du geste ; rien de B
    n'est écrit.

### `tests/Feature/Tenancy/FermerUnEtablissementTest` · `test_proprietaire_ferme_temporairement_ou_pour_cessation`

- **Lot** : L11 ; L46 ajoute la variante du cabinet ; L50 celle de l'expert-comptable déclaré.
- **Groupe** : aucun.
- **Règles protégées** :
  - `societe-et-etablissements.md` · La société ferme elle-même un établissement et le
  - `comptes-et-equipe.md` · Les comptes d'un établissement cédé ou fermé définitivement
  - `emails-audit-fichiers.md` · Journal d'audit : les opérations importantes (factures, paiements,
  - `cahier/2` · `periodes_activite.periodes_activite_une_ouverte`
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; A validée.
- **Geste** : P ferme A2 pour `temporaire` avec son mot de passe par `POST
  /societe/{societe}/etablissements/{etablissement}/fermeture` ; AT ferme un autre établissement pour `cessation`.
- **Résultat attendu** :
  - `statut = ferme`, `motif_fermeture` écrit ; la période ouverte se ferme (fin, motif, auteur et son nom figé) ; une
    entrée `etablissement_ferme` au journal d'audit ; `confirmation.etablissement.fermer` (« Établissement Morel
    Fort-de-France fermé. ») ; les comptes de A2 sont gardés.
  - Mauvais mot de passe : `refus.mot_de_passe.incorrect` (« Le mot de passe est incorrect. ») ; motif `cession` ou
    inconnu : refusée comme une saisie forgée (`ErreurTechnique` journalisée avec le nom du champ, alerte
    `refus.base.structure` (« Cette opération n’a pas pu être enregistrée. Rien n’a été modifié. »), HTTP 422), rien
    n'étant écrit (la cession a son propre geste).
- **Variantes d'isolation** :
  - Autorisation retirée : AT sans « Établissements : créer…, modifier, fermer et rouvrir » : `refus.autorisation`
    (autorisation `societe.etablissements.gerer`, « Votre compte n’a pas l’autorisation « Établissements : créer (avec
    tous les établissements), modifier, fermer et rouvrir ». »), HTTP 403 ; base inchangée.
  - AS avec cette autorisation dans sa portée {A1} ferme A1 : permis (la fermeture ne demande pas l'accès à tous).
  - Autre établissement : AS, sur la fiche de A2 : `page.introuvable` (« Page introuvable. »), HTTP 404, la même
    réponse qu'un uuid qui n'existe pas, avant tout contrôle d'autorisation ; rien ne dit que la ligne existe.
  - Autre société : P de B vise la fiche d'un établissement de A par son uuid : `page.introuvable` (« Page
    introuvable. »), HTTP 404, la même réponse qu'un uuid qui n'existe pas ; rien de A n'est écrit ni lu.
  - Compte d'un cabinet (L46 ajoute la variante) : CP et CS du cabinet C, lié à A, tentent la fermeture de A2 sur une
    ligne de A depuis l'espace du cabinet : `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse
    qu'un uuid qui n'existe pas ; aucun compte d'un cabinet n'ouvre l'espace de la société ni un établissement de A.
  - Expert-comptable déclaré (L50 ajoute la variante) : EC de B tente la fermeture d'un établissement de B dans
    l'espace de la société de B : une ligne hors de sa portée rend `page.introuvable` (« Page introuvable. »), HTTP
    404, la même réponse qu'un uuid qui n'existe pas ; dans sa portée, le refus d'autorisation du geste ; rien de B
    n'est écrit.

### `tests/Feature/Tenancy/FermerUnEtablissementTest` · `test_etablissement_deja_ferme`

- **Lot** : L11
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `etablissements.etablissements_ferme_en_lecture_seule`
  - `cahier/2` · `etablissements.etablissements_motif_fermeture_connu`
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; A2 fermé temporairement.
- **Geste** : P ferme A2 pour `cessation` par `POST /societe/{societe}/etablissements/{etablissement}/fermeture`.
- **Résultat attendu** :
  - `refus.etablissements.deja_ferme` (« Cet établissement est déjà fermé. ») ; le motif reste `temporaire` (la base
    refuse aussi de changer le motif d'un établissement fermé).
- **Variantes d'isolation** : sans objet : la fermeture ne lit que l'établissement visé.

### `tests/Feature/Tenancy/RouvrirUnEtablissementTest` · `test_proprietaire_rouvre_apres_le_controle_au_repertoire`

- **Lot** : L11 ; L46 ajoute la variante du cabinet ; L50 celle de l'expert-comptable déclaré.
- **Groupe** : aucun.
- **Règles protégées** :
  - `societe-et-etablissements.md` · La société ferme elle-même un établissement et le
  - `societe-et-etablissements.md` · Chaque nouvel établissement, changement de SIRET ou réouverture
  - `cahier/2` · `periodes_activite.periodes_activite_une_ouverte`
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; A2 fermé temporairement, son entrée active au répertoire ;
    A8 fermé temporairement, au SIRET fermé au répertoire ; A9 fermé temporairement, au SIRET inconnu au répertoire ;
    le répertoire Sirene répondu par `Http::fake` (« Données du module 1 ») ; une société N non validée avec un
    établissement fermé.
- **Geste** : P rouvre A2 avec son mot de passe par `POST
  /societe/{societe}/etablissements/{etablissement}/reouverture` ; puis A8, puis A9 ; AT rouvre A8 ; P de N rouvre le
  sien.
- **Résultat attendu** :
  - Entrée active : `statut = actif`, motif effacé, une période ouverte, `etablissement_verifie_le` à l'instant du
    contrôle, une seule requête à l'API Sirene, pour ce SIRET (`Http::assertSentCount(1)`), aucune autre requête
    (`Http::preventStrayRequests()`), une entrée `etablissement_rouvert` au journal ;
    `confirmation.etablissement.rouvrir` (« Établissement Morel Fort-de-France rouvert. »).
  - A8 : `refus.etablissements.siret_ferme_au_repertoire` (« Cet établissement est fermé au répertoire Sirene de
    l’INSEE : il ne peut être ni créé ni rouvert dans PILIQI. ») ; A9 :
    `refus.etablissements.siret_inconnu_au_repertoire` (« Ce SIRET est inconnu au répertoire Sirene de l’INSEE :
    l’établissement ne peut être ni créé ni rouvert dans PILIQI. À la création, vérifiez le NIC saisi. ») ; chacun
    reste fermé, rien n'est écrit, une seule requête à l'API Sirene.
  - N non validée : rouvert sans période d'activité ; une réouverture ne lève jamais une suspension décidée par
    l'éditeur.
- **Variantes d'isolation** :
  - Administrateur de tous les établissements : AT sur A8 : `refus.etablissements.siret_ferme_au_repertoire` (« Cet
    établissement est fermé au répertoire Sirene de l’INSEE : il ne peut être ni créé ni rouvert dans PILIQI. ») ; A8
    reste fermé, rien n'est écrit, une seule requête à l'API Sirene.
  - Autre établissement : AS, sur la fiche de A2 : `page.introuvable` (« Page introuvable. »), HTTP 404, la même
    réponse qu'un uuid qui n'existe pas, avant tout contrôle d'autorisation ; rien ne dit que la ligne existe.
  - Autre société : P de B vise la fiche d'un établissement de A par son uuid : `page.introuvable` (« Page
    introuvable. »), HTTP 404, la même réponse qu'un uuid qui n'existe pas ; rien de A n'est écrit ni lu.
  - Compte d'un cabinet (L46 ajoute la variante) : CP et CS du cabinet C, lié à A, tentent la réouverture de A2 sur
    une ligne de A depuis l'espace du cabinet : `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse
    qu'un uuid qui n'existe pas ; aucun compte d'un cabinet n'ouvre l'espace de la société ni un établissement de A.
  - Expert-comptable déclaré (L50 ajoute la variante) : EC de B tente la réouverture d'un établissement de B dans
    l'espace de la société de B : une ligne hors de sa portée rend `page.introuvable` (« Page introuvable. »), HTTP
    404, la même réponse qu'un uuid qui n'existe pas ; dans sa portée, le refus d'autorisation du geste ; rien de B
    n'est écrit.

### `tests/Feature/Tenancy/RouvrirUnEtablissementTest` · `test_controles_de_piliqi_avant_la_lecture_du_repertoire`

- **Lot** : L11
- **Groupe** : aucun.
- **Règles protégées** :
  - `societe-et-etablissements.md` · La société ferme elle-même un établissement et le
  - `societe-et-etablissements.md` · Chaque nouvel établissement, changement de SIRET ou réouverture
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; A2 fermé temporairement ; A8 fermé, au SIRET fermé au
    répertoire ; le répertoire Sirene répondu par `Http::fake` (« Données du module 1 ») ;
    `Http::preventStrayRequests()`.
- **Geste** : `POST /societe/{societe}/etablissements/{etablissement}/reouverture`, un cas par ligne : AS sur A2 hors
  de sa portée ; AS sur A1 sans « Établissements : créer…, modifier, fermer et rouvrir » ; P avec un faux mot de passe
  ; P sans mot de passe ; P sur A1 ouvert ; P sur un établissement cédé ; société suspendue ; uuid inconnu ; P de B
  sur A2 ; P avec un faux mot de passe sur A8.
- **Résultat attendu** :
  - Chaque cas, son refus : `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse qu'un uuid qui
    n'existe pas (AS sur A2, uuid inconnu, P de B) ; `refus.autorisation` (autorisation
    `societe.etablissements.gerer`, « Votre compte n’a pas l’autorisation « Établissements : créer (avec tous les
    établissements), modifier, fermer et rouvrir ». »), HTTP 403 (AS sans la case) ; `refus.mot_de_passe.incorrect` («
    Le mot de passe est incorrect. ») (faux mot de passe, sans mot de passe, faux mot de passe sur A8) ;
    `refus.etablissements.pas_ferme` (« Cet établissement n’est pas fermé. ») (A1 ouvert) ;
    `refus.etablissements.ne_se_rouvre_pas` (« Cet établissement ne se rouvre pas. ») (établissement cédé) ;
    `refus.societe.pas_active` (« La société n’est pas active. ») (société suspendue).
  - Chaque fois : aucune requête à l'API Sirene (`Http::assertNothingSent()`) ; base inchangée (`etablissements`,
    `sirets_etablissements`, `periodes_activite`, `affectations`, `autorisations_affectations` et `journal_audit`
    comptées avant et après).
  - Réouverture acceptée, ou refusée par le répertoire (A8 avec le bon mot de passe) : une seule requête
    (`Http::assertSentCount(1)`).
- **Variantes d'isolation** :
  - Autre société : P de B : `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse qu'un uuid qui
    n'existe pas ; rien de A n'est lu.
  - Autre établissement : AS : `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse qu'un uuid qui
    n'existe pas.
  - Compte d'un cabinet (L46) et expert-comptable déclaré (L50) : `page.introuvable` (« Page introuvable. »), HTTP
    404, la même réponse qu'un uuid qui n'existe pas, aucune requête.

### `tests/Feature/Tenancy/RouvrirUnEtablissementTest` · `test_etablissement_ouvert_refuse`

- **Lot** : L11
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `periodes_activite.periodes_activite_une_ouverte`
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
- **Geste** : P rouvre A1, ouvert, par `POST /societe/{societe}/etablissements/{etablissement}/reouverture`.
- **Résultat attendu** :
  - `refus.etablissements.pas_ferme` (« Cet établissement n’est pas fermé. ») ; aucune seconde période ouverte.
- **Variantes d'isolation** : sans objet : la réouverture ne lit que l'établissement visé.

### `tests/Feature/Tenancy/RouvrirUnEtablissementTest` · `test_etablissement_cede_ne_se_rouvre_pas`

- **Lot** : L11
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `etablissements.etablissements_cede_ne_se_rouvre_pas`
  - `societe-et-etablissements.md` · Seul le propriétaire cède un établissement (nom de
  - `societe-et-etablissements.md` · Une activité reprise par une autre société s'ouvre
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; A2 fermé pour `cession` (`ferme('cession')`).
- **Geste** : P rouvre A2 par `POST /societe/{societe}/etablissements/{etablissement}/reouverture`.
- **Résultat attendu** :
  - `refus.etablissements.ne_se_rouvre_pas` (« Cet établissement ne se rouvre pas. ») ; A2 reste cédé.
- **Variantes d'isolation** : sans objet : la réouverture ne lit que l'établissement visé.

### `tests/Feature/Tenancy/CederUnEtablissementTest` · `test_seul_le_proprietaire_cede_une_societe_validee`

- **Lot** : L11 ; Attend l'écran de la maquette : le geste de la cession (`etabcede`) reste sur sa transition et se
  rebranche avec son module.
- **Groupe** : aucun.
- **Règles protégées** :
  - `societe-et-etablissements.md` · Seul le propriétaire cède un établissement (nom de
  - `societe-et-etablissements.md` · Une activité reprise par une autre société s'ouvre
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; A2 ouvert, puis fermé temporairement ; une société N non
    validée.
- **Geste** : P cède A2 en retapant son nom et son mot de passe ; AT tente la cession ; P de N tente de céder.
- **Résultat attendu** :
  - P : A2 fermé pour `cession` (ou passé à la cession s'il était fermé), sans réouverture ni contrôle au répertoire ;
    le stock sort au coût moyen, journalisé (dès L17) ; rien d'autre ne bouge.
  - AT : `refus.autorisation` (autorisation `proprietaire`, « Votre compte n’a pas l’autorisation « Propriétaire de la
    société ». »), HTTP 403 ; N non validée : refusé, un établissement s'y ferme pour cessation (message de la
    maquette, Entrée).
- **Variantes d'isolation** :
  - Autre société : P de B vise la fiche d'un établissement de A par son uuid : `page.introuvable` (« Page
    introuvable. »), HTTP 404, la même réponse qu'un uuid qui n'existe pas ; rien de A n'est écrit ni lu.
  - Compte d'un cabinet (L46 ajoute la variante) : CP et CS du cabinet C, lié à A, tentent la cession de A2 sur une
    ligne de A depuis l'espace du cabinet : `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse
    qu'un uuid qui n'existe pas ; aucun compte d'un cabinet n'ouvre l'espace de la société ni un établissement de A.

### `tests/Feature/Tenancy/ChangerLeSiretTest` · `test_changement_de_siret_controle_au_repertoire`

- **Lot** : L11 ; Attend l'écran de la maquette : le geste du changement de SIRET (`etabsiret`) reste sur sa
  transition et se rebranche avec son module.
- **Groupe** : aucun.
- **Règles protégées** :
  - `societe-et-etablissements.md` · Un changement de SIRET (déménagement) se fait par
  - `societe-et-etablissements.md` · Une société et un établissement ne se suppriment
  - `societe-et-etablissements.md` · Chaque nouvel établissement, changement de SIRET ou réouverture
  - `cahier/2` · `etablissements.etablissements_siret_libere_le_figee`
  - `cahier/2` · `sirets_etablissements.sirets_etablissements_un_actuel`
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; le répertoire Sirene répondu par `Http::fake` (« Données du
    module 1 ») avec une nouvelle entrée active de A, même commune que A1, et une d'un autre territoire.
- **Geste** : P change le SIRET de A1 pour la nouvelle entrée ; puis pour l'entrée d'un autre territoire.
- **Résultat attendu** :
  - Même territoire : même établissement et son historique, nouveau SIRET effectif le jour même, l'ancien reste
    réservé (`sirets_etablissements`), contrôle au répertoire daté.
  - Autre territoire : refusé (un nouvel établissement s'impose), A1 inchangé.
- **Variantes d'isolation** :
  - Autre société : P de B vise la fiche d'un établissement de A par son uuid : `page.introuvable` (« Page
    introuvable. »), HTTP 404, la même réponse qu'un uuid qui n'existe pas ; rien de A n'est écrit ni lu.
  - Compte d'un cabinet (L46 ajoute la variante) : CP et CS du cabinet C, lié à A, tentent le changement de SIRET de
    A1 sur une ligne de A depuis l'espace du cabinet : `page.introuvable` (« Page introuvable. »), HTTP 404, la même
    réponse qu'un uuid qui n'existe pas ; aucun compte d'un cabinet n'ouvre l'espace de la société ni un établissement
    de A.

### `tests/Feature/Tenancy/SocieteQuiNEstPlusActiveTest` · `test_rien_ne_se_cree_ni_ne_se_rouvre`

- **Lot** : L11
- **Groupe** : aucun.
- **Règles protégées** :
  - `societe-et-etablissements.md` · Dans une société suspendue, résiliée ou révoquée, fermer
  - `societe-et-etablissements.md` · Société ou établissement suspendu, fermé, résilié ou révoqué
  - `societe-et-etablissements.md` · Une société suspendue ou résiliée met tous ses
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; A suspendue (`suspendue()`), puis résiliée, puis révoquée ;
    A2 fermé temporairement.
- **Geste** : P crée un établissement (`POST /societe/{societe}/etablissements` (espace de la société ; `POST
  /cabinet/etablissements` dans un cabinet)), rouvre A2 (`POST
  /societe/{societe}/etablissements/{etablissement}/reouverture`), modifie A1 (`PATCH
  /societe/{societe}/etablissements/{etablissement}` (espace de la société)), coche une activité (`PUT
  /societe/{societe}/etablissements/{etablissement}/activites`) et « Je vends moi-même ici » (`PUT
  /app/{etablissement}/equipe/je-vends-moi-meme-ici` (« Équipe de l'établissement »)).
- **Résultat attendu** :
  - Chaque fois : `refus.societe.pas_active` (« La société n’est pas active. ») ; base inchangée (`etablissements`,
    `sirets_etablissements`, `periodes_activite`, `affectations`, `autorisations_affectations` et `journal_audit`
    comptées avant et après).
  - Tous les établissements sont en lecture seule (consultation et téléchargements) ; aucune vente ni aucun e-mail aux
    clients.
- **Variantes d'isolation** : sans objet : le statut ne lit que la société de la session.

### `tests/Feature/Tenancy/SocieteQuiNEstPlusActiveTest` · `test_fermer_reste_permis_et_l_equipe_reste_geree`

- **Lot** : L11 ; L12 ajoute l'équipe.
- **Groupe** : aucun.
- **Règles protégées** :
  - `societe-et-etablissements.md` · Dans une société suspendue, résiliée ou révoquée, fermer
  - `societe-et-etablissements.md` · Une société suspendue ou résiliée met tous ses
  - `societe-et-etablissements.md` · Clôtures, statuts, déclarations et preuves d'exonération (preuves d'export
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; A suspendue, puis résiliée, puis révoquée.
- **Geste** : P ferme A1 (`POST /societe/{societe}/etablissements/{etablissement}/fermeture`) ; dans A suspendue puis
  résiliée, P suspend V et coche une case à O.
- **Résultat attendu** :
  - Fermer : permis dans les trois statuts (son statut survit, comme ses clôtures).
  - L'équipe reste gérable et l'espace de la société consultable dans une société suspendue ou résiliée ; les
    clôtures, statuts, déclarations et preuves d'exonération continuent jusqu'au bout.
- **Variantes d'isolation** : sans objet : le statut ne lit que la société de la session.

### `tests/Feature/Tenancy/TerritoireDUnEtablissementTest` · `test_territoire_lu_a_la_commune_entiere`

- **Lot** : L02 ; L11 l'écrit à la création.
- **Groupe** : aucun.
- **Règles protégées** :
  - `societe-et-etablissements.md` · Il se lit au code de la commune
  - `societe-et-etablissements.md` · Territoires :
  - `societe-et-etablissements.md` · Les territoires de la TVA sont la métropole,
  - `territoires-et-ventes-hors-de-france.md` · Territoires
  - `territoires-et-ventes-hors-de-france.md` · Territoires de la TVA (décision du 08/12/2026) :
  - `societe-et-etablissements.md` · Saint-Martin, Saint-Barthélemy et Saint-Pierre-et-Miquelon entrent dans PILIQI (décision
  - `societe-et-etablissements.md` · Le premier contrôle concluant fixe le territoire de
- **Données de départ** :
  - le répertoire Sirene répondu par `Http::fake` (« Données du module 1 ») avec des entrées de commune et code postal
    : 97801/97150, 97701/97133, 97502/97500, 97105/97100 (Guadeloupe), 97209/97200, 97411/97400, 97302/97300,
    97611/97600, 2A004/20000, 69381/69001 ; une entrée sans commune, de code postal 97150.
- **Geste** : `Territoire::lire(commune, codePostal)` pour chaque entrée ; puis P crée un établissement de chaque
  entrée.
- **Résultat attendu** :
  - Saint-Martin, Saint-Barthélemy, Saint-Pierre-et-Miquelon, Guadeloupe, Martinique, La Réunion, Guyane, Mayotte,
    Corse, métropole, dans cet ordre ; la commune se compare en entier, à défaut le code postal entier (sans commune,
    97150 : Saint-Martin), jamais ses trois premiers chiffres ; le territoire écrit vient toujours de la liste du code
    ; il ne change plus ensuite.
  - Les territoires de la TVA (métropole, Corse, Guadeloupe, Martinique, La Réunion) demandent le régime de TVA de la
    société ; les cinq autres non.
- **Variantes d'isolation** : sans objet : le territoire ne lit que l'entrée lue.

### `tests/Feature/Tenancy/TerritoireDUnEtablissementTest` · `test_collectivites_entrent_dans_piliqi_avec_leurs_limites`

- **Lot** : L11
- **Groupe** : aucun.
- **Règles protégées** :
  - `societe-et-etablissements.md` · Saint-Martin, Saint-Barthélemy et Saint-Pierre-et-Miquelon entrent dans PILIQI (décision
  - `societe-et-etablissements.md` · à Saint-Martin, à Saint-Barthélemy et à Saint-Pierre-et-Miquelon :
  - `societe-et-etablissements.md` · Limites connues, dites à l'inscription ou à la
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; le répertoire Sirene répondu par `Http::fake` (« Données du
    module 1 ») avec une entrée de Marigot (97801), de Gustavia (97701), de Saint-Pierre (97502) sous le SIREN de A.
- **Geste** : P crée chaque établissement par `POST /societe/{societe}/etablissements` (espace de la société ; `POST
  /cabinet/etablissements` dans un cabinet).
- **Résultat attendu** :
  - Créés, hors des territoires de la TVA, en euros ; la création dit leurs limites connues (biens livrés droits
    acquittés, services électroniques à un particulier d'un territoire de la TVA, droits de douane et de quai,
    déclarations préparées sans être transmises), par les messages que la maquette ajoute au catalogue (Entrée : leurs
    clés).
- **Variantes d'isolation** : sans objet : les limites ne lisent que l'établissement créé.

### `tests/Feature/Tenancy/ControleAuRepertoireTest` · `test_reverification_qui_change_de_territoire_alerte`

- **Lot** : L11 ; Attend l'écran de la maquette : l'« À faire » de l'espace de la société et la procédure de l'éditeur
  (module du tableau de bord et de l'éditeur).
- **Groupe** : aucun.
- **Règles protégées** :
  - `societe-et-etablissements.md` · Contrôle de chaque établissement :
  - `societe-et-etablissements.md` · Une revérification qui lit un autre territoire pour
  - `societe-et-etablissements.md` · Tant qu'aucun document de l'établissement n'est numéroté, l'éditeur
  - `societe-et-etablissements.md` · Une revérification négative après la validation alerte le
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; le répertoire Sirene répondu par `Http::fake` (« Données du
    module 1 ») : l'entrée de A1 rend un autre territoire, puis est fermée.
- **Geste** : la revérification planifiée relit A1 ; puis P, puis AT, disent « C'est vérifié » ; avant le premier
  document, l'éditeur corrige le territoire par sa procédure.
- **Résultat attendu** :
  - Autre territoire ou entrée fermée après la validation : le propriétaire et l'éditeur sont alertés, rien n'est
    bloqué ; l'écart reste une seule fois dans l'« À faire » de l'espace de la société jusqu'au « C'est vérifié » de P
    ou d'un administrateur qui peut rouvrir A1, inscrit au journal d'audit.
  - Correction de l'éditeur avant tout document numéroté : inscrite au journal des événements de A1 et au journal
    d'audit ; après, refusée (fermeture pour cessation et nouvel établissement).
- **Variantes d'isolation** :
  - Autre établissement : un administrateur dont la portée n'a pas A1 ne voit pas l'écart de A1 et son « C'est vérifié
    » sur A1 rend `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse qu'un uuid qui n'existe pas.
  - Autre société : P de B vise l'écart d'un établissement de A par son uuid : `page.introuvable` (« Page introuvable.
    »), HTTP 404, la même réponse qu'un uuid qui n'existe pas ; rien de A n'est écrit ni lu.

### `tests/Feature/Tenancy/ControleAuRepertoireTest` · `test_code_d_activite_garde_tel_que_le_repertoire_le_donne`

- **Lot** : L09 ; L11 ; L46 pour le cabinet.
- **Groupe** : aucun.
- **Règles protégées** :
  - `societe-et-etablissements.md` · Code d'activité :
  - `societe-et-etablissements.md` · PILIQI lit et garde le code d'activité de
  - `societe-et-etablissements.md` · Il ne bloque que le cabinet d'expertise comptable
  - `outillage.md` · Ses lignes viennent des fichiers publiés par l'INSEE
  - `outillage.md` · Les activités qu'un code propose à un établissement
  - `cahier/2` · `etablissements.etablissements_code_activite_et_nomenclature`
- **Données de départ** :
  - le répertoire Sirene répondu par `Http::fake` (« Données du module 1 ») avec une entrée en NAF rév. 2 (47.25Z),
    une en NAF 2025, une au code absent de la table des codes, et la table des codes d'activité écrite par sa
    migration (fichiers de l'INSEE du dépôt, Entrée : sa table entre à `cahier/2`).
- **Geste** : P crée un établissement de chaque entrée ; lire les activités proposées et les avertissements ; une
  société de type cabinet inscrite avec 47.25Z.
- **Résultat attendu** :
  - Le code et sa nomenclature sont gardés tels que le répertoire les donne ; les activités proposées et les
    avertissements se lisent dans la table, un code de la NAF rév. 2 par ses codes de la NAF 2025 ; un code absent est
    gardé sans activité proposée ni avertissement ; aucune autre requête que la lecture de l'entrée
    (`Http::preventStrayRequests()`).
  - Le code ne bloque que le cabinet (69.20Y ou 69.20Z exigé) ; une activité exonérée de TVA affiche « Déclarez son
    motif dans les paramètres fiscaux. ».
- **Variantes d'isolation** : sans objet : le code ne lit que l'entrée lue.

### `tests/Feature/Tenancy/LimitesConnuesTest` · `test_limites_connues_dites_a_la_creation`

- **Lot** : L11 ; L09 les dit à l'inscription.
- **Groupe** : aucun.
- **Règles protégées** :
  - `societe-et-etablissements.md` · Limites connues, dites à l'inscription ou à la
  - `societe-et-etablissements.md` · feuilles de soins électroniques et tiers payant (santé,
  - `societe-et-etablissements.md` · taximètre : le taxi garde son taximètre et
  - `societe-et-etablissements.md` · tabac, jeux d'argent, presse, timbres et titres de
  - `societe-et-etablissements.md` · fiche individuelle de police des clients étrangers d'un
  - `societe-et-etablissements.md` · octroi de mer en Guyane et à Mayotte
  - `societe-et-etablissements.md` · à Saint-Martin, à Saint-Barthélemy et à Saint-Pierre-et-Miquelon :
  - `societe-et-etablissements.md` · TVA des services achetés à l'étranger par une
  - `societe-et-etablissements.md` · Il ne bloque que le cabinet d'expertise comptable
- **Données de départ** :
  - le répertoire Sirene répondu par `Http::fake` (« Données du module 1 ») avec des entrées de codes 86.21Z
    (médecin), 47.73Z (pharmacie), 49.32Z (taxi), 47.26Z (tabac), 55.10Z (« Hébergement »), une de Cayenne, une de
    Marigot ; une société qui ne fait que des opérations exonérées.
- **Geste** : P crée un établissement de chaque entrée par `POST /societe/{societe}/etablissements` (espace de la
  société ; `POST /cabinet/etablissements` dans un cabinet) ; lire les avertissements de la réponse et de l'étape 1.
- **Résultat attendu** :
  - Chaque création dit ses limites connues d'après son code, ses activités ou son territoire : SESAM-Vitale et tiers
    payant, taximètre, tabac et prix fixés par un tiers, fiche de police des clients étrangers, octroi de mer et
    guichet OSS, limites des collectivités, TVA des services achetés à l'étranger ; aucune ne bloque la création.
  - Les textes, hors l'octroi de mer, entrent au catalogue avec la maquette (Entrée : leurs clés).
- **Variantes d'isolation** : sans objet : les limites ne lisent que l'établissement créé.

### `tests/Feature/Inscription/PremierEtablissementTest` · `test_etablissements_choisis_a_l_inscription`

- **Lot** : L09 ; L46 pour la société invitée par un cabinet.
- **Groupe** : aucun.
- **Règles protégées** :
  - `societe-et-etablissements.md` · Premier établissement :
  - `societe-et-etablissements.md` · Sur la page du lien d'inscription, une fois
  - `societe-et-etablissements.md` · Pour une société invitée par un cabinet d'expertise
  - `societe-et-etablissements.md` · Un commerçant ambulant, un artisan qui travaille chez
  - `societe-et-etablissements.md` · Un établissement en diffusion partielle (adresse exacte cachée
- **Données de départ** :
  - le répertoire Sirene répondu par `Http::fake` (« Données du module 1 ») avec un SIREN à un seul établissement
    actif (le siège), un à trois, dont un en diffusion partielle.
- **Geste** : sur la page du lien d'inscription, le propriétaire coche les établissements qu'il gère ; une société
  invitée par un cabinet voit le choix du cabinet.
- **Résultat attendu** :
  - Le siège seul est coché d'avance ; au moins un ; chacun reçoit un code proposé et les activités de son code, que
    le propriétaire confirme ; la saisie du NIC reste possible, et celui en diffusion partielle se saisit à la main,
    son adresse tapée ; un commerçant ambulant a pour établissement celui du répertoire.
  - Invitée : la personne voit le choix du cabinet sans le changer ; elle peut refuser l'invitation.
- **Variantes d'isolation** :
  - Le répertoire n'est lu que pour le SIREN contrôlé ; un SIREN déjà pris est refusé sans rien dire d'autre
    (`InscrireUneSocieteTest`).

### `tests/Feature/Inscription/InscrireUneSocieteTest` · `test_siren_deja_pris_refuse_sans_rien_dire_d_autre`

- **Lot** : L09
- **Groupe** : aucun.
- **Règles protégées** :
  - `cahier/2` · `societes.societes_siren_unique`
  - `societe-et-etablissements.md` · SIREN : il ne change jamais.
- **Données de départ** :
  - Une société A inscrite au SIREN 001 122 332 ; une société close au SIREN S2 (inscription close) ; une société
    révoquée au SIREN S3.
- **Geste** : un nouveau propriétaire s'inscrit avec le SIREN de A, puis avec S2, puis avec S3.
- **Résultat attendu** :
  - SIREN de A : refusé par le message de l'inscription (module 2, Entrée : sa clé) qui ne dit rien d'autre (ni nom,
    ni ville, ni existence d'un compte) ; S2 et S3 : libres (unicité partielle) ; le SIREN d'une société ne change
    jamais.
- **Variantes d'isolation** :
  - Ce test est lui-même la variante : le refus ne révèle rien de A à un tiers.

### `tests/Feature/Inscription/InscrireUneSocieteConcurrenceTest` · `test_deux_inscriptions_du_meme_siren`

- **Lot** : L09
- **Groupe** : `concurrence`.
- **Règles protégées** :
  - `cahier/2` · `societes.societes_siren_unique`
- **Données de départ** :
  - `DatabaseMigrations` ; aucun SIREN inscrit.
- **Geste** : deux processus inscrivent en même temps le même SIREN.
- **Résultat attendu** :
  - Une seule société ; l'autre reçoit le refus du SIREN déjà pris (SQLSTATE 23505 traduit), sans rien d'autre ;
    aucune erreur technique.
- **Variantes d'isolation** :
  - Deux SIREN différents en même temps : deux sociétés.

### `tests/Feature/Tenancy/SirenFigeTest` · `test_siren_ne_change_jamais`

- **Lot** : L09 ; le déclencheur `societes_siren_fige` arrive au module 2 de la maquette.
- **Groupe** : aucun.
- **Règles protégées** :
  - `societe-et-etablissements.md` · SIREN : il ne change jamais.
- **Données de départ** :
  - Une société A inscrite.
- **Geste** : une requête SQL change `societes.siren` de A ; aucun geste ne l'offre.
- **Résultat attendu** :
  - Refusé par la base (Entrée : le déclencheur `societes_siren_fige`, décision du coordinateur du 08/12/2026, entre à
    `cahier/2` au module 2) ; aucune route ni action n'écrit le SIREN après l'inscription.
- **Variantes d'isolation** : sans objet : le SIREN ne lit que sa société.

### `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_minuit_de_chaque_territoire`

- **Lot** : L02
- **Groupe** : aucun.
- **Règles protégées** :
  - `caisse-et-clotures.md` · Calendrier :
  - `caisse-et-clotures.md` · Le calendrier d'un établissement est celui de son
  - `outillage.md` · Heure des territoires :
  - `outillage.md` · chaque établissement suit l'heure locale de son territoire
  - `CLAUDE.md` · Le calendrier d'un établissement est celui de son
- **Données de départ** :
  - Horloge figée ; les dix territoires : métropole, Corse, Guadeloupe, Martinique, La Réunion, Guyane, Mayotte,
    Saint-Martin, Saint-Barthélemy, Saint-Pierre-et-Miquelon.
- **Geste** : `Calendrier::pour(territoire)->jour(instant)` juste avant et juste après le minuit local de chaque
  territoire ; `minuitDe('2027-06-15')`.
- **Résultat attendu** :
  - Le jour change au minuit local de chaque territoire, jamais au minuit de l'UTC : 2027-06-15T04:00:00Z est le
    minuit du 15 en Martinique (`America/Martinique`), 2027-06-14T20:00:00Z celui de La Réunion (`Indian/Reunion`) ;
    une vente faite à 20 h en Martinique est du jour même.
  - Chaque territoire a son fuseau : `Europe/Paris` (métropole et Corse), `America/Guadeloupe`, `America/Martinique`,
    `Indian/Reunion`, `America/Cayenne`, `Indian/Mayotte`, `America/Marigot`, `America/St_Barthelemy`,
    `America/Miquelon` (dix territoires, quand `cahier/5` L02 n'en écrit encore que cinq).
- **Variantes d'isolation** : sans objet : le calendrier ne lit aucune donnée d'une société.

### `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_saint_pierre_et_miquelon_change_d_heure_aux_dates_de_l_amerique_du_nord`

- **Lot** : L02
- **Groupe** : aucun.
- **Règles protégées** :
  - `outillage.md` · chaque établissement suit l'heure locale de son territoire
  - `outillage.md` · Heure répétée : le journal des événements et
- **Données de départ** :
  - Horloge figée ; les dimanches du changement d'heure de 2027 à Saint-Pierre-et-Miquelon (deuxième dimanche de mars,
    premier dimanche de novembre) et à Paris (derniers dimanches de mars et d'octobre).
- **Geste** : jour, minuit et décalage de n jours à la même heure murale autour de chaque changement d'heure.
- **Résultat attendu** :
  - Saint-Pierre-et-Miquelon change d'heure aux dates de l'Amérique du Nord, seul des territoires d'outre-mer ; jours
    de 23 et de 25 heures justes ; « (heure d'été) » et « (heure d'hiver) » pour 01:00 à 01:59 le premier dimanche de
    novembre à Saint-Pierre, pour 02:00 à 02:59 le dernier dimanche d'octobre à Paris.
- **Variantes d'isolation** : sans objet : le calendrier ne lit aucune donnée d'une société.

### `tests/Unit/Calendrier/CalendrierDesTerritoiresTest` · `test_societe_et_journal_a_l_heure_de_paris`

- **Lot** : L02 ; L05 ajoute le journal d'audit.
- **Groupe** : aucun.
- **Règles protégées** :
  - `outillage.md` · la société, ses courriers et ses e-mails, le
  - `outillage.md` · une page qui montre des heures de plusieurs
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; un geste de A2 (Martinique) à 2027-06-15T01:30:00Z.
- **Geste** : lire l'heure affichée de ce geste dans le journal d'audit, l'e-mail au propriétaire et la page de la
  société qui montre des heures de A1 et de A2.
- **Résultat attendu** :
  - Le journal d'audit, l'e-mail et la société suivent l'heure de Paris (03:30) ; une page qui montre des heures de
    plusieurs calendriers prend Paris pour référence et nomme l'autre heure : « 21:30 (heure de la Martinique) ».
- **Variantes d'isolation** : sans objet : l'heure ne lit que l'établissement de la ligne.

### `tests/Feature/Audit/HeureRepeteeTest` · `test_mention_dans_les_journaux_et_nulle_part_ailleurs`

- **Lot** : L05
- **Groupe** : aucun.
- **Règles protégées** :
  - `outillage.md` · Heure répétée : le journal des événements et
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; deux entrées du journal d'audit de A à 2027-10-31T00:30:00Z
    et 2027-10-31T01:30:00Z.
- **Geste** : le propriétaire ouvre le journal d'audit ; lire aussi la liste des comptes et un e-mail de ces instants.
- **Résultat attendu** :
  - Le journal montre « 02:30 (heure d'été) » puis « 02:30 (heure d'hiver) » ; aucun autre affichage n'ajoute la
    mention.
- **Variantes d'isolation** : sans objet : la mention ne lit que l'entrée affichée.

### `tests/Unit/Calendrier/ContenuSigneTest` · `test_dates_avec_leur_decalage_et_horodatage_utc`

- **Lot** : L02 ; L20 l'emploie pour le registre signé.
- **Groupe** : aucun.
- **Règles protégées** :
  - `outillage.md` · Le contenu signé garde ses dates avec le
- **Données de départ** :
  - Un contenu à signer d'un établissement de Martinique et un de Paris.
- **Geste** : `ContenuSigne::dates(...)` pour une vente de 20 h en Martinique.
- **Résultat attendu** :
  - Les dates gardent le décalage de leur calendrier (« 2027-06-15T20:00:00-04:00 ») et l'horodatage est en UTC ; la
    vérification d'une signature ne dépend pas du fuseau du serveur.
- **Variantes d'isolation** : sans objet : le contenu ne lit que sa ligne.

### `tests/Feature/Audit/JournalDAuditTest` · `test_chaque_geste_du_module_1_inscrit_avant_et_apres`

- **Lot** : L05 ; chaque lot ajoute ses gestes au fournisseur.
- **Groupe** : aucun.
- **Règles protégées** :
  - `emails-audit-fichiers.md` · Journal d'audit : les opérations importantes (factures, paiements,
  - `emails-audit-fichiers.md` · Le journal d'audit inscrit aussi les écritures comptables,
  - `comptes-et-equipe.md` · L'historique garde le nom de chaque personne tel
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
  - Fournisseur de données : chaque geste du module 1 qui écrit (création d'un compte ou d'un administrateur, cases
    cochées, portée, rôle, statut, accès redonné, nomination, création, modification, activités, « Je vends moi-même
    ici », fermeture et réouverture d'un établissement, demande de voir un identifiant) et son action au journal.
- **Geste** : faire chaque geste ; lire la dernière entrée de la chaîne de la société ou de l'établissement.
- **Résultat attendu** :
  - Une entrée par geste, dans la transaction du geste (un geste refusé n'en écrit aucune), avec l'action, l'auteur et
    son nom figé, la cible désignée par son uuid, la valeur avant et après de chaque paramètre ; l'entrée d'un geste
    d'établissement est dans la chaîne de cet établissement, celle d'un geste de la société dans la chaîne de la
    société ; aucune entrée ne porte un identifiant de connexion ni un mot de passe.
  - Seule exception à « avant et après » : `identifiant_affiche` (catégorie `acces`) n'a ni valeur avant ni valeur
    après, l'identifiant ne s'écrivant jamais au journal ; l'entrée nomme l'auteur et le compte visé.
- **Variantes d'isolation** :
  - Autre société : P de B ouvre une entrée de A par son uuid : `page.introuvable` (« Page introuvable. »), HTTP 404,
    la même réponse qu'un uuid qui n'existe pas ; le journal de B ne montre jamais une entrée de A.
  - Autre établissement : le journal n'est lu que par le propriétaire, qui voit toutes les chaînes ; un
    administrateur, un responsable, un vendeur et un observateur ne l'ouvrent pas (`GestesDuProprietaireTest`).

### `tests/Feature/Audit/JournalDAuditTest` · `test_journal_du_cabinet_et_evenements_de_liaison`

- **Lot** : L51 ; L46 ajoute les liens avec un cabinet.
- **Groupe** : aucun.
- **Règles protégées** :
  - `emails-audit-fichiers.md` · Le journal d'audit du cabinet entier se consulte
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; dès L46, le cabinet C lié à A.
- **Geste** : C invite A, A accepte, change le partage, puis met fin au lien ; le propriétaire de C ouvre le journal
  du cabinet entier.
- **Résultat attendu** :
  - Chaque événement de liaison est inscrit au journal de A et à celui de C ; le journal du cabinet entier ne se
    consulte que par son propriétaire.
- **Variantes d'isolation** :
  - Compte d'un cabinet : CS, membre de C, n'ouvre pas le journal du cabinet entier : `refus.autorisation`
    (autorisation `proprietaire`, « Votre compte n’a pas l’autorisation « Propriétaire de la société ». »), HTTP 403.

### `tests/Feature/Audit/JournalDAuditTest` · `test_echanges_des_interfaces_exterieures_dans_un_journal_a_part`

- **Lot** : L09 ; L38, L81 et L82 ajoutent leurs interfaces.
- **Groupe** : aucun.
- **Règles protégées** :
  - `emails-audit-fichiers.md` · Les échanges de chaque interface extérieure (date, contenu
- **Données de départ** :
  - Le répertoire Sirene simulé (L09) qui échoue une fois puis répond.
- **Geste** : contrôler un SIREN au répertoire ; rejouer l'interface après l'échec.
- **Résultat attendu** :
  - Chaque échange (date, contenu envoyé, réponse) est dans le journal des échanges, pas au journal d'audit ; le rejeu
    n'écrit aucun doublon (même clé d'échange).
- **Variantes d'isolation** : sans objet : l'échange ne lit que la société contrôlée.

### `tests/Feature/Audit/JournalDAuditTest` · `test_conservation_par_categorie`

- **Lot** : L05 ; L80 écrit les effacements à l'échéance.
- **Groupe** : aucun.
- **Règles protégées** :
  - `emails-audit-fichiers.md` · Chaque catégorie se conserve selon l'obligation légale qui
  - `caisse-et-clotures.md` · les entrées d'audit de gestion des accès (après
  - `caisse-et-clotures.md` · les vérifications d'une société, ses codes de courrier
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
- **Geste** : lire la catégorie et la date d'expiration de chaque entrée écrite par les gestes du module 1.
- **Résultat attendu** :
  - Chaque entrée porte sa catégorie et l'échéance de son obligation légale (gestion des accès : 5 ans ; vérification
    de la société : 5 ans après la fin de la relation ; opérations : 10 ans) ; aucune donnée personnelle inutile n'y
    est écrite (ni adresse IP ni navigateur, gardés à part dans `traces_audit`).
- **Variantes d'isolation** : sans objet : l'échéance ne lit que l'entrée.

### `tests/Feature/Audit/ChaineDuJournalTest` · `test_empreinte_avec_la_cle_de_production_et_son_identifiant`

- **Lot** : L05 ; L87 éprouve la clé de production.
- **Groupe** : aucun.
- **Règles protégées** :
  - `emails-audit-fichiers.md` · Journal d'audit : les opérations importantes (factures, paiements,
  - `emails-audit-fichiers.md` · Le journal d'audit inscrit aussi les écritures comptables,
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; la clé de la chaîne lue dans la configuration (une clé de
    test au format de production, avec son identifiant), jamais la clé publique « piliqi-demonstration » de la
    maquette.
- **Geste** : inscrire trois gestes dans la chaîne de A1 ; recalculer la chaîne ; modifier une entrée en base
  (déclencheurs coupés dans la transaction du test) ; changer la clé de la configuration.
- **Résultat attendu** :
  - Chaque entrée porte l'empreinte HMAC-SHA-256 de la précédente et de son contenu, calculée avec la clé de
    production, et l'identifiant de cette clé ; la tête de la chaîne termine la chaîne ; la vérification trouve
    l'entrée modifiée et la nomme ; une entrée écrite avec une autre clé est nommée par l'identifiant de sa clé ; en
    production, la clé publique de la démonstration est refusée au démarrage.
- **Variantes d'isolation** :
  - Autre établissement : une entrée de A1 insérée dans la chaîne de A2 est trouvée et nommée par la vérification.
  - Autre société : les chaînes de A et de B sont indépendantes ; une entrée de B ne s'insère jamais dans une chaîne
    de A.

### `tests/Feature/Audit/InscrireAuJournalConcurrenceTest` · `test_deux_inscriptions_dans_la_meme_chaine`

- **Lot** : L05
- **Groupe** : `concurrence`.
- **Règles protégées** :
  - `cahier/2` · `journal_audit.journal_audit_sequence_etablissement`
  - `cahier/2` · `journal_audit.journal_audit_sequence_societe`
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; `DatabaseMigrations`.
- **Geste** : deux processus inscrivent en même temps une entrée dans la chaîne de A1, puis dans celle de la société
  A.
- **Résultat attendu** :
  - Deux entrées, séquences consécutives sans trou ni doublon, chacune chaînée à la précédente ; la tête de la chaîne
    est verrouillée pendant l'inscription ; aucune erreur technique.
- **Variantes d'isolation** :
  - Deux chaînes différentes (A1 et A2, A et B) en même temps : aucune attente de l'une sur l'autre.

### `tests/Feature/CaisseSecurisee/RegistreSigneTest` · `test_signature_du_registre_avec_la_cle_de_production`

- **Lot** : L20 ; L87 éprouve la clé de production.
- **Groupe** : aucun.
- **Règles protégées** :
  - `outillage.md` · Le contenu signé garde ses dates avec le
- **Données de départ** :
  - Un établissement A1 ; la clé de signature lue dans la configuration (clé de test au format de production, avec son
    identifiant).
- **Geste** : écrire trois événements au registre signé de A1 ; vérifier ; changer un octet d'un événement.
- **Résultat attendu** :
  - Chaque événement est signé avec la clé de production et porte son identifiant ; ses dates gardent le décalage de
    leur calendrier, son horodatage est en UTC ; la vérification trouve l'événement changé ; la clé de la
    démonstration est refusée en production.
- **Variantes d'isolation** :
  - Autre établissement : un événement de A1 copié dans le registre de A2 est trouvé par la vérification.

### `tests/Feature/Tenancy/EffacementDesJetonsTest` · `test_jeton_efface_au_trentieme_jour_pas_au_vingt_neuvieme`

- **Lot** : L08
- **Groupe** : aucun.
- **Règles protégées** :
  - `caisse-et-clotures.md` · les jetons des demandes répétées (après 30 jours)
  - `CLAUDE.md` · Le calendrier d'un établissement est celui de son
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; un jeton de `compte.creer` de A traité le 2027-12-03 à
    09:00, heure de Paris.
- **Geste** : la tâche planifiée des effacements passe le 2027-12-31 à 23:59, puis le 2028-01-02 à 09:01.
- **Résultat attendu** :
  - Au 29e jour : le jeton reste, une demande répétée rend encore le résultat enregistré ; au 30e : il est effacé ;
    aucun autre effacement (ni compte, ni entrée du journal) ; la tâche n'efface que les jetons de plus de 30 jours,
    la liste des effacements étant fermée (`EffacementsTest`).
- **Variantes d'isolation** :
  - Autre société : un jeton de B du même jour suit la même règle ; la tâche filtre par société et ne lit que la date
    et l'identifiant.

### `tests/Feature/Audit/EffacementDesTracesTest` · `test_trace_effacee_au_bout_d_un_an_jour_pour_jour`

- **Lot** : L05
- **Groupe** : aucun.
- **Règles protégées** :
  - `caisse-et-clotures.md` · les traces techniques (adresse IP et navigateur, après
  - `emails-audit-fichiers.md` · Chaque catégorie se conserve selon l'obligation légale qui
  - `cahier/2` · `traces_audit.traces_audit_effacement_apres_expiration_delete`
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; une connexion de V le 2027-12-03 avec sa trace (adresse IP,
    navigateur).
- **Geste** : la tâche des effacements passe le 2028-12-02, puis le 2028-12-03 ; puis un `DELETE` de la trace avant la
  date.
- **Résultat attendu** :
  - Le 2028-12-02 la trace reste ; le 2028-12-03 elle est effacée, l'entrée du journal reste ; le `DELETE` avant la
    date est refusé par la base (`traces_audit_effacement_apres_expiration_delete`).
- **Variantes d'isolation** :
  - Autre société : la tâche ne lit que l'échéance et la société de chaque trace.

### `tests/Feature/Audit/EffacementDesEntreesTest` · `test_effacement_a_l_expiration_pas_une_milliseconde_avant`

- **Lot** : L05 ; L80 écrit la procédure planifiée.
- **Groupe** : aucun.
- **Règles protégées** :
  - `caisse-et-clotures.md` · les entrées d'audit de gestion des accès (après
  - `caisse-et-clotures.md` · les vérifications d'une société, ses codes de courrier
  - `emails-audit-fichiers.md` · Chaque catégorie se conserve selon l'obligation légale qui
  - `cahier/2` · `journal_audit.journal_audit_effacement_apres_expiration_delete`
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; une entrée de gestion des accès de A dont l'échéance est
    2032-12-03T08:00:00Z.
- **Geste** : effacer l'entrée à 2032-12-03T07:59:59.999Z, puis à 2032-12-03T08:00:00Z.
- **Résultat attendu** :
  - Une milliseconde avant : refusé par la base (`journal_audit_effacement_apres_expiration_delete`, SQLSTATE P0001) ;
    à l'échéance : effacée, la chaîne restant vérifiable par sa tête ; les entrées de la vérification d'une société
    s'effacent 5 ans après la fin de la relation.
- **Variantes d'isolation** :
  - Autre société : la procédure ne lit que l'échéance et la société de chaque entrée.

### `tests/Feature/Emails/EnvoiDesEmailsTest` · `test_plafonds_par_membre_et_par_etablissement`

- **Lot** : L08 ; L27 ajoute la relance par jour et par facture.
- **Groupe** : aucun.
- **Règles protégées** :
  - `emails-audit-fichiers.md` · E-mails : au plus 60 e-mails par heure
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; la file d'attente des e-mails en mode synchrone de test ;
    horloge figée.
- **Geste** : V demande 61 e-mails dans l'heure ; puis les comptes de A1 en demandent 201.
- **Résultat attendu** :
  - Le 60e e-mail de V part, le 61e attend l'heure suivante ; le 200e de A1 part, le 201e attend ; rien n'est perdu ;
    dès L27, une seule relance par jour et par facture.
- **Variantes d'isolation** :
  - Autre établissement : les e-mails de A2 ne comptent pas dans le plafond de A1 ; autre société : ni ceux de B.

### `tests/Feature/Emails/EnvoiDesEmailsTest` · `test_relances_dans_l_ordre_et_aux_professionnels`

- **Lot** : L27
- **Groupe** : aucun.
- **Règles protégées** :
  - `emails-audit-fichiers.md` · Les relances partent dans l'ordre, chacune pas avant
  - `emails-audit-fichiers.md` · Les relances automatiques ne partent qu'aux clients professionnels,
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; une facture échue d'un client professionnel et une d'un
    particulier de A1.
- **Geste** : la tâche des relances passe chaque jour.
- **Résultat attendu** :
  - Les relances partent dans l'ordre, chacune pas avant son délai, avec l'écart entre deux ; le particulier n'en
    reçoit que si A1 coche « Relancer aussi les particuliers », et jamais une mention des pénalités ni de l'indemnité
    de 40 €.
- **Variantes d'isolation** :
  - Autre établissement : les relances de A1 suivent les seuls délais de A1, jamais ceux de A2.

### `tests/Feature/Emails/EnvoiDesEmailsTest` · `test_alertes_de_stock_aux_comptes_autorises`

- **Lot** : L17 ; L08 a écrit l'envoi.
- **Groupe** : aucun.
- **Règles protégées** :
  - `emails-audit-fichiers.md` · Les alertes de stock bas ou négatif vont
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; un produit de A1 sous son seuil ; le cabinet C lié à A (dès
    L46).
- **Geste** : le stock de A1 passe sous le seuil.
- **Résultat attendu** :
  - L'alerte va à P, aux responsables de A1 et à tout compte qui a accès à A1 et la case de gestion du stock
    (administrateurs, vendeurs, observateurs) ; jamais à un compte d'un cabinet.
- **Variantes d'isolation** :
  - Autre établissement : R2 et V2, de A2, ne reçoivent pas l'alerte de A1.
  - Compte d'un cabinet (L46 ajoute la variante) : CP et CS du cabinet C, lié à A, tentent la lecture de l'alerte sur
    une ligne de A depuis l'espace du cabinet : `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse
    qu'un uuid qui n'existe pas ; aucun compte d'un cabinet n'ouvre l'espace de la société ni un établissement de A.

### `tests/Feature/Emails/EnvoiDesEmailsTest` · `test_nouvel_essai_aux_trois_delais_puis_cause_en_clair`

- **Lot** : L08
- **Groupe** : aucun.
- **Règles protégées** :
  - `emails-audit-fichiers.md` · Un envoi d'e-mail raté repart aussitôt, puis 30
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; un serveur d'envoi de test qui refuse trois fois.
- **Geste** : P demande un e-mail.
- **Résultat attendu** :
  - Essai aussitôt, puis 30 secondes et 2 minutes plus tard ; après le dernier, l'abandon est inscrit, sa cause dite
    en clair (en français) et P prévenu.
- **Variantes d'isolation** : sans objet : l'envoi ne lit que sa demande.

### `tests/Feature/Emails/EnvoiDesEmailsTest` · `test_plafonds_du_cabinet`

- **Lot** : L47
- **Groupe** : aucun.
- **Règles protégées** :
  - `emails-audit-fichiers.md` · Les e-mails du cabinet suivent les mêmes plafonds
- **Données de départ** :
  - Le cabinet C et ses comptes (dès L46).
- **Geste** : CS demande 61 e-mails dans l'heure ; les comptes de C en demandent 201 ; une question reçoit deux
  relances le même jour.
- **Résultat attendu** :
  - Le 61e de CS attend ; le 201e de C attend ; une seule relance par jour et par question.
- **Variantes d'isolation** :
  - Les e-mails d'un cabinet ne comptent jamais dans les plafonds de ses clients.

### `tests/Feature/Emails/EnvoiDesEmailsTest` · `test_e_mail_demande_ne_part_que_si_le_droit_reste`

- **Lot** : L08 ; L27 ajoute l'envoi d'un document.
- **Groupe** : aucun.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Un e-mail demandé par une personne ne part
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; un e-mail demandé par V, en attente dans la file.
- **Geste** : P suspend V avant l'envoi ; puis décoche à V le droit d'envoyer ; puis V est retiré.
- **Résultat attendu** :
  - Chaque fois l'e-mail ne part pas et P en est prévenu ; un e-mail dont l'auteur a encore accès et le droit part.
- **Variantes d'isolation** :
  - Autre établissement : la personne de V reçoit un nouveau compte dans A2 et son compte de A1 est retiré : l'e-mail
    demandé par le compte de A1 ne part pas.

### `tests/Feature/Emails/EnvoiDesEmailsTest` · `test_domaines_reserves_refuses_en_production`

- **Lot** : L08
- **Groupe** : aucun.
- **Règles protégées** :
  - `outillage.md` · Domaines réservés : en production, le site réel
- **Données de départ** :
  - L'environnement de production simulé ; adresses sur `example.com`, `exemple.example`, `a.test`, `b.invalid`,
    `c.localhost`.
- **Geste** : demander un e-mail vers chaque adresse ; puis en développement.
- **Résultat attendu** :
  - En production : refusé avant l'envoi, la cause dite en clair ; en développement et en test : permis (vers le faux
    serveur).
- **Variantes d'isolation** : sans objet : le domaine ne lit que l'adresse.

### `tests/Feature/Fichiers/FichiersRecusTest` · `test_type_lu_dans_le_contenu_et_nom_reecrit`

- **Lot** : L08 ; L16, L34, L42, L52, L79 et L81 l'emploient.
- **Groupe** : aucun.
- **Règles protégées** :
  - `emails-audit-fichiers.md` · Fichiers reçus : toute pièce reçue, d'où qu'elle
  - `emails-audit-fichiers.md` · Type lu dans son contenu (PDF, JPEG ou
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; des fichiers de test : un PDF nommé `facture.jpg`, un JPEG
    nommé `photo.pdf`, un PNG, un exécutable nommé `scan.pdf`, un nom avec un caractère invisible (U+200B).
- **Geste** : déposer chaque fichier par le service `FichiersRecus` (l'entrée de chaque pièce reçue).
- **Résultat attendu** :
  - Le type se lit dans le contenu ; le nom est réécrit avec l'extension de ce type, sans caractère invisible ;
    l'exécutable est refusé par un message clair ; rien n'est gardé d'un fichier refusé.
- **Variantes d'isolation** :
  - Autre société : P de B vise un fichier de A par son uuid : `page.introuvable` (« Page introuvable. »), HTTP 404,
    la même réponse qu'un uuid qui n'existe pas ; rien de A n'est écrit ni lu. Un fichier de A ne se lit ni ne se
    télécharge depuis B.

### `tests/Feature/Fichiers/FichiersRecusTest` · `test_heic_converti_en_jpeg`

- **Lot** : L08 ; la bibliothèque libre de conversion s'ajoute selon la règle des paquets (`outillage.md`, S60 au
  `cahier/5`) ; le test ne dépend pas de celle qui sera prise.
- **Groupe** : aucun.
- **Règles protégées** :
  - `emails-audit-fichiers.md` · Un HEIC (photo d'iPhone) s'accepte et se convertit
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; une photo HEIC d'iPhone.
- **Geste** : déposer la photo.
- **Résultat attendu** :
  - Acceptée et convertie en JPEG à la réception, sur le serveur comme sur le poste Windows ; l'original HEIC est
    gardé octet pour octet.
- **Variantes d'isolation** : sans objet : la conversion ne lit que le fichier.

### `tests/Feature/Fichiers/FichiersRecusTest` · `test_pdf_actif_refuse_avec_un_message`

- **Lot** : L08
- **Groupe** : aucun.
- **Règles protégées** :
  - `emails-audit-fichiers.md` · Un PDF qui contient du JavaScript, un lancement
- **Données de départ** :
  - Des PDF de test : avec JavaScript, avec un lancement de programme, avec une action automatique, avec un formulaire
    qui s'envoie, avec un contenu multimédia, avec un fichier joint autre que le XML d'une Factur-X, tronqué ; une
    Factur-X valide.
- **Geste** : déposer chaque PDF (lu en entier par `qpdf`).
- **Résultat attendu** :
  - Chaque PDF actif ou illisible : refusé, avec un message qui dit comment obtenir une copie propre ; la Factur-X :
    acceptée.
- **Variantes d'isolation** : sans objet : le contrôle ne lit que le fichier.

### `tests/Feature/Fichiers/FichiersRecusTest` · `test_original_garde_octet_pour_octet_avec_son_empreinte`

- **Lot** : L08
- **Groupe** : aucun.
- **Règles protégées** :
  - `emails-audit-fichiers.md` · Le fichier reçu se garde tel quel, octet
  - `emails-audit-fichiers.md` · Le propriétaire peut le télécharger.
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; un PDF déposé dans A1.
- **Geste** : lire le fichier gardé ; tenter de le remplacer ; P puis V le téléchargent.
- **Résultat attendu** :
  - Le fichier est identique octet pour octet, avec son empreinte SHA-256 et l'instant de réception (UTC), gardé 10
    ans ; il ne change jamais ; ses métadonnées se gardent sans s'afficher ; P le télécharge.
- **Variantes d'isolation** :
  - Autre établissement : R, sur le fichier de A2 : `page.introuvable` (« Page introuvable. »), HTTP 404, la même
    réponse qu'un uuid qui n'existe pas, avant tout contrôle d'autorisation ; rien ne dit que la ligne existe.

### `tests/Feature/Fichiers/FichiersRecusTest` · `test_photo_nettoyee_de_ses_metadonnees`

- **Lot** : L08
- **Groupe** : aucun.
- **Règles protégées** :
  - `emails-audit-fichiers.md` · Une photo est décodée et réenregistrée sans ses
- **Données de départ** :
  - Une photo JPEG avec une position GPS et un appareil dans ses métadonnées.
- **Geste** : déposer la photo ; lire la copie nettoyée.
- **Résultat attendu** :
  - La copie nettoyée est décodée et réenregistrée sans aucune métadonnée (GPS compris) et sert à l'affichage et au
    téléchargement de tous les jours ; l'original reste gardé.
- **Variantes d'isolation** : sans objet : le nettoyage ne lit que le fichier.

### `tests/Feature/Fichiers/FichiersRecusTest` · `test_photo_de_facture_rangee_dans_un_pdf`

- **Lot** : L16 ; L34 pour les notes de frais.
- **Groupe** : aucun.
- **Règles protégées** :
  - `emails-audit-fichiers.md` · Une photo de facture papier est aussi rangée
- **Données de départ** :
  - Une photo de facture papier.
- **Geste** : déposer la photo comme facture d'achat.
- **Résultat attendu** :
  - Un PDF la contient sans traitement de l'image, compressé sans perte seulement si nécessaire, avec son empreinte et
    son horodatage ; l'aide rappelle les conditions (copie complète, lisible, aux couleurs fidèles) avant de jeter le
    papier.
- **Variantes d'isolation** : sans objet : le PDF ne lit que la photo.

### `tests/Feature/Fichiers/FichiersRecusTest` · `test_antivirus_au_depot_et_au_telechargement`

- **Lot** : L08
- **Groupe** : aucun.
- **Règles protégées** :
  - `emails-audit-fichiers.md` · Chaque fichier passe un antivirus (ClamAV sur le
- **Données de départ** :
  - L'antivirus factice de test : le fichier EICAR, un fichier sain ; un antivirus injoignable.
- **Geste** : déposer puis télécharger chaque fichier ; en production simulée, l'antivirus injoignable.
- **Résultat attendu** :
  - EICAR refusé au dépôt ; un fichier marqué infecté après coup refusé au téléchargement ; antivirus injoignable en
    production : dépôt refusé.
- **Variantes d'isolation** : sans objet : l'antivirus ne lit que le fichier.

### `tests/Feature/Fichiers/FichiersRecusTest` · `test_piece_toujours_en_piece_jointe_sauf_la_copie_nettoyee`

- **Lot** : L08
- **Groupe** : aucun.
- **Règles protégées** :
  - `emails-audit-fichiers.md` · Une pièce reçue se télécharge toujours en pièce
- **Données de départ** :
  - Un PDF et une photo déposés.
- **Geste** : télécharger le PDF et la photo ; ouvrir la copie nettoyée dans l'écran de lecture des pièces.
- **Résultat attendu** :
  - Le PDF et l'original de la photo : `Content-Disposition: attachment` ; la copie nettoyée : affichable, servie avec
    un type fixe et `X-Content-Type-Options: nosniff`.
- **Variantes d'isolation** : sans objet : l'en-tête ne lit que la pièce.

### `tests/Feature/Fichiers/FichiersRecusTest` · `test_chaque_refus_au_journal_d_audit`

- **Lot** : L08
- **Groupe** : aucun.
- **Règles protégées** :
  - `emails-audit-fichiers.md` · Chaque refus s'inscrit au journal d'audit.
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
- **Geste** : V dépose un exécutable, un PDF avec JavaScript, le fichier EICAR.
- **Résultat attendu** :
  - Chaque refus s'inscrit au journal d'audit de A1 (motif, nom réécrit, empreinte), sans le contenu du fichier.
- **Variantes d'isolation** : sans objet : l'entrée ne lit que le dépôt.

### `tests/Feature/Notifications/NotificationsTest` · `test_destinataires_des_notifications_de_la_societe`

- **Lot** : L08 ; L12 ajoute les notifications des comptes.
- **Groupe** : aucun.
- **Règles protégées** :
  - `isolation-et-lectures.md` · Société :
  - `isolation-et-lectures.md` · les destinataires des notifications ;
  - `isolation-et-lectures.md` · Une référence vers une ligne qu'un compte ne
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier).
- **Geste** : AS crée R3 responsable de A1 ; AS nomme V responsable ; V se connecte pour la première fois ; AS redonne
  l'accès à O ; AT demande à voir l'identifiant de V2, dont le mot de passe est encore l'identifiant.
- **Résultat attendu** :
  - Chaque notification va au propriétaire seul (« Le propriétaire est prévenu »), avec le nom de l'auteur, le nom
    visé et l'établissement ; la liste des destinataires ne sort jamais un compte que le lecteur ne voit pas ; les
    messages sont ceux du catalogue (`notification.compte_cree_par_un_administrateur` (« AS a créé le compte de R3
    dans l’établissement Morel Lyon. ») ; `notification.identifiant_affiche` (« AT a affiché l’identifiant de V2, dont
    le mot de passe est encore l’identifiant. »), qui ne porte jamais l'identifiant).
- **Variantes d'isolation** :
  - Autre société : la cloche de P de B ne montre aucune notification de A ; P de B vise une notification de A par son
    uuid : `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse qu'un uuid qui n'existe pas ; rien de
    A n'est écrit ni lu.

### `tests/Feature/Notifications/NotificationsTest` · `test_notification_lue_par_son_seul_destinataire`

- **Lot** : L08
- **Groupe** : aucun.
- **Règles protégées** :
  - `ecrans.md` · la carte n'écrit rien sur la notification, que
  - `isolation-et-lectures.md` · Une référence vers une ligne qu'un compte ne
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; une notification non lue de P.
- **Geste** : P la marque lue (`PATCH /notifications/{notification}`) ; AT, puis P de B, appellent la même route ; P
  la marque lue une seconde fois.
- **Résultat attendu** :
  - P : lue (`read_at`) ; la seconde fois rien ne change ; AT et P de B : `page.introuvable` (« Page introuvable. »),
    HTTP 404, la même réponse qu'un uuid qui n'existe pas, rien n'est écrit.
- **Variantes d'isolation** :
  - Autre compte : AT, puis O, marquent lue la notification de P par son uuid : `page.introuvable` (« Page
    introuvable. »), HTTP 404, la même réponse qu'un uuid qui n'existe pas ; elle reste non lue pour P.
  - Autre société : P de B, même geste : `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse qu'un
    uuid qui n'existe pas ; rien de A n'est écrit.

### `tests/Feature/Tenancy/GestesAJetonAuJournalTest` · `test_depot_visa_remboursement_prorata_et_ca3_au_journal`

- **Lot** : L08 ; L24, L33 et L35 ajoutent chacun ses gestes.
- **Groupe** : aucun.
- **Règles protégées** :
  - `paiements-et-avoirs.md` · Chaque geste porte le jeton du dépôt gardé
  - `paiements-et-avoirs.md` · Le visa et le remboursement de la détaxe,
  - `territoires-et-ventes-hors-de-france.md` · Le visa et le remboursement au voyageur portent
  - `paiements-et-avoirs.md` · Demandes répétées : chaque émission, vente à la
  - `CLAUDE.md` · Chaque émission, vente à la caisse, émission de
- **Données de départ** :
  - Fournisseur de données : dépôt de garantie reçu, rendu, gardé (reçu d'indemnité compris) (L33), visa et
    remboursement d'un bordereau de détaxe (L24), prorata prévisionnel et CA3 notée (L35).
- **Geste** : faire chaque geste avec son jeton, puis le répéter avec le même jeton.
- **Résultat attendu** :
  - Chaque geste porte son jeton propre (le visa et le remboursement chacun le leur) et s'inscrit au journal d'audit ;
    la demande répétée rend le résultat enregistré, sans seconde entrée au journal.
- **Variantes d'isolation** :
  - Autre société : le même jeton dans B est libre (`DemandesRepeteesTest`).

### `tests/Feature/Facturation/NumerotationConcurrenceTest` · `test_deux_documents_en_meme_temps_prennent_deux_numeros`

- **Lot** : L21
- **Groupe** : `concurrence`.
- **Règles protégées** :
  - `cahier/2` · `sequences_documents.sequences_documents_unique`
  - `caisse-et-clotures.md` · Le calendrier d'un établissement est celui de son
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; `DatabaseMigrations` ; A1 sans facture en 2027.
- **Geste** : deux processus émettent en même temps une facture de A1.
- **Résultat attendu** :
  - Deux numéros consécutifs, `FAC-LYO-2027-000001` et `FAC-LYO-2027-000002`, sans trou ni doublon ; la ligne de
    `sequences_documents` est verrouillée ; l'année est celle du calendrier de A1.
- **Variantes d'isolation** :
  - Deux processus, l'un dans A1, l'autre dans A2 : chacun prend son premier numéro, sans attendre l'autre.

### `tests/Feature/Tenancy/SchemaDesClesTest` · `test_aucune_cle_simple_entre_tables_d_une_societe_hors_des_exceptions_declarees`

- **Lot** : L03 ; chaque lot qui crée une table l'éprouve.
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · Clés : en base, toute référence d'une table
  - `isolation-et-lectures.md` · Les données propres à une société utilisent `BelongsToSociete`
  - `isolation-et-lectures.md` · Chaque société est strictement isolée des autres, et
- **Données de départ** :
  - La base migrée (schéma réel de PostgreSQL) ; la liste des 14 clés simples vers `users` déclarées dans `cahier/2`,
    lue d'un seul endroit, `App\Domain\Tenancy\ReglesDIsolation` (décision du coordinateur du 08/12/2026), par
    l'application, par le SQL de nuit et par ce contrôle.
- **Geste** : lire `pg_constraint` : chaque clé étrangère, ses colonnes et sa table cible.
- **Résultat attendu** :
  - Toute clé vers une table d'une société contient `societe_id`, toute clé entre tables d'un établissement contient
    `etablissement_id` ; les seules clés simples sont celles de la liste, chacune avec sa raison et le déclencheur qui
    refuse un compte d'une autre société ; une clé simple absente de la liste, ou une clé de la liste absente du
    schéma, fait échouer le test en la nommant.
- **Variantes d'isolation** : sans objet : le test lit le schéma, pas les données.

### `tests/Feature/Tenancy/VerifierIsolationTest` · `test_compte_d_une_autre_societe_dans_une_cle_simple_declaree_trouve`

- **Lot** : L03
- **Groupe** : aucun.
- **Règles protégées** :
  - `CLAUDE.md` · Clés : en base, toute référence d'une table
  - `CLAUDE.md` · Chaque société est strictement isolée des autres, et
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; pour chaque clé simple de la liste (la liste des 14 clés
    simples vers `users` déclarées dans `cahier/2`, lue d'un seul endroit, `App\Domain\Tenancy\ReglesDIsolation`
    (décision du coordinateur du 08/12/2026), par l'application, par le SQL de nuit et par ce contrôle), une ligne de
    A qui cite un compte de B, insérée avec le déclencheur de garde coupé dans la transaction du test.
- **Geste** : lancer `php artisan app:verifier-isolation`.
- **Résultat attendu** :
  - Chaque ligne plantée est trouvée par Laravel et par SQL, nommée par sa table, sa colonne et son uuid ; la commande
    échoue et l'e-mail à l'éditeur ne contient aucune donnée d'une société ; sans défaut, elle passe.
- **Variantes d'isolation** :
  - Ce test est lui-même la variante : un compte d'une autre société dans chaque clé simple.

### `tests/Feature/Tenancy/IsolationDeLaSocieteTest` · `test_donnees_de_la_societe_sous_societe_scope`

- **Lot** : L03 ; L05, L07, L09, L12 et L35 ajoutent leurs modèles.
- **Groupe** : aucun.
- **Règles protégées** :
  - `isolation-et-lectures.md` · Les données propres à une société utilisent `BelongsToSociete`
  - `isolation-et-lectures.md` · journal d'audit, vérifications, identifiants de connexion ;
  - `isolation-et-lectures.md` · ses déclarations du crédit de TVA, ses transmissions
  - `isolation-et-lectures.md` · Chaque société est strictement isolée des autres, et
- **Données de départ** :
  - `JeuDIsolation` du module 1 (en tête de ce fichier) ; dans A et dans B : des entrées du journal d'audit, une
    vérification, des identifiants, une transmission de la propriété (dès L12), une déclaration du crédit de TVA (dès
    L35).
- **Geste** : le contexte actif sur A, lire chaque modèle par Eloquent ; puis sans contexte.
- **Résultat attendu** :
  - Chaque modèle porte `BelongsToSociete` et `SocieteScope` : seules les lignes de A sortent ; sans contexte, aucune
    ; une écriture qui désigne une ligne de B ne la trouve pas.
- **Variantes d'isolation** :
  - Ce test est lui-même la variante : les lignes de B ne sortent jamais pour A.

### `tests/Feature/Socle/TablesDuModule1Test` · `test_tables_du_module_1_egales_au_cahier`

- **Lot** : L03 ; L04, L05, L07 et L08 ajoutent leurs tables.
- **Groupe** : aucun.
- **Règles protégées** :
  - `demonstration.md` · Ses tables sont celles de la base de
- **Données de départ** :
  - La base migrée ; `tests/Fixtures/maquette/schema-du-cahier.json` (copie du schéma de `cahier/2` que la maquette
    compare aussi).
- **Geste** : comparer chaque table du module 1 (`societes`, `etablissements`, `users`, `identifiants`,
  `affectations`, `autorisations_affectations`, `autorisations_societe`, `journal_audit`, `traces_audit`,
  `notifications`, `actions_traitees_de_la_societe`, …) au schéma du cahier.
- **Résultat attendu** :
  - Mêmes noms, mêmes colonnes et types, montants en centimes entiers, mêmes règles ; le moindre écart échoue en le
    nommant.
- **Variantes d'isolation** : sans objet : le test lit le schéma.

### `tests/Unit/CasDeReference/FichierDesCasTest` · `test_module_1_sans_calcul_d_argent`

- **Lot** : L01
- **Groupe** : aucun.
- **Règles protégées** :
  - `demonstration.md` · Ses calculs écrivent les cas de référence que
- **Données de départ** :
  - `tests/Fixtures/maquette/cas-de-reference.json`, copié de la maquette.
- **Geste** : lire les familles du fichier et les gestes du module 1.
- **Résultat attendu** :
  - Le module 1 n'écrit aucun cas (aucun montant calculé) ; les familles des modules suivants se rejouent au centime
    près par leurs tests (`tests-generaux.md`, « Cas de référence »).
- **Variantes d'isolation** : sans objet : le fichier n'a pas de société.

## Écrans et gestes en navigateur

### `tests/Browser/Coquille/PanneauDUnAutreEtablissementTest` · `test_panneau_hors_de_la_portee_page_introuvable_sans_rien_de_lui`

- **Lot** : L06 ; L11 et L12 ajoutent leurs pages.
- **Groupe** : navigateurs.
- **Règles protégées** :
  - `CLAUDE.md` · Aucun écran ni aucun message du panneau d'un
  - `ecrans.md` · Un écran de l'espace courant que le compte
  - `isolation-et-lectures.md` · Chaque société est strictement isolée des autres, et
  - `isolation-et-lectures.md` · Une référence vers une ligne qu'un compte ne
- **Données de départ** :
  - `JeuDesEcransDuModule1` (en tête de ce fichier).
- **Geste** : M. Joseph (responsable de `LYO`) ouvre l'adresse de « Équipe de l'établissement » de `FDF` ; L. Ferrand
  (administrateur de `FDF` seul) ouvre le tableau de bord, puis l'équipe de `LYO` ; chacun par l'uuid, par l'adresse
  d'un écran, puis par un lien gardé dans l'historique du navigateur.
- **Résultat attendu** :
  - Chaque fois la page dit « Page introuvable. » (`page.introuvable` (« Page introuvable. »)) ; la barre latérale est
    celle de l'espace courant du compte (son seul établissement, ou l'espace de la société), jamais celle de
    l'établissement demandé : ni « Fort-de-France », ni « FDF », ni « Martinique » pour M. Joseph, ni « Lyon », ni «
    LYO », ni « Les Halles » pour L. Ferrand, ni son menu ; la réponse HTML ne les contient pas non plus.
  - La même page qu'un uuid qui n'existe pas (comparée octet pour octet hors du jeton de la page).
- **Variantes d'isolation** :
  - Autre société : S. Haddad (Mobile Express) ouvre l'adresse de cette page de Maison Ferrand, avec son uuid :
    `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse qu'un uuid qui n'existe pas ; ni nom, ni
    code, ni territoire, ni menu de Maison Ferrand dans la barre latérale ni dans la page.
  - Autre établissement : ce test est lui-même la variante.

### `tests/Browser/Coquille/PanneauDUnAutreEtablissementTest` · `test_homonyme_n_herite_ni_de_la_route_ni_de_la_portee`

- **Lot** : L06 ; L12 crée l'homonyme.
- **Groupe** : navigateurs.
- **Règles protégées** :
  - `CLAUDE.md` · Aucun écran ni aucun message du panneau d'un
  - `comptes-et-equipe.md` · Comptes et équipe : un compte appartient pour
  - `comptes-et-equipe.md` · Une personne qui travaille dans plusieurs établissements de
- **Données de départ** :
  - `JeuDesEcransDuModule1` (en tête de ce fichier) ; C. Ferrand crée à `FDF` un vendeur nommé « M. Joseph », comme le
    responsable de `LYO`.
- **Geste** : le nouveau « M. Joseph » se connecte avec son identifiant, puis ouvre la dernière adresse de l'autre M.
  Joseph.
- **Résultat attendu** :
  - Il arrive dans le panneau de `FDF` ; aucun écran ne montre « Lyon », « LYO » ni le menu d'un responsable ; la
    session ne se rattache qu'à son compte (son uuid), jamais à un nom ; l'adresse de l'autre : `page.introuvable` («
    Page introuvable. »), HTTP 404, la même réponse qu'un uuid qui n'existe pas ; aucune lecture ne choisit un compte
    par son nom.
- **Variantes d'isolation** :
  - Autre société : un compte de Mobile Express du même nom n'hérite de rien de Maison Ferrand.

### `tests/Browser/Coquille/PagesDuModule1Test` · `test_ecran_non_ouvert_de_l_espace_courant`

- **Lot** : L06 ; L05 ajoute le journal d'audit.
- **Groupe** : navigateurs.
- **Règles protégées** :
  - `ecrans.md` · Un écran de l'espace courant que le compte
  - `ecrans.md` · Le menu de l'espace de la société ne
  - `comptes-et-equipe.md` · Gestes réservés au propriétaire : connecter la plateforme
- **Données de départ** :
  - `JeuDesEcransDuModule1` (en tête de ce fichier).
- **Geste** : L. Ferrand ouvre l'adresse du « Journal d'audit » de Maison Ferrand ; puis celle de « Administrateurs »
  ; L. Fontaine, `societe.etablissements.gerer` retirée, ouvre l'adresse de « Créer un établissement » ; M. Joseph,
  dans le panneau de `LYO`, ouvre l'adresse de « Comptes ».
- **Résultat attendu** :
  - Chaque fois : `page.pas_ouverte` (« Cette page n’est pas ouverte à votre compte. »), HTTP 403 ; la page ne montre
    aucune donnée de l'écran demandé ; ni le menu ni la palette ne proposent ces écrans à ce compte.
  - Aucune page ne s'intitule « Accès refusé » (décision de l'éditeur du 08/12/2026) : ni le titre de la page, ni
    celui de l'onglet, ni un texte de la page.
  - La page d'un écran non ouvert n'est jamais « Page introuvable » : celle-ci est réservée à une fiche ou un panneau
    d'un autre établissement, d'une autre société, ou d'une ligne qui n'existe pas.
- **Variantes d'isolation** :
  - Autre société : S. Haddad (Mobile Express) ouvre l'adresse de cette page de Maison Ferrand, avec son uuid :
    `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse qu'un uuid qui n'existe pas ; ni nom, ni
    code, ni territoire, ni menu de Maison Ferrand dans la barre latérale ni dans la page.

### `tests/Browser/Coquille/OuvrirUnEspaceTest` · `test_passer_de_l_espace_de_la_societe_au_panneau_d_un_etablissement`

- **Lot** : L06
- **Groupe** : navigateurs.
- **Règles protégées** :
  - `CLAUDE.md` · Aucun écran ni aucun message du panneau d'un
  - `ecrans.md` · Le menu de l'espace de la société ne
  - `ecrans.md` · Un écran de l'espace courant que le compte
- **Données de départ** :
  - `JeuDesEcransDuModule1` (en tête de ce fichier).
- **Geste** : C. Ferrand, depuis l'espace de la société, ouvre le panneau de `LYO`, puis celui de `FDF`, puis revient
  à l'espace de la société, par les liens que l'écran propose ; L. Ferrand regarde les panneaux que l'écran lui
  propose ; M. Joseph ouvre l'adresse de l'espace de la société.
- **Résultat attendu** :
  - Chaque ouverture : un seul appel au serveur, qui change des données retenues (le compte rendu du lot nomme ce
    geste) (la session change d'espace) ; la barre latérale et le menu deviennent ceux de l'espace ouvert, sans rien
    de l'espace quitté.
  - L. Ferrand : l'écran ne lui propose que le panneau de `FDF` et l'espace de la société.
  - M. Joseph (un seul établissement) : `page.pas_ouverte` (« Cette page n’est pas ouverte à votre compte. »), HTTP
    403.
- **Variantes d'isolation** :
  - Autre établissement : L. Ferrand ouvre l'adresse du panneau de `LYO` : `page.introuvable` (« Page introuvable. »),
    HTTP 404, la même réponse qu'un uuid qui n'existe pas.
  - Autre société : S. Haddad ouvre l'adresse du panneau de `LYO` : `page.introuvable` (« Page introuvable. »), HTTP
    404, la même réponse qu'un uuid qui n'existe pas ; ni nom, ni code, ni territoire de Maison Ferrand.

### `tests/Browser/Coquille/MenuEtPaletteTest` · `test_menu_selon_les_autorisations_et_les_activites`

- **Lot** : L06 ; L11 ajoute les activités ; L84 la page « Veille et mises à jour ».
- **Groupe** : navigateurs.
- **Règles protégées** :
  - `ecrans.md` · Le menu et la palette d'un établissement ne
  - `ecrans.md` · Le menu de l'espace de la société ne
  - `ecrans.md` · La version des règles fiscales s'affiche en bas
  - `societe-et-etablissements.md` · Les six cases :
  - `societe-et-etablissements.md` · Ce qu'a tout établissement, sans case : services
- **Données de départ** :
  - `JeuDesEcransDuModule1` (en tête de ce fichier).
- **Geste** : lire le menu de L. Ferrand (espace de la société), de M. Joseph (`LYO`), de T. Girard (`VIN`) et de C.
  Ferrand (`LYO`, sans « Je vends moi-même ici », puis avec) ; ouvrir et fermer le menu sur téléphone.
- **Résultat attendu** :
  - L. Ferrand : Tableau de bord, Comptes, Vérification, Établissements, Les caisses, Télécharger les documents,
    jamais Journal d'audit, Administrateurs ni Expert-comptable de la société.
  - Le menu d'un établissement ne montre les écrans d'une activité (« Revente d'articles », « Objets d'occasion », «
    Restauration », « Hébergement », « Chantiers », « Location ») que s'il l'a cochée : `VIN` a « Occasions › Livre de
    police », `LYO` non ; « Caisse » n'est au menu de `LYO` que là où le propriétaire y vend.
  - La version des règles fiscales s'affiche en bas du menu, dans l'espace de la société, avec un lien vers « Veille
    et mises à jour » ; aucun nombre dans un menu ; ouvrir et fermer le menu : zéro requête réseau pendant le geste
    (compteur du harnais en navigateur).
- **Variantes d'isolation** :
  - Autre établissement : le menu de `LYO` ne lit que les activités de `LYO`, jamais celles de `VIN` ni de `FDF`.
  - Autre société : S. Haddad (Mobile Express) ouvre l'adresse de cette page de Maison Ferrand, avec son uuid :
    `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse qu'un uuid qui n'existe pas ; ni nom, ni
    code, ni territoire, ni menu de Maison Ferrand dans la barre latérale ni dans la page.

### `tests/Browser/Coquille/MenuEtPaletteTest` · `test_palette_ctrl_k_sans_appel_au_serveur`

- **Lot** : L06
- **Groupe** : navigateurs.
- **Règles protégées** :
  - `ecrans.md` · Ctrl K ouvre une palette des écrans permis
  - `ecrans.md` · Un geste d'écran qui ne change que l'affichage
- **Données de départ** :
  - `JeuDesEcransDuModule1` (en tête de ce fichier).
- **Geste** : L. Ferrand presse Ctrl K, tape « comp », descend au clavier, presse Échap ; puis rouvre et choisit «
  Comptes ».
- **Résultat attendu** :
  - La palette liste les seuls écrans permis à son compte, filtrés en direct ; elle ne cherche aucune fiche ; ouvrir,
    filtrer, fermer : zéro requête réseau pendant le geste (compteur du harnais en navigateur) ; choisir « Comptes »
    ouvre sa page, comme un lien.
- **Variantes d'isolation** :
  - Autre établissement : la palette de M. Joseph ne propose aucun écran de `FDF`.

### `tests/Browser/Coquille/BullesTest` · `test_bulle_i_au_toucher_au_clic_et_au_clavier`

- **Lot** : L06 ; L11 ajoute les bulles du territoire et de l'adresse.
- **Groupe** : navigateurs.
- **Règles protégées** :
  - `ecrans.md` · Une longue explication sous un champ devient une
- **Données de départ** :
  - `JeuDesEcransDuModule1` (en tête de ce fichier).
- **Geste** : C. Ferrand ouvre la bulle « i » du territoire à l'étape 1 de la création (écran `A-creation-bulle`), au
  clic, au toucher (390 px), puis au clavier (Tab, Entrée ; Échap la ferme) ; puis la bulle de l'adresse sur la fiche
  de `LYO`.
- **Résultat attendu** :
  - La bulle s'ouvre chaque fois, lisible en clair et en sombre, sans sortir de l'écran ; elle dit que le territoire
    se lit au code de commune entier, à défaut au code postal entier, jamais à ses trois premiers chiffres, fixé par
    le premier contrôle concluant ; celle de l'adresse dit `refus.etablissements.adresse_du_repertoire` (« L’adresse,
    la commune et le code postal de l’établissement sont ceux du répertoire Sirene : ils ne se modifient pas ici. Un
    déménagement passe par un changement de SIRET. ») ; zéro requête réseau pendant le geste (compteur du harnais en
    navigateur).
- **Variantes d'isolation** : sans objet : la bulle ne lit que la page.

### `tests/Browser/Coquille/ErreursDesGestesTest` · `test_erreur_inattendue_rend_le_message_generique_sans_texte_technique`

- **Lot** : L06
- **Groupe** : navigateurs.
- **Règles protégées** :
  - `ecrans.md` · Écrans : une erreur métier s'affiche partout en
  - `CLAUDE.md` · Une erreur métier s'affiche partout en alerte claire,
- **Données de départ** :
  - `JeuDesEcransDuModule1` (en tête de ce fichier) ; une action de test qui lève une exception inattendue (en
    anglais, avec un nom de classe et un SQLSTATE) dans chaque geste du module 1, l'un après l'autre.
- **Geste** : faire chaque geste du module 1 depuis son écran.
- **Résultat attendu** :
  - Chaque fois une alerte : `refus.base.structure` (« Cette opération n’a pas pu être enregistrée. Rien n’a été
    modifié. ») ; aucune alerte ni aucune confirmation brève ne contient un mot anglais, un nom de classe, un
    SQLSTATE, une trace, « undefined », « null » ni « Exception » (liste de mots interdits lue dans le DOM) ; l'erreur
    est journalisée côté serveur ; la page reste utilisable.
- **Variantes d'isolation** : sans objet : le message ne lit rien d'une société.

### `tests/Browser/Coquille/ErreursDesGestesTest` · `test_refus_metier_en_alerte_a_l_endroit_du_geste`

- **Lot** : L11 ; L12
- **Groupe** : navigateurs.
- **Règles protégées** :
  - `ecrans.md` · Écrans : une erreur métier s'affiche partout en
  - `CLAUDE.md` · Une erreur métier s'affiche partout en alerte claire,
  - `ecrans.md` · Un écran de l'espace courant que le compte
- **Données de départ** :
  - `JeuDesEcransDuModule1` (en tête de ce fichier).
- **Geste** : provoquer chaque refus des images : mauvais mot de passe dans une fenêtre (C2), « Objets d'occasion »
  sans « Revente d'articles » (C4), activité touchée par un administrateur d'une sélection (C5), une case verrouillée
  du tiroir des autorisations, un e-mail invalide sur la fiche.
- **Résultat attendu** :
  - Chaque refus s'affiche en alerte française qui dit pourquoi, à l'endroit du geste (sous le champ, en tête des
    activités, dans la carte du propriétaire) ; un refus d'autorisation nomme l'autorisation qui manque par son
    libellé ; le champ en erreur est bordé de rouge ; aucune erreur technique.
- **Variantes d'isolation** :
  - Autre société : S. Haddad (Mobile Express) ouvre l'adresse de cette page de Maison Ferrand, avec son uuid :
    `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse qu'un uuid qui n'existe pas ; ni nom, ni
    code, ni territoire, ni menu de Maison Ferrand dans la barre latérale ni dans la page.

### `tests/Browser/Coquille/ModesEtLargeursTest` · `test_bascule_clair_et_sombre_sans_appel`

- **Lot** : L06
- **Groupe** : navigateurs.
- **Règles protégées** :
  - `ecrans.md` · Chaque écran, chaque fenêtre, chaque menu déroulant ouvert,
  - `CLAUDE.md` · 8. Écrans et gestes : pas de maquette,
- **Données de départ** :
  - `JeuDesEcransDuModule1` (en tête de ce fichier).
- **Geste** : C. Ferrand bascule clair, puis sombre, sur chaque page du module 1.
- **Résultat attendu** :
  - La page change de mode sans se recharger ; zéro requête réseau pendant le geste (compteur du harnais en
    navigateur) ; chaque page reste lisible (contrôle de `ModesClairEtSombreTest` sur chaque page du module 1).
- **Variantes d'isolation** : sans objet : le mode ne lit rien d'une société.

### `tests/Browser/Coquille/ModesEtLargeursTest` · `test_chaque_page_du_module_1_a_390_pixels_en_clair_et_en_sombre`

- **Lot** : L06
- **Groupe** : navigateurs.
- **Règles protégées** :
  - `ecrans.md` · Chaque écran, chaque fenêtre, chaque menu déroulant ouvert,
  - `CLAUDE.md` · 8. Écrans et gestes : pas de maquette,
- **Données de départ** :
  - `JeuDesEcransDuModule1` (en tête de ce fichier) ; la liste des pages du module 1 : tableau de bord de la société,
    « Établissements » (liste, création en quatre étapes, fiche), « Équipe de l'établissement », rôle et autorisations
    d'un membre, « Comptes », fiche d'un compte, « Journal d'audit », « La société », « Postes reconnus », la
    connexion, la cloche et la carte d'une notification, le menu et la palette ouverts.
- **Geste** : C. Ferrand, puis L. Ferrand (administrateur), puis M. Joseph (responsable de `LYO`), ouvrent chaque page
  qu'ils lisent, en mode clair puis sombre (par `prefers-color-scheme` et par `data-theme`), à 390 pixels de large, et
  mesurent chaque texte visible et chaque bordure utile contre son fond réel, menus, bulles et fenêtres ouverts
  compris.
- **Résultat attendu** :
  - Chaque page, pour chacun des trois comptes : aucun défilement de côté de la page à 390 pixels ; les listes de
    l'établissement s'affichent en cartes (une carte par ligne, le libellé à gauche, la valeur à droite, le tri en
    pastilles, `ecrans.md`) et les autres tableaux défilent de côté dans leur cadre ; aucun texte coupé ni caché sous
    un autre ; contraste AA dans les deux modes (4,5:1 pour le texte, 3:1 pour les grands textes et les bordures
    utiles) ; la page d'une image acceptée est celle de son image, celle que `ecrans.md` garde dans le style de la
    maquette unique garde ce style.
  - L'échec nomme la page, le compte, la largeur, le mode et l'élément, avec une capture en artefact.
- **Variantes d'isolation** :
  - Autre société : S. Haddad (Mobile Express) ouvre l'adresse de cette page de Maison Ferrand, avec son uuid :
    `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse qu'un uuid qui n'existe pas ; ni nom, ni
    code, ni territoire, ni menu de Maison Ferrand dans la barre latérale ni dans la page.

### `tests/Browser/Coquille/ChampsEnDirectTest` · `test_champ_en_cours_de_frappe_jamais_reecrit`

- **Lot** : L11
- **Groupe** : navigateurs.
- **Règles protégées** :
  - `ecrans.md` · Le champ en cours de frappe n'est jamais
- **Données de départ** :
  - `JeuDesEcransDuModule1` (en tête de ce fichier).
- **Geste** : C. Ferrand tape « cav » lettre par lettre dans le code de la fiche de `LYO`, puis à l'étape 1 de la
  création.
- **Résultat attendu** :
  - Le champ garde ce qui est tapé, sans être réécrit pendant la frappe ; l'aperçu voisin des numéros
    (`FAC-CAV-2027-…`, `TK-CAV-2027-…`) suit en direct, en majuscules ; zéro requête réseau pendant le geste (compteur
    du harnais en navigateur).
- **Variantes d'isolation** : sans objet : l'aperçu ne lit que la page.

### `tests/Browser/Coquille/RetourALaListeTest` · `test_apres_chaque_enregistrement_retour_a_la_liste`

- **Lot** : L11 ; L12
- **Groupe** : navigateurs.
- **Règles protégées** :
  - `ecrans.md` · Après chaque enregistrement, l'écran revient à la liste
- **Données de départ** :
  - `JeuDesEcransDuModule1` (en tête de ce fichier).
- **Geste** : C. Ferrand crée un établissement ; crée un compte dans l'équipe de `LYO` ; enregistre la fiche de `LYO`.
- **Résultat attendu** :
  - Après chaque enregistrement, l'écran revient à la liste de la ressource (« Établissements », « Équipe de
    l'établissement ») avec la confirmation brève du geste.
- **Variantes d'isolation** : sans objet : le retour ne lit que la page.

### `tests/Browser/Coquille/ListesTest` · `test_filtrer_trier_chercher_sans_appel`

- **Lot** : L12 ; L05 ajoute le journal d'audit.
- **Groupe** : navigateurs.
- **Règles protégées** :
  - `ecrans.md` · Une liste charge les lignes de sa période,
  - `ecrans.md` · Un geste d'écran qui ne change que l'affichage
- **Données de départ** :
  - `JeuDesEcransDuModule1` (en tête de ce fichier).
- **Geste** : dans « Comptes » de Mobile Express, S. Haddad filtre par rôle, par statut et par établissement, trie par
  nom, cherche « Gir », change de page ; dans le journal d'audit, il filtre les lignes du mois, puis choisit le mois
  précédent.
- **Résultat attendu** :
  - Filtrer, trier, chercher, changer de page dans les lignes chargées : zéro requête réseau pendant le geste
    (compteur du harnais en navigateur).
  - Un autre mois ouvre une nouvelle page, comme un lien, sans rien enregistrer (`ecrans.md` ; `cahier/5`, L05, écrit
    au contraire que le serveur retient le choix : écart signalé).
- **Variantes d'isolation** :
  - Autre établissement : les filtres de L. Ferrand ne proposent que `FDF`.

### `tests/Browser/Notifications/CarteDeNotificationTest` · `test_carte_arrivee_pendant_que_la_page_est_ouverte`

- **Lot** : L08
- **Groupe** : navigateurs.
- **Règles protégées** :
  - `ecrans.md` · Une notification de la cloche arrivée pendant qu'une
  - `ecrans.md` · la carte glisse depuis le bord droit, en
  - `ecrans.md` · elle reste 8 secondes, ou tant que la
  - `ecrans.md` · la page regarde au rythme de la cloche
  - `ecrans.md` · elle est annoncée aux lecteurs d'écran, et avec
- **Données de départ** :
  - `JeuDesEcransDuModule1` (en tête de ce fichier) ; S. Haddad a ouvert « Comptes » ; l'horloge du navigateur avancée
    par le test.
- **Geste** : T. Girard se connecte pour la première fois ; l'horloge avance de 30 secondes ; puis quatre
  notifications arrivent ; puis la souris reste sur la carte ; puis « réduire les animations » est demandé.
- **Résultat attendu** :
  - Au rythme de la cloche (30 secondes) la carte glisse depuis le bord droit, en haut à droite, sous la barre du haut
    ; la cloche bouge un instant ; la carte porte l'icône, le titre, le texte (`notification.premiere_connexion` (« T.
    Girard s’est connecté pour la première fois. »)), ses boutons, une croix et la barre du temps qui reste ; elle
    reste 8 secondes, ou tant que la souris ou le clavier est dessus ; trois au plus à la fois ; une seule à
    l'ouverture d'une session ; annoncée aux lecteurs d'écran (`aria-live`) ; avec « réduire les animations », rien ne
    glisse ; aucun service extérieur.
  - Attend l'écran de la maquette : carte de notification du modèle A dans les trois espaces (`cahier/5`, L08, S139).
- **Variantes d'isolation** :
  - Autre établissement : L. Fontaine, qui n'a pas cette notification dans sa cloche, ne reçoit pas la carte.
  - Autre société : C. Ferrand ne reçoit jamais une carte de Mobile Express.

### `tests/Browser/Notifications/CarteDeNotificationTest` · `test_carte_n_ecrit_rien_seul_son_bouton_marque_lue`

- **Lot** : L08
- **Groupe** : navigateurs.
- **Règles protégées** :
  - `ecrans.md` · une notification lue ou déjà montrée à ce
  - `ecrans.md` · la carte n'écrit rien sur la notification, que
- **Données de départ** :
  - `JeuDesEcransDuModule1` (en tête de ce fichier) ; une notification non lue de S. Haddad.
- **Geste** : la carte paraît puis disparaît ; S. Haddad recharge la page ; puis une autre carte : il clique son
  bouton « Marquer comme lue » ; puis il ouvre la cloche et y ouvre une notification.
- **Résultat attendu** :
  - La carte n'écrit rien sur la notification (zéro requête réseau pendant le geste (compteur du harnais en
    navigateur) pour son apparition et sa disparition) et une notification déjà montrée à ce compte ne revient jamais
    en carte ; le bouton de la carte la marque lue (un seul appel au serveur, qui change des données retenues (le
    compte rendu du lot nomme ce geste)) ; ouvrir la cloche déjà chargée : zéro requête réseau pendant le geste
    (compteur du harnais en navigateur) ; ouvrir une notification dans la cloche la marque lue (un seul appel au
    serveur, qui change des données retenues (le compte rendu du lot nomme ce geste)).
  - Attend l'écran de la maquette : carte de notification du modèle A dans les trois espaces (`cahier/5`, L08, S139).
- **Variantes d'isolation** :
  - Autre compte : L. Fontaine envoie « Marquer comme lue » sur la notification de S. Haddad par son uuid :
    `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse qu'un uuid qui n'existe pas ; elle reste non
    lue pour S. Haddad.
  - Autre société : une notification d'une autre société ne se marque jamais par son uuid (`page.introuvable` (« Page
    introuvable. »), HTTP 404, la même réponse qu'un uuid qui n'existe pas).

### `tests/Browser/Etablissements/ListeDesEtablissementsTest` · `test_comme_son_image_en_clair_et_en_sombre`

- **Lot** : L11
- **Groupe** : navigateurs.
- **Règles protégées** :
  - `ecrans.md` · Chaque écran, chaque fenêtre, chaque menu déroulant ouvert,
  - `CLAUDE.md` · 8. Écrans et gestes : pas de maquette,
  - `societe-et-etablissements.md` · Chacun garde sa caisse, ses stocks, ses ventes,
  - `societe-et-etablissements.md` · Les territoires de la TVA sont la métropole,
- **Données de départ** :
  - `JeuDesEcransDuModule1` (en tête de ce fichier) ; C. Ferrand dans l'espace de la société.
- **Geste** : ouvrir « Établissements » (écran `A-etablissements`) en mode clair puis sombre (par
  `prefers-color-scheme` et par `data-theme`), à 1280 puis à 390 pixels : la page est celle de l'image acceptée (mêmes
  blocs, mêmes textes, mêmes données), aucun défilement de côté à 390 pixels, aucun texte de la couleur de son fond,
  contraste AA (4,5:1 pour le texte, 3:1 pour les grands textes et les bordures utiles), mesuré sur chaque texte
  visible, menus, bulles et fenêtres ouverts compris.
- **Résultat attendu** :
  - Les cinq établissements, le principal en tête puis par code (décision du coordinateur) ; chaque carte : code, nom,
    territoire, « N membres de l'équipe » (le nombre de membres, décision du coordinateur), activités ; les chiffres :
    Ouverts 4 sur 5, Fermés 1, Territoires 5 dont 3 sans TVA, Répertoire Sirene 4 sur 4 ; « Gustavia · Hôtel » marqué
    « Fermé temporairement », « Fermé le 24/10/2027 » au pied de sa carte (image `A-etablissements`) ; aucun nombre
    dans le menu.
- **Variantes d'isolation** :
  - Autre société : S. Haddad (Mobile Express) ouvre l'adresse de cette page de Maison Ferrand, avec son uuid :
    `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse qu'un uuid qui n'existe pas ; ni nom, ni
    code, ni territoire, ni menu de Maison Ferrand dans la barre latérale ni dans la page.

### `tests/Browser/Etablissements/ListeDesEtablissementsTest` · `test_ferme_le_au_calendrier_de_l_etablissement`

- **Lot** : L11
- **Groupe** : navigateurs.
- **Règles protégées** :
  - `caisse-et-clotures.md` · Le calendrier d'un établissement est celui de son
  - `outillage.md` · chaque établissement suit l'heure locale de son territoire
  - `societe-et-etablissements.md` · La société ferme elle-même un établissement et le
- **Données de départ** :
  - `JeuDesEcransDuModule1` (en tête de ce fichier) ; `FDF` (Martinique) fermé à 2027-10-25T02:30:00Z ; un
    établissement fermé d'une société non validée, sans période d'activité.
- **Geste** : C. Ferrand ouvre « Établissements ».
- **Résultat attendu** :
  - « Fermé le 24/10/2027 » au pied de la carte de `FDF` (image `A-etablissements`) : la fin de sa dernière période
    d'activité, au calendrier de la Martinique (22:30 le 24), pas au jour de Paris (le 25) ; aucune colonne nouvelle
    n'est lue.
  - Attend l'écran de la maquette : la carte d'un établissement fermé sans période d'activité (société non validée) ;
    l'image acceptée ne montre que le cas daté, et l'écran de la maquette ne rend pas encore la date.
- **Variantes d'isolation** : sans objet : la date ne lit que l'établissement de la carte.

### `tests/Browser/Etablissements/ListeDesEtablissementsTest` · `test_marque_de_fermeture_selon_le_motif`

- **Lot** : L11
- **Groupe** : navigateurs.
- **Règles protégées** :
  - `societe-et-etablissements.md` · La société ferme elle-même un établissement et le
  - `ecrans.md` · Un geste d'écran qui ne change que l'affichage
- **Données de départ** :
  - `JeuDesEcransDuModule1` (en tête de ce fichier) ; `GUS` fermé temporairement (jeu) ; `SPM` fermé pour cessation
    par la fabrique du test.
- **Geste** : C. Ferrand ouvre « Établissements », choisit le filtre « Fermés », puis ouvre la fiche de `GUS` et de
  `SPM`.
- **Résultat attendu** :
  - Cartes : « Fermé temporairement » pour `GUS`, « Fermé définitivement » pour `SPM`, « Ouvert » pour les trois
    autres ; la même marque sur la fiche de chacun.
  - Chiffre « Fermés » : 2, « temporairement ou définitivement » ; filtre « Fermés » : les deux cartes seules, zéro
    requête réseau pendant le geste (compteur du harnais en navigateur).
- **Variantes d'isolation** : sans objet : la marque ne lit que l'établissement de la carte.

### `tests/Browser/Etablissements/ListeDesEtablissementsTest` · `test_menu_d_une_carte_selon_les_gestes_acceptes`

- **Lot** : L11
- **Groupe** : navigateurs.
- **Règles protégées** :
  - `ecrans.md` · Un geste d'écran qui ne change que l'affichage
  - `societe-et-etablissements.md` · La société ferme elle-même un établissement et le
  - `comptes-et-equipe.md` · Autorisé à créer les établissements (avec l'accès à
- **Données de départ** :
  - `JeuDesEcransDuModule1` (en tête de ce fichier).
- **Geste** : C. Ferrand ouvre le menu « ⋯ » de `FDF`, puis de `GUS` ; L. Ferrand ouvre le menu de `FDF`.
- **Résultat attendu** :
  - Ouvrir le menu : zéro requête réseau pendant le geste (compteur du harnais en navigateur).
  - C. Ferrand : « Fermer l'établissement » pour `FDF`, « Rouvrir l'établissement » pour `GUS` ; L. Ferrand
    (`societe.etablissements.gerer` sans l'accès à tous) : « Fermer l'établissement » pour `FDF`, accepté par le
    serveur, et rien qui demande l'accès à tous (le menu lit `Autorisations::gestesSur`, comme le serveur) ; une carte
    sans geste permis n'a pas de menu « ⋯ » ; chaque carte garde son bouton « Gérer », qui ouvre la fiche.
  - Attend l'écran de la maquette : « Céder », « Indiquer comme principal » et « Changer de SIRET » restent sur leur
    transition et se testent avec leur module.
- **Variantes d'isolation** :
  - Autre établissement : L. Ferrand ne voit que la carte de `FDF`.

### `tests/Browser/Etablissements/ListeDesEtablissementsTest` · `test_fermer_et_rouvrir_depuis_la_carte`

- **Lot** : L11
- **Groupe** : navigateurs.
- **Règles protégées** :
  - `societe-et-etablissements.md` · La société ferme elle-même un établissement et le
  - `comptes-et-equipe.md` · « Je vends moi-même ici » : il
- **Données de départ** :
  - `JeuDesEcransDuModule1` (en tête de ce fichier).
- **Geste** : C. Ferrand choisit « Fermer l'établissement » pour `SPM` : la fenêtre s'ouvre ; il garde le motif «
  Fermeture temporaire », tape un mauvais mot de passe, puis le bon ; puis « Rouvrir l'établissement » `SPM`.
- **Résultat attendu** :
  - Ouvrir et annuler la fenêtre : zéro requête réseau pendant le geste (compteur du harnais en navigateur) ; mauvais
    mot de passe : `refus.mot_de_passe.incorrect` (« Le mot de passe est incorrect. ») sous le champ, bordé de rouge
    (écran C2) ; le bon : un seul appel au serveur, qui change des données retenues (le compte rendu du lot nomme ce
    geste), `confirmation.etablissement.fermer` (« Établissement Saint-Pierre · Gîte fermé. »), la carte dit « Fermé
    temporairement » et « Fermé le 03/12/2027 » ; « Rouvrir l'établissement » : `confirmation.etablissement.rouvrir`
    (« Établissement Saint-Pierre · Gîte rouvert. »), la carte redit « Ouvert ».
- **Variantes d'isolation** : sans objet : la fermeture ne lit que l'établissement de la carte.

### `tests/Browser/Etablissements/ListeDesEtablissementsTest` · `test_administrateur_d_une_selection_ne_voit_que_sa_portee`

- **Lot** : L11
- **Groupe** : navigateurs.
- **Règles protégées** :
  - `isolation-et-lectures.md` · Une donnée d'un établissement qui dit quelque chose
  - `isolation-et-lectures.md` · la liste et le tableau de bord des
- **Données de départ** :
  - `JeuDesEcransDuModule1` (en tête de ce fichier).
- **Geste** : L. Ferrand ouvre « Établissements ».
- **Résultat attendu** :
  - Une seule carte, `FDF` ; aucun chiffre ne compte un établissement hors de sa portée ; ni « Établissement principal
    », ni rang, ni nombre d'établissements de la société ; pas de bouton « Créer un établissement » (l'accès à tous
    est exigé).
- **Variantes d'isolation** :
  - Ce test est lui-même la variante : un administrateur d'une sélection.

### `tests/Browser/Etablissements/CreationDUnEtablissementTest` · `test_quatre_etapes_comme_leurs_images`

- **Lot** : L11
- **Groupe** : navigateurs.
- **Règles protégées** :
  - `ecrans.md` · Chaque écran, chaque fenêtre, chaque menu déroulant ouvert,
  - `CLAUDE.md` · 8. Écrans et gestes : pas de maquette,
  - `societe-et-etablissements.md` · Création des autres établissements :
  - `societe-et-etablissements.md` · À la création, PILIQI propose la liste des
- **Données de départ** :
  - `JeuDesEcransDuModule1` (en tête de ce fichier) ; C. Ferrand dans l'espace de la société.
- **Geste** : ouvrir chaque étape de la création (écrans `A-creation-etape-1`, `A-creation`, `A-creation-etape-3`,
  `A-creation-etape-4`, `A-creation-guyane`, `A-creation-bulle`) en mode clair puis sombre (par `prefers-color-scheme`
  et par `data-theme`), à 1280 puis à 390 pixels : la page est celle de l'image acceptée (mêmes blocs, mêmes textes,
  mêmes données), aucun défilement de côté à 390 pixels, aucun texte de la couleur de son fond, contraste AA (4,5:1
  pour le texte, 3:1 pour les grands textes et les bordures utiles), mesuré sur chaque texte visible, menus, bulles et
  fenêtres ouverts compris.
- **Résultat attendu** :
  - Chaque étape est celle de son image ; le SIREN 007 788 995 est montré, jamais modifiable ; la carte « Répertoire
    Sirene » dit « 2 disponibles » et montre exactement trois tuiles : CAVE FERRAND (…00038, « 5 place des Terreaux,
    69001 Lyon », 47.25Z), l'entrée sans enseigne de Cayenne (…00053, « 12 avenue du Général de Gaulle, 97300 Cayenne
    », 47.29Z), et « Saisir un NIC » ; ni l'entrée fermée (…00087), ni celle en diffusion partielle (…00095), ni un
    établissement déjà créé ; « Déjà dans PILIQI » liste `LYO`, `FDF`, `MAR`, `GUS` et `SPM` ; adresse, commune et
    territoire en lecture seule.
  - Le chargement de la page lit la liste du SIREN à l'API Sirene, une seule requête (`Http::fake`).
- **Variantes d'isolation** :
  - Autre société : S. Haddad (Mobile Express) ouvre l'adresse de cette page de Maison Ferrand, avec son uuid :
    `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse qu'un uuid qui n'existe pas ; ni nom, ni
    code, ni territoire, ni menu de Maison Ferrand dans la barre latérale ni dans la page.

### `tests/Browser/Etablissements/CreationDUnEtablissementTest` · `test_choisir_une_tuile_du_repertoire_sans_appel`

- **Lot** : L11
- **Groupe** : navigateurs.
- **Règles protégées** :
  - `societe-et-etablissements.md` · À la création, PILIQI propose la liste des
  - `ecrans.md` · Un geste d'écran qui ne change que l'affichage
  - `societe-et-etablissements.md` · Activités de l'établissement (décision du 08/12/2026) : six
  - `societe-et-etablissements.md` · Il se lit au code de la commune
  - `societe-et-etablissements.md` · PILIQI lit et garde le code d'activité de
- **Données de départ** :
  - `JeuDesEcransDuModule1` (en tête de ce fichier).
- **Geste** : C. Ferrand choisit la tuile CAVE FERRAND, puis celle de Cayenne, puis revient à la première.
- **Résultat attendu** :
  - Le NIC et le nom se préremplissent (« Cave Ferrand »), un code est proposé (« CAV »), les activités de son code
    d'activité sont proposées avec l'étiquette « proposé » (case ronde des tuiles) ; la carte « Territoire » dit «
    Métropole », la commune « Lyon », le code de commune 69381 et le code d'activité « 47.25Z · NAF rév. 2 », en
    lecture seule ; Cayenne : « Guyane », « Établissement Cayenne », code « CAY », l'avertissement de l'octroi de mer
    ; choisir une tuile : zéro requête réseau pendant le geste (compteur du harnais en navigateur) (la liste du
    répertoire est chargée avec la page).
- **Variantes d'isolation** :
  - Autre société : la liste ne montre que les entrées du SIREN de Maison Ferrand.

### `tests/Browser/Etablissements/CreationDUnEtablissementTest` · `test_saisir_un_nic`

- **Lot** : L11
- **Groupe** : navigateurs.
- **Règles protégées** :
  - `societe-et-etablissements.md` · À la création, PILIQI propose la liste des
  - `societe-et-etablissements.md` · Un établissement en diffusion partielle (adresse exacte cachée
  - `societe-et-etablissements.md` · Le SIRET, à clé de contrôle valide, actif
  - `societe-et-etablissements.md` · Chaque nouvel établissement, changement de SIRET ou réouverture
- **Données de départ** :
  - `JeuDesEcransDuModule1` (en tête de ce fichier) ; le répertoire du SIREN a …00095 en diffusion partielle (commune
    69266, Villeurbanne), …00087 fermé, et aucune entrée pour 00103 (SIRET à clé juste).
- **Geste** : C. Ferrand choisit « Saisir un NIC » : la carte « Établissement absent de la liste » montre les champs
  NIC et « Voie », « Complément » et « Code postal », chacun « en diffusion partielle seulement », à côté du nom et du
  code ; il tape 00038 (le NIC d'une tuile) et clique « Continuer » ; puis tape 00095, la voie « 3 rue Francis de
  Pressensé » et le code postal 69100, un nom et un code, va jusqu'au récapitulatif et clique « Créer l'établissement
  » ; puis recommence avec 00087, puis 00103, sans voie ni code postal.
- **Résultat attendu** :
  - Le NIC d'une tuile : l'alerte « Cet établissement est dans la liste du répertoire Sirene : choisissez-le dans la
    liste. » à l'étape 1, zéro requête réseau pendant le geste (compteur du harnais en navigateur) ; un NIC de moins
    de cinq chiffres : « Saisissez le NIC à cinq chiffres de l'établissement. », zéro requête réseau pendant le geste
    (compteur du harnais en navigateur).
  - Avant la création, l'écran ne lit rien au répertoire pour un NIC tapé : l'adresse dit « 3 rue Francis de
    Pressensé, 69100, commune lue au répertoire Sirene à la création » et le territoire « Lu au répertoire Sirene à la
    création », à l'étape 2 et au récapitulatif ; aucune carte « Territoire ».
  - 00095 : un seul appel au serveur, qui change des données retenues (le compte rendu du lot nomme ce geste) ;
    l'établissement est créé avec la voie et le code postal tapés, la commune 69266, la ville « Villeurbanne », le
    territoire `metropole` et le code 47.11G (NAF 2025) lus au répertoire ; la demande n'envoie que le SIRET, le nom,
    le code, les activités, l'e-mail, la case, la voie, le complément et le code postal.
  - 00087 : `refus.etablissements.siret_ferme_au_repertoire` (« Cet établissement est fermé au répertoire Sirene de
    l’INSEE : il ne peut être ni créé ni rouvert dans PILIQI. ») ; 00103 :
    `refus.etablissements.siret_inconnu_au_repertoire` (« Ce SIRET est inconnu au répertoire Sirene de l’INSEE :
    l’établissement ne peut être ni créé ni rouvert dans PILIQI. À la création, vérifiez le NIC saisi. ») ; chaque
    refus en alerte au récapitulatif, là où le geste a été fait ; rien n'est créé.
- **Variantes d'isolation** : sans objet : le NIC se compose avec le SIREN de la société de la session.

### `tests/Browser/Etablissements/CreationDUnEtablissementTest` · `test_activites_et_refus_de_l_occasion_sans_revente`

- **Lot** : L11
- **Groupe** : navigateurs.
- **Règles protégées** :
  - `societe-et-etablissements.md` · Activités de l'établissement (décision du 08/12/2026) : six
  - `societe-et-etablissements.md` · « Objets d'occasion », qui exige « Revente
  - `ecrans.md` · Un geste d'écran qui ne change que l'affichage
- **Données de départ** :
  - `JeuDesEcransDuModule1` (en tête de ce fichier).
- **Geste** : à l'étape 2, C. Ferrand coche et décoche chaque tuile ; coche « Objets d'occasion » seule et va jusqu'à
  « Créer l'établissement ».
- **Résultat attendu** :
  - Cocher et décocher : zéro requête réseau pendant le geste (compteur du harnais en navigateur).
  - La création revient à l'étape 2 avec `refus.etablissements.etablissements_occasion_avec_articles` (« « Objets
    d’occasion » demande aussi « Revente d’articles ». ») en tête des activités (écran C4) ; rien n'est créé.
- **Variantes d'isolation** : sans objet : les activités ne lisent que la page.

### `tests/Browser/Etablissements/CreationDUnEtablissementTest` · `test_votre_vente_pour_le_proprietaire_seul`

- **Lot** : L11
- **Groupe** : navigateurs.
- **Règles protégées** :
  - `comptes-et-equipe.md` · « Je vends moi-même ici » : il
  - `caisse-et-clotures.md` · Le propriétaire qui a coché « Je vends
- **Données de départ** :
  - `JeuDesEcransDuModule1` (en tête de ce fichier) ; L. Fontaine avec « Établissements : créer… » et l'accès à tous,
    à Mobile Express.
- **Geste** : C. Ferrand ouvre l'étape 3 « Votre vente », coche « Je vends moi-même ici », tape un mauvais mot de
  passe puis le bon ; L. Fontaine crée un établissement de Mobile Express.
- **Résultat attendu** :
  - C. Ferrand : ce que la case ouvre en pastilles (tickets et factures, encaissements, bons d'avoir, vente sans
    stock, caisse personnelle), le mot de passe redemandé ; un mauvais mot de passe : `refus.mot_de_passe.incorrect`
    (« Le mot de passe est incorrect. ») à la création ; cocher : zéro requête réseau pendant le geste (compteur du
    harnais en navigateur).
  - L. Fontaine : aucune étape « Votre vente » (la case est au propriétaire seul, pour lui-même).
- **Variantes d'isolation** : sans objet : la case ne lit que l'établissement créé.

### `tests/Browser/Etablissements/CreationDUnEtablissementTest` · `test_recapitulatif_et_creation`

- **Lot** : L11
- **Groupe** : navigateurs.
- **Règles protégées** :
  - `societe-et-etablissements.md` · Il a un code court, unique dans la
  - `societe-et-etablissements.md` · Le premier contrôle concluant fixe le territoire de
  - `ecrans.md` · Après chaque enregistrement, l'écran revient à la liste
  - `societe-et-etablissements.md` · Les entreprises de Nouvelle-Calédonie, de Polynésie française et
- **Données de départ** :
  - `JeuDesEcransDuModule1` (en tête de ce fichier).
- **Geste** : au récapitulatif de CAVE FERRAND renommée « Cave Ferrand · Terreaux », C. Ferrand clique « Modifier » de
  chaque carte, revient, puis « Créer l'établissement » ; une autre création avec une entrée de code postal 98000
  (Monaco) ajoutée au répertoire du SIREN pour ce test.
- **Résultat attendu** :
  - Quatre cartes (Établissement, Activités, Votre vente, Numéros), chacune avec « Modifier » qui rouvre son étape
    (zéro requête réseau pendant le geste (compteur du harnais en navigateur)) ; une ligne dit que le code `CAV` ne
    change plus dès le premier document et que le territoire est fixé ; « Créer l'établissement » : un seul appel au
    serveur, qui change des données retenues (le compte rendu du lot nomme ce geste), retour à « Établissements » avec
    la nouvelle carte et `confirmation.etablissement.creer` (« Établissement Cave Ferrand · Terreaux créé. »).
  - Code postal 98000 : la carte « Territoire » et le récapitulatif disent « Hors des territoires de PILIQI », jamais
    « Métropole », avec l'alerte `refus.etablissements.territoire_hors_de_piliqi` (« PILIQI ne couvre pas ce
    territoire. ») ; la création rend le même refus.
- **Variantes d'isolation** : sans objet : le récapitulatif ne lit que la page.

### `tests/Browser/Etablissements/CreationDUnEtablissementTest` · `test_guyane_dit_que_l_octroi_de_mer_n_est_pas_calcule`

- **Lot** : L11
- **Groupe** : navigateurs.
- **Règles protégées** :
  - `societe-et-etablissements.md` · Guyane et Mayotte entrent dans PILIQI : la
  - `territoires-et-ventes-hors-de-france.md` · Guyane et Mayotte (décision du 08/12/2026) : la
- **Données de départ** :
  - `JeuDesEcransDuModule1` (en tête de ce fichier).
- **Geste** : C. Ferrand choisit la tuile de Cayenne (écran `A-creation-guyane`) et va au récapitulatif.
- **Résultat attendu** :
  - Territoire « Guyane », sans TVA, avec l'avertissement `avertissement.etablissements.octroi_de_mer_non_calcule` («
    La TVA n’existe pas dans ce territoire, et PILIQI ne calcule pas l’octroi de mer de cet établissement. ») à
    l'étape 1 et au récapitulatif.
- **Variantes d'isolation** : sans objet : l'avertissement ne lit que la page.

### `tests/Browser/Etablissements/FicheDUnEtablissementTest` · `test_comme_son_image_en_clair_et_en_sombre`

- **Lot** : L11
- **Groupe** : navigateurs.
- **Règles protégées** :
  - `ecrans.md` · Chaque écran, chaque fenêtre, chaque menu déroulant ouvert,
  - `CLAUDE.md` · 8. Écrans et gestes : pas de maquette,
  - `societe-et-etablissements.md` · À la création, PILIQI propose la liste des
  - `isolation-et-lectures.md` · Une donnée d'un établissement qui dit quelque chose
- **Données de départ** :
  - `JeuDesEcransDuModule1` (en tête de ce fichier).
- **Geste** : C. Ferrand ouvre la fiche de `LYO` (écran `A-modification`) en mode clair puis sombre (par
  `prefers-color-scheme` et par `data-theme`), à 1280 puis à 390 pixels : la page est celle de l'image acceptée (mêmes
  blocs, mêmes textes, mêmes données), aucun défilement de côté à 390 pixels, aucun texte de la couleur de son fond,
  contraste AA (4,5:1 pour le texte, 3:1 pour les grands textes et les bordures utiles), mesuré sur chaque texte
  visible, menus, bulles et fenêtres ouverts compris.
- **Résultat attendu** :
  - En-tête : code en pavé, nom, Ouvert, Métropole, « Établissement principal », menu « ⋯ » ; « Répertoire Sirene » en
    lecture seule (SIRET, adresse, code postal et ville, commune, territoire, code d'activité, « Vérifié le 07/01/2027
    ») ; « Établissement » ; « Activités de l'établissement » ; « Votre vente ».
- **Variantes d'isolation** :
  - Autre société : S. Haddad (Mobile Express) ouvre l'adresse de cette page de Maison Ferrand, avec son uuid :
    `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse qu'un uuid qui n'existe pas ; ni nom, ni
    code, ni territoire, ni menu de Maison Ferrand dans la barre latérale ni dans la page.
  - Autre établissement : L. Ferrand ouvre l'adresse de la fiche de `LYO` : `page.introuvable` (« Page introuvable.
    »), HTTP 404, la même réponse qu'un uuid qui n'existe pas.

### `tests/Browser/Etablissements/FicheDUnEtablissementTest` · `test_enregistrer_l_etablissement`

- **Lot** : L11
- **Groupe** : navigateurs.
- **Règles protégées** :
  - `societe-et-etablissements.md` · Chacun garde sa caisse, ses stocks, ses ventes,
  - `societe-et-etablissements.md` · Il a un code court, unique dans la
  - `ecrans.md` · Le champ en cours de frappe n'est jamais
  - `ecrans.md` · Après chaque enregistrement, l'écran revient à la liste
- **Données de départ** :
  - `JeuDesEcransDuModule1` (en tête de ce fichier).
- **Geste** : C. Ferrand change le nom, le code, l'e-mail (d'abord « contact@ », puis valide) et le téléphone, et
  clique « Enregistrer ».
- **Résultat attendu** :
  - « contact@ » : `refus.etablissements.email_invalide` (« L’adresse e-mail n’est pas valide. ») sous le champ ;
    valide : un seul appel au serveur, qui change des données retenues (le compte rendu du lot nomme ce geste),
    `confirmation.etablissement.modifier` (« Les informations de l’établissement sont enregistrées. ») ; l'aperçu des
    numéros suit le code en direct (zéro requête réseau pendant le geste (compteur du harnais en navigateur)) ; sur
    téléphone, l'e-mail et le téléphone l'un sous l'autre.
- **Variantes d'isolation** : sans objet : la fiche ne lit que son établissement.

### `tests/Browser/Etablissements/FicheDUnEtablissementTest` · `test_decocher_une_activite_confirme_les_autorisations_retirees`

- **Lot** : L11
- **Groupe** : navigateurs.
- **Règles protégées** :
  - `societe-et-etablissements.md` · Elles se cochent à la création de l'établissement,
  - `societe-et-etablissements.md` · « Revente d'articles » : produits suivis en
  - `societe-et-etablissements.md` · « Objets d'occasion », qui exige « Revente
- **Données de départ** :
  - `JeuDesEcransDuModule1` (en tête de ce fichier).
- **Geste** : C. Ferrand décoche « Revente d'articles » de `LYO` et clique « Enregistrer les activités » (écran
  `A-modification-decocher-revente`), clique « Annuler », recommence et confirme ; S. Haddad décoche « Objets
  d'occasion » de `VIN` (écran `A-modification-decocher-occasion`) et confirme.
- **Résultat attendu** :
  - La fenêtre nomme chaque compte et les autorisations qui seront retirées (D. Roux : 1 ; A. Vidal : 4 ; à `VIN` : T.
    Girard 1, L. Fontaine 1, décrit par « `autorisation.acces_a_tous_les_etablissements` (« Accès à tous les
    établissements de la société ») ») sans nommer un autre établissement ni un nombre d'établissements ; l'ouvrir et
    l'annuler : zéro requête réseau pendant le geste (compteur du harnais en navigateur), rien ne change.
  - Le bouton « Décocher et retirer ces autorisations » est le bouton principal vert (décision du coordinateur) : un
    seul appel au serveur, qui change des données retenues (le compte rendu du lot nomme ce geste) ; la fiche sans
    aucune activité est permise (« 0 cochée »).
  - Textes de la fenêtre : proposés, hors du catalogue (Entrée : leurs clés au catalogue avec la maquette).
- **Variantes d'isolation** : sans objet : la fenêtre ne lit que les affectations de l'établissement de la fiche.

### `tests/Browser/Etablissements/FicheDUnEtablissementTest` · `test_votre_vente_en_lecture_avec_un_lien_vers_l_equipe`

- **Lot** : L11 ; L12
- **Groupe** : navigateurs.
- **Règles protégées** :
  - `comptes-et-equipe.md` · « Je vends moi-même ici » : il
- **Données de départ** :
  - `JeuDesEcransDuModule1` (en tête de ce fichier).
- **Geste** : C. Ferrand lit « Votre vente » sur la fiche de `LYO` et suit son lien.
- **Résultat attendu** :
  - L'état de « Je vends moi-même ici » en lecture seule (décision du coordinateur), et un lien qui ouvre « Équipe de
    l'établissement » de `LYO`, où la case se coche ; aucune case sur la fiche.
- **Variantes d'isolation** : sans objet : la case ne lit que l'établissement de la fiche.

### `tests/Browser/Etablissements/FicheDUnEtablissementTest` · `test_administrateur_d_une_selection_en_lecture`

- **Lot** : L11
- **Groupe** : navigateurs.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Autorisé à créer les établissements (avec l'accès à
  - `isolation-et-lectures.md` · Une donnée d'un établissement qui dit quelque chose
  - `societe-et-etablissements.md` · Il a un code court, unique dans la
- **Données de départ** :
  - `JeuDesEcransDuModule1` (en tête de ce fichier).
- **Geste** : L. Ferrand ouvre la fiche de `FDF` et touche une tuile d'activité (écran C5).
- **Résultat attendu** :
  - Ses tuiles sont en lecture, sans « Enregistrer les activités » ; son code est verrouillé ; ni « Établissement
    principal » ni « Votre vente » ; « Enregistrer » (les autres champs) et « Fermer l'établissement » restent, comme
    l'image C5.
  - Toucher une tuile affiche en tête des activités, sans appel au serveur (zéro requête réseau pendant le geste
    (compteur du harnais en navigateur)), l'alerte que le serveur rend au geste : `refus.autorisation` (autorisation
    `acces_a_tous_les_etablissements`) ; le même geste envoyé par son adresse rend `refus.autorisation` (autorisation
    `acces_a_tous_les_etablissements`, « Votre compte n’a pas l’autorisation « Accès à tous les établissements de la
    société ». »), HTTP 403, rien n'est écrit (L. Ferrand a `societe.etablissements.gerer`, que le serveur contrôle
    d'abord, décision C5 du coordinateur).
  - L. Fontaine, `societe.etablissements.gerer` retirée, ouvre la fiche de `VIN` : le nom, le code, l'e-mail et le
    téléphone en lecture seule (`readonly`), sans « Enregistrer » ni « Enregistrer les activités », les tuiles
    désactivées, aucun geste dans le menu « ⋯ » ; ce qu'elle ne peut pas changer ne se montre jamais modifiable.
- **Variantes d'isolation** :
  - Ce test est lui-même la variante : un administrateur d'une sélection, puis un administrateur sans l'autorisation
    de gérer les établissements.

### `tests/Browser/Etablissements/FicheDUnEtablissementTest` · `test_activite_gardee_par_ses_documents`

- **Lot** : L17 ; L21 ajoute le code verrouillé par le premier document.
- **Groupe** : navigateurs.
- **Règles protégées** :
  - `societe-et-etablissements.md` · Elles se cochent à la création de l'établissement,
  - `societe-et-etablissements.md` · Il a un code court, unique dans la
- **Données de départ** :
  - `JeuDesEcransDuModule1` (en tête de ce fichier) ; une facture d'achat de `LYO` (dès L17), une facture numérotée
    (dès L21).
- **Geste** : C. Ferrand ouvre la fiche de `LYO` (écran C3) et touche « Revente d'articles ».
- **Résultat attendu** :
  - La tuile est verrouillée, « Utilisée par des documents », et le code aussi ; toucher la tuile dit le refus C3
    (Entrée : son message au catalogue avec le module qui le met en service) ; zéro requête réseau pendant le geste
    (compteur du harnais en navigateur).
- **Variantes d'isolation** : sans objet : la fiche ne lit que ses documents.

### `tests/Browser/Equipe/EquipeDeLEtablissementTest` · `test_comme_son_image_en_clair_et_en_sombre`

- **Lot** : L12
- **Groupe** : navigateurs.
- **Règles protégées** :
  - `ecrans.md` · Chaque écran, chaque fenêtre, chaque menu déroulant ouvert,
  - `CLAUDE.md` · 8. Écrans et gestes : pas de maquette,
  - `comptes-et-equipe.md` · Il ne se montre qu'à la personne, au
- **Données de départ** :
  - `JeuDesEcransDuModule1` (en tête de ce fichier) ; C. Ferrand dans le panneau de `LYO`.
- **Geste** : ouvrir « Équipe de l'établissement » (écran `B-equipe`) en mode clair puis sombre (par
  `prefers-color-scheme` et par `data-theme`), à 1280 puis à 390 pixels : la page est celle de l'image acceptée (mêmes
  blocs, mêmes textes, mêmes données), aucun défilement de côté à 390 pixels, aucun texte de la couleur de son fond,
  contraste AA (4,5:1 pour le texte, 3:1 pour les grands textes et les bordures utiles), mesuré sur chaque texte
  visible, menus, bulles et fenêtres ouverts compris.
- **Résultat attendu** :
  - M. Joseph, responsable, « + Télécharger les documents » ; D. Roux, vendeur, « 17 sur 51 », « Mot de passe : encore
    son identifiant » ; A. Vidal, observateur, « 8 sur 51 » ; l'interrupteur « Je vends moi-même ici » éteint ; chaque
    identifiant montré à C. Ferrand sur chaque carte ; aucune carte ne propose « Afficher l'identifiant » (geste de la
    seule fiche d'un compte) ; le panneau en indigo.
  - M. Joseph ouvre la même page : il voit son identifiant et ceux de D. Roux et d'A. Vidal, aucun autre.
- **Variantes d'isolation** :
  - Autre société : S. Haddad (Mobile Express) ouvre l'adresse de cette page de Maison Ferrand, avec son uuid :
    `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse qu'un uuid qui n'existe pas ; ni nom, ni
    code, ni territoire, ni menu de Maison Ferrand dans la barre latérale ni dans la page.

### `tests/Browser/Equipe/EquipeDeLEtablissementTest` · `test_je_vends_moi_meme_ici`

- **Lot** : L12 ; L24 ajoute la caisse ouverte (C1).
- **Groupe** : navigateurs.
- **Règles protégées** :
  - `comptes-et-equipe.md` · « Je vends moi-même ici » : il
  - `caisse-et-clotures.md` · Le propriétaire qui a coché « Je vends
  - `comptes-et-equipe.md` · Dans un établissement où elle n'est pas cochée,
- **Données de départ** :
  - `JeuDesEcransDuModule1` (en tête de ce fichier).
- **Geste** : C. Ferrand bascule l'interrupteur : la fenêtre s'ouvre (écran `B-cocher-je-vends`) ; « Annuler » ;
  recommence, tape un mauvais mot de passe (C2), puis le bon et clique « Cocher » ; puis décoche.
- **Résultat attendu** :
  - Ouvrir et annuler : zéro requête réseau pendant le geste (compteur du harnais en navigateur) ; mauvais mot de
    passe : `refus.mot_de_passe.incorrect` (« Le mot de passe est incorrect. ») sous le champ ; « Cocher » : un seul
    appel au serveur, qui change des données retenues (le compte rendu du lot nomme ce geste),
    `confirmation.etablissement.proprietaire_vend.coche` (« « Je vends moi-même ici » est cochée : vous vendez dans
    cet établissement. »), « Caisse » paraît au menu de `LYO` ; décocher :
    `confirmation.etablissement.proprietaire_vend.decoche` (« « Je vends moi-même ici » est décochée : vous ne vendez
    plus dans cet établissement. »).
  - Dès L24, décocher avec sa caisse ouverte : le refus C1 dans la carte du propriétaire (Entrée : son message au
    catalogue).
  - M. Joseph, D. Roux et A. Vidal ne voient pas l'interrupteur.
  - C. Ferrand dans le panneau de `GUS`, fermé : l'interrupteur est montré désactivé, sans geste ; le toucher
    n'appelle pas le serveur (zéro requête réseau pendant le geste (compteur du harnais en navigateur)).
- **Variantes d'isolation** : sans objet : la case ne lit que l'établissement du panneau.

### `tests/Browser/Equipe/EquipeDeLEtablissementTest` · `test_creer_un_compte_et_remettre_l_identifiant`

- **Lot** : L12
- **Groupe** : navigateurs.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Vendeurs et observateurs : seuls le propriétaire et
  - `comptes-et-equipe.md` · Premier mot de passe : un compte créé
  - `ecrans.md` · Après chaque enregistrement, l'écran revient à la liste
- **Données de départ** :
  - `JeuDesEcransDuModule1` (en tête de ce fichier).
- **Geste** : M. Joseph clique « Créer un compte », choisit « Vendeur », tape « Denis Roux » et enregistre.
- **Résultat attendu** :
  - un seul appel au serveur, qui change des données retenues (le compte rendu du lot nomme ce geste) ; la
    confirmation donne l'identifiant à remettre en main propre (`confirmation.compte.creer.vendeur` (« Vendeur Denis
    Roux créé. Son identifiant est <identifiant> ; c’est aussi son premier mot de passe, à lui remettre en main
    propre. »)) ; retour à l'équipe, la nouvelle carte avec « Mot de passe : encore son identifiant ».
- **Variantes d'isolation** :
  - Autre établissement : le formulaire de M. Joseph ne propose aucun autre établissement.

### `tests/Browser/Equipe/EquipeDeLEtablissementTest` · `test_suspendre_reactiver_retirer_et_reintegrer_un_vendeur`

- **Lot** : L12
- **Groupe** : navigateurs.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Un responsable gère (crée, coche, modifie, suspend, réactive,
  - `comptes-et-equipe.md` · Suspension et retrait : la suspension ou le
  - `ecrans.md` · Après chaque enregistrement, l'écran revient à la liste
  - `ecrans.md` · Un geste d'écran qui ne change que l'affichage
- **Données de départ** :
  - `JeuDesEcransDuModule1` (en tête de ce fichier) ; D. Roux connecté dans un second navigateur.
- **Geste** : M. Joseph ouvre le menu « ⋯ » de D. Roux, choisit « Suspendre », annule la fenêtre, recommence et
  confirme ; puis « Réactiver » ; puis « Retirer » et confirme ; puis « Réintégrer » sur la carte de D. Roux parmi les
  comptes retirés. Ensuite, pendant que sa page est ouverte, C. Ferrand suspend A. Vidal depuis un autre navigateur,
  et M. Joseph choisit « Suspendre » sur la carte d'A. Vidal, que sa page montre encore active.
- **Résultat attendu** :
  - Ouvrir le menu, ouvrir et annuler la fenêtre : zéro requête réseau pendant le geste (compteur du harnais en
    navigateur).
  - Chaque confirmation : un seul appel au serveur, qui change des données retenues (le compte rendu du lot nomme ce
    geste) ; « Suspendre » : `confirmation.compte.suspendre` (« Le compte est suspendu : il ne se connecte plus
    jusqu’à sa réactivation. »), la carte dit « Suspendu », et la page de D. Roux dans le second navigateur renvoie à
    la connexion à sa requête suivante ; « Réactiver » : `confirmation.compte.reactiver` (« Le compte est réactivé.
    »), la session fermée ne revient pas ; « Retirer » : `confirmation.compte.retirer` (« Le compte est retiré : il ne
    se connecte plus. ») ; « Réintégrer » : `confirmation.compte.reintegrer` (« Le compte est réintégré. ») ; après
    chaque geste, l'écran revient à l'équipe.
  - A. Vidal déjà suspendue par le propriétaire : `refus.comptes.pas_actif` (« Ce compte n’est pas actif. ») en alerte
    française à l'endroit du geste, rien n'est écrit ; la carte se relit et ne propose plus aucun geste de statut à M.
    Joseph (sa réactivation est une décision du propriétaire : `refus.comptes.decision_du_proprietaire` (« Le
    propriétaire a décidé du statut de ce compte : lui seul peut le changer. ») si M. Joseph l'envoie par l'adresse du
    geste).
- **Variantes d'isolation** :
  - Autre établissement : M. Joseph vise J. Marie-Rose (`FDF`) par l'adresse du geste : `page.introuvable` (« Page
    introuvable. »), HTTP 404, la même réponse qu'un uuid qui n'existe pas.
  - Autre compte : la suspension de D. Roux laisse ouverte la session d'A. Vidal, connectée en même temps.
  - Autre société : S. Haddad vise D. Roux par son uuid : `page.introuvable` (« Page introuvable. »), HTTP 404, la
    même réponse qu'un uuid qui n'existe pas.

### `tests/Browser/Equipe/EquipeDeLEtablissementTest` · `test_redonner_l_acces_present_puis_absent`

- **Lot** : L12
- **Groupe** : navigateurs.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Accès perdu : il se redonne par le
  - `comptes-et-equipe.md` · La personne présente tape elle-même son nouveau mot
  - `comptes-et-equipe.md` · Personne ne redonne l'accès du propriétaire : il
  - `comptes-et-equipe.md` · Il ne se montre qu'à la personne, au
- **Données de départ** :
  - `JeuDesEcransDuModule1` (en tête de ce fichier).
- **Geste** : M. Joseph choisit « Redonner l'accès » pour D. Roux, « présent » : D. Roux tape sur l'écran de M. Joseph
  un mot de passe de 7 caractères, puis un bon ; puis « Redonner l'accès » pour A. Vidal, « absente ». L. Ferrand
  redonne l'accès à J. Marie-Rose, « absente ».
- **Résultat attendu** :
  - Ouvrir la fenêtre et choisir présent ou absent : zéro requête réseau pendant le geste (compteur du harnais en
    navigateur).
  - 7 caractères : `refus.mot_de_passe.trop_court` (« Le mot de passe doit compter au moins 8 caractères. ») sous le
    champ, bordé de rouge ; rien n'est écrit.
  - Le bon : un seul appel au serveur, qui change des données retenues (le compte rendu du lot nomme ce geste) ;
    `confirmation.compte.redonner_acces.present` (« L’accès de D. Roux est redonné avec le mot de passe choisi devant
    vous ; toutes ses sessions sont fermées. ») ; le mot de passe tapé ne s'affiche jamais.
  - A. Vidal absente : un seul appel au serveur, qui change des données retenues (le compte rendu du lot nomme ce
    geste) ; `confirmation.compte.redonner_acces.absent` (« L’accès de A. Vidal est redonné : son mot de passe est de
    nouveau son identifiant, <identifiant>, et toutes ses sessions sont fermées. ») ; sa carte dit « Mot de passe :
    encore son identifiant ».
  - L. Ferrand (`societe.acces.redonner`) : un seul appel au serveur, qui change des données retenues (le compte rendu
    du lot nomme ce geste) ; l'identifiant de J. Marie-Rose ne lui est montré que dans la confirmation de ce geste,
    inscrit au journal d'audit.
  - C. Ferrand ne voit « Redonner l'accès » sur aucune carte du propriétaire : personne ne redonne l'accès du
    propriétaire.
- **Variantes d'isolation** :
  - Autre établissement : M. Joseph vise P. Lucien (`FDF`) par l'adresse du geste : `page.introuvable` (« Page
    introuvable. »), HTTP 404, la même réponse qu'un uuid qui n'existe pas.
  - Autre compte : le mot de passe tapé pour D. Roux ne change que son compte ; celui de M. Joseph reste le sien.
  - Autre société : S. Haddad vise D. Roux par son uuid : `page.introuvable` (« Page introuvable. »), HTTP 404, la
    même réponse qu'un uuid qui n'existe pas.

### `tests/Browser/Equipe/EquipeDeLEtablissementTest` · `test_nommer_responsable`

- **Lot** : L12
- **Groupe** : navigateurs.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Responsables : un établissement peut en avoir plusieurs,
  - `comptes-et-equipe.md` · Il ne nomme et ne retire les responsables
  - `ecrans.md` · Après chaque enregistrement, l'écran revient à la liste
  - `ecrans.md` · Un geste d'écran qui ne change que l'affichage
- **Données de départ** :
  - `JeuDesEcransDuModule1` (en tête de ce fichier).
- **Geste** : C. Ferrand ouvre le menu « ⋯ » d'A. Vidal, choisit « Nommer responsable », annule, recommence et
  confirme. Puis, pendant que sa page est ouverte, M. Joseph suspend D. Roux depuis un autre navigateur, et C. Ferrand
  choisit « Nommer responsable » sur D. Roux, que sa page montre encore actif. L. Fontaine nomme R. Diallo responsable
  de `MTR`.
- **Résultat attendu** :
  - Ouvrir le menu, ouvrir et annuler la fenêtre : zéro requête réseau pendant le geste (compteur du harnais en
    navigateur).
  - A. Vidal : un seul appel au serveur, qui change des données retenues (le compte rendu du lot nomme ce geste) ;
    `confirmation.compte.nommer_responsable` (« Le compte est nommé responsable de l’établissement. ») ; elle est
    responsable de `LYO` à côté de M. Joseph (un établissement peut en avoir plusieurs) ; M. Joseph ne voit plus aucun
    geste de statut sur elle ; retour à l'équipe.
  - D. Roux suspendu entre-temps : `refus.comptes.pas_actif` (« Ce compte n’est pas actif. ») en alerte française à
    l'endroit du geste, rien n'est écrit, la carte se relit.
  - L. Fontaine : un seul appel au serveur, qui change des données retenues (le compte rendu du lot nomme ce geste) ;
    S. Haddad en est prévenu (notification).
  - Attend l'écran de la maquette : l'« À faire » du tableau de bord, où le propriétaire annule ou garde la nomination
    d'un administrateur ; ces deux gestes se testent en navigateur avec son module.
- **Variantes d'isolation** :
  - Autre établissement : L. Ferrand, sans « Responsables : nommer et retirer… », ne voit pas « Nommer responsable »
    sur J. Marie-Rose (`GestesMontresEtAcceptesTest`) ; M. Joseph ne voit aucune carte de `FDF`.
  - Autre société : S. Haddad vise A. Vidal par son uuid : `page.introuvable` (« Page introuvable. »), HTTP 404, la
    même réponse qu'un uuid qui n'existe pas.

### `tests/Browser/Equipe/EquipeDeLEtablissementTest` · `test_menu_d_un_membre_selon_les_gestes_acceptes`

- **Lot** : L12
- **Groupe** : navigateurs.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Un responsable gère (crée, coche, modifie, suspend, réactive,
  - `comptes-et-equipe.md` · Personne ne modifie ses propres droits ni ceux
  - `ecrans.md` · Un geste d'écran qui ne change que l'affichage
- **Données de départ** :
  - `JeuDesEcransDuModule1` (en tête de ce fichier).
- **Geste** : M. Joseph ouvre le menu « ⋯ » de sa propre carte, puis de D. Roux ; S. Haddad celui de H. Perrin dans
  `MTR`, L. Fontaine aussi.
- **Résultat attendu** :
  - Ouvrir un menu : zéro requête réseau pendant le geste (compteur du harnais en navigateur).
  - Sa propre carte : ni « Suspendre », ni « Retirer », ni « Redonner l'accès » ; D. Roux : « Rôle et autorisations »,
    « Suspendre », « Retirer », « Redonner l'accès » ; L. Fontaine sur H. Perrin : « Retirer de la société » et «
    Redonner l'accès », tous deux acceptés par le serveur (voir `GestesMontresEtAcceptesTest`).
- **Variantes d'isolation** :
  - Autre établissement : M. Joseph ne voit aucune carte de `FDF`.

### `tests/Browser/Equipe/EquipeDeLEtablissementTest` · `test_recherche_nom_ou_identifiant_sans_appel`

- **Lot** : L12
- **Groupe** : navigateurs.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Il ne se montre qu'à la personne, au
  - `ecrans.md` · Une liste charge les lignes de sa période,
  - `comptes-et-equipe.md` · La recherche d'un compte par son identifiant ne
- **Données de départ** :
  - `JeuDesEcransDuModule1` (en tête de ce fichier).
- **Geste** : M. Joseph tape « Roux », puis l'identifiant de D. Roux, puis celui de L. Ferrand, dans « Nom ou
  identifiant ».
- **Résultat attendu** :
  - D. Roux trouvé par son nom et par son identifiant ; l'identifiant de L. Ferrand ne trouve personne, comme un
    identifiant absent ; zéro requête réseau pendant le geste (compteur du harnais en navigateur).
- **Variantes d'isolation** :
  - Autre société : un identifiant d'un compte de Mobile Express ne trouve personne.

### `tests/Browser/Equipe/RoleEtAutorisationsTest` · `test_comme_ses_images_en_clair_et_en_sombre`

- **Lot** : L12
- **Groupe** : navigateurs.
- **Règles protégées** :
  - `ecrans.md` · Chaque écran, chaque fenêtre, chaque menu déroulant ouvert,
  - `CLAUDE.md` · 8. Écrans et gestes : pas de maquette,
  - `ecrans.md` · Les quantités de produits s'affichent et se saisissent
- **Données de départ** :
  - `JeuDesEcransDuModule1` (en tête de ce fichier).
- **Geste** : C. Ferrand ouvre le tiroir de D. Roux (écran `B-autorisations-vendeur`), puis d'A. Vidal
  (`B-autorisations-observateur`) ; S. Haddad celui de T. Girard (`B-autorisations-vendeur-occasion`) en mode clair
  puis sombre (par `prefers-color-scheme` et par `data-theme`), à 1280 puis à 390 pixels : la page est celle de
  l'image acceptée (mêmes blocs, mêmes textes, mêmes données), aucun défilement de côté à 390 pixels, aucun texte de
  la couleur de son fond, contraste AA (4,5:1 pour le texte, 3:1 pour les grands textes et les bordures utiles),
  mesuré sur chaque texte visible, menus, bulles et fenêtres ouverts compris.
- **Résultat attendu** :
  - Le rôle en deux tuiles ; « 17 sur 51 » et « Comme le modèle Vendeur » ; « 8 sur 51 » ; « 18 sur 52 » et « + 1 de
    plus que le modèle Vendeur » ; les groupes et leurs comptes ; un point sur chaque case précochée par le modèle ;
    les compteurs entiers ; les libellés des autorisations sont ceux du référentiel.
- **Variantes d'isolation** :
  - Autre société : S. Haddad (Mobile Express) ouvre l'adresse de cette page de Maison Ferrand, avec son uuid :
    `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse qu'un uuid qui n'existe pas ; ni nom, ni
    code, ni territoire, ni menu de Maison Ferrand dans la barre latérale ni dans la page.

### `tests/Browser/Equipe/RoleEtAutorisationsTest` · `test_cocher_chercher_revenir_au_modele_sans_appel_puis_enregistrer`

- **Lot** : L12
- **Groupe** : navigateurs.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Pour eux, le rôle n'est qu'un modèle qui
  - `comptes-et-equipe.md` · « Tableau de bord : voir les graphiques
  - `comptes-et-equipe.md` · « Charges : déposer mes notes de frais
  - `ecrans.md` · Un geste d'écran qui ne change que l'affichage
- **Données de départ** :
  - `JeuDesEcransDuModule1` (en tête de ce fichier).
- **Geste** : C. Ferrand, dans le tiroir de D. Roux, coche et décoche des puces, tape « fact » dans « Chercher une
  autorisation », passe à la tuile « Observateur » puis revient, touche une case verrouillée, clique « Revenir au
  modèle », « Annuler » ; recommence et clique « Enregistrer ».
- **Résultat attendu** :
  - Chaque geste avant « Enregistrer » : zéro requête réseau pendant le geste (compteur du harnais en navigateur) ; le
    compteur suit en direct (« 18 sur 51 ») ; une case verrouillée dit `refus.autorisations.jamais_au_vendeur` (« Les
    graphiques du tableau de bord et l’ajout de charges ne se cochent jamais à un vendeur ni à un observateur. »)
    (pour A. Vidal, « Déposer mes notes de frais » dit `refus.autorisations.notes_de_frais_de_l_observateur` (« Un
    observateur ne dépose pas de notes de frais. »)) ; « Annuler » ne garde rien.
  - « Enregistrer » : un seul appel au serveur, qui change des données retenues (le compte rendu du lot nomme ce
    geste) (une seule écriture pour toute la grille), `confirmation.autorisations.cocher` (« Les autorisations sont
    enregistrées. »).
- **Variantes d'isolation** : sans objet : le tiroir ne lit que l'affectation du compte.

### `tests/Browser/Equipe/RoleEtAutorisationsTest` · `test_denominateur_compte_les_autorisations_de_l_etablissement`

- **Lot** : L12
- **Groupe** : navigateurs.
- **Règles protégées** :
  - `comptes-et-equipe.md` · « Livre de police : inscrire un rachat
  - `societe-et-etablissements.md` · Les autorisations d'établissement se rangent en deux familles,
- **Données de départ** :
  - `JeuDesEcransDuModule1` (en tête de ce fichier).
- **Geste** : lire le dénominateur du tiroir à `LYO` et à `VIN`.
- **Résultat attendu** :
  - 51 à `LYO`, où « Livre de police : inscrire un rachat » n'a pas d'objet ; 52 à `VIN` ; la bulle du rôle dit que le
    rôle n'est qu'un modèle et qu'un vendeur devient responsable par « Nommer responsable »
    (`refus.comptes.nommer_par_son_geste` (« Un vendeur ou un observateur devient responsable par « Nommer responsable
    ». »)).
- **Variantes d'isolation** : sans objet : le dénominateur ne lit que l'établissement du tiroir.

### `tests/Browser/Comptes/PageComptesTest` · `test_dans_le_style_de_la_maquette_unique`

- **Lot** : L12
- **Groupe** : navigateurs.
- **Règles protégées** :
  - `ecrans.md` · Chaque écran, chaque fenêtre, chaque menu déroulant ouvert,
  - `CLAUDE.md` · 8. Écrans et gestes : pas de maquette,
  - `isolation-et-lectures.md` · la liste et le tableau de bord des
  - `comptes-et-equipe.md` · Il ne se montre qu'à la personne, au
  - `comptes-et-equipe.md` · La recherche d'un compte par son identifiant ne
- **Données de départ** :
  - `JeuDesEcransDuModule1` (en tête de ce fichier).
- **Geste** : C. Ferrand, puis L. Ferrand, ouvrent « Comptes » en mode clair puis sombre (par `prefers-color-scheme`
  et par `data-theme`), à 1280 puis à 390 pixels : aucun défilement de côté à 390 pixels, aucun texte de la couleur de
  son fond, contraste AA (4,5:1 pour le texte, 3:1 pour les grands textes et les bordures utiles), mesuré sur chaque
  texte visible, menus, bulles et fenêtres ouverts compris.
- **Résultat attendu** :
  - La page est dans le style de la maquette unique (tableaux `fi-ta`, `fiPage`, `fiSec`), que `ecrans.md` garde pour
    cet écran : aucune image nouvelle n'est attendue (décision du coordinateur du 08/12/2026) ; C. Ferrand voit tous
    les comptes et « Créer un administrateur » ; L. Ferrand ne voit que les comptes de sa portée (`FDF`) et les
    administrateurs, sans autre identifiant que le sien, et sans bouton « Créer un administrateur » ; dans « Nom, rôle
    ou identifiant », l'identifiant de P. Lucien ne trouve personne, le sien la trouve (zéro requête réseau pendant le
    geste (compteur du harnais en navigateur)).
- **Variantes d'isolation** :
  - Autre société : S. Haddad (Mobile Express) ouvre l'adresse de cette page de Maison Ferrand, avec son uuid :
    `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse qu'un uuid qui n'existe pas ; ni nom, ni
    code, ni territoire, ni menu de Maison Ferrand dans la barre latérale ni dans la page.
  - Autre établissement : L. Ferrand ne voit aucun compte de `LYO`.

### `tests/Browser/Comptes/PageComptesTest` · `test_creer_un_administrateur`

- **Lot** : L12
- **Groupe** : navigateurs.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Administrateurs : seul le propriétaire les crée et
  - `paiements-et-avoirs.md` · Demandes répétées : chaque émission, vente à la
  - `ecrans.md` · Après chaque enregistrement, l'écran revient à la liste
- **Données de départ** :
  - `JeuDesEcransDuModule1` (en tête de ce fichier).
- **Geste** : C. Ferrand clique « Créer un administrateur », laisse le nom vide et enregistre ; tape « Inès Bernard »,
  choisit « Une sélection » sans établissement et enregistre ; coche `FDF` et `MAR` et enregistre d'un double clic.
- **Résultat attendu** :
  - Ouvrir la fenêtre, choisir la portée, cocher : zéro requête réseau pendant le geste (compteur du harnais en
    navigateur).
  - Nom vide : `refus.comptes.nom_obligatoire` (« Le nom est obligatoire. ») sous le champ ; sélection vide :
    `refus.administrateurs.portee_vide` (« Choisissez au moins un établissement. ») ; rien n'est écrit.
  - Le double clic : une seule demande change des données retenues (le compte rendu du lot nomme ce geste) ; si un
    second envoi part, il porte le même jeton et reçoit la même réponse sans rien écrire (un seul compte, une seule
    entrée au journal d'audit) ; `confirmation.administrateur.creer` (« Administrateur Inès Bernard créé. Son
    identifiant est <identifiant> ; c’est aussi son premier mot de passe, à lui remettre en main propre. ») ; retour à
    « Comptes », la nouvelle ligne avec sa portée (`FDF`, `MAR`).
- **Variantes d'isolation** :
  - Autre compte : L. Ferrand ne voit pas « Créer un administrateur » ; le geste envoyé par son adresse rend
    `refus.autorisation` (autorisation `proprietaire`, « Votre compte n’a pas l’autorisation « Propriétaire de la
    société ». »), HTTP 403, rien n'est créé.
  - Autre société : S. Haddad ne voit jamais Inès Bernard ; son identifiant ne trouve personne dans Mobile Express.

### `tests/Browser/Comptes/FicheDUnCompteTest` · `test_dans_le_style_de_la_maquette_unique_avec_ses_gestes`

- **Lot** : L12
- **Groupe** : navigateurs.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Administrateurs : seul le propriétaire les crée et
  - `comptes-et-equipe.md` · Changement de rôle : il garde le compte,
  - `comptes-et-equipe.md` · Il ne se montre qu'à la personne, au
- **Données de départ** :
  - `JeuDesEcransDuModule1` (en tête de ce fichier).
- **Geste** : C. Ferrand ouvre la fiche de L. Ferrand, puis de D. Roux en mode clair puis sombre (par
  `prefers-color-scheme` et par `data-theme`), à 1280 puis à 390 pixels : aucun défilement de côté à 390 pixels, aucun
  texte de la couleur de son fond, contraste AA (4,5:1 pour le texte, 3:1 pour les grands textes et les bordures
  utiles), mesuré sur chaque texte visible, menus, bulles et fenêtres ouverts compris.
- **Résultat attendu** :
  - La fiche est dans le style de la maquette unique (tableaux `fi-ta`, `fiPage`, `fiSec`), que `ecrans.md` garde pour
    cet écran : aucune image nouvelle n'est attendue (décision du coordinateur du 08/12/2026) ; son menu « ⋯ » («
    Gestes du compte ») montre, chacun seulement quand la garde de son geste le permet (`Autorisations::gestesSur`), «
    Nommer responsable », « Redonner l'accès », « Afficher l'identifiant », « Suspendre », « Réactiver », « Réintégrer
    » et, à part, « Retirer de la société » ; une fiche sans geste permis n'a pas de menu ; la fiche d'un vendeur,
    d'un observateur ou d'un responsable a le bouton « Équipe de l'établissement ».
  - La carte « Le compte » : Nom, Identifiant de connexion, Rôle, Établissements, Statut, Connexion, « Mot de passe »
    (« Encore son identifiant » ou « Choisi par la personne ») pour le propriétaire seul, E-mail quand il existe.
  - Attend l'écran de la maquette (I2 de `en-cours/MODULE-1.md`) : « Modifier la portée et les autorisations de
    société » d'un administrateur (`administrateur.portee` et `compte.modifier`) et le passage d'un membre à
    administrateur ; « Transmettre la propriété » reste sur sa transition (module suivant).
  - La ligne « Identifiant de connexion » montre l'identifiant à qui le lit (C. Ferrand, pour chaque compte), « — » à
    tout autre ; « Afficher l'identifiant » n'est que dans le menu « ⋯ » de la fiche, jamais sur une carte de
    l'équipe.
- **Variantes d'isolation** :
  - Autre société : S. Haddad (Mobile Express) ouvre l'adresse de cette page de Maison Ferrand, avec son uuid :
    `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse qu'un uuid qui n'existe pas ; ni nom, ni
    code, ni territoire, ni menu de Maison Ferrand dans la barre latérale ni dans la page.

### `tests/Browser/Comptes/FicheDUnCompteTest` · `test_modifier_la_portee_et_les_autorisations_de_societe`

- **Lot** : L12
- **Groupe** : navigateurs.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Administrateurs : seul le propriétaire les crée et
  - `comptes-et-equipe.md` · Les comptes d'un établissement cédé ou fermé définitivement
- **Données de départ** :
  - `JeuDesEcransDuModule1` (en tête de ce fichier).
- **Geste** : C. Ferrand ouvre « Modifier la portée et les autorisations de société » de L. Ferrand, coche `MAR` et
  `GUS` (fermé), coche « Responsables : nommer et retirer… », puis enregistre.
- **Résultat attendu** :
  - Attend l'écran de la maquette (I2 de `en-cours/MODULE-1.md`) : le geste `administrateur.portee` est dans la base
    de la maquette, son écran est à remettre ; ce test se code sur l'écran accepté.
  - Cocher dans la fenêtre : zéro requête réseau pendant le geste (compteur du harnais en navigateur) ; enregistrer :
    un seul appel au serveur, qui change des données retenues (le compte rendu du lot nomme ce geste) ; la portée
    garde `GUS` fermé (modifiable, décision du coordinateur) ; les autorisations de la société qui demandent l'accès à
    tous ne se proposent pas pour une sélection ; L. Ferrand ne voit pas ce geste sur sa propre fiche.
- **Variantes d'isolation** : sans objet : la fiche ne lit que le compte visé.

### `tests/Browser/Comptes/FicheDUnCompteTest` · `test_changer_de_role`

- **Lot** : L12
- **Groupe** : navigateurs.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Changement de rôle : il garde le compte,
  - `comptes-et-equipe.md` · Un vendeur devient responsable de son établissement ou
  - `comptes-et-equipe.md` · Les comptes d'un établissement cédé ou fermé définitivement
- **Données de départ** :
  - `JeuDesEcransDuModule1` (en tête de ce fichier) ; `GUS` fermé avec un vendeur.
- **Geste** : C. Ferrand ouvre « Rôle et autorisations » de D. Roux, choisit la tuile « Observateur », puis « Changer
  le rôle » ; puis envoie le rôle « responsable » par la route du geste ; puis fait de même pour le vendeur de `GUS`.
- **Résultat attendu** :
  - Le panneau n'offre que les tuiles « Vendeur » et « Observateur » ; sa bulle dit qu'un vendeur ou un observateur
    devient responsable par « Nommer responsable ».
  - Vendeur → observateur : un seul appel au serveur, qui change des données retenues (le compte rendu du lot nomme ce
    geste), `confirmation.compte.modifier` (« Le rôle du compte est modifié. »).
  - « responsable » envoyé à la route : `refus.comptes.nommer_par_son_geste` (« Un vendeur ou un observateur devient
    responsable par « Nommer responsable ». ») ; vendeur de `GUS` fermé : `refus.comptes.etablissement_ferme` (« Cet
    établissement est fermé : son équipe ne change plus. ») ; rien n'est changé.
  - Attend l'écran de la maquette (I2 de `en-cours/MODULE-1.md`) : le passage d'un membre à administrateur d'une
    sélection, sa portée choisie dans la même fenêtre.
- **Variantes d'isolation** : sans objet : le rôle ne lit que le compte visé.

### `tests/Browser/Comptes/FicheDUnCompteTest` · `test_afficher_l_identifiant_par_un_administrateur`

- **Lot** : L12
- **Groupe** : navigateurs.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Il ne se montre qu'à la personne, au
  - `comptes-et-equipe.md` · Un administrateur ne demande à voir que l'identifiant
  - `ecrans.md` · Un geste d'écran qui ne change que l'affichage
- **Données de départ** :
  - `JeuDesEcransDuModule1` (en tête de ce fichier) ; A. Morin (vendeur de `PAR`, jamais connecté) a encore son
    identifiant pour mot de passe ; T. Girard (vendeur de `VIN`) a choisi le sien.
- **Geste** : L. Fontaine ouvre la fiche de T. Girard, ouvre le menu « ⋯ », choisit « Afficher l'identifiant » : la
  fenêtre s'ouvre ; elle l'annule, recommence et clique « Afficher l'identifiant » ; puis recharge la fiche ; puis
  fait de même sur la fiche d'A. Morin ; S. Haddad ouvre ensuite les fiches et sa cloche.
- **Résultat attendu** :
  - Avant le geste, la ligne « Identifiant de connexion » dit « — », et l'identifiant n'est pas dans le HTML.
  - Ouvrir le menu, ouvrir et annuler la fenêtre : zéro requête réseau pendant le geste (compteur du harnais en
    navigateur) ; la fenêtre, titrée « Afficher l'identifiant » avec le nom du compte, dit « Votre demande s’inscrit
    au journal d’audit. Si le mot de passe de ce compte est encore son identifiant, le propriétaire en est prévenu. ».
  - « Afficher l'identifiant » : un seul appel au serveur, qui change des données retenues (le compte rendu du lot
    nomme ce geste) ; la confirmation brève dit `confirmation.compte.afficher_identifiant` (« Identifiant de T. Girard
    : 90437215. Votre demande est inscrite au journal d’audit. ») ; la fenêtre se ferme ; la fiche rechargée dit de
    nouveau « — » : la page ne garde pas l'identifiant.
  - T. Girard : aucune notification ; A. Morin : la cloche de S. Haddad montre `notification.identifiant_affiche` («
    L. Fontaine a affiché l’identifiant de A. Morin, dont le mot de passe est encore l’identifiant. »), sans
    l'identifiant.
  - S. Haddad lit les deux identifiants sans geste, et ne voit pas « Afficher l'identifiant » ; H. Perrin lit celui de
    R. Diallo, vendeur de `MTR`, sans geste, depuis l'équipe de son panneau.
- **Variantes d'isolation** :
  - Autre établissement : H. Perrin ne lit ni l'identifiant de T. Girard (`VIN`) ni sa fiche.
  - Autre compte : L. Fontaine ne voit « Afficher l'identifiant » ni sur sa propre fiche, ni sur celle de S. Haddad ;
    sa demande ne change aucun compte.

### `tests/Browser/Comptes/GestesMontresEtAcceptesTest` · `test_chaque_geste_montre_est_accepte_et_chaque_geste_accepte_est_montre`

- **Lot** : L12 ; L11 ajoute les gestes des établissements.
- **Groupe** : navigateurs.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Un responsable gère (crée, coche, modifie, suspend, réactive,
  - `comptes-et-equipe.md` · Personne ne modifie ses propres droits ni ceux
  - `comptes-et-equipe.md` · Il ne suspend, ne réactive ni ne rétrograde
  - `comptes-et-equipe.md` · Il ne crée, ne nomme ni ne retire
  - `comptes-et-equipe.md` · Il ne crée ni ne gère jamais les
  - `comptes-et-equipe.md` · Il ne nomme et ne retire les responsables
  - `ecrans.md` · Écrans : une erreur métier s'affiche partout en
- **Données de départ** :
  - `JeuDesEcransDuModule1` (en tête de ce fichier).
  - Fournisseur de données : chaque paire (lecteur, compte visé) et (lecteur, établissement) de Maison Ferrand et de
    Mobile Express, et chaque geste de compte (nommer responsable, redonner l'accès, suspendre, réactiver, retirer,
    réintégrer, rôle et autorisations, changer de rôle, afficher l'identifiant), d'établissement (créer un compte de
    chaque rôle, modifier le nom, le code, activités, fermer, rouvrir, « Je vends moi-même ici ») et de la société
    (créer un établissement).
- **Geste** : pour chaque cas, lire si l'écran (« Équipe de l'établissement », fiche d'un compte, carte et fiche d'un
  établissement, « Établissements ») montre le geste, puis appeler le serveur dans une transaction annulée.
- **Résultat attendu** :
  - Montré si et seulement si accepté ; l'écran et le serveur lisent les mêmes gardes (les gestes sur un compte, les
    cases modifiables, les gestes sur un établissement et ceux de la société, comme `Autorisations.gestesSur`,
    `casesModifiables`, `gestesSurLEtablissement` et `gestesDeLaSociete` de la maquette), jamais le nom du rôle ;
    `GestesProposesTest` le prouve sur les routes, ce test sur les pages.
  - « Afficher l'identifiant » n'est montré que sur la fiche d'un compte, jamais sur une carte de l'équipe ; « Créer
    un compte » de L. Fontaine ne propose que « Responsable » (un vendeur ou un observateur se crée par le
    propriétaire ou un responsable) ; L. Fontaine, `societe.etablissements.gerer` retirée, ne voit ni le bouton «
    Créer un établissement » ni sa page (`page.pas_ouverte` (« Cette page n’est pas ouverte à votre compte. »), HTTP
    403).
  - Cas de la revue indépendante, chacun nommé : M. Joseph sur sa carte (rien de son statut) ; M. Joseph sur A. Vidal
    nommée responsable (rien) ; L. Ferrand sur P. Lucien (pas « Redonner l'accès » s'il est refusé) et sur J.
    Marie-Rose (ni « Nommer responsable », ni « Suspendre », ni « Retirer ») ; L. Fontaine sur T. Girard, H. Perrin,
    E. Caron (suspendu) et B. Lemaire (retiré), selon le serveur ; L. Fontaine voit « Retirer de la société » sur H.
    Perrin ; L. Ferrand voit « Fermer l'établissement » sur `FDF` et rien qui demande l'accès à tous (activités,
    code).
- **Variantes d'isolation** :
  - Ce test est lui-même la variante : chaque compte de chaque société, sur chaque compte visible.

### `tests/Browser/Audit/JournalDAuditTest` · `test_dans_le_style_de_la_maquette_unique`

- **Lot** : L05 ; L12 ajoute la demande de voir un identifiant.
- **Groupe** : navigateurs.
- **Règles protégées** :
  - `ecrans.md` · Chaque écran, chaque fenêtre, chaque menu déroulant ouvert,
  - `CLAUDE.md` · 8. Écrans et gestes : pas de maquette,
  - `emails-audit-fichiers.md` · Journal d'audit : les opérations importantes (factures, paiements,
  - `comptes-et-equipe.md` · Il ne se montre qu'à la personne, au
  - `comptes-et-equipe.md` · Un administrateur ne demande à voir que l'identifiant
- **Données de départ** :
  - `JeuDesEcransDuModule1` (en tête de ce fichier) ; des entrées de chaque geste du module 1.
- **Geste** : C. Ferrand ouvre le « Journal d'audit » en mode clair puis sombre (par `prefers-color-scheme` et par
  `data-theme`), à 1280 puis à 390 pixels : aucun défilement de côté à 390 pixels, aucun texte de la couleur de son
  fond, contraste AA (4,5:1 pour le texte, 3:1 pour les grands textes et les bordures utiles), mesuré sur chaque texte
  visible, menus, bulles et fenêtres ouverts compris.
- **Résultat attendu** :
  - La page est dans le style de la maquette unique (tableaux `fi-ta`, `fiPage`, `fiSec`), que `ecrans.md` garde pour
    cet écran : aucune image nouvelle n'est attendue (décision du coordinateur du 08/12/2026) ; chaque entrée : heure
    de Paris, auteur et son nom figé, action, cible, valeur avant et après ; jamais un identifiant ni un mot de passe.
  - Une demande de voir un identifiant se lit « Identifiant affiché », catégorie « Accès », avec l'auteur et le compte
    visé ; ses valeurs avant et après disent « Aucune » : l'identifiant n'y est pas.
- **Variantes d'isolation** :
  - Autre société : S. Haddad (Mobile Express) ouvre l'adresse de cette page de Maison Ferrand, avec son uuid :
    `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse qu'un uuid qui n'existe pas ; ni nom, ni
    code, ni territoire, ni menu de Maison Ferrand dans la barre latérale ni dans la page.

### `tests/Browser/Audit/JournalDAuditTest` · `test_deplier_une_entree_sans_appel_et_heure_repetee`

- **Lot** : L05
- **Groupe** : navigateurs.
- **Règles protégées** :
  - `outillage.md` · Heure répétée : le journal des événements et
  - `ecrans.md` · Un geste d'écran qui ne change que l'affichage
- **Données de départ** :
  - `JeuDesEcransDuModule1` (en tête de ce fichier) ; deux entrées à 2027-10-31T00:30:00Z et 2027-10-31T01:30:00Z.
- **Geste** : C. Ferrand déplie une entrée, la replie, puis lit les deux entrées de l'heure répétée.
- **Résultat attendu** :
  - Déplier et replier : zéro requête réseau pendant le geste (compteur du harnais en navigateur) ; « 02:30 (heure
    d'été) » et « 02:30 (heure d'hiver) ».
- **Variantes d'isolation** : sans objet : l'affichage ne lit que l'entrée.

### `tests/Browser/Audit/JournalDAuditTest` · `test_ouvert_au_seul_proprietaire`

- **Lot** : L05
- **Groupe** : navigateurs.
- **Règles protégées** :
  - `comptes-et-equipe.md` · Gestes réservés au propriétaire : connecter la plateforme
  - `ecrans.md` · Le menu de l'espace de la société ne
  - `ecrans.md` · Un écran de l'espace courant que le compte
- **Données de départ** :
  - `JeuDesEcransDuModule1` (en tête de ce fichier).
- **Geste** : L. Fontaine, puis M. Joseph, ouvrent l'adresse du journal d'audit.
- **Résultat attendu** :
  - L. Fontaine : `page.pas_ouverte` (« Cette page n’est pas ouverte à votre compte. »), HTTP 403 ; M. Joseph, dont
    l'espace n'est pas celui de la société : `page.pas_ouverte` (« Cette page n’est pas ouverte à votre compte. »),
    HTTP 403 ; aucun menu ne propose l'écran.
- **Variantes d'isolation** :
  - Autre société : S. Haddad (Mobile Express) ouvre l'adresse de cette page de Maison Ferrand, avec son uuid :
    `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse qu'un uuid qui n'existe pas ; ni nom, ni
    code, ni territoire, ni menu de Maison Ferrand dans la barre latérale ni dans la page.

### `tests/Browser/Etablissements/LaSocieteTest` · `test_ne_nomme_aucun_autre_etablissement`

- **Lot** : L11
- **Groupe** : navigateurs.
- **Règles protégées** :
  - `isolation-et-lectures.md` · Une donnée d'un établissement qui dit quelque chose
  - `CLAUDE.md` · Aucun écran ni aucun message du panneau d'un
  - `societe-et-etablissements.md` · Les deux types de société et les six
- **Données de départ** :
  - `JeuDesEcransDuModule1` (en tête de ce fichier).
- **Geste** : M. Joseph ouvre « La société » dans le panneau de `LYO` en mode clair puis sombre (par
  `prefers-color-scheme` et par `data-theme`), à 1280 puis à 390 pixels : aucun défilement de côté à 390 pixels, aucun
  texte de la couleur de son fond, contraste AA (4,5:1 pour le texte, 3:1 pour les grands textes et les bordures
  utiles), mesuré sur chaque texte visible, menus, bulles et fenêtres ouverts compris.
- **Résultat attendu** :
  - Le type d'activité dit « Entreprise » (S135) ; la page ne nomme, ne compte ni ne classe aucun autre établissement
    (ni « principal », ni rang, ni nombre).
- **Variantes d'isolation** :
  - Autre société : S. Haddad (Mobile Express) ouvre l'adresse de cette page de Maison Ferrand, avec son uuid :
    `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse qu'un uuid qui n'existe pas ; ni nom, ni
    code, ni territoire, ni menu de Maison Ferrand dans la barre latérale ni dans la page.

### `tests/Browser/Coquille/TableauDeBordDeLaSocieteTest` · `test_membres_et_etablissements_limites_a_la_portee`

- **Lot** : L06
- **Groupe** : navigateurs.
- **Règles protégées** :
  - `isolation-et-lectures.md` · Espace d'administration, pour le propriétaire et, dans sa
  - `isolation-et-lectures.md` · la liste et le tableau de bord des
  - `isolation-et-lectures.md` · Une donnée d'un établissement qui dit quelque chose
- **Données de départ** :
  - `JeuDesEcransDuModule1` (en tête de ce fichier).
- **Geste** : C. Ferrand, puis L. Ferrand, ouvrent le tableau de bord de l'espace de la société.
- **Résultat attendu** :
  - C. Ferrand : les cinq établissements et leurs membres ; L. Ferrand : `FDF` et ses membres seulement, sans «
    principal » ni nombre d'établissements.
- **Variantes d'isolation** :
  - Autre société : S. Haddad (Mobile Express) ouvre l'adresse de cette page de Maison Ferrand, avec son uuid :
    `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse qu'un uuid qui n'existe pas ; ni nom, ni
    code, ni territoire, ni menu de Maison Ferrand dans la barre latérale ni dans la page.

### `tests/Browser/Equipe/PostesReconnusTest` · `test_postes_en_lecture_seule`

- **Lot** : L07 ; les gestes des postes arrivent au module 2 de la maquette.
- **Groupe** : navigateurs.
- **Règles protégées** :
  - `ecrans.md` · Chaque écran, chaque fenêtre, chaque menu déroulant ouvert,
- **Données de départ** :
  - `JeuDesEcransDuModule1` (en tête de ce fichier).
- **Geste** : M. Joseph ouvre « Postes reconnus » de `LYO` en mode clair puis sombre (par `prefers-color-scheme` et
  par `data-theme`), à 1280 puis à 390 pixels : aucun défilement de côté à 390 pixels, aucun texte de la couleur de
  son fond, contraste AA (4,5:1 pour le texte, 3:1 pour les grands textes et les bordures utiles), mesuré sur chaque
  texte visible, menus, bulles et fenêtres ouverts compris.
- **Résultat attendu** :
  - Les postes reconnus de `LYO` en lecture seule, sans geste ; aucun poste de `FDF`.
- **Variantes d'isolation** :
  - Autre société : S. Haddad (Mobile Express) ouvre l'adresse de cette page de Maison Ferrand, avec son uuid :
    `page.introuvable` (« Page introuvable. »), HTTP 404, la même réponse qu'un uuid qui n'existe pas ; ni nom, ni
    code, ni territoire, ni menu de Maison Ferrand dans la barre latérale ni dans la page.

### `tests/Browser/Connexion/ConnexionTest` · `test_connexion_deconnexion_et_profil`

- **Lot** : L07
- **Groupe** : navigateurs.
- **Règles protégées** :
  - `ecrans.md` · Écrans : une erreur métier s'affiche partout en
  - `CLAUDE.md` · Une erreur métier s'affiche partout en alerte claire,
  - `ecrans.md` · Chaque écran, chaque fenêtre, chaque menu déroulant ouvert,
- **Données de départ** :
  - `JeuDesEcransDuModule1` (en tête de ce fichier).
- **Geste** : D. Roux se connecte avec son identifiant (son mot de passe est encore son identifiant, sur un poste
  reconnu), change son mot de passe dans son profil (d'abord 7 caractères), se déconnecte ; un identifiant inconnu.
- **Résultat attendu** :
  - Chaque refus en alerte française (`refus.mot_de_passe.trop_court` (« Le mot de passe doit compter au moins 8
    caractères. »)) ; l'identifiant inconnu reçoit la même réponse qu'un mauvais mot de passe ; la déconnexion revient
    à la page de connexion.
  - Attend l'écran de la maquette : connexion, profil, mot de passe oublié, premier mot de passe (`cahier/5`, L07,
    S139).
- **Variantes d'isolation** :
  - Autre compte : le profil de D. Roux ne montre que son compte ; son nouveau mot de passe ne change pas celui d'A.
    Vidal, qui se connecte toujours avec le sien.
  - Autre société : la connexion ne dit jamais à quelle société appartient un identifiant.
