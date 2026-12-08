# `tests/Unit/ValeurRequiseTest.php`

- **Sort du fichier** : garder
- **Module** : tests généraux (2)
- **Objet** : Outils techniques communs (valeurs lues, saisies, en-têtes de confiance).
- **Tests** : 2 ; **assertions** (développées dans les aides) : 7 ; sorts : garder 2

## `test_une_valeur_non_nulle_est_rendue_telle_quelle_meme_vide_ou_fausse`

- **Ligne** : 16
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_type_en_ligne_ou_un_silence`
- **Entrée à créer** : `tests/Unit/ValeurRequiseTest` · `test_une_valeur_non_nulle_est_rendue_telle_quelle_meme_vide_ou_fausse` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertSame('2026-11-10', ValeurRequise::de('2026-11-10', 'le jour'))
2. $this->assertSame('', ValeurRequise::de('', 'le texte'))
3. $this->assertSame(0, ValeurRequise::de(0, 'le nombre'))
4. $this->assertFalse(ValeurRequise::de(false, 'le choix'))
5. $this->assertSame([], ValeurRequise::de([], 'la liste'))
~~~~~

## `test_une_valeur_nulle_est_refusee_avec_son_nom`

- **Ligne** : 25
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_resume_des_tests_refuse_un_test_saute`
- **Entrée à créer** : `tests/Unit/ValeurRequiseTest` · `test_une_valeur_nulle_est_refusee_avec_son_nom` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->expectException(UnexpectedValueException::class)
2. $this->expectExceptionMessage(sprintf(ValeurRequise::REFUS, "l'échéance de la facture émise"))
~~~~~
