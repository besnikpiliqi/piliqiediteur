# `tests/Feature/Proprietes/CalculsAuHasardTest.php`

- **Sort du fichier** : garder
- **Module** : 6 (4)
- **Objet** : Ventes et calculs tirés au hasard.
- **Tests** : 4 ; **assertions** (développées dans les aides) : 35 ; sorts : garder 4

## `test_une_vente_tiree_au_hasard_suit_la_regle_de_la_tva_ligne_par_ligne`

- **Ligne** : 50
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `GRAINE`, `NOMBRE_DE_CAS`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (11) :

~~~~~
1. $this->fail(sprintf("Le cas n° %d (graine %d) ne tient pas une règle.\nPlus petit cas qui échoue :\n%s\nÉchec : %s\nÀ garder comme test nommé, puis à corriger.", $rang, $tirage->graine, var_export($minimal, true), $echecMinimal->getMessage(),)) ⟵ VerifieDesProprietes::pourChaqueCas()
2. Assert::assertSame($ht, $montants['montant_ht'], "HT de la ligne {$rang} : son TTC moins sa TVA arrondie, un centime ajusté par taux")
3. Assert::assertSame($montants['montant_ttc'] - $montants['montant_ht'], $montants['montant_tva'], "TVA de la ligne {$rang} : TTC moins HT")
4. Assert::assertGreaterThanOrEqual(0, $montants['montant_tva'], "TVA de la ligne {$rang} jamais négative")
5. Assert::assertSame($ligne['taux_tva'] === $ligne['taux_tva_du_prix'] ? $ttcAuPrix : $ht, $montants['montant_ttc'], "TTC de la ligne {$rang} : quantité x PU TTC, remise déduite, ou son HT sans la TVA française")
6. Assert::assertSame(array_sum(array_column($calcul['lignes'], $montant)), $calcul['total'][$montant], "{$montant} du document : la somme de ses lignes") ⟵ CalculsAuHasardTest::verifierLesSommes()
7. Assert::assertSame(array_sum(array_column($calcul['taux'], $montant)), $calcul['total'][$montant], "{$montant} du document : la somme de ses taux") ⟵ CalculsAuHasardTest::verifierLesSommes()
8. Assert::assertSame($calcul['total']['montant_ht'] + $calcul['total']['montant_tva'], $calcul['total']['montant_ttc']) ⟵ CalculsAuHasardTest::verifierLesSommes()
9. Assert::assertLessThanOrEqual(1, abs($montants['montant_tva'] - self::arrondi($montants['montant_ht'] * $taux, 10000)), "BR-CO-17 : la TVA à {$taux} centièmes de point s'écarte de plus d'un centime de sa base x taux") ⟵ CalculsAuHasardTest::verifierLaTvaDeChaqueTaux()
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_tva_de_chaque_taux_reste_a_six_dixiemes_de_centime_de_sa_base_fois_le_taux`

- **Ligne** : 109
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `GRAINE`, `NOMBRE_DE_CAS`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->fail(sprintf("Le cas n° %d (graine %d) ne tient pas une règle.\nPlus petit cas qui échoue :\n%s\nÉchec : %s\nÀ garder comme test nommé, puis à corriger.", $rang, $tirage->graine, var_export($minimal, true), $echecMinimal->getMessage(),)) ⟵ VerifieDesProprietes::pourChaqueCas()
2. Assert::assertLessThanOrEqual(6000, abs($montants['montant_tva'] * 10000 - $montants['montant_ht'] * $taux), "La TVA à {$taux} centièmes de point s'écarte de plus de 0,6 centime de sa base x taux")
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_retours_tires_au_hasard_d_une_ligne_ne_rendent_jamais_plus_qu_elle`

- **Ligne** : 125
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `GRAINE`, `NOMBRE_DE_CAS`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (9) :

~~~~~
1. $this->fail(sprintf("Le cas n° %d (graine %d) ne tient pas une règle.\nPlus petit cas qui échoue :\n%s\nÉchec : %s\nÀ garder comme test nommé, puis à corriger.", $rang, $tirage->graine, var_export($minimal, true), $echecMinimal->getMessage(),)) ⟵ VerifieDesProprietes::pourChaqueCas()
2. Assert::assertGreaterThanOrEqual(0, $retour['montant_ht'], "HT du retour jusqu'à {$quantite} articles")
3. Assert::assertGreaterThanOrEqual(0, $retour['montant_tva'], "TVA du retour jusqu'à {$quantite} articles")
4. Assert::assertSame($retour['montant_ht'] + $retour['montant_tva'], $retour['montant_ttc'])
5. Assert::assertLessThanOrEqual($ligne['montant_ht'], $rendu['montant_ht'], 'Les retours ne rendent jamais plus que le HT de la ligne')
6. Assert::assertLessThanOrEqual($ligne['montant_tva'], $rendu['montant_tva'], 'Les retours ne rendent jamais plus que la TVA de la ligne')
7. Assert::assertSame([$ligne['montant_ht'], $ligne['montant_tva']], [$rendu['montant_ht'], $rendu['montant_tva']], 'Le retour de toute la ligne rend exactement ses montants')
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_achat_tire_au_hasard_garde_la_tva_ecrite_et_la_repartit_sans_ligne_negative`

- **Ligne** : 164
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `GRAINE`, `NOMBRE_DE_CAS`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (11) :

~~~~~
1. $this->fail(sprintf("Le cas n° %d (graine %d) ne tient pas une règle.\nPlus petit cas qui échoue :\n%s\nÉchec : %s\nÀ garder comme test nommé, puis à corriger.", $rang, $tirage->graine, var_export($minimal, true), $echecMinimal->getMessage(),)) ⟵ VerifieDesProprietes::pourChaqueCas()
2. Assert::assertGreaterThanOrEqual(0, $montants['montant_tva'], "TVA de la ligne {$rang} jamais négative")
3. Assert::assertLessThanOrEqual($montants['montant_ht'], $montants['montant_tva'], "TVA de la ligne {$rang} jamais plus grande que son HT")
4. Assert::assertSame($parTaux[$taux]['ht'], $montants['montant_ht'], "Base à {$taux} : la somme de ses lignes")
5. Assert::assertSame($parTaux[$taux]['tva'], $montants['montant_tva'], "TVA à {$taux} : la somme de ses lignes")
6. Assert::assertSame($cas['tva_ecrite'][$taux] ?? self::arrondi($montants['montant_ht'] * $taux, 10000), $montants['montant_tva'], "TVA à {$taux} : celle qu'écrit le fournisseur, sinon base x taux arrondi une fois")
7. Assert::assertSame(array_sum(array_column($calcul['lignes'], $montant)), $calcul['total'][$montant], "{$montant} du document : la somme de ses lignes") ⟵ CalculsAuHasardTest::verifierLesSommes()
8. Assert::assertSame(array_sum(array_column($calcul['taux'], $montant)), $calcul['total'][$montant], "{$montant} du document : la somme de ses taux") ⟵ CalculsAuHasardTest::verifierLesSommes()
9. Assert::assertSame($calcul['total']['montant_ht'] + $calcul['total']['montant_tva'], $calcul['total']['montant_ttc']) ⟵ CalculsAuHasardTest::verifierLesSommes()
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
