# `tests/Feature/Providers/AppServiceProviderTest.php`

- **Sort du fichier** : garder
- **Module** : tests généraux (1)
- **Objet** : Câblage, qualité, recherche et styles communs.
- **Tests** : 1 ; **assertions** (développées dans les aides) : 3 ; sorts : garder 1

## `test_le_message_d_une_regle_de_date_ecrit_la_date_en_francais`

- **Ligne** : 28
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Socle/ConfigurationTest` · `test_application_en_utc_et_en_francais`
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame($message, $validateur->errors()->first('jour'))
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
