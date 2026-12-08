# `tests/Unit/ValeursLuesTest.php`

- **Sort du fichier** : garder
- **Module** : tests généraux (34)
- **Objet** : Outils techniques communs (valeurs lues, saisies, en-têtes de confiance).
- **Tests** : 34 ; **assertions** (développées dans les aides) : 86 ; sorts : garder 34

## `test_un_texte_et_un_entier_sont_rendus_tels_quels`

- **Ligne** : 21
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_type_en_ligne_ou_un_silence`
- **Entrée à créer** : `tests/Unit/ValeursLuesTest` · `test_un_texte_et_un_entier_sont_rendus_tels_quels` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertSame('0', ValeursLues::texte('0'))
2. $this->assertSame('', ValeursLues::texte(''))
3. $this->assertSame(0, ValeursLues::entier(0))
4. $this->assertSame(-12, ValeursLues::entier(-12))
~~~~~

## `test_une_valeur_qui_n_est_pas_un_texte_est_refusee`

- **Ligne** : 44
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_type_en_ligne_ou_un_silence`
- **Entrée à créer** : `tests/Unit/ValeursLuesTest` · `test_une_valeur_qui_n_est_pas_un_texte_est_refusee` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->expectException(UnexpectedValueException::class)
2. $this->expectExceptionMessage(sprintf(ValeursLues::REFUS_TEXTE, $type))
~~~~~

## `test_une_valeur_qui_n_est_pas_un_entier_est_refusee`

- **Ligne** : 69
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_type_en_ligne_ou_un_silence`
- **Entrée à créer** : `tests/Unit/ValeursLuesTest` · `test_une_valeur_qui_n_est_pas_un_entier_est_refusee` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->expectException(UnexpectedValueException::class)
2. $this->expectExceptionMessage(sprintf(ValeursLues::REFUS_ENTIER, $type))
~~~~~

## `test_une_cle_saisie_est_rendue_telle_quelle`

- **Ligne** : 82
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_type_en_ligne_ou_un_silence`
- **Entrée à créer** : `tests/Unit/ValeursLuesTest` · `test_une_cle_saisie_est_rendue_telle_quelle` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (7) :

~~~~~
1. $this->assertSame('12', ValeursLues::cle('12'))
2. $this->assertSame(12, ValeursLues::cle(12))
3. $this->assertSame('1', ValeursLues::cle('1'))
4. $this->assertSame('0', ValeursLues::cle('0'))
5. $this->assertSame('', ValeursLues::cle(''))
6. $this->assertTrue(ValeursLues::cle(true))
7. $this->assertNull(ValeursLues::cle(null))
~~~~~

## `test_une_cle_saisie_qui_n_est_pas_une_seule_cle_est_refusee`

- **Ligne** : 109
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_type_en_ligne_ou_un_silence`
- **Entrée à créer** : `tests/Unit/ValeursLuesTest` · `test_une_cle_saisie_qui_n_est_pas_une_seule_cle_est_refusee` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->expectException(UnexpectedValueException::class)
2. $this->expectExceptionMessage(sprintf(ValeursLues::REFUS_CLE, $type))
~~~~~

## `test_une_cle_saisie_se_lit_comme_la_cle_de_tableau_que_php_en_fait`

- **Ligne** : 143
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_type_en_ligne_ou_un_silence`
- **Entrée à créer** : `tests/Unit/ValeursLuesTest` · `test_une_cle_saisie_se_lit_comme_la_cle_de_tableau_que_php_en_fait` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->assertSame($cle, ValeursLues::cleDeTableau($valeur))
~~~~~

## `test_une_cle_de_tableau_qui_n_est_pas_une_seule_cle_est_refusee`

- **Ligne** : 149
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_type_en_ligne_ou_un_silence`
- **Entrée à créer** : `tests/Unit/ValeursLuesTest` · `test_une_cle_de_tableau_qui_n_est_pas_une_seule_cle_est_refusee` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->expectException(UnexpectedValueException::class)
2. $this->expectExceptionMessage(sprintf(ValeursLues::REFUS_CLE, $type))
~~~~~

## `test_les_champs_d_un_tableau_lu_sont_rendus_tels_quels`

- **Ligne** : 157
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_resume_des_tests_refuse_un_test_saute`
- **Entrée à créer** : `tests/Unit/ValeursLuesTest` · `test_les_champs_d_un_tableau_lu_sont_rendus_tels_quels` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. $this->assertSame('Caisse 1', ValeursLues::texteDe($tableau, 'nom'))
2. $this->assertSame('Caisse 1', ValeursLues::texteOuNulDe($tableau, 'nom'))
3. $this->assertNull(ValeursLues::texteOuNulDe($tableau, 'complement'))
4. $this->assertFalse(ValeursLues::booleenDe($tableau, 'personne_morale'))
5. $this->assertTrue(ValeursLues::booleenDe(['personne_morale' => true], 'personne_morale'))
6. $this->assertSame(['ville' => 'Lyon'], ValeursLues::tableauDe($tableau, 'adresse'))
~~~~~

