# `tests/Unit/SaisieDecimaleTest.php`

- **Sort du fichier** : garder
- **Module** : tests généraux (10)
- **Objet** : Outils techniques communs (valeurs lues, saisies, en-têtes de confiance).
- **Tests** : 10 ; **assertions** (développées dans les aides) : 59 ; sorts : garder 10

## `test_une_notation_scientifique_se_lit_par_son_ecriture_decimale`

- **Ligne** : 29
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Browser/Socle/QuantitesEntieresTest` · `test_quantites_entieres_et_durees_en_heures_et_minutes`
- **Entrée à créer** : `tests/Unit/SaisieDecimaleTest` · `test_une_notation_scientifique_se_lit_par_son_ecriture_decimale` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->assertSame($centiemes, SaisieDecimale::enCentiemes($saisie))
~~~~~

## `test_une_notation_scientifique_garde_toutes_ses_decimales`

- **Ligne** : 40
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Browser/Socle/QuantitesEntieresTest` · `test_quantites_entieres_et_durees_en_heures_et_minutes`
- **Entrée à créer** : `tests/Unit/SaisieDecimaleTest` · `test_une_notation_scientifique_garde_toutes_ses_decimales` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (8) :

~~~~~
1. $this->assertSame(832, SaisieDecimale::enCentiemes('8.3249996e0'))
2. $this->assertSame(123456, SaisieDecimale::enMillioniemes('1.23456e-1'))
3. $this->assertSame($message, $refus->getMessage()) ⟵ SaisieDecimaleTest::assertThrows()
4. $this->fail("La saisie devait être refusée : {$message}") ⟵ SaisieDecimaleTest::assertThrows()
5. $this->assertThrows(fn () => SaisieDecimale::montantAuCentime('6.0000004e0'), SaisieDecimale::REFUS_MONTANT_TROP_PRECIS)
6. $this->assertSame($message, $refus->getMessage()) ⟵ SaisieDecimaleTest::assertThrows()
7. $this->fail("La saisie devait être refusée : {$message}") ⟵ SaisieDecimaleTest::assertThrows()
8. $this->assertThrows(fn () => SaisieDecimale::enMillioniemes('1.2345674e-1'), SaisieDecimale::REFUS_PRIX_D_ACHAT_TROP_PRECIS)
~~~~~

## `test_un_flottant_se_lit_par_son_ecriture_la_plus_courte_et_s_arrondit_une_seule_fois`

- **Ligne** : 72
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Browser/Socle/QuantitesEntieresTest` · `test_quantites_entieres_et_durees_en_heures_et_minutes`
- **Entrée à créer** : `tests/Unit/SaisieDecimaleTest` · `test_un_flottant_se_lit_par_son_ecriture_la_plus_courte_et_s_arrondit_une_seule_fois` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->assertSame($centiemes, SaisieDecimale::enCentiemes($saisie))
~~~~~

## `test_un_montant_et_un_prix_d_achat_en_flottant_se_lisent_a_leur_derniere_decimale`

- **Ligne** : 83
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Browser/Socle/QuantitesEntieresTest` · `test_quantites_entieres_et_durees_en_heures_et_minutes`
- **Entrée à créer** : `tests/Unit/SaisieDecimaleTest` · `test_un_montant_et_un_prix_d_achat_en_flottant_se_lisent_a_leur_derniere_decimale` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (14) :

