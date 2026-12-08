# `tests/Feature/Qualite/TestsSautesTest.php`

- **Sort du fichier** : garder
- **Module** : tests généraux (3)
- **Objet** : Câblage, qualité, recherche et styles communs.
- **Tests** : 3 ; **assertions** (développées dans les aides) : 17 ; sorts : garder 3

## `test_un_test_ne_se_saute_que_pour_une_raison_permise`

- **Ligne** : 36
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_resume_des_tests_refuse_un_test_saute`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame([], $refus)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_test_saute_a_revoir_fait_echouer_la_regle`

- **Ligne** : 55
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_resume_des_tests_refuse_un_test_saute`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame(['exemple.php : « À revoir : échoue sous Windows. »', 'exemple.php : « Pas fini. »', 'exemple.php : « sans raison écrite »', 'exemple.php : « RequiresOperatingSystemFamily » (un saut s\'écrit markTestSkipped, avec une raison de la liste fermée)', 'exemple.php : « RequiresPhp » (un saut s\'écrit markTestSkipped, avec une raison de la liste fermée)', 'exemple.php : « skipOnWindows » (un saut s\'écrit markTestSkipped, avec une raison de la liste fermée)', 'exemple.php : « onlyOnLinux » (un saut s\'écrit markTestSkipped, avec une raison de la liste fermée)',], self::sautsNonPermis($code, 'exemple.php'))
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_resume_de_la_ci_compte_les_tests_et_echoue_sur_un_test_saute`

- **Ligne** : 89
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_resume_des_tests_refuse_un_test_saute`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `RAISONS_PERMISES`.
- **Geste** : `->run([PHP_BINARY, 'tests/Qualite/resume-des-tests.php', ...$rapports])`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (11) :

~~~~~
1. $this->assertStringContainsString('<skipped/>', File::get($avecSaut[0]))
2. $this->assertSame(1, $avecSautResume->exitCode())
3. $this->assertStringContainsString('2 test(s) sauté(s) en CI', $avecSautResume->errorOutput())
4. $this->assertStringContainsString("| 1 | 1 | 2 |\n", File::get("{$dossier}/resume.md"))
5. $this->assertStringContainsString("| {$raison} | 2 |\n", File::get("{$dossier}/resume.md"))
6. $this->assertSame(0, $resumer(...$sansSaut)->exitCode())
7. $this->assertStringContainsString("| 1 | 0 | 0 |\n", File::get("{$dossier}/resume.md"))
8. $this->assertSame(1, $resumer("{$dossier}/absent.xml", $sansSaut[1])->exitCode())
9. $this->assertSame(1, $resumer($avecSaut[0])->exitCode())
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
