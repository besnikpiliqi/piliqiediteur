# `tests/Feature/Tenancy/CompteConnecteTest.php`

- **Sort du fichier** : garder
- **Module** : tests généraux (2)
- **Objet** : Outils techniques communs.
- **Tests** : 2 ; **assertions** (développées dans les aides) : 9 ; sorts : garder 2

## `test_le_compte_connecte_est_rendu_tel_quel`

- **Ligne** : 19
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/ModelesEtScopesTest` · `test_le_scope_cache_les_autres_en_lecture_ecriture_et_suppression`
- **Entrée à créer** : `tests/Feature/Tenancy/CompteConnecteTest` · `test_le_compte_connecte_est_rendu_tel_quel` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : aides : `proprietaireDe()`, `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($proprietaire)`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertTrue(CompteConnecte::exiger()->is($proprietaire))
3. $this->assertInstanceOf(User::class, CompteConnecte::exiger())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_compte_connecte_l_appel_est_refuse`

- **Ligne** : 28
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/ModelesEtScopesTest` · `test_le_scope_cache_les_autres_en_lecture_ecriture_et_suppression`
- **Entrée à créer** : `tests/Feature/Tenancy/CompteConnecteTest` · `test_sans_compte_connecte_l_appel_est_refuse` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->expectException(RuntimeException::class)
2. $this->expectExceptionMessage(CompteConnecte::REFUS)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
