# `tests/Unit/QuantiteEntiereTest.php`

- **Sort du fichier** : garder
- **Module** : tests généraux (2)
- **Objet** : Quantités entières.
- **Tests** : 2 ; **assertions** (développées dans les aides) : 3 ; sorts : garder 2

## `test_une_quantite_entiere_est_acceptee_telle_quelle`

- **Ligne** : 28
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Browser/Socle/QuantitesEntieresTest` · `test_quantites_entieres_et_durees_en_heures_et_minutes`
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->assertSame($attendue, QuantiteEntiere::depuisSaisie($saisie))
~~~~~

## `test_une_quantite_non_entiere_ou_inferieure_a_1_est_refusee`

- **Ligne** : 55
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Browser/Socle/QuantitesEntieresTest` · `test_quantites_entieres_et_durees_en_heures_et_minutes`
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->expectException(InvalidArgumentException::class)
2. $this->expectExceptionMessage("La quantité doit être un nombre entier d'articles, au moins 1.")
~~~~~
