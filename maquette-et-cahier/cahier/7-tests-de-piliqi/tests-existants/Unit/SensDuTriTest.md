# `tests/Unit/SensDuTriTest.php`

- **Sort du fichier** : garder
- **Module** : tests généraux (2)
- **Objet** : Outils techniques communs (valeurs lues, saisies, en-têtes de confiance).
- **Tests** : 2 ; **assertions** (développées dans les aides) : 3 ; sorts : garder 2

## `test_asc_et_desc_sont_lus_sans_tenir_compte_de_la_casse`

- **Ligne** : 31
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_type_en_ligne_ou_un_silence`
- **Entrée à créer** : `tests/Unit/SensDuTriTest` · `test_asc_et_desc_sont_lus_sans_tenir_compte_de_la_casse` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->assertSame($lu, SensDuTri::de($sens))
~~~~~

## `test_un_autre_sens_est_refuse`

- **Ligne** : 50
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_type_en_ligne_ou_un_silence`
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->expectException(InvalidArgumentException::class)
2. $this->expectExceptionMessage(SensDuTri::REFUS)
~~~~~
