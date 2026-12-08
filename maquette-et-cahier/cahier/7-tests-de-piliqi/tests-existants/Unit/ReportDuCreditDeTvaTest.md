# `tests/Unit/ReportDuCreditDeTvaTest.php`

- **Sort du fichier** : garder
- **Module** : 10 (8)
- **Objet** : Report du crédit de TVA.
- **Tests** : 8 ; **assertions** (développées dans les aides) : 104 ; sorts : garder 8

## `test_la_chaine_mensuelle_de_la_maquette`

- **Ligne** : 36
- **Sort** : garder
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (11) :

~~~~~
1. $this->assertSame([-1640, 0, 0, 1640], self::solde($report, '2027-01'))
2. self::fail("La période du mois {$mois} n'est pas dans la chaîne.") ⟵ ReportDuCreditDeTvaTest::solde() → ReportDuCreditDeTvaTest::periode()
3. $this->assertSame([-2100, 1640, 0, 3740], self::solde($report, '2027-02'))
4. self::fail("La période du mois {$mois} n'est pas dans la chaîne.") ⟵ ReportDuCreditDeTvaTest::solde() → ReportDuCreditDeTvaTest::periode()
5. $this->assertSame([14000, 3740, 10260, 0], self::solde($report, '2027-03'))
6. self::fail("La période du mois {$mois} n'est pas dans la chaîne.") ⟵ ReportDuCreditDeTvaTest::solde() → ReportDuCreditDeTvaTest::periode()
7. $this->assertSame(StatutDuReport::SansCreditDeclare, $report->deLaPeriodeDu('2027-03')?->statut)
8. $this->assertSame('TVA du mois 140,00 € − crédit reporté 37,40 € = 102,60 € à payer.', TextesDuCreditDeTva::calculDeLaPeriode(CadenceDeLaTva::Mensuelle, '2027-03', self::periode($report, '2027-03')->reelle, StatutDuReport::SansCreditDeclare))
9. self::fail("La période du mois {$mois} n'est pas dans la chaîne.") ⟵ ReportDuCreditDeTvaTest::periode()
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_credit_de_depart_de_1_250_euros_entre_dans_la_chaine_a_la_periode_qui_suit_sa_declaration`

- **Ligne** : 53
- **Sort** : garder
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (22) :

~~~~~
1. $this->assertSame(StatutDuReport::SansCreditDeclare, self::periode($report, '2026-11')->statut)
2. self::fail("La période du mois {$mois} n'est pas dans la chaîne.") ⟵ ReportDuCreditDeTvaTest::periode()
3. $this->assertSame([184230, 0, 184230, 0], self::solde($report, '2026-11'))
4. self::fail("La période du mois {$mois} n'est pas dans la chaîne.") ⟵ ReportDuCreditDeTvaTest::solde() → ReportDuCreditDeTvaTest::periode()
5. $this->assertSame(StatutDuReport::Declaree, self::periode($report, '2026-12')->statut)
6. self::fail("La période du mois {$mois} n'est pas dans la chaîne.") ⟵ ReportDuCreditDeTvaTest::periode()
7. $this->assertSame([50000, 0, null, 125000], self::solde($report, '2026-12'))
8. self::fail("La période du mois {$mois} n'est pas dans la chaîne.") ⟵ ReportDuCreditDeTvaTest::solde() → ReportDuCreditDeTvaTest::periode()
9. $this->assertSame(StatutDuReport::AvecCreditDeclare, self::periode($report, '2027-01')->statut)
10. self::fail("La période du mois {$mois} n'est pas dans la chaîne.") ⟵ ReportDuCreditDeTvaTest::periode()
11. $this->assertSame([224000, 125000, 99000, 0], self::solde($report, '2027-01'))
12. self::fail("La période du mois {$mois} n'est pas dans la chaîne.") ⟵ ReportDuCreditDeTvaTest::solde() → ReportDuCreditDeTvaTest::periode()
13. $this->assertSame([-3000, 0, 0, 3000], self::solde($report, '2027-02'))
14. self::fail("La période du mois {$mois} n'est pas dans la chaîne.") ⟵ ReportDuCreditDeTvaTest::solde() → ReportDuCreditDeTvaTest::periode()
15. $this->assertSame([1000, 3000, 0, 2000], self::solde($report, '2027-03'))
16. self::fail("La période du mois {$mois} n'est pas dans la chaîne.") ⟵ ReportDuCreditDeTvaTest::solde() → ReportDuCreditDeTvaTest::periode()
17. $this->assertSame('TVA du mois 2 240,00 € − crédit reporté 1 250,00 € = 990,00 € à payer.', TextesDuCreditDeTva::calculDeLaPeriode(CadenceDeLaTva::Mensuelle, '2027-01', self::periode($report, '2027-01')->reelle, StatutDuReport::AvecCreditDeclare))
18. self::fail("La période du mois {$mois} n'est pas dans la chaîne.") ⟵ ReportDuCreditDeTvaTest::periode()
19. $this->assertSame('Déclaration de décembre 2026 : 1 250,00 € de crédit à reporter déclaré.', TextesDuCreditDeTva::calculDeLaPeriode(CadenceDeLaTva::Mensuelle, '2026-12', self::periode($report, '2026-12')->reelle, StatutDuReport::Declaree))
20. self::fail("La période du mois {$mois} n'est pas dans la chaîne.") ⟵ ReportDuCreditDeTvaTest::periode()
21. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
22. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_aucun_credit_declare_remet_la_chaine_a_zero`

