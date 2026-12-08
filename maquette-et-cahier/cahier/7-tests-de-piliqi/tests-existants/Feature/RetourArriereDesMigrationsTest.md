# `tests/Feature/RetourArriereDesMigrationsTest.php`

- **Sort du fichier** : garder
- **Module** : tests généraux (1)
- **Objet** : Outillage et protections communs.
- **Tests** : 1 ; **assertions** (développées dans les aides) : 10 ; sorts : garder 1

## `test_toutes_les_migrations_se_defont_une_par_une_puis_se_rejouent`

- **Ligne** : 24
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/SchemaReelTest` · `test_chaque_table_est_dans_regles_d_isolation`
- **Entrée à créer** : `tests/Feature/RetourArriereDesMigrationsTest` · `test_toutes_les_migrations_se_defont_une_par_une_puis_se_rejouent` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->artisan('migrate:rollback', ['--step' => 1])` ; `$this->artisan('migrate')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (10) :

~~~~~
1. ->assertSuccessful()
2. $this->assertSame(0, DB::table('migrations')->count())
3. $this->assertSame(['migrations'], $this->tablesDuSchema())
4. $this->assertSame([], $this->fonctionsDuSchema())
5. ->assertSuccessful()
6. $this->assertSame($nombreDeMigrations, DB::table('migrations')->count())
7. $this->assertSame($tablesAvant, $this->tablesDuSchema())
8. $this->assertSame($fonctionsAvant, $this->fonctionsDuSchema())
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
