# `tests/Feature/Calendrier/ReglesDuCalendrierTest.php`

- **Sort du fichier** : adapter
- **Module** : tests généraux (9)
- **Objet** : Instants en UTC, fuseau de la base, tâches planifiées, règles du calendrier.
- **Tests** : 9 ; **assertions** (développées dans les aides) : 42 ; sorts : adapter 2, garder 7

## `test_seul_le_calendrier_connait_un_fuseau_et_met_les_dates_en_forme`

- **Ligne** : 196
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Unit/Calendrier/FuseauxTest` · `test_seul_le_calendrier_connait_un_fuseau`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `MOTIFS_DU_FUSEAU`, `FUSEAU_DE_PARIS`, `NOM_DE_FUSEAU`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertSame([], $this->violationsDansLApplication(self::MOTIFS_DU_FUSEAU))
2. $this->assertSame([1, 1, 1], [substr_count($code, "'Europe/Paris'"), substr_count($code, "private const FUSEAU_DE_PARIS = 'Europe/Paris';"), substr_count($code, 'self::FUSEAU_DE_PARIS'),])
3. $this->assertSame(1, preg_match('/public static function deParis\(\): self\s*\{\s*return new self\(self::FUSEAU_DE_PARIS\);/', $code))
4. $this->assertSame([['private', '__construct']], array_values(array_map(static fn (array $fonction): array => [$fonction[1], $fonction[2]], $recoiventUnFuseau)))
5. $this->assertSame(1, preg_match('/public static function duTerritoire\(Territoire \$territoire\): self\s*\{(.*?)\n \}/s', $code, $table))
6. $this->assertSame(5, $nomsHorsDeParis($table[1]))
7. $this->assertSame($nomsHorsDeParis($table[1]), $nomsHorsDeParis($code))
8. $this->assertStringContainsString('Territoire::Metropole, Territoire::Corse => self::deParis()', $table[1])
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_code_d_un_magasin_prend_le_calendrier_de_son_magasin`

- **Ligne** : 228
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Unit/Calendrier/FuseauxTest` · `test_seul_le_calendrier_connait_un_fuseau`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `CODE_D_UN_MAGASIN`, `PARIS_PERMIS_DANS_UN_MAGASIN`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame([], $violations)
2. $this->assertStringContainsString('Calendrier::deParis()', File::get(base_path($chemin)), "{$chemin} : exception devenue inutile, à retirer")
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_calendrier_d_affichage_ne_sert_qu_a_filament`

- **Ligne** : 260
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Calendrier/FuseauxTest` · `test_seul_le_calendrier_connait_un_fuseau`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (7) :

~~~~~
1. $this->assertCount(2, $appels)
2. $this->assertStringStartsWith('app/Domain/Tenancy/Services/TenantContext.php:', $appels[0])
3. $this->assertStringStartsWith('app/Providers/AppServiceProvider.php:', $appels[1])
4. $this->assertStringContainsString('public function calendrierDAffichage(): Calendrier', explode("\n", File::get(base_path('app/Domain/Tenancy/Services/TenantContext.php')))[(int) explode(':', $appels[0])[1] - 1])
5. $this->assertSame([], $this->violationsDansLesTests(static fn (string $ligne): array => str_contains($ligne, 'calendrierDAffichage(') ? ['calendrier d\'affichage hors de Filament'] : [], []))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_aucune_requete_n_extrait_une_date_en_sql_ni_ne_compare_par_where_date`

- **Ligne** : 285
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Calendrier/FuseauxTest` · `test_seul_le_calendrier_connait_un_fuseau`
- **Entrée à créer** : `tests/Feature/Calendrier/ReglesDuCalendrierTest` · `test_aucune_requete_n_extrait_une_date_en_sql_ni_ne_compare_par_where_date` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `MOTIFS_DES_REQUETES`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame([], $this->violationsDansLApplication(self::MOTIFS_DES_REQUETES))
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_colonnes_de_date_ont_les_casts_du_calendrier_et_aucune_heure_par_defaut`

- **Ligne** : 297
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Calendrier/FuseauxTest` · `test_seul_le_calendrier_connait_un_fuseau`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `MOTIFS_DES_CASTS`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertSame([], $this->violationsDansLApplication(self::MOTIFS_DES_CASTS))
2. $this->assertSame([], $heuresParDefaut)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_tests_lisent_le_jour_et_le_fuseau_par_le_calendrier`

- **Ligne** : 324
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Calendrier/FuseauxTest` · `test_seul_le_calendrier_connait_un_fuseau`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `NOM_DE_FUSEAU`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame([], $violations)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_tests_donnent_le_fuseau_de_chaque_heure_ecrite`

- **Ligne** : 347
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/TestsDeterministesTest` · `test_aucun_appel_a_l_heure_reelle_ni_au_hasard_dans_les_tests`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `HEURE_ECRITE`, `HEURES_ECRITES_PERMISES`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame([], $violations)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_aucun_test_ne_voyage_en_jours_ni_ne_part_de_l_heure_reelle`

- **Ligne** : 367
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/TestsDeterministesTest` · `test_aucun_appel_a_l_heure_reelle_ni_au_hasard_dans_les_tests`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `VOYAGES_PERMIS`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame([], $violations)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_voyage_dans_le_temps_exige_une_horloge_figee`

- **Ligne** : 384
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/TestsDeterministesTest` · `test_horloge_figee_et_faker_seme_dans_chaque_test`
- **Données de départ** : horloge : `$this->travel(1)` ; `$this->freezeTime()` ; `$this->travelTo(self::enUtc('2026-10-09 08:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertThrows($partir, LogicException::class, "{$voyage} partirait de l'heure réelle : figez d'abord l'horloge à un instant écrit")
2. $this->assertSame($enUtc($attendu), $obtenu === null ? null : $enUtc($obtenu), $message) ⟵ TestCase::assertMemeInstant()
3. $this->assertMemeInstant(self::enUtc('2026-10-09 09:00:00'), now())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
