# `tests/Feature/Tenancy/ReglageTest.php`

- **Sort du fichier** : garder
- **Module** : tests généraux (2)
- **Objet** : Outils techniques communs.
- **Tests** : 2 ; **assertions** (développées dans les aides) : 11 ; sorts : garder 2

## `test_un_reglage_du_type_attendu_est_rendu_tel_quel`

- **Ligne** : 17
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Socle/ConfigurationTest` · `test_application_en_utc_et_en_francais`
- **Entrée à créer** : `tests/Feature/Tenancy/ReglageTest` · `test_un_reglage_du_type_attendu_est_rendu_tel_quel` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (7) :

~~~~~
1. $this->assertSame('0', Reglage::texte('piliqi.essai.texte'))
2. $this->assertSame('0', Reglage::texteOuNul('piliqi.essai.texte'))
3. $this->assertNull(Reglage::texteOuNul('piliqi.essai.vide'))
4. $this->assertSame(0, Reglage::entier('piliqi.essai.entier'))
5. $this->assertSame(['a' => 1], Reglage::tableau('piliqi.essai.tableau'))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_reglage_absent_ou_d_un_autre_type_est_refuse`

- **Ligne** : 51
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Socle/ConfigurationTest` · `test_application_en_utc_et_en_francais`
- **Entrée à créer** : `tests/Feature/Tenancy/ReglageTest` · `test_un_reglage_absent_ou_d_un_autre_type_est_refuse` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->expectException(UnexpectedValueException::class)
2. $this->expectExceptionMessage($refus)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