- **Ligne** : 80
- **Sort** : garder
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (10) :

~~~~~
1. $this->assertSame([-5000, 0, 0, 5000], self::solde($report, '2027-01'))
2. self::fail("La période du mois {$mois} n'est pas dans la chaîne.") ⟵ ReportDuCreditDeTvaTest::solde() → ReportDuCreditDeTvaTest::periode()
3. $this->assertSame([-2000, 5000, null, 0], self::solde($report, '2027-02'))
4. self::fail("La période du mois {$mois} n'est pas dans la chaîne.") ⟵ ReportDuCreditDeTvaTest::solde() → ReportDuCreditDeTvaTest::periode()
5. $this->assertSame([3000, 0, 3000, 0], self::solde($report, '2027-03'))
6. self::fail("La période du mois {$mois} n'est pas dans la chaîne.") ⟵ ReportDuCreditDeTvaTest::solde() → ReportDuCreditDeTvaTest::periode()
7. $this->assertSame('Déclaration de février 2027 : aucun crédit à reporter déclaré.', TextesDuCreditDeTva::calculDeLaPeriode(CadenceDeLaTva::Mensuelle, '2027-02', self::periode($report, '2027-02')->reelle, StatutDuReport::Declaree))
8. self::fail("La période du mois {$mois} n'est pas dans la chaîne.") ⟵ ReportDuCreditDeTvaTest::periode()
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_mois_d_une_declaration_s_elide_devant_une_voyelle`

- **Ligne** : 97
- **Sort** : garder
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new CreditDeTva)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (7) :

~~~~~
1. $this->assertSame(['d\'octobre 2025', 'd\'avril 2026', 'd\'août 2026', 'de mars 2026', 'du 4e trimestre 2026'], [TextesDuCreditDeTva::deLaPeriode(CadenceDeLaTva::Mensuelle, '2025-10'), TextesDuCreditDeTva::deLaPeriode(CadenceDeLaTva::Mensuelle, '2026-04'), TextesDuCreditDeTva::deLaPeriode(CadenceDeLaTva::Mensuelle, '2026-08'), TextesDuCreditDeTva::deLaPeriode(CadenceDeLaTva::Mensuelle, '2026-03'), TextesDuCreditDeTva::deLaPeriode(CadenceDeLaTva::Trimestrielle, '2026-10'),],)
2. $this->assertSame('Déclaration d\'avril 2026 : 1 250,00 € de crédit à reporter déclaré.', TextesDuCreditDeTva::calculDeLaPeriode(CadenceDeLaTva::Mensuelle, '2026-04', self::periode($report, '2026-04')->reelle, StatutDuReport::Declaree))
3. self::fail("La période du mois {$mois} n'est pas dans la chaîne.") ⟵ ReportDuCreditDeTvaTest::periode()
4. $this->assertSame('-1 250,00 € (déclaration d\'octobre 2025)', TextesDuCreditDeTva::soldeDeclare((new CreditDeTva)->forceFill(['cadence' => CadenceDeLaTva::Mensuelle, 'periode' => '2025-10', 'solde' => -125000])))
5. $this->assertSame('aucun crédit (déclaration du 4e trimestre 2026)', TextesDuCreditDeTva::soldeDeclare((new CreditDeTva)->forceFill(['cadence' => CadenceDeLaTva::Trimestrielle, 'periode' => '2026-10', 'solde' => 0])))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_chaine_trimestrielle_additionne_les_trois_mois_avant_le_report`