## `test_un_champ_absent_est_refuse`

- **Ligne** : 191
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_type_en_ligne_ou_un_silence`
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->expectException(UnexpectedValueException::class)
2. $this->expectExceptionMessage(sprintf(ValeursLues::REFUS_CHAMP, 'ville'))
~~~~~

## `test_un_champ_d_un_autre_type_est_refuse`

- **Ligne** : 199
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_type_en_ligne_ou_un_silence`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->assertSame([sprintf(ValeursLues::REFUS_TEXTE, 'int'), sprintf(ValeursLues::REFUS_TEXTE, 'bool'), sprintf(ValeursLues::REFUS_BOOLEEN, 'int'), sprintf(ValeursLues::REFUS_BOOLEEN, 'string'), sprintf(ValeursLues::REFUS_TABLEAU, 'string'),], $refus)
~~~~~

## `test_vrai_ou_faux_est_rendu_tel_quel`

- **Ligne** : 226
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_type_en_ligne_ou_un_silence`
- **Entrée à créer** : `tests/Unit/ValeursLuesTest` · `test_vrai_ou_faux_est_rendu_tel_quel` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->assertTrue(ValeursLues::booleen(true))
2. $this->assertFalse(ValeursLues::booleen(false))
~~~~~

## `test_une_valeur_ni_vraie_ni_fausse_est_refusee`

- **Ligne** : 248
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_type_en_ligne_ou_un_silence`
- **Entrée à créer** : `tests/Unit/ValeursLuesTest` · `test_une_valeur_ni_vraie_ni_fausse_est_refusee` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->expectException(UnexpectedValueException::class)
2. $this->expectExceptionMessage(sprintf(ValeursLues::REFUS_BOOLEEN, $type))
~~~~~

## `test_un_entier_ou_un_texte_est_rendu_tel_quel`

- **Ligne** : 261
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_type_en_ligne_ou_un_silence`
- **Entrée à créer** : `tests/Unit/ValeursLuesTest` · `test_un_entier_ou_un_texte_est_rendu_tel_quel` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame(3, ValeursLues::entierOuTexte(3))
2. $this->assertSame('3', ValeursLues::entierOuTexte('3'))
3. $this->assertSame('', ValeursLues::entierOuTexte(''))
~~~~~

## `test_une_valeur_ni_entiere_ni_texte_est_refusee`

- **Ligne** : 282
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_type_en_ligne_ou_un_silence`
- **Entrée à créer** : `tests/Unit/ValeursLuesTest` · `test_une_valeur_ni_entiere_ni_texte_est_refusee` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->expectException(UnexpectedValueException::class)
2. $this->expectExceptionMessage(sprintf(ValeursLues::REFUS_ENTIER_OU_TEXTE, $type))
~~~~~

## `test_une_liste_de_textes_ou_d_entiers_garde_son_ordre_sans_ses_cles`

- **Ligne** : 294
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_type_en_ligne_ou_un_silence`
- **Entrée à créer** : `tests/Unit/ValeursLuesTest` · `test_une_liste_de_textes_ou_d_entiers_garde_son_ordre_sans_ses_cles` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new ArrayIterator([7 => 3, 2 => 1, 5 => 2]))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame(['b', 'a'], ValeursLues::textes(['x' => 'b', 'y' => 'a']))
2. $this->assertSame([], ValeursLues::textes([]))
3. $this->assertSame([3, 1, 2], ValeursLues::entiers(new ArrayIterator([7 => 3, 2 => 1, 5 => 2])))
~~~~~

## `test_une_liste_qui_contient_une_autre_valeur_est_refusee`

- **Ligne** : 301
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_type_en_ligne_ou_un_silence`
- **Entrée à créer** : `tests/Unit/ValeursLuesTest` · `test_une_liste_qui_contient_une_autre_valeur_est_refusee` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->assertSame([sprintf(ValeursLues::REFUS_TEXTE, 'null'), sprintf(ValeursLues::REFUS_ENTIER, 'string')], $refus)
~~~~~

## `test_des_textes_par_cle_gardent_leur_cle_et_leur_ordre`

