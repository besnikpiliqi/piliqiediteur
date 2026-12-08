# `tests/Feature/EcrituresSansBaseDeTestTest.php`

- **Sort du fichier** : garder
- **Module** : tests généraux (3)
- **Objet** : Outillage et protections communs.
- **Tests** : 3 ; **assertions** (développées dans les aides) : 12 ; sorts : garder 3

## `test_seules_les_ecritures_hors_transaction_ou_validees_sont_durables`

- **Ligne** : 26
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/OrganisationDesTestsTest` · `test_phpunit_hors_du_navigateur_et_pest_dedans`
- **Entrée à créer** : `tests/Feature/EcrituresSansBaseDeTestTest` · `test_seules_les_ecritures_hors_transaction_ou_validees_sont_durables` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::transactionLevel()` ; `DB::statement('create temporary table temoin_des_ecritures (valeur integer)')` ; `DB::insert('insert into temoin_des_ecritures values (1)')` ; `DB::transaction(function (): void { DB::insert('insert into temoin_des_ecritures values (2)'); DB::transaction(fn () => DB::update('update temoin_des…` ; `DB::insert('insert into temoin_des_ecritures values (2)')` ; `DB::transaction(fn () => DB::update('update temoin_des_ecritures set valeur = 3 where valeur = 2'))` ; `DB::update('update temoin_des_ecritures set valeur = 3 where valeur = 2')` ; `DB::insert('insert into temoin_des_ecritures values (4)')` ….
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertSame(['create temporary table temoin_des_ecritures (valeur integer)', 'insert into temoin_des_ecritures values (1)', 'insert into temoin_des_ecritures values (2)', 'update temoin_des_ecritures set valeur = 3 where valeur = 2',], $ecritures->durables())
2. $this->assertSame([1, 3], DB::table('temoin_des_ecritures')->orderBy('valeur')->pluck('valeur')->all())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_ecriture_annulee_par_un_point_de_sauvegarde_ne_devient_pas_durable_a_la_validation_de_la_transaction_qui_l_entoure`

- **Ligne** : 57
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/TestsDeterministesTest` · `test_aucun_appel_a_l_heure_reelle_ni_au_hasard_dans_les_tests`
- **Entrée à créer** : `tests/Feature/EcrituresSansBaseDeTestTest` · `test_une_ecriture_annulee_par_un_point_de_sauvegarde_ne_devient_pas_durable_a_la_validation_de_la_transaction_qui_l_ento` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::transactionLevel()` ; `DB::statement('create temporary table temoin_des_ecritures (valeur integer)')` ; `DB::transaction(function (): void { DB::insert('insert into temoin_des_ecritures values (1)'); try { DB::transaction(function (): void { DB::insert('…` ; `DB::insert('insert into temoin_des_ecritures values (1)')` ; `DB::transaction(function (): void { DB::insert('insert into temoin_des_ecritures values (9)'); throw new RuntimeException('Transaction imbriquée annu…` ; `DB::insert('insert into temoin_des_ecritures values (9)')` ; `DB::transaction(fn () => DB::transaction(fn () => DB::insert('insert into temoin_des_ecritures values (2)')))` ; `DB::transaction(fn () => DB::insert('insert into temoin_des_ecritures values (2)'))` ….
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertSame(['create temporary table temoin_des_ecritures (valeur integer)', 'insert into temoin_des_ecritures values (1)', 'insert into temoin_des_ecritures values (2)',], $ecritures->durables())
2. $this->assertSame([1, 2], DB::table('temoin_des_ecritures')->orderBy('valeur')->pluck('valeur')->all())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_test_sans_base_de_test_qui_a_ecrit_est_refuse_en_nommant_ses_ecritures`

- **Ligne** : 88
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/TestsDeterministesTest` · `test_horloge_figee_et_faker_seme_dans_chaque_test`
- **Entrée à créer** : `tests/Feature/EcrituresSansBaseDeTestTest` · `test_un_test_sans_base_de_test_qui_a_ecrit_est_refuse_en_nommant_ses_ecritures` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::transactionLevel()` ; `DB::select('select 1')` ; `DB::statement('create temporary table temoin_des_ecritures (valeur integer)')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertNull($ecritures->refusSansBaseDeTest('Un test qui n\'écrit pas'))
2. $this->assertSame(RequeteDuModeleTest::class."::test_exemple écrit en base sans base de test : sa classe doit utiliser RefreshDatabase (ou DatabaseMigrations), sinon ses lignes restent dans la base que partagent les tests de son processus, et, premier de son processus à la toucher, il écrit dans une base que rien n'a encore migrée. Écritures :\ncreate temporary table temoin_des_ecritures (valeur integer)", $ecritures->refusSansBaseDeTest(RequeteDuModeleTest::class.'::test_exemple'),)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
