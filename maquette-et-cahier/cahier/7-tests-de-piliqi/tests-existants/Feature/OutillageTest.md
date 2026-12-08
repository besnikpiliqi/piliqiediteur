# `tests/Feature/OutillageTest.php`

- **Sort du fichier** : adapter
- **Module** : tests généraux (18)
- **Objet** : Outillage et protections communs.
- **Tests** : 18 ; **assertions** (développées dans les aides) : 100 ; sorts : adapter 2, garder 16

## `test_les_pages_d_un_pdf_se_lisent_quand_un_flux_compresse_finit_par_un_retour_chariot`

- **Ligne** : 45
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/DepotTest` · `test_ci_une_course_par_envoi_sur_php_8_5_et_postgresql_18`
- **Entrée à créer** : `tests/Feature/OutillageTest` · `test_les_pages_d_un_pdf_se_lisent_quand_un_flux_compresse_finit_par_un_retour_chariot` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertSame('0.000 0.000 595.280 841.890', $pages[0]['format'])
2. $this->assertSame([$texte], array_column($pages[0]['textes'], 'texte'))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_faker_est_seme_par_test_et_redonne_les_memes_valeurs_a_chaque_execution`

- **Ligne** : 86
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/DepotTest` · `test_ci_une_course_par_envoi_sur_php_8_5_et_postgresql_18`
- **Entrée à créer** : `tests/Feature/OutillageTest` · `test_faker_est_seme_par_test_et_redonne_les_memes_valeurs_a_chaque_execution` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : DataProvider ; fabriques : `Client` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame($valeursDuTest, $tirer())
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_str_random_est_seme_par_test_et_redonne_les_memes_chaines_a_chaque_execution`

- **Ligne** : 106
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/DepotTest` · `test_aucun_programme_unix_exige`
- **Entrée à créer** : `tests/Feature/OutillageTest` · `test_str_random_est_seme_par_test_et_redonne_les_memes_chaines_a_chaque_execution` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(new class extends Component { public function render(): string { return '<div>Composant de test</div>'; } })`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (3) :

~~~~~
1. $this->assertSame($chainesDuTest, $tirer())
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_aucune_route_d_un_paquet_retire_n_est_exposee`

- **Ligne** : 125
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/DepotTest` · `test_licence_php_et_extensions_de_composer_json`
- **Entrée à créer** : `tests/Feature/OutillageTest` · `test_aucune_route_d_un_paquet_retire_n_est_exposee` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->get('/sanctum/csrf-cookie')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $reponse->assertNotFound()
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_aucune_commande_d_un_paquet_retire_n_est_proposee`

- **Ligne** : 132
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/DepotTest` · `test_aucun_programme_unix_exige`
- **Entrée à créer** : `tests/Feature/OutillageTest` · `test_aucune_commande_d_un_paquet_retire_n_est_proposee` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame([], $commandesDesPaquetsRetires)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_postgresql_est_le_seul_moteur_de_la_base`

- **Ligne** : 154
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/DepotTest` · `test_ci_une_course_par_envoi_sur_php_8_5_et_postgresql_18`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `->run([PHP_BINARY, '-r', 'require "vendor/autoload.php"; echo (require "config/database.php")["default"];'])`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (7) :

~~~~~
1. $this->assertSame(['pgsql'], array_keys($configuration['connections']))
2. $this->assertSame('pgsql', $defautSansDbConnection->output())
3. $this->assertSame('pgsql', config('database.default'))
4. $this->assertSame('pgsql', DB::connection()->getDriverName())
5. $this->assertSame(['sqlite' => self::refusDuMoteur('sqlite', 'sqlite'), 'mysql' => self::refusDuMoteur('mysql', 'mysql'), 'mariadb' => self::refusDuMoteur('mariadb', 'mariadb'), 'sqlsrv' => self::refusDuMoteur('sqlsrv', 'sqlsrv'), 'adresse_sqlite' => self::refusDuMoteur('adresse_sqlite', 'sqlite'),], $refus)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_ancienne_base_sqlite_ne_s_ouvre_ni_pour_les_migrations_ni_pour_le_diagnostic_ni_pour_l_application`

- **Ligne** : 191
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/DepotTest` · `test_ci_une_course_par_envoi_sur_php_8_5_et_postgresql_18`
- **Entrée à créer** : `tests/Feature/OutillageTest` · `test_une_ancienne_base_sqlite_ne_s_ouvre_ni_pour_les_migrations_ni_pour_le_diagnostic_ni_pour_l_application` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `->run([PHP_BINARY, 'artisan', ...$commande])`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (11) :

