# `tests/Feature/Authorization/ReferentielDesAutorisationsTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (5)
- **Objet** : Rôles, autorisations et contrôle des droits.
- **Tests** : 5 ; **assertions** (développées dans les aides) : 44 ; sorts : adapter 4, garder 1

## `test_le_referentiel_des_autorisations_est_exactement_celui_du_registre`

- **Ligne** : 34
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ReferentielDesAutorisationsTest` · `test_referentiels_ecrits_par_leur_migration`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertEqualsCanonicalizing(PermissionRegistry::toutes(), $magasin)
2. $this->assertCount(count(PermissionRegistry::toutes()), $magasin)
3. $this->assertEqualsCanonicalizing(PermissionRegistry::articles(), DB::table('referentiel_autorisations_magasin')->where('famille', PermissionRegistry::FAMILLE_ARTICLES)->pluck('cle')->all())
4. $this->assertEqualsCanonicalizing(array_values(array_diff(PermissionRegistry::toutes(), PermissionRegistry::articles())), DB::table('referentiel_autorisations_magasin')->where('famille', PermissionRegistry::FAMILLE_COMMUNE)->pluck('cle')->all())
5. $this->assertEqualsCanonicalizing(AutorisationsSociete::toutes(), $societe)
6. $this->assertCount(count(AutorisationsSociete::toutes()), $societe)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_autorisation_inconnue_ne_s_enregistre_jamais`

- **Ligne** : 52
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CocherLesAutorisationsTest` · `test_autorisation_de_societe_jamais_en_double`
- **Données de départ** : aides : `ouvrirUneSociete()`, `membre()`, `administrateur()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ModifierMembreAction::class)` ; `->handle($this->proprietaireDe($magasin), $vendeur, RoleMagasin::Vendeur, [PermissionRegistry::FACTURE_VIEW, 'facture.tout_faire'])` ; `DB::table('autorisations_affectations')` ; `DB::table('autorisations_societe')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(ModifierMembreAction::class)->handle($this->proprietaireDe($magasin), $vendeur, RoleMagasin::Vendeur, [PermissionRegistry::FACTURE_VIEW, 'facture.tout_faire']), InvalidArgumentException::class, 'Autorisation inconnue : facture.tout_faire',)
3. $this->assertSame([PermissionRegistry::FACTURE_VIEW], $affectation->autorisations())
4. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('autorisations_affectations')->insert(['affectation_id' => $affectation->id, 'autorisation' => 'facture.tout_faire'])), QueryException::class)
5. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('autorisations_societe')->insert(['societe_id' => $magasin->societe_id, 'user_id' => $administrateur->id, 'autorisation' => 'societe.tout_faire'])), QueryException::class)
6. $this->assertSame([PermissionRegistry::FACTURE_VIEW], $affectation->autorisations())
7. $this->assertSame([], $administrateur->refresh()->autorisationsDeSociete())
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_autorisation_de_societe_ne_se_coche_jamais_dans_un_magasin_et_inversement`

- **Ligne** : 78
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CocherLesAutorisationsTest` · `test_autorisation_de_societe_jamais_en_double`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `membre()`, `administrateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ModifierMembreAction::class)` ; `->handle($proprietaire, $vendeur, RoleMagasin::Vendeur, [AutorisationsSociete::RESPONSABLES_NOMMER])` ; `app(CreerAdministrateurAction::class)` ; `->handle($proprietaire, $magasin->societe, ['name' => 'Alix'], null, [], [PermissionRegistry::FACTURE_EMETTRE])` ; `DB::table('autorisations_affectations')` ; `DB::table('autorisations_societe')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(ModifierMembreAction::class)->handle($proprietaire, $vendeur, RoleMagasin::Vendeur, [AutorisationsSociete::RESPONSABLES_NOMMER]), InvalidArgumentException::class,)
3. $this->assertThrows(fn () => app(CreerAdministrateurAction::class)->handle($proprietaire, $magasin->societe, ['name' => 'Alix'], null, [], [PermissionRegistry::FACTURE_EMETTRE]), InvalidArgumentException::class,)
4. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('autorisations_affectations')->insert(['affectation_id' => $affectation->id, 'autorisation' => AutorisationsSociete::MAGASINS_GERER])), QueryException::class)
5. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('autorisations_societe')->insert(['societe_id' => $magasin->societe_id, 'user_id' => $administrateur->id, 'autorisation' => PermissionRegistry::FACTURE_EMETTRE])), QueryException::class)
6. $this->assertSame([PermissionRegistry::FACTURE_VIEW], $affectation->autorisations())
7. $this->assertSame([], $administrateur->refresh()->autorisationsDeSociete())
8. $this->assertFalse(User::query()->where('email', 'alix@example.test')->exists())
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_cle_portee_par_des_cases_ne_se_supprime_pas`

- **Ligne** : 107
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CocherLesAutorisationsTest` · `test_proprietaire_coche_et_decoche_les_cases_d_un_vendeur`
- **Données de départ** : aides : `ouvrirUneSociete()`, `membre()`, `administrateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('referentiel_autorisations_magasin')` ; `DB::table('referentiel_autorisations_societe')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('referentiel_autorisations_magasin')->where('cle', PermissionRegistry::FACTURE_VIEW)->delete()), QueryException::class)
3. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('referentiel_autorisations_societe')->where('cle', AutorisationsSociete::PARAMETRES_GERER)->delete()), QueryException::class)
4. $this->assertTrue(DB::table('referentiel_autorisations_magasin')->where('cle', PermissionRegistry::FACTURE_VIEW)->exists())
5. $this->assertTrue(DB::table('referentiel_autorisations_societe')->where('cle', AutorisationsSociete::PARAMETRES_GERER)->exists())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_aucune_table_ni_aucune_classe_de_spatie_ne_subsiste`

- **Ligne** : 125
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ReferentielDesAutorisationsTest` · `test_referentiels_ecrits_par_leur_migration`
- **Entrée à créer** : `tests/Feature/Authorization/ReferentielDesAutorisationsTest` · `test_aucune_table_ni_aucune_classe_de_spatie_ne_subsiste` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (10) :

~~~~~
1. $this->assertFalse(Schema::hasTable($table), $table)
2. $this->assertFalse(class_exists('Spatie\\Permission\\PermissionRegistrar'))
3. $this->assertFalse(class_exists('Spatie\\Permission\\Models\\Permission'))
4. $this->assertFalse(trait_exists('Spatie\\Permission\\Traits\\HasRoles'))
5. $this->assertNull(config('permission'))
6. $this->assertFileDoesNotExist(config_path('permission.php'))
7. $this->assertStringNotContainsString('spatie/laravel-permission', File::get(base_path('composer.json')))
8. $this->assertStringNotContainsString('spatie/laravel-permission', File::get(base_path('composer.lock')))
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