- **Ligne** : 323
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_type_en_ligne_ou_un_silence`
- **Entrée à créer** : `tests/Unit/ValeursLuesTest` · `test_des_textes_par_cle_gardent_leur_cle_et_leur_ordre` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new ArrayIterator([7 => 'Lyon', 2 => 'Annecy']))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->assertSame([7 => 'Lyon', 2 => 'Annecy'], ValeursLues::textesParCle(new ArrayIterator([7 => 'Lyon', 2 => 'Annecy'])))
2. $this->assertSame([], ValeursLues::textesParCle([]))
~~~~~

## `test_des_textes_par_cle_dont_une_cle_ou_une_valeur_est_d_un_autre_type_sont_refuses`

- **Ligne** : 329
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_type_en_ligne_ou_un_silence`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->assertSame([sprintf(ValeursLues::REFUS_ENTIER, 'string'), sprintf(ValeursLues::REFUS_TEXTE, 'null')], $refus)
~~~~~

## `test_l_entier_facultatif_d_un_champ_est_rendu_tel_quel_ou_nul`

- **Ligne** : 347
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_type_en_ligne_ou_un_silence`
- **Entrée à créer** : `tests/Unit/ValeursLuesTest` · `test_l_entier_facultatif_d_un_champ_est_rendu_tel_quel_ou_nul` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->assertSame(0, ValeursLues::entierOuNulDe(['capital_social' => 0], 'capital_social'))
2. $this->assertNull(ValeursLues::entierOuNulDe(['capital_social' => null], 'capital_social'))
~~~~~

## `test_l_entier_facultatif_d_un_autre_type_est_refuse`

- **Ligne** : 353
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_type_en_ligne_ou_un_silence`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->expectException(UnexpectedValueException::class)
2. $this->expectExceptionMessage(sprintf(ValeursLues::REFUS_ENTIER, 'string'))
~~~~~

## `test_un_champ_present_est_rendu_tel_quel_meme_nul`

- **Ligne** : 361
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_type_en_ligne_ou_un_silence`
- **Entrée à créer** : `tests/Unit/ValeursLuesTest` · `test_un_champ_present_est_rendu_tel_quel_meme_nul` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame('12.50', ValeursLues::champ(['jusqu_a' => '12.50', 'benefice' => null], 'jusqu_a'))
2. $this->assertNull(ValeursLues::champ(['jusqu_a' => '12.50', 'benefice' => null], 'benefice'))
3. $this->assertSame([], ValeursLues::champ(['paliers' => []], 'paliers'))
~~~~~

## `test_l_entier_d_un_champ_est_rendu_tel_quel`

- **Ligne** : 368
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_type_en_ligne_ou_un_silence`
- **Entrée à créer** : `tests/Unit/ValeursLuesTest` · `test_l_entier_d_un_champ_est_rendu_tel_quel` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->assertSame(0, ValeursLues::entierDe(['sequence' => 0], 'sequence'))
2. $this->assertSame(-12, ValeursLues::entierDe(['montant' => -12, 'sequence' => 3], 'montant'))
~~~~~

## `test_l_entier_d_un_champ_absent_ou_d_un_autre_type_est_refuse`

- **Ligne** : 374
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_type_en_ligne_ou_un_silence`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->assertSame([sprintf(ValeursLues::REFUS_ENTIER, 'string'), sprintf(ValeursLues::REFUS_CHAMP, 'sequence')], $refus)
~~~~~

## `test_un_texte_facultatif_est_rendu_tel_quel_ou_nul`

- **Ligne** : 392
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_type_en_ligne_ou_un_silence`
- **Entrée à créer** : `tests/Unit/ValeursLuesTest` · `test_un_texte_facultatif_est_rendu_tel_quel_ou_nul` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame('0', ValeursLues::texteOuNul('0'))
2. $this->assertSame('', ValeursLues::texteOuNul(''))
3. $this->assertNull(ValeursLues::texteOuNul(null))
~~~~~

## `test_un_texte_facultatif_d_un_autre_type_est_refuse`

- **Ligne** : 399
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_type_en_ligne_ou_un_silence`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->expectException(UnexpectedValueException::class)
2. $this->expectExceptionMessage(sprintf(ValeursLues::REFUS_TEXTE, 'int'))
~~~~~

## `test_un_tableau_est_rendu_tel_quel`

- **Ligne** : 407
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_type_en_ligne_ou_un_silence`
- **Entrée à créer** : `tests/Unit/ValeursLuesTest` · `test_un_tableau_est_rendu_tel_quel` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->assertSame(['ville' => 'Lyon', 3 => null], ValeursLues::tableau(['ville' => 'Lyon', 3 => null]))
2. $this->assertSame([], ValeursLues::tableau([]))
~~~~~

## `test_une_valeur_qui_n_est_pas_un_tableau_est_refusee`

