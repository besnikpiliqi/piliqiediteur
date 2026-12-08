# `tests/Feature/DatabaseSeederTest.php`

- **Sort du fichier** : retirer
- **Module** : tests généraux (7)
- **Objet** : Semis d'un poste de développement : supprimé (décision de l'éditeur du 08/12/2026, `CLAUDE.md` point 6).
- **Tests** : 7 ; **assertions** (développées dans les aides) : 37 ; sorts : retirer 7

## `test_le_semis_est_refuse_en_production_sans_rien_ecrire`

- **Ligne** : 41
- **Sort** : retirer
- **Module** : tests généraux
- **Clé** : —
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Raison du retrait** : le test vérifie le semis, supprimé (décision de l'éditeur du 08/12/2026, `CLAUDE.md` point 6) : « Le premier lot du code retire tout le semis (`database/seeders/`, `SemisComplet`, ses tests du groupe `semis`, la tâche « Semis complet » de la CI) ; aucun lot n'en recrée. »
- **Ce que les assertions deviennent** : rien : le semis n'existe plus ; une table se remplit par les gestes de l'écran, ou par les fabriques dans les tests ; l'absence du semis est vérifiée par `tests/Unit/Qualite/SemisAbsentTest` · `test_aucun_semis` (tests généraux).
- **Assertions** (5) :

~~~~~
1. $this->assertSame(DatabaseSeeder::MESSAGE_HORS_DU_DEVELOPPEMENT, $this->refusDuSemis(['--force' => true]))
2. $this->assertDatabaseEmpty('societes')
3. $this->assertDatabaseEmpty('users')
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_semis_est_refuse_avec_un_fournisseur_reel_sans_rien_ecrire`

- **Ligne** : 71
- **Sort** : retirer
- **Module** : tests généraux
- **Clé** : —
- **Données de départ** : préparation : setUp, DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Raison du retrait** : le test vérifie le semis, supprimé (décision de l'éditeur du 08/12/2026, `CLAUDE.md` point 6) : « Le premier lot du code retire tout le semis (`database/seeders/`, `SemisComplet`, ses tests du groupe `semis`, la tâche « Semis complet » de la CI) ; aucun lot n'en recrée. »
- **Ce que les assertions deviennent** : rien : le semis n'existe plus ; une table se remplit par les gestes de l'écran, ou par les fabriques dans les tests ; l'absence du semis est vérifiée par `tests/Unit/Qualite/SemisAbsentTest` · `test_aucun_semis` (tests généraux).
- **Assertions** (5) :

~~~~~
1. $this->assertSame(DatabaseSeeder::MESSAGE_FOURNISSEURS_REELS, $this->refusDuSemis())
2. $this->assertDatabaseEmpty('societes')
3. $this->assertDatabaseEmpty('users')
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_semis_est_refuse_sans_qpdf_en_disant_quoi_ecrire_sans_rien_ecrire`

- **Ligne** : 86
- **Sort** : retirer
- **Module** : tests généraux
- **Clé** : —
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Raison du retrait** : le test vérifie le semis, supprimé (décision de l'éditeur du 08/12/2026, `CLAUDE.md` point 6) : « Le premier lot du code retire tout le semis (`database/seeders/`, `SemisComplet`, ses tests du groupe `semis`, la tâche « Semis complet » de la CI) ; aucun lot n'en recrée. »
- **Ce que les assertions deviennent** : rien : le semis n'existe plus ; une table se remplit par les gestes de l'écran, ou par les fabriques dans les tests ; l'absence du semis est vérifiée par `tests/Unit/Qualite/SemisAbsentTest` · `test_aucun_semis` (tests généraux).
- **Assertions** (6) :

~~~~~
1. $this->assertStringStartsWith(DatabaseSeeder::MESSAGE_SANS_QPDF.'qpdf ne se lance pas (/chemin/qui/n/existe/pas/qpdf)', $refus)
2. $this->assertStringContainsString('QPDF_BINAIRE', $refus)
3. $this->assertDatabaseEmpty('societes')
4. $this->assertDatabaseEmpty('users')
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_semis_est_refuse_dans_une_base_qui_a_deja_des_societes`

- **Ligne** : 98
- **Sort** : retirer
- **Module** : tests généraux
- **Clé** : —
- **Données de départ** : préparation : setUp ; aides : `inscrireUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Raison du retrait** : le test vérifie le semis, supprimé (décision de l'éditeur du 08/12/2026, `CLAUDE.md` point 6) : « Le premier lot du code retire tout le semis (`database/seeders/`, `SemisComplet`, ses tests du groupe `semis`, la tâche « Semis complet » de la CI) ; aucun lot n'en recrée. »
- **Ce que les assertions deviennent** : rien : le semis n'existe plus ; une table se remplit par les gestes de l'écran, ou par les fabriques dans les tests ; l'absence du semis est vérifiée par `tests/Unit/Qualite/SemisAbsentTest` · `test_aucun_semis` (tests généraux).
- **Assertions** (4) :

~~~~~
1. $this->assertSame(DatabaseSeeder::MESSAGE_BASE_DEJA_REMPLIE, $this->refusDuSemis())
2. $this->assertSame([(int) $societe->getKey()], DB::table('societes')->pluck('id')->map(fn (mixed $id): int => (int) $id)->all())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_mot_de_passe_commun_hors_de_la_regle_est_refuse_sans_rien_ecrire`

- **Ligne** : 119
- **Sort** : retirer
- **Module** : tests généraux
- **Clé** : —
- **Données de départ** : préparation : setUp, DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Raison du retrait** : le test vérifie le semis, supprimé (décision de l'éditeur du 08/12/2026, `CLAUDE.md` point 6) : « Le premier lot du code retire tout le semis (`database/seeders/`, `SemisComplet`, ses tests du groupe `semis`, la tâche « Semis complet » de la CI) ; aucun lot n'en recrée. »
- **Ce que les assertions deviennent** : rien : le semis n'existe plus ; une table se remplit par les gestes de l'écran, ou par les fabriques dans les tests ; l'absence du semis est vérifiée par `tests/Unit/Qualite/SemisAbsentTest` · `test_aucun_semis` (tests généraux).
- **Assertions** (5) :

~~~~~
1. $this->assertSame(sprintf(MotsDePasseDuSemis::MESSAGE_REFUSE, $reproche), $this->refusDuSemis())
2. $this->assertDatabaseEmpty('societes')
3. $this->assertDatabaseEmpty('users')
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_mot_de_passe_commun_va_a_chaque_compte_sauf_s_il_contient_son_identifiant`

- **Ligne** : 128
- **Sort** : retirer
- **Module** : tests généraux
- **Clé** : —
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Raison du retrait** : le test vérifie le semis, supprimé (décision de l'éditeur du 08/12/2026, `CLAUDE.md` point 6) : « Le premier lot du code retire tout le semis (`database/seeders/`, `SemisComplet`, ses tests du groupe `semis`, la tâche « Semis complet » de la CI) ; aucun lot n'en recrée. »
- **Ce que les assertions deviennent** : rien : le semis n'existe plus ; une table se remplit par les gestes de l'écran, ou par les fabriques dans les tests ; l'absence du semis est vérifiée par `tests/Unit/Qualite/SemisAbsentTest` · `test_aucun_semis` (tests généraux).
- **Assertions** (7) :

~~~~~
1. $this->assertTrue($motsDePasse->sontCommuns())
2. $this->assertSame('Clef-48151623', $motsDePasse->nouveau())
3. $this->assertSame('Clef-48151623', $motsDePasse->pour('27182818'))
4. $this->fail('Un mot de passe commun qui contient l\'identifiant d\'un compte doit être refusé.')
5. $this->assertSame(sprintf(MotsDePasseDuSemis::MESSAGE_IDENTIFIANT, '48151623'), $refus->getMessage())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_mot_de_passe_commun_chaque_compte_recoit_un_mot_de_passe_tire_au_hasard`

- **Ligne** : 145
- **Sort** : retirer
- **Module** : tests généraux
- **Clé** : —
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Raison du retrait** : le test vérifie le semis, supprimé (décision de l'éditeur du 08/12/2026, `CLAUDE.md` point 6) : « Le premier lot du code retire tout le semis (`database/seeders/`, `SemisComplet`, ses tests du groupe `semis`, la tâche « Semis complet » de la CI) ; aucun lot n'en recrée. »
- **Ce que les assertions deviennent** : rien : le semis n'existe plus ; une table se remplit par les gestes de l'écran, ou par les fabriques dans les tests ; l'absence du semis est vérifiée par `tests/Unit/Qualite/SemisAbsentTest` · `test_aucun_semis` (tests généraux).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($motsDePasse->sontCommuns())
2. $this->assertSame('k7qp-2mzr-xa4d', $motsDePasse->pour('48151623'))
3. $this->assertSame('b3nw-q9te-lm2c', $motsDePasse->nouveau())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
