# `tests/Feature/Ecrans/ClassesDeStyleConnuesTest.php`

- **Sort du fichier** : garder
- **Module** : tests généraux (5)
- **Objet** : Câblage, qualité, recherche et styles communs.
- **Tests** : 5 ; **assertions** (développées dans les aides) : 16 ; sorts : garder 5

## `test_aucun_ecran_n_utilise_une_classe_absente_des_feuilles`

- **Ligne** : 65
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Ecrans/ClassesDeStyleTest` · `test_aucune_classe_absente_des_feuilles`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame([], array_values(array_unique($absentes)), "Classes de style qu'aucune feuille des panneaux ne définit : remplacez-les par une classe de la feuille de Filament ou écrivez la règle dans une feuille de resources/css (publiée dans public/css/app).")
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_chaque_vue_autonome_exclue_existe_et_porte_son_propre_style`

- **Ligne** : 81
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Ecrans/ClassesDeStyleTest` · `test_aucune_classe_absente_des_feuilles`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `VUES_AUTONOMES`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertFileExists(base_path($vue))
2. $this->assertMatchesRegularExpression('/<style|\sstyle="/', (string) file_get_contents(base_path($vue)), $vue)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_lecture_d_une_vue_trouve_ses_classes`

- **Ligne** : 114
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Ecrans/ClassesDeStyleTest` · `test_aucune_classe_absente_des_feuilles`
- **Entrée à créer** : `tests/Feature/Ecrans/ClassesDeStyleConnuesTest` · `test_la_lecture_d_une_vue_trouve_ses_classes` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame($attendues, array_values(array_unique(self::classesDUneVue($vue))))
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_lecture_du_code_trouve_les_classes_des_chaines`

- **Ligne** : 119
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Ecrans/ClassesDeStyleTest` · `test_aucune_classe_absente_des_feuilles`
- **Entrée à créer** : `tests/Feature/Ecrans/ClassesDeStyleConnuesTest` · `test_la_lecture_du_code_trouve_les_classes_des_chaines` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame(['text-success-600', 'font-medium', 'mt-4', 'gap-0.5', 'bg-warning-50', 'text-warning-700'], self::classesDuCode($code),)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_classes_connues_se_lisent_dans_les_selecteurs_echappes`

- **Ligne** : 136
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Ecrans/ClassesDeStyleTest` · `test_aucune_classe_absente_des_feuilles`
- **Entrée à créer** : `tests/Feature/Ecrans/ClassesDeStyleConnuesTest` · `test_les_classes_connues_se_lisent_dans_les_selecteurs_echappes` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame(['dark:bg-white/5', 'dark', 'sm:grid-cols-2', 'gap-0.5', 'a', 'b', '!p-0', '2xl:mt-2'], array_keys($connues))
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