- **Ligne** : 428
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_type_en_ligne_ou_un_silence`
- **Entrée à créer** : `tests/Unit/ValeursLuesTest` · `test_une_valeur_qui_n_est_pas_un_tableau_est_refusee` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->expectException(UnexpectedValueException::class)
2. $this->expectExceptionMessage(sprintf(ValeursLues::REFUS_TABLEAU, $type))
~~~~~

## `test_les_champs_d_un_tableau_sont_rendus_tels_quels_dans_leur_ordre`

- **Ligne** : 436
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_type_en_ligne_ou_un_silence`
- **Entrée à créer** : `tests/Unit/ValeursLuesTest` · `test_les_champs_d_un_tableau_sont_rendus_tels_quels_dans_leur_ordre` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->assertSame(['nom' => 'Caisse 1', 'code' => null], ValeursLues::champs(['nom' => 'Caisse 1', 'code' => null]))
2. $this->assertSame([], ValeursLues::champs([]))
~~~~~

## `test_un_tableau_qui_a_une_cle_entiere_ou_une_valeur_qui_n_est_pas_un_tableau_est_refuse`

- **Ligne** : 458
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_type_en_ligne_ou_un_silence`
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->expectException(UnexpectedValueException::class)
2. $this->expectExceptionMessage($refus)
~~~~~

## `test_les_lignes_d_un_repeteur_sont_rendues_sous_leurs_cles_dans_leur_ordre`

- **Ligne** : 466
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_type_en_ligne_ou_un_silence`
- **Entrée à créer** : `tests/Unit/ValeursLuesTest` · `test_les_lignes_d_un_repeteur_sont_rendues_sous_leurs_cles_dans_leur_ordre` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->assertSame($lignes, ValeursLues::lignes($lignes))
2. $this->assertSame([], ValeursLues::lignes([]))
~~~~~

## `test_des_lignes_qui_ne_sont_pas_des_tableaux_de_champs_sont_refusees`

- **Ligne** : 487
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_type_en_ligne_ou_un_silence`
- **Entrée à créer** : `tests/Unit/ValeursLuesTest` · `test_des_lignes_qui_ne_sont_pas_des_tableaux_de_champs_sont_refusees` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->expectException(UnexpectedValueException::class)
2. $this->expectExceptionMessage($refus)
~~~~~

## `test_la_valeur_au_bout_d_un_chemin_est_rendue_ou_nulle_quand_un_maillon_manque`

- **Ligne** : 500
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_seuil_qui_baisse`
- **Entrée à créer** : `tests/Unit/ValeursLuesTest` · `test_la_valeur_au_bout_d_un_chemin_est_rendue_ou_nulle_quand_un_maillon_manque` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (10) :

~~~~~
1. $this->assertSame('rne', ValeursLues::valeurAu($reponse, 'adresse', 'source'))
2. $this->assertSame(['source' => 'rne', 'complement' => null, 'voie' => '', 'numero' => 0], ValeursLues::valeurAu($reponse, 'adresse'))
3. $this->assertSame('', ValeursLues::valeurAu($reponse, 'adresse', 'voie'))
4. $this->assertSame(0, ValeursLues::valeurAu($reponse, 'adresse', 'numero'))
5. $this->assertSame($reponse, ValeursLues::valeurAu($reponse))
6. $this->assertNull(ValeursLues::valeurAu($reponse, 'adresse', 'complement'))
7. $this->assertNull(ValeursLues::valeurAu($reponse, 'adresse', 'ville'))
8. $this->assertNull(ValeursLues::valeurAu($reponse, 'nom', 'source'))
9. $this->assertNull(ValeursLues::valeurAu(null, 'adresse'))
10. $this->assertNull(ValeursLues::valeurAu('rne', 'adresse'))
~~~~~

## `test_un_objet_de_la_classe_attendue_ou_d_une_classe_qui_en_herite_est_rendu_tel_quel`

- **Ligne** : 516
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_type_en_ligne_ou_un_silence`
- **Entrée à créer** : `tests/Unit/ValeursLuesTest` · `test_un_objet_de_la_classe_attendue_ou_d_une_classe_qui_en_herite_est_rendu_tel_quel` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->assertSame($iterateur, ValeursLues::instance($iterateur, ArrayIterator::class))
2. $this->assertSame($recursif, ValeursLues::instance($recursif, ArrayIterator::class))
~~~~~

## `test_une_valeur_qui_n_est_pas_un_objet_de_la_classe_attendue_est_refusee`

- **Ligne** : 538
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_type_en_ligne_ou_un_silence`
- **Entrée à créer** : `tests/Unit/ValeursLuesTest` · `test_une_valeur_qui_n_est_pas_un_objet_de_la_classe_attendue_est_refusee` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->expectException(UnexpectedValueException::class)
2. $this->expectExceptionMessage(sprintf(ValeursLues::REFUS_INSTANCE, ArrayIterator::class, $type))
~~~~~
