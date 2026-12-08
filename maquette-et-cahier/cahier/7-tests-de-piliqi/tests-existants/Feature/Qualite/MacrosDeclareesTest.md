# `tests/Feature/Qualite/MacrosDeclareesTest.php`

- **Sort du fichier** : garder
- **Module** : tests généraux (1)
- **Objet** : Câblage, qualité, recherche et styles communs.
- **Tests** : 1 ; **assertions** (développées dans les aides) : 6 ; sorts : garder 1

## `test_chaque_macro_declaree_a_l_analyse_statique_est_enregistree_avec_ses_parametres`

- **Ligne** : 20
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_seuil_qui_baisse`
- **Entrée à créer** : `tests/Feature/Qualite/MacrosDeclareesTest` · `test_chaque_macro_declaree_a_l_analyse_statique_est_enregistree_avec_ses_parametres` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new ReflectionProperty($classe, 'macros'))` ; `(new ReflectionFunction($macro))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. $this->assertNotEmpty($declarees)
2. $this->assertTrue($classe::hasMacro($nom), "{$classe}::{$nom}() est déclarée dans macros.stub mais n'est pas une macro enregistrée.")
3. $this->assertInstanceOf(Closure::class, $macro, "{$classe}::{$nom}() n'est pas enregistrée sur {$classe} lui-même.")
4. $this->assertSame($parametres, array_map(fn (ReflectionParameter $parametre): string => $parametre->getName(), (new ReflectionFunction($macro))->getParameters()), "Les paramètres de {$classe}::{$nom}() ne sont pas ceux que déclare macros.stub.",)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
