# `tests/Unit/ResultatDePhpTest.php`

- **Sort du fichier** : garder
- **Module** : tests généraux (4)
- **Objet** : Outils techniques communs (valeurs lues, saisies, en-têtes de confiance).
- **Tests** : 4 ; **assertions** (développées dans les aides) : 8 ; sorts : garder 4

## `test_un_texte_est_rendu_tel_quel_meme_vide`

- **Ligne** : 16
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_type_en_ligne_ou_un_silence`
- **Entrée à créer** : `tests/Unit/ResultatDePhpTest` · `test_un_texte_est_rendu_tel_quel_meme_vide` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame('1 234,50', ResultatDePhp::texte('1 234,50', 'Number::format()'))
2. $this->assertSame('', ResultatDePhp::texte('', 'Number::format()'))
3. $this->assertSame('0', ResultatDePhp::texte('0', 'Number::format()'))
~~~~~

## `test_un_texte_qui_echoue_leve_une_exception_qui_nomme_l_operation`

- **Ligne** : 23
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_seuil_qui_baisse`
- **Entrée à créer** : `tests/Unit/ResultatDePhpTest` · `test_un_texte_qui_echoue_leve_une_exception_qui_nomme_l_operation` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->expectException(RuntimeException::class)
2. $this->expectExceptionMessage(sprintf(ResultatDePhp::ECHEC, 'Number::format()'))
~~~~~

## `test_un_flux_ouvert_est_rendu_tel_quel`

- **Ligne** : 31
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_type_en_ligne_ou_un_silence`
- **Entrée à créer** : `tests/Unit/ResultatDePhpTest` · `test_un_flux_ouvert_est_rendu_tel_quel` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->assertSame($ouvert, ResultatDePhp::flux($ouvert, 'fopen()'))
~~~~~

## `test_un_flux_qui_n_a_pas_pu_s_ouvrir_leve_une_exception_qui_nomme_l_operation`

- **Ligne** : 42
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_seuil_qui_baisse`
- **Entrée à créer** : `tests/Unit/ResultatDePhpTest` · `test_un_flux_qui_n_a_pas_pu_s_ouvrir_leve_une_exception_qui_nomme_l_operation` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->expectException(RuntimeException::class)
2. $this->expectExceptionMessage(sprintf(ResultatDePhp::ECHEC, 'fopen()'))
~~~~~