~~~~~
1. $this->assertSame(650, SaisieDecimale::montantAuCentime(6.5))
2. $this->assertSame(123456, SaisieDecimale::enMillioniemes(0.123456))
3. $this->assertSame($message, $refus->getMessage()) ⟵ SaisieDecimaleTest::assertThrows()
4. $this->fail("La saisie devait être refusée : {$message}") ⟵ SaisieDecimaleTest::assertThrows()
5. $this->assertThrows(fn () => SaisieDecimale::montantAuCentime(6.005), SaisieDecimale::REFUS_MONTANT_TROP_PRECIS)
6. $this->assertSame($message, $refus->getMessage()) ⟵ SaisieDecimaleTest::assertThrows()
7. $this->fail("La saisie devait être refusée : {$message}") ⟵ SaisieDecimaleTest::assertThrows()
8. $this->assertThrows(fn () => SaisieDecimale::montantAuCentime(6.0000001), SaisieDecimale::REFUS_MONTANT_TROP_PRECIS)
9. $this->assertSame($message, $refus->getMessage()) ⟵ SaisieDecimaleTest::assertThrows()
10. $this->fail("La saisie devait être refusée : {$message}") ⟵ SaisieDecimaleTest::assertThrows()
11. $this->assertThrows(fn () => SaisieDecimale::montantAuCentime(0.1 + 0.2), SaisieDecimale::REFUS_MONTANT_TROP_PRECIS)
12. $this->assertSame($message, $refus->getMessage()) ⟵ SaisieDecimaleTest::assertThrows()
13. $this->fail("La saisie devait être refusée : {$message}") ⟵ SaisieDecimaleTest::assertThrows()
14. $this->assertThrows(fn () => SaisieDecimale::enMillioniemes(0.1234567), SaisieDecimale::REFUS_PRIX_D_ACHAT_TROP_PRECIS)
~~~~~

## `test_la_lecture_d_un_flottant_ne_depend_pas_des_reglages_de_php`

- **Ligne** : 98
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_seuil_qui_baisse`
- **Entrée à créer** : `tests/Unit/SaisieDecimaleTest` · `test_la_lecture_d_un_flottant_ne_depend_pas_des_reglages_de_php` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->assertSame([833, 832], [SaisieDecimale::enCentiemes(8.325), SaisieDecimale::enCentiemes(8.3249996)])
~~~~~

## `test_un_nombre_hors_limites_est_refuse_jamais_lu_zero`

- **Ligne** : 133
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_type_en_ligne_ou_un_silence`
- **Entrée à créer** : `tests/Unit/SaisieDecimaleTest` · `test_un_nombre_hors_limites_est_refuse_jamais_lu_zero` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new InvalidArgumentException('Montant hors limites.'))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->expectExceptionObject(new InvalidArgumentException('Montant hors limites.'))
~~~~~

## `test_un_montant_hors_limites_est_refuse_jamais_lu_zero`

- **Ligne** : 141
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Unit/Qualite/QualiteTest` · `test_seuils_refuse_un_type_en_ligne_ou_un_silence`
- **Entrée à créer** : `tests/Unit/SaisieDecimaleTest` · `test_un_montant_hors_limites_est_refuse_jamais_lu_zero` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new InvalidArgumentException('Montant hors limites.'))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->expectExceptionObject(new InvalidArgumentException('Montant hors limites.'))
~~~~~

## `test_la_borne_du_calcul_se_compte_apres_l_arrondi`

- **Ligne** : 153
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Browser/Socle/QuantitesEntieresTest` · `test_quantites_entieres_et_durees_en_heures_et_minutes`
- **Entrée à créer** : `tests/Unit/SaisieDecimaleTest` · `test_la_borne_du_calcul_se_compte_apres_l_arrondi` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new InvalidArgumentException('Montant hors limites.'))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertSame(99_999_999_999_999, SaisieDecimale::montantAuCentime('999999999999.99'))
2. $this->assertSame(99_999_999_999_999, SaisieDecimale::enCentiemes('999999999999.994'))
3. $this->assertSame(-99_999_999_999_999, SaisieDecimale::enCentiemes('-999999999999.99'))
4. $this->expectExceptionObject(new InvalidArgumentException('Montant hors limites.'))
~~~~~

## `test_une_saisie_se_lit_exactement_quelle_que_soit_son_ecriture`

