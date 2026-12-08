# `tests/Unit/RegleDuMotDePasseTest.php`

- **Sort du fichier** : garder
- **Module** : 1 (1)
- **Objet** : Règles des comptes et des autorisations.
- **Tests** : 1 ; **assertions** (développées dans les aides) : 1 ; sorts : garder 1

## `test_seule_une_suite_de_chiffres_de_bout_en_bout_est_refusee`

- **Ligne** : 38
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/MotDePasseTest` · `test_pas_une_suite_de_chiffres`
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->assertSame($reproches, RegleDuMotDePasse::reproches($motDePasse, null))
~~~~~
