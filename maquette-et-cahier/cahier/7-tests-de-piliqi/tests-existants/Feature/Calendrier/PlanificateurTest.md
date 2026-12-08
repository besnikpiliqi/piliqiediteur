# `tests/Feature/Calendrier/PlanificateurTest.php`

- **Sort du fichier** : adapter
- **Module** : tests généraux (6)
- **Objet** : Instants en UTC, fuseau de la base, tâches planifiées, règles du calendrier.
- **Tests** : 6 ; **assertions** (développées dans les aides) : 34 ; sorts : adapter 2, garder 3, retirer 1

## `test_chaque_tache_planifiee_a_son_horaire_attendu`

- **Ligne** : 62
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Feature/Socle/PlanificateurTest` · `test_aucune_tache_quotidienne_entre_deux_et_trois_heures`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `TACHES`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A9 : la part du site de démonstration sort de l'assertion (`demonstration.md`).
- **Assertions** (4) :

~~~~~
1. ->assertSuccessful() ⟵ PlanificateurTest::evenements()
2. $this->assertSame(array_map(static fn (array $tache): array => [...$tache, Calendrier::deParis()->fuseau()], self::TACHES), $taches)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_taches_quotidiennes_et_mensuelles_partent_a_l_heure_de_paris_en_ete_en_hiver_et_les_jours_de_changement_d_heure`

- **Ligne** : 77
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Feature/Socle/PlanificateurTest` · `test_aucune_tache_quotidienne_entre_deux_et_trois_heures`
- **Données de départ** : horloge : `$this->travelTo($instant)` ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (10) :

~~~~~
1. ->assertSuccessful() ⟵ PlanificateurTest::assertDepartsDesTachesQuotidiennes() → PlanificateurTest::evenements()
2. $this->assertCount(1, $departs[self::commande($evenement)] ?? [], "{$journee} : ".self::commande($evenement)) ⟵ PlanificateurTest::assertDepartsDesTachesQuotidiennes()
3. $this->assertSame([$verificationDeLaCaisse->getTimestamp()], $departs['caisse:verifier'], "{$journee} : caisse:verifier") ⟵ PlanificateurTest::assertDepartsDesTachesQuotidiennes()
4. $this->assertDepartsDesTachesQuotidiennes($journee, $minuit, $heures, $verificationDeLaCaisse)
5. ->assertSuccessful() ⟵ PlanificateurTest::evenements()
6. $this->assertSame($due, $mensuelle->isDue($this->app), $instant->toIso8601String())
7. ->assertSuccessful() ⟵ PlanificateurTest::evenements()
8. $this->assertSame($due, $evenement->isDue($this->app), $instant->toIso8601String().' : '.self::commande($evenement))
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_chaque_minuit_local_tombe_sur_un_passage_horaire`

- **Ligne** : 118
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Feature/Socle/PlanificateurTest` · `test_taches_des_etablissements_toutes_les_heures`
- **Entrée à créer** : `tests/Feature/Calendrier/PlanificateurTest` · `test_chaque_minuit_local_tombe_sur_un_passage_horaire` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : `$this->travelTo($minuit)` ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. ->assertSuccessful() ⟵ PlanificateurTest::evenements()
2. $this->assertSame(0, $minuit->getTimestamp() % 3600, "{$territoire->value} : {$jour}")
3. $this->assertTrue($cloture->isDue($this->app), "{$territoire->value} : {$jour}")
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_taches_du_calendrier_des_magasins_ne_se_chevauchent_pas`

- **Ligne** : 140
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Feature/Socle/PlanificateurTest` · `test_taches_des_etablissements_toutes_les_heures`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. ->assertSuccessful() ⟵ PlanificateurTest::evenements()
2. $this->assertTrue($evenement->withoutOverlapping, self::commande($evenement))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_aucune_tache_planifiee_ne_part_pendant_le_semis`

- **Ligne** : 153
- **Sort** : retirer
- **Module** : tests généraux
- **Clé** : —
- **Données de départ** : horloge : `$this->travelTo(self::enUtc('2026-11-13 09:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Raison du retrait** : le test vérifie le semis, supprimé (décision de l'éditeur du 08/12/2026, `CLAUDE.md` point 6) : « Le premier lot du code retire tout le semis (`database/seeders/`, `SemisComplet`, ses tests du groupe `semis`, la tâche « Semis complet » de la CI) ; aucun lot n'en recrée. »
- **Ce que les assertions deviennent** : rien : le semis n'existe plus ; une table se remplit par les gestes de l'écran, ou par les fabriques dans les tests ; l'absence du semis est vérifiée par `tests/Unit/Qualite/SemisAbsentTest` · `test_aucun_semis` (tests généraux).
- **Assertions** (6) :

~~~~~
1. ->assertSuccessful() ⟵ PlanificateurTest::evenements()
2. $this->assertSame(array_map(static fn (Event $evenement): string => self::commande($evenement).' : attend', $evenements), $pendantLeSemis)
3. $this->assertFalse(SemisEnCours::estEnCours())
4. $this->assertSame(array_map(static fn (Event $evenement): string => self::commande($evenement).' : part', $evenements), $partent())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_aucune_tache_quotidienne_n_est_planifiee_entre_2_et_3_heures`

- **Ligne** : 171
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Feature/Socle/PlanificateurTest` · `test_aucune_tache_quotidienne_entre_deux_et_trois_heures`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. ->assertSuccessful() ⟵ PlanificateurTest::evenements()
2. $this->assertNotContains('2', $heures)
3. $this->assertSame([], array_filter($heures, static fn (string $heure): bool => $heure !== '*' && preg_match('/^\d+$/', $heure) !== 1))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