~~~~~
1. $this->assertThrows(fn () => RechercheSansAccents::appliquer(Societe::query(), 'creme', ['raison_sociale'])->get(), RuntimeException::class, self::refusDuMoteur('ancienne_base', 'sqlite'))
2. $this->assertSame(1, $migration->exitCode())
3. $this->assertStringContainsString(self::refusDuMoteur('sqlite', 'sqlite'), $migration->errorOutput().$migration->output())
4. $this->assertSame(1, $migrationSansFichier->exitCode())
5. $this->assertStringContainsString(self::refusDuMoteur('sqlite', 'sqlite'), $migrationSansFichier->errorOutput().$migrationSansFichier->output())
6. $this->assertSame("SQLite format 3\0 base migrée avant PostgreSQL", File::get($migree))
7. $this->assertFileDoesNotExist($absente)
8. $this->assertSame(1, $diagnostic->exitCode())
9. $this->assertMatchesRegularExpression('/\| Fuseau par défaut de la base +\| ÉCHEC +\| '.preg_quote(self::refusDuMoteur('sqlite', 'sqlite'), '/').' +\|/u', $diagnostic->output())
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_trie_les_textes_dans_l_ordre_binaire`

- **Ligne** : 339
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/DepotTest` · `test_ci_une_course_par_envoi_sur_php_8_5_et_postgresql_18`
- **Entrée à créer** : `tests/Feature/OutillageTest` · `test_la_base_trie_les_textes_dans_l_ordre_binaire` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::select("select column1 as texte from (values ('Éco'), ('facture_achat.view'), ('eco'), ('facture.view'), ('FAC-1')) as textes order by column1")`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame(['FAC-1', 'eco', 'facture.view', 'facture_achat.view', 'Éco'], array_column($textes, 'texte'))
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_consignes_des_agents_ne_renvoient_a_aucun_outil_absent`

- **Ligne** : 354
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/DepotTest` · `test_aucun_outil_node_hors_de_playwright`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame([], $renvoisVersUnOutilAbsent)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_aucun_skill_d_un_paquet_absent_n_est_propose_aux_agents`

- **Ligne** : 375
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/DepotTest` · `test_aucun_outil_node_hors_de_playwright`
- **Entrée à créer** : `tests/Feature/OutillageTest` · `test_aucun_skill_d_un_paquet_absent_n_est_propose_aux_agents` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(SkillComposer::class)` ; `->keys()`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame([], $skillsProposesAuxAgents->diff($skillsDesPaquetsInstalles)->values()->all())
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_aucun_commentaire_des_tests_n_avale_une_fonction`

- **Ligne** : 395
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/DepotTest` · `test_ci_passe_la_suite_sous_faketime`
- **Entrée à créer** : `tests/Feature/OutillageTest` · `test_aucun_commentaire_des_tests_n_avale_une_fonction` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame([], $fonctionsAvalees)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_aucun_commentaire_du_code_ne_laisse_un_raccourci`

- **Ligne** : 422
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/DepotTest` · `test_aucun_programme_unix_exige`
- **Entrée à créer** : `tests/Feature/OutillageTest` · `test_aucun_commentaire_du_code_ne_laisse_un_raccourci` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (7) :

~~~~~
1. $this->assertTrue($estUnRaccourci('// TODO : finir le calcul'))
2. $this->assertTrue($estUnRaccourci("/**\n * ...\n */"))
3. $this->assertTrue($estUnRaccourci('// Le reste inchangé.'))
4. $this->assertFalse($estUnRaccourci('// La requête reste inchangée quand elle est refusée.'))
5. $this->assertSame([], $raccourcis)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_aucun_texte_du_code_ne_garde_une_formule_retiree_meme_coupee_en_fin_de_ligne`

- **Ligne** : 473
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/DepotTest` · `test_aucun_programme_unix_exige`
- **Entrée à créer** : `tests/Feature/OutillageTest` · `test_aucun_texte_du_code_ne_garde_une_formule_retiree_meme_coupee_en_fin_de_ligne` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertStringContainsString('un seul magasin', $enUneLigne("Il n'appartient qu'à un seul\n * magasin de la société"))
2. $this->assertStringContainsString('seul le propriétaire coche', $enUneLigne("celles que seul le\n // propriétaire coche"))
3. $this->assertStringContainsString('magasins réels', $enUneLigne("les responsables des magasins\n * réels de sa portée"))
4. $this->assertSame([], $trouvees)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_package_json_ne_declare_que_playwright_pour_les_tests_en_navigateur`

- **Ligne** : 504
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/DepotTest` · `test_aucun_outil_node_hors_de_playwright`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (9) :

~~~~~
1. $this->assertIsArray($paquet)
2. $this->assertTrue($paquet['private'] ?? false)
3. $this->assertSame(['playwright'], array_keys($paquet['devDependencies'] ?? []))
4. $this->assertArrayNotHasKey('dependencies', $paquet)
5. $this->assertArrayNotHasKey('scripts', $paquet)
6. $this->assertFileDoesNotExist(base_path('vite.config.js'))
7. $this->assertFileDoesNotExist(base_path('tailwind.config.js'))
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_composer_declare_la_licence_proprietaire_et_les_extensions_php`

- **Ligne** : 522
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/DepotTest` · `test_licence_php_et_extensions_de_composer_json`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertIsArray($composer)
2. $this->assertSame('proprietary', $composer['license'] ?? null)
3. $this->assertArrayHasKey($extension, $composer['require'] ?? [], $extension.' n\'est pas déclarée dans composer.json.')
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_piliqi_ne_vise_que_php_8_5_et_postgresql_18_dans_composer_et_dans_la_ci`

- **Ligne** : 545
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/DepotTest` · `test_licence_php_et_extensions_de_composer_json`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (8) :