- **Ligne** : 123
- **Sort** : garder
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (13) :

~~~~~
1. $this->assertSame([-3000, 0, 0, 3000], self::solde($report, '2027-02'))
2. self::fail("La période du mois {$mois} n'est pas dans la chaîne.") ⟵ ReportDuCreditDeTvaTest::solde() → ReportDuCreditDeTvaTest::periode()
3. $this->assertSame([10000, 3000, 7000, 0], self::solde($report, '2027-04'))
4. self::fail("La période du mois {$mois} n'est pas dans la chaîne.") ⟵ ReportDuCreditDeTvaTest::solde() → ReportDuCreditDeTvaTest::periode()
5. $this->assertNull($report->montrePar('2027-01'))
6. $this->assertNull($report->montrePar('2027-02'))
7. $this->assertSame('2027-01', $report->montrePar('2027-03')?->periode)
8. $this->assertNull($report->montrePar('2027-04'))
9. $this->assertSame('2027-04', $report->montrePar('2027-05')?->periode)
10. $this->assertSame('TVA du trimestre 100,00 € − crédit reporté 30,00 € = 70,00 € à payer.', TextesDuCreditDeTva::calculDeLaPeriode(CadenceDeLaTva::Trimestrielle, '2027-04', self::periode($report, '2027-04')->reelle, StatutDuReport::SansCreditDeclare))
11. self::fail("La période du mois {$mois} n'est pas dans la chaîne.") ⟵ ReportDuCreditDeTvaTest::periode()
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_estimation_a_sa_propre_chaine`

- **Ligne** : 154
- **Sort** : garder
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (19) :

~~~~~
1. $this->assertSame([1000, 0, 1000, 0], self::solde($report, '2027-01'))
2. self::fail("La période du mois {$mois} n'est pas dans la chaîne.") ⟵ ReportDuCreditDeTvaTest::solde() → ReportDuCreditDeTvaTest::periode()
3. $this->assertSame([-3000, 0, 0, 3000], self::solde($report, '2027-01', estimee: true))
4. self::fail("La période du mois {$mois} n'est pas dans la chaîne.") ⟵ ReportDuCreditDeTvaTest::solde() → ReportDuCreditDeTvaTest::periode()
5. $this->assertSame([2000, 0, 2000, 0], self::solde($report, '2027-02'))
6. self::fail("La période du mois {$mois} n'est pas dans la chaîne.") ⟵ ReportDuCreditDeTvaTest::solde() → ReportDuCreditDeTvaTest::periode()
7. $this->assertSame([2000, 3000, 0, 1000], self::solde($report, '2027-02', estimee: true))
8. self::fail("La période du mois {$mois} n'est pas dans la chaîne.") ⟵ ReportDuCreditDeTvaTest::solde() → ReportDuCreditDeTvaTest::periode()
9. $this->assertSame(-1000, self::periode($report, '2027-02')->estimee->signe())
10. self::fail("La période du mois {$mois} n'est pas dans la chaîne.") ⟵ ReportDuCreditDeTvaTest::periode()
11. $this->assertSame([3000, 1000, 2000, 0], self::solde($report, '2027-03', estimee: true))
12. self::fail("La période du mois {$mois} n'est pas dans la chaîne.") ⟵ ReportDuCreditDeTvaTest::solde() → ReportDuCreditDeTvaTest::periode()
13. $this->assertSame(self::solde($report, '2027-04'), self::solde($report, '2027-04', estimee: true))
14. self::fail("La période du mois {$mois} n'est pas dans la chaîne.") ⟵ ReportDuCreditDeTvaTest::solde() → ReportDuCreditDeTvaTest::periode()
15. self::fail("La période du mois {$mois} n'est pas dans la chaîne.") ⟵ ReportDuCreditDeTvaTest::solde() → ReportDuCreditDeTvaTest::periode()
16. $this->assertSame(['2027-01' => true, '2027-02' => true, '2027-03' => true, '2027-04' => false], array_map(fn (string $mois): bool => self::periode($report, $mois)->estimationDifferente(), ['2027-01' => '2027-01', '2027-02' => '2027-02', '2027-03' => '2027-03', '2027-04' => '2027-04']),)
17. self::fail("La période du mois {$mois} n'est pas dans la chaîne.") ⟵ ReportDuCreditDeTvaTest::periode()
18. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
19. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_charges_a_valider_de_la_periode_declaree_ne_changent_pas_son_resultat`