- **Ligne** : 171
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Browser/Socle/QuantitesEntieresTest` · `test_quantites_entieres_et_durees_en_heures_et_minutes`
- **Entrée à créer** : `tests/Unit/SaisieDecimaleTest` · `test_une_saisie_se_lit_exactement_quelle_que_soit_son_ecriture` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (17) :

~~~~~
1. $this->assertSame(2500, SaisieDecimale::enCentiemes(25))
2. $this->assertSame(5, SaisieDecimale::enCentiemes('0.05'))
3. $this->assertSame(150, SaisieDecimale::enCentiemes('0000000000001.50'))
4. $this->assertSame(123400, SaisieDecimale::enMillioniemes('0.1234'))
5. $this->assertSame(123456789012345678, SaisieDecimale::enMillioniemes(' 123456789012.345678 '))
6. $this->assertSame($message, $refus->getMessage()) ⟵ SaisieDecimaleTest::assertThrows()
7. $this->fail("La saisie devait être refusée : {$message}") ⟵ SaisieDecimaleTest::assertThrows()
8. $this->assertThrows(fn () => SaisieDecimale::enCentiemes(null), 'Nombre illisible.')
9. $this->assertSame($message, $refus->getMessage()) ⟵ SaisieDecimaleTest::assertThrows()
10. $this->fail("La saisie devait être refusée : {$message}") ⟵ SaisieDecimaleTest::assertThrows()
11. $this->assertThrows(fn () => SaisieDecimale::enCentiemes([]), 'Nombre illisible.')
12. $this->assertSame($message, $refus->getMessage()) ⟵ SaisieDecimaleTest::assertThrows()
13. $this->fail("La saisie devait être refusée : {$message}") ⟵ SaisieDecimaleTest::assertThrows()
14. $this->assertThrows(fn () => SaisieDecimale::enCentiemes('douze'), '« douze » n\'est pas un nombre.')
15. $this->assertSame($message, $refus->getMessage()) ⟵ SaisieDecimaleTest::assertThrows()
16. $this->fail("La saisie devait être refusée : {$message}") ⟵ SaisieDecimaleTest::assertThrows()
17. $this->assertThrows(fn () => SaisieDecimale::montantAuCentime('12,50'), '« 12,50 » n\'est pas un nombre.')
~~~~~

## `test_un_montant_et_un_prix_d_achat_se_lisent_a_leur_derniere_decimale`

- **Ligne** : 189
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Browser/Socle/QuantitesEntieresTest` · `test_quantites_entieres_et_durees_en_heures_et_minutes`
- **Entrée à créer** : `tests/Unit/SaisieDecimaleTest` · `test_un_montant_et_un_prix_d_achat_se_lisent_a_leur_derniere_decimale` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (11) :

~~~~~
1. $this->assertSame(650, SaisieDecimale::montantAuCentime('6.5'))
2. $this->assertSame(50, SaisieDecimale::montantAuCentime('0.50'))
3. $this->assertSame(605, SaisieDecimale::montantAuCentime('6.050'))
4. $this->assertSame(600, SaisieDecimale::montantAuCentime('6.000'))
5. $this->assertSame(123456, SaisieDecimale::enMillioniemes('0.1234560'))
6. $this->assertSame($message, $refus->getMessage()) ⟵ SaisieDecimaleTest::assertThrows()
7. $this->fail("La saisie devait être refusée : {$message}") ⟵ SaisieDecimaleTest::assertThrows()
8. $this->assertThrows(fn () => SaisieDecimale::montantAuCentime('6.005'), SaisieDecimale::REFUS_MONTANT_TROP_PRECIS)
9. $this->assertSame($message, $refus->getMessage()) ⟵ SaisieDecimaleTest::assertThrows()
10. $this->fail("La saisie devait être refusée : {$message}") ⟵ SaisieDecimaleTest::assertThrows()
11. $this->assertThrows(fn () => SaisieDecimale::enMillioniemes('0.1234567'), SaisieDecimale::REFUS_PRIX_D_ACHAT_TROP_PRECIS)
~~~~~