~~~~~
1. $this->assertSame('^8.5', data_get(self::contenuJson('composer.json'), 'require.php'))
2. $this->assertSame('^8.5', data_get(self::contenuJson('composer.lock'), 'platform.php'))
3. $this->assertSame('8.5.0', data_get(self::contenuJson('tools/psalm/composer.json'), 'config.platform.php'))
4. $this->assertSame(['php' => ['8.5'], 'postgres' => ['18']], $matrice)
5. $this->assertSame([], self::ecartsDeVersionDeLaCI('tests.yml', $ci))
6. $this->assertSame([], self::ecartsDeVersionDeLaCI('audit-quotidien.yml', $audit))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_controle_des_versions_de_la_ci_reconnait_chaque_ecart`

- **Ligne** : 567
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/DepotTest` · `test_ci_une_course_par_envoi_sur_php_8_5_et_postgresql_18`
- **Entrée à créer** : `tests/Feature/OutillageTest` · `test_le_controle_des_versions_de_la_ci_reconnait_chaque_ecart` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (15) :

~~~~~
1. $this->assertSame([], self::ecartsDeVersionDeLaCI('ci', $tache(['services' => $postgres('postgres:18')], $installer(8.5), $composer)))
2. $this->assertSame([], self::ecartsDeVersionDeLaCI('ci', $tache([...$matrice([8.5], [18]), 'services' => $postgres('postgres:${{ matrix.postgres }}')], $installer('${{ matrix.php }}'), $composer)))
3. $this->assertSame([], self::ecartsDeVersionDeLaCI('ci', $tache([], ['run' => 'echo "rien de PHP ici"'])))
4. $this->assertSame(['ci › t : setup-php installe PHP « 8.3 »'], self::ecartsDeVersionDeLaCI('ci', $tache([], $installer(8.3), $composer)))
5. $this->assertSame(['ci › t : setup-php installe PHP « 8.4 »'], self::ecartsDeVersionDeLaCI('ci', $tache($matrice([8.4, 8.5], [18]), $installer('${{ matrix.php }}'), $composer)))
6. $this->assertSame(['ci › t : setup-php installe PHP « ${{ matrix.php }} »'], self::ecartsDeVersionDeLaCI('ci', $tache([], $installer('${{ matrix.php }}'), $composer)))
7. $this->assertSame(['ci › t : lance PHP ou Composer sans installer PHP 8.5'], self::ecartsDeVersionDeLaCI('ci', $tache([], $composer)))
8. $this->assertSame(['ci › t : lance PHP ou Composer sans installer PHP 8.5'], self::ecartsDeVersionDeLaCI('ci', $tache([], ['run' => 'vendor/bin/pint --test'])))
9. $this->assertSame(['ci › t : le service PostgreSQL est « postgres:17 »'], self::ecartsDeVersionDeLaCI('ci', $tache(['services' => $postgres('postgres:17')], $installer(8.5), $composer)))
10. $this->assertSame(['ci › t : le service PostgreSQL est « postgres:17 »'], self::ecartsDeVersionDeLaCI('ci', $tache([...$matrice([8.5], [17, 18]), 'services' => $postgres('postgres:${{ matrix.postgres }}')], $installer(8.5), $composer)))
11. $this->assertSame(['ci › t : le service PostgreSQL est « postgres:${{ matrix.postgres }} »'], self::ecartsDeVersionDeLaCI('ci', $tache(['services' => $postgres('postgres:${{ matrix.postgres }}')], $installer(8.5), $composer)))
12. $this->assertSame(['ci › t : le conteneur PostgreSQL est « postgres:16 »'], self::ecartsDeVersionDeLaCI('ci', $tache(['container' => 'postgres:16'], $installer(8.5), $composer)))
13. $this->assertSame(['ci › t : le conteneur PostgreSQL est « postgis/postgis:18-3.5 »'], self::ecartsDeVersionDeLaCI('ci', $tache(['container' => ['image' => 'postgis/postgis:18-3.5']], $installer(8.5), $composer)))
14. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
15. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_aucun_texte_n_attend_l_avis_d_un_professionnel`

- **Ligne** : 598
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/DepotTest` · `test_ci_une_course_par_envoi_sur_php_8_5_et_postgresql_18`
- **Entrée à créer** : `tests/Feature/OutillageTest` · `test_aucun_texte_n_attend_l_avis_d_un_professionnel` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertSame([], $trouves)
2. $this->assertMatchesRegularExpression($motif, $temoin)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