- **Ligne** : 176
- **Sort** : garder
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (15) :

~~~~~
1. $this->assertSame([1000, 0, null, 2000], self::solde($report, '2027-01'))
2. self::fail("La période du mois {$mois} n'est pas dans la chaîne.") ⟵ ReportDuCreditDeTvaTest::solde() → ReportDuCreditDeTvaTest::periode()
3. $this->assertSame(2000, self::periode($report, '2027-01')->estimee->creditAReporter)
4. self::fail("La période du mois {$mois} n'est pas dans la chaîne.") ⟵ ReportDuCreditDeTvaTest::periode()
5. $this->assertFalse(self::periode($report, '2027-01')->estimationDifferente())
6. self::fail("La période du mois {$mois} n'est pas dans la chaîne.") ⟵ ReportDuCreditDeTvaTest::periode()
7. $this->assertSame([5000, 2000, 3000, 0], self::solde($report, '2027-02'))
8. self::fail("La période du mois {$mois} n'est pas dans la chaîne.") ⟵ ReportDuCreditDeTvaTest::solde() → ReportDuCreditDeTvaTest::periode()
9. $this->assertSame(self::solde($report, '2027-02'), self::solde($report, '2027-02', estimee: true))
10. self::fail("La période du mois {$mois} n'est pas dans la chaîne.") ⟵ ReportDuCreditDeTvaTest::solde() → ReportDuCreditDeTvaTest::periode()
11. self::fail("La période du mois {$mois} n'est pas dans la chaîne.") ⟵ ReportDuCreditDeTvaTest::solde() → ReportDuCreditDeTvaTest::periode()
12. $this->assertFalse(self::periode($report, '2027-02')->estimationDifferente())
13. self::fail("La période du mois {$mois} n'est pas dans la chaîne.") ⟵ ReportDuCreditDeTvaTest::periode()
14. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
15. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_declaration_d_avant_l_arrivee_ne_sert_pas_de_point_de_depart`

- **Ligne** : 193
- **Sort** : garder
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (7) :

~~~~~
1. $this->assertNull($report->deLaPeriodeDu('2027-01'))
2. $this->assertSame([1000, 0, 1000, 0], self::solde($report, '2027-02'))
3. self::fail("La période du mois {$mois} n'est pas dans la chaîne.") ⟵ ReportDuCreditDeTvaTest::solde() → ReportDuCreditDeTvaTest::periode()
4. $this->assertSame(StatutDuReport::SansCreditDeclare, self::periode($report, '2027-02')->statut)
5. self::fail("La période du mois {$mois} n'est pas dans la chaîne.") ⟵ ReportDuCreditDeTvaTest::periode()
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
