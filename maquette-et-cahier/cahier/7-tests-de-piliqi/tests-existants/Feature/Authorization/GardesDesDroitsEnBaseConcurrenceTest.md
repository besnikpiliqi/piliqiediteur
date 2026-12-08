# `tests/Feature/Authorization/GardesDesDroitsEnBaseConcurrenceTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (4)
- **Objet** : Rôles, autorisations et contrôle des droits.
- **Tests** : 4 ; **assertions** (développées dans les aides) : 39 ; sorts : adapter 4

## `test_une_retrogradation_et_une_affectation_globale_simultanees_ne_laissent_jamais_une_affectation_globale_a_un_membre`

- **Ligne** : 42
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/DroitsDansLaTransactionConcurrenceTest` · `test_case_decochee_entre_le_controle_et_l_ecriture_refuse`
- **Entrée à créer** : `tests/Feature/Authorization/GardesDesDroitsEnBaseConcurrenceTest` · `test_une_retrogradation_et_une_affectation_globale_simultanees_ne_laissent_jamais_une_affectation_globale_a_un_membre` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : aides : `ouvrirUneSociete()`, `administrateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('affectations')` ; `DB::transaction(function () use ($administrateur): void { DB::table('affectations')->where('user_id', $administrateur->id)->delete(); DB::table('user…` ; `DB::table('users')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ GardesDesDroitsEnBaseConcurrenceTest::concurrencerDesQue() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->assertInstanceOf(InvokedProcess::class, $processus) ⟵ GardesDesDroitsEnBaseConcurrenceTest::attendre()
4. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ GardesDesDroitsEnBaseConcurrenceTest::attendre() → TestCase::attendreLeProcessusConcurrent()
5. $this->assertFalse($resultat->successful())
6. $this->assertStringContainsString('seul un administrateur a une affectation sans rôle', $resultat->errorOutput())
7. $this->assertTrue($administrateur->refresh()->estMembre())
8. $this->assertSame(0, Affectation::query()->where('user_id', $administrateur->id)->count())
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_deux_affectations_simultanees_globale_et_par_magasin_d_un_administrateur_n_en_retiennent_qu_une`

- **Ligne** : 70
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/DroitsDansLaTransactionConcurrenceTest` · `test_case_decochee_entre_le_controle_et_l_ecriture_refuse`
- **Entrée à créer** : `tests/Feature/Authorization/GardesDesDroitsEnBaseConcurrenceTest` · `test_deux_affectations_simultanees_globale_et_par_etablissement_d_un_administrateur_n_en_retiennent_qu_une` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : aides : `ouvrirUneSociete()`, `administrateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('affectations')` ; `DB::transaction(fn () => DB::table('affectations')->insert($ligne($magasin->id)))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ GardesDesDroitsEnBaseConcurrenceTest::concurrencerDesQue() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->assertInstanceOf(InvokedProcess::class, $processus) ⟵ GardesDesDroitsEnBaseConcurrenceTest::attendre()
4. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ GardesDesDroitsEnBaseConcurrenceTest::attendre() → TestCase::attendreLeProcessusConcurrent()
5. $this->assertFalse($resultat->successful())
6. $this->assertStringContainsString('jamais aux deux', $resultat->errorOutput())
7. $this->assertSame([$magasin->id], Affectation::query()->where('user_id', $administrateur->id)->pluck('magasin_id')->all())
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_promotion_en_responsable_et_une_case_simultanees_ne_laissent_jamais_une_case_a_un_responsable`

- **Ligne** : 96
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/DroitsDansLaTransactionConcurrenceTest` · `test_case_decochee_entre_le_controle_et_l_ecriture_refuse`
- **Données de départ** : aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('autorisations_affectations')` ; `DB::transaction(fn () => DB::table('affectations')->where('id', $affectationId)->update(['role' => RoleMagasin::Responsable->value]))` ; `DB::table('affectations')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ GardesDesDroitsEnBaseConcurrenceTest::concurrencerDesQue() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->assertInstanceOf(InvokedProcess::class, $processus) ⟵ GardesDesDroitsEnBaseConcurrenceTest::attendre()
4. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ GardesDesDroitsEnBaseConcurrenceTest::attendre() → TestCase::attendreLeProcessusConcurrent()
5. $this->assertFalse($resultat->successful())
6. $this->assertStringContainsString('un responsable n\'a de case que celles que le propriétaire est seul à cocher', $resultat->errorOutput())
7. $this->assertSame(RoleMagasin::Responsable, Affectation::query()->whereKey($affectationId)->sole()->role)
8. $this->assertSame(0, DB::table('autorisations_affectations')->where('affectation_id', $affectationId)->count())
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_retrogradation_et_une_autorisation_de_societe_simultanees_ne_laissent_jamais_une_autorisation_a_un_membre`

- **Ligne** : 122
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/DroitsDansLaTransactionConcurrenceTest` · `test_case_decochee_entre_le_controle_et_l_ecriture_refuse`
- **Entrée à créer** : `tests/Feature/Authorization/GardesDesDroitsEnBaseConcurrenceTest` · `test_une_retrogradation_et_une_autorisation_de_societe_simultanees_ne_laissent_jamais_une_autorisation_a_un_membre` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : aides : `ouvrirUneSociete()`, `administrateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('autorisations_societe')` ; `DB::transaction(function () use ($administrateur): void { DB::table('affectations')->where('user_id', $administrateur->id)->delete(); DB::table('user…` ; `DB::table('affectations')` ; `DB::table('users')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail("Au bout de {$limite} s, l'autre processus tourne sans attendre de verrou que tient le test : l'opération concurrente ne passerait pas après celle du test.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ GardesDesDroitsEnBaseConcurrenceTest::concurrencerDesQue() → TestCase::attendreQueLeProcessusAttendeUnVerrou()
3. $this->assertInstanceOf(InvokedProcess::class, $processus) ⟵ GardesDesDroitsEnBaseConcurrenceTest::attendre()
4. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ GardesDesDroitsEnBaseConcurrenceTest::attendre() → TestCase::attendreLeProcessusConcurrent()
5. $this->assertFalse($resultat->successful())
6. $this->assertStringContainsString('seul un administrateur a des autorisations de société', $resultat->errorOutput())
7. $this->assertTrue($administrateur->refresh()->estMembre())
8. $this->assertSame(0, DB::table('autorisations_societe')->where('user_id', $administrateur->id)->count())
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
