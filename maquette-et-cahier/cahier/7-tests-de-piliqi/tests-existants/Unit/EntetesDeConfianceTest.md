# `tests/Unit/EntetesDeConfianceTest.php`

- **Sort du fichier** : garder
- **Module** : tests généraux (2)
- **Objet** : Outils techniques communs (valeurs lues, saisies, en-têtes de confiance).
- **Tests** : 2 ; **assertions** (développées dans les aides) : 6 ; sorts : garder 2

## `test_un_masque_des_en_tetes_de_symfony_est_rendu_tel_quel`

- **Ligne** : 18
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Feature/Socle/PolitiqueDeContenuTest` · `test_en_tetes_de_chaque_page`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertSame(63, $tous)
2. $this->assertSame($tous, EntetesDeConfiance::masque($tous))
3. $this->assertSame(0, EntetesDeConfiance::masque(0))
4. $this->assertSame(Request::HEADER_X_FORWARDED_FOR, EntetesDeConfiance::masque(Request::HEADER_X_FORWARDED_FOR))
~~~~~

## `test_un_nombre_hors_du_masque_est_refuse`

- **Ligne** : 41
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Feature/Protections/DiagnosticDeProductionTest` · `test_configuration_dangereuse_refusee`
- **Entrée à créer** : `tests/Unit/EntetesDeConfianceTest` · `test_un_nombre_hors_du_masque_est_refuse` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->expectException(InvalidArgumentException::class)
2. $this->expectExceptionMessage(sprintf(EntetesDeConfiance::REFUS, $entetes))
~~~~~
