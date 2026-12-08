# `tests/Unit/ValeurSimpleTest.php`

- **Sort du fichier** : garder
- **Module** : tests généraux (7)
- **Objet** : Outils techniques communs (valeurs lues, saisies, en-têtes de confiance).
- **Tests** : 7 ; **assertions** (développées dans les aides) : 15 ; sorts : garder 7

## `test_une_valeur_simple_est_lue_comme_la_lisait_une_conversion`

- **Ligne** : 41
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_type_en_ligne_ou_un_silence`
- **Entrée à créer** : `tests/Unit/ValeurSimpleTest` · `test_une_valeur_simple_est_lue_comme_la_lisait_une_conversion` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->assertSame($texte, ValeurSimple::enTexte($valeur))
2. $this->assertSame($entier, ValeurSimple::enEntier($valeur))
~~~~~

## `test_une_valeur_simple_facultative_reste_nulle_et_une_valeur_simple_est_rendue_telle_quelle`

- **Ligne** : 52
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_type_en_ligne_ou_un_silence`
- **Entrée à créer** : `tests/Unit/ValeurSimpleTest` · `test_une_valeur_simple_facultative_reste_nulle_et_une_valeur_simple_est_rendue_telle_quelle` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame($valeur === null ? null : $texte, ValeurSimple::enTexteOuNul($valeur))
2. $this->assertSame($valeur === null ? null : $entier, ValeurSimple::enEntierOuNul($valeur))
3. $this->assertSame($valeur, ValeurSimple::simple($valeur))
~~~~~

## `test_un_tableau_ou_un_objet_est_refuse_en_texte`

- **Ligne** : 72
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_type_en_ligne_ou_un_silence`
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->expectException(UnexpectedValueException::class)
2. $this->expectExceptionMessage(sprintf(ValeurSimple::REFUS, $type))
~~~~~

## `test_un_tableau_ou_un_objet_est_refuse_en_entier`

- **Ligne** : 81
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_type_en_ligne_ou_un_silence`
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->expectException(UnexpectedValueException::class)
2. $this->expectExceptionMessage(sprintf(ValeurSimple::REFUS, $type))
~~~~~

## `test_un_tableau_ou_un_objet_est_refuse_en_texte_facultatif`

- **Ligne** : 90
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_type_en_ligne_ou_un_silence`
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->expectException(UnexpectedValueException::class)
2. $this->expectExceptionMessage(sprintf(ValeurSimple::REFUS, $type))
~~~~~

## `test_un_tableau_ou_un_objet_est_refuse_en_entier_facultatif`

- **Ligne** : 99
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_type_en_ligne_ou_un_silence`
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->expectException(UnexpectedValueException::class)
2. $this->expectExceptionMessage(sprintf(ValeurSimple::REFUS, $type))
~~~~~

## `test_un_tableau_ou_un_objet_est_refuse_tel_quel`

- **Ligne** : 108
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_type_en_ligne_ou_un_silence`
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->expectException(UnexpectedValueException::class)
2. $this->expectExceptionMessage(sprintf(ValeurSimple::REFUS, $type))
~~~~~
