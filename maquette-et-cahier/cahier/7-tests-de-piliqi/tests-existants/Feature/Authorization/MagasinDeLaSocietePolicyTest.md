# `tests/Feature/Authorization/MagasinDeLaSocietePolicyTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (3)
- **Objet** : Rôles, autorisations et contrôle des droits.
- **Tests** : 3 ; **assertions** (développées dans les aides) : 17 ; sorts : adapter 3

## `test_chaque_compte_n_a_que_les_gestes_de_sa_portee_sur_un_magasin`

- **Ligne** : 31
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_proprietaire_cree_un_etablissement_lu_au_repertoire`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `administrateur()`, `responsable()`, `membre()`, `collaborateurDuCabinetLie()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
5. $this->assertSame(['propriétaire' => self::gestes(true, true, true), 'administrateur de tous les magasins autorisé' => self::gestes(true, false, true), 'administrateur de ce magasin autorisé' => self::gestes(true, false, false), 'administrateur d\'un autre magasin autorisé' => self::gestes(false, false, false), 'administrateur sans l\'autorisation' => self::gestes(false, false, false), 'responsable' => self::gestes(false, false, false), 'vendeur' => self::gestes(false, false, false), 'collaborateur du cabinet lié' => self::gestes(false, false, false), 'propriétaire d\'une autre société' => self::gestes(false, false, false),], array_map(fn (User $compte): array => self::permis($compte, $magasin), $comptes))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_seuls_le_proprietaire_et_les_administrateurs_actifs_lisent_les_magasins_de_leur_portee`

- **Ligne** : 67
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_seuls_le_proprietaire_et_un_administrateur_avec_l_acces_a_tous_creent`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `administrateur()`, `proprietaireDe()`, `responsable()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->assertSame(['propriétaire' => [true, true], 'administrateur de ce magasin' => [true, true], 'administrateur d\'un autre magasin' => [true, false], 'administrateur suspendu' => [false, false], 'responsable' => [false, false], 'propriétaire d\'une autre société' => [false, false],], array_map(fn (User $compte): array => [$compte->fresh()->can('viewAny', Magasin::class), $compte->fresh()->can('view', $magasin)], $comptes))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_societe_en_lecture_seule_n_agit_plus_sur_ses_magasins`

- **Ligne** : 98
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/ModifierUnEtablissementTest` · `test_etablissement_ferme_en_lecture_seule`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertTrue($proprietaire->can('view', $magasin->fresh()))
3. $this->assertSame(self::gestes(false, false, false), self::permis($proprietaire, $magasin->fresh()))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
