# `tests/Unit/BaremePrixDeVenteTest.php`

- **Sort du fichier** : garder
- **Module** : 5 (20)
- **Objet** : Barème du prix de vente et ses arrondis (paramètres des produits).
- **Tests** : 20 ; **assertions** (développées dans les aides) : 88 ; sorts : garder 20

## `test_le_benefice_depend_du_palier_du_prix_dachat`

- **Ligne** : 38
- **Sort** : garder
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame($benefice, BaremePrixDeVente::parDefaut()->beneficePour($prixAchatHt))
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_prix_de_vente_ajoute_le_benefice_au_prix_dachat_puis_la_tva`

- **Ligne** : 43
- **Sort** : garder
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertSame(['prix_vente_ttc' => 1256, 'prix_cible_ttc' => 1256, 'benefice' => 1000, 'laisse_tel_quel' => false], $bareme->prixDeVente(4700, 2000))
2. $this->assertSame(19200, $bareme->prixDeVente(1000000, 2000)['prix_vente_ttc'])
3. $this->assertSame(6330, $bareme->prixDeVente(200000, 550)['prix_vente_ttc'], '(20 + 40) x 1,055 = 63,30.')
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_arrondi_ramene_le_prix_au_x9_le_plus_proche`

- **Ligne** : 69
- **Sort** : garder
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame($prixArrondi, $sansBeneficeNiTva->prixDeVente($prixCibleTtc, 0)['prix_vente_ttc'])
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_benefice_au_dela_un_article_plus_cher_n_a_pas_de_prix_propose`

- **Ligne** : 80
- **Sort** : garder
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertSame(6000, $bareme->prixDeVente(300000, 2000)['prix_vente_ttc'])
2. $this->assertNull($bareme->beneficePour(500000))
3. $this->assertNull($bareme->prixDeVente(800000, 2000))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_bareme_vide_est_refuse`

- **Ligne** : 89
- **Sort** : garder
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->expectException(InvalidArgumentException::class)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_arrondi_x9_part_du_prix_cible_exact`

- **Ligne** : 114
- **Sort** : garder
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame(['prix_vente_ttc' => $prixArrondi, 'prix_cible_ttc' => $prixCibleAffiche], array_intersect_key($bareme->prixDeVente($prixAchatHt, $tauxTva) ?? [], ['prix_vente_ttc' => true, 'prix_cible_ttc' => true],))
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_palier_en_double_est_refuse`

- **Ligne** : 124
- **Sort** : garder
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->expectException(InvalidArgumentException::class)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_benefice_negatif_est_refuse`

- **Ligne** : 131
- **Sort** : garder
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->expectException(InvalidArgumentException::class)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_paliers_sont_ranges_par_prix_dachat`

- **Ligne** : 138
- **Sort** : garder
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertSame(1000, $bareme->beneficePour(10000))
2. $this->assertSame(3000, $bareme->beneficePour(50000))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_palier_a_zero_ou_un_benefice_au_dela_negatif_est_refuse`

- **Ligne** : 154
- **Sort** : garder
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertThrows($bareme, InvalidArgumentException::class, 'Chaque palier du barème a son propre prix d\'achat, supérieur à 0.')
2. $this->assertThrows($bareme, InvalidArgumentException::class, 'Un bénéfice du barème ne peut pas être négatif.')
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_palier_aux_montants_a_virgule_est_refuse`

- **Ligne** : 172
- **Sort** : garder
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertThrows($bareme, InvalidArgumentException::class, 'Les montants du barème sont des centimes entiers, jamais un nombre à virgule.')
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_montant_du_bareme_plus_precis_que_le_centime_est_refuse_jamais_arrondi`

- **Ligne** : 191
- **Sort** : garder
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertThrows(fn () => BaremePrixDeVente::depuisTableau([...$bareme, 'arrondi' => 'aucun']), InvalidArgumentException::class, SaisieDecimale::REFUS_MONTANT_TROP_PRECIS)
2. $this->assertSame([['jusqu_a' => 250, 'benefice' => 12]], $bareme->paliers)
3. $this->assertSame(6000, $bareme->beneficeAuDela)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_bareme_d_un_formulaire_se_lit_en_nombres`

- **Ligne** : 213
- **Sort** : garder
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. $this->assertSame([['jusqu_a' => 200, 'benefice' => 1000]], $bareme->paliers)
2. $this->assertSame(6000, $bareme->beneficeAuDela)
3. $this->assertNull(BaremePrixDeVente::depuisTableau(['paliers' => [['jusqu_a' => '2', 'benefice' => '10']], 'benefice_au_dela' => '', 'arrondi' => 'aucun'])->beneficeAuDela)
4. $this->assertThrows(fn () => BaremePrixDeVente::depuisTableau(['paliers' => [['jusqu_a' => '2', 'benefice' => '10'], ['jusqu_a' => '2.0', 'benefice' => '15']], 'benefice_au_dela' => null, 'arrondi' => 'aucun']), InvalidArgumentException::class, 'Chaque palier du barème a son propre prix d\'achat, supérieur à 0.',)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_bareme_s_ecrit_en_tableau_et_se_relit_a_l_identique`

- **Ligne** : 233
- **Sort** : garder
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertSame($tableau, $bareme->versTableau())
2. $this->assertEquals($bareme, BaremePrixDeVente::depuisTableau($tableau))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_milieu_se_juge_sur_le_prix_exact_jamais_sur_le_prix_au_centime`

- **Ligne** : 247
- **Sort** : garder
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (7) :

~~~~~
1. $this->assertSame(['prix_vente_ttc' => 1000, 'prix_cible_ttc' => 1050, 'benefice' => 0, 'laisse_tel_quel' => false], $euro->prixDeVente(104950, 0))
2. $this->assertSame(1000, $cinq->prixDeVente(104950, 0)['prix_vente_ttc'])
3. $this->assertSame(1100, $euro->prixDeVente(105000, 0)['prix_vente_ttc'], '10,50 € exactement monte.')
4. $this->assertSame(['prix_vente_ttc' => 1000, 'prix_cible_ttc' => 1050], array_intersect_key($bareme->prixDeVente(47467, 2000) ?? [], ['prix_vente_ttc' => true, 'prix_cible_ttc' => true]), '(4,7467 + 4) x 1,2 = 10,49604 €.')
5. $this->assertSame(1100, $bareme->prixDeVente(47500, 2000)['prix_vente_ttc'], '(4,75 + 4) x 1,2 = 10,50 € exactement.')
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_chaque_formule_d_un_meme_prix`

- **Ligne** : 279
- **Sort** : garder
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new BaremePrixDeVente([['jusqu_a' => 10000, 'benefice' => $benefice]], null, $formule))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame($prixParFormule, $prix)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_laisse_tel_quel_dit_quand_la_formule_n_arrondit_pas`

- **Ligne** : 295
- **Sort** : garder
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new BaremePrixDeVente([], 0, $formule))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($laisseTelQuel(ArrondiDuPrixDeVente::Aucun, 40))
2. $this->assertTrue($laisseTelQuel(ArrondiDuPrixDeVente::UnPrixEn9, 499))
3. $this->assertTrue($laisseTelQuel(ArrondiDuPrixDeVente::EuroLePlusProche, 49))
4. $this->assertTrue($laisseTelQuel(ArrondiDuPrixDeVente::MultipleDeCinq, 249))
5. $this->assertFalse($laisseTelQuel(ArrondiDuPrixDeVente::UnPrixEn9, 500))
6. $this->assertFalse($laisseTelQuel(ArrondiDuPrixDeVente::EuroLePlusProche, 50))
7. $this->assertFalse($laisseTelQuel(ArrondiDuPrixDeVente::MultipleDeCinq, 250))
8. $this->assertFalse($laisseTelQuel(ArrondiDuPrixDeVente::EuroLePlusProche, 1800), 'Un prix que l\'arrondi laisse identique est un prix arrondi.')
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_palier_pour`

- **Ligne** : 309
- **Sort** : garder
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new BaremePrixDeVente([['jusqu_a' => 5000, 'benefice' => 2000]], null, ArrondiDuPrixDeVente::Aucun))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. $this->assertSame(200, $bareme->palierPour(19900))
2. $this->assertSame(500, $bareme->palierPour(20000))
3. $this->assertNull($bareme->palierPour(990000), 'Au-delà du dernier palier.')
4. $this->assertNull((new BaremePrixDeVente([['jusqu_a' => 5000, 'benefice' => 2000]], null, ArrondiDuPrixDeVente::Aucun))->palierPour(800000))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_formule_inconnue_ou_absente_est_refusee`

- **Ligne** : 319
- **Sort** : garder
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertThrows(fn () => BaremePrixDeVente::depuisTableau(['paliers' => $paliers, 'benefice_au_dela' => '60', 'arrondi' => 'dix']), InvalidArgumentException::class, ArrondiDuPrixDeVente::REFUS_FORMULE_INCONNUE)
2. $this->assertThrows(fn () => BaremePrixDeVente::depuisTableau(['paliers' => $paliers, 'benefice_au_dela' => '60']), UnexpectedValueException::class)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_bareme_de_chaque_formule_s_ecrit_en_tableau_et_se_relit_a_l_identique`

- **Ligne** : 327
- **Sort** : garder
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertSame($formule->value, $bareme->versTableau()['arrondi'])
2. $this->assertEquals($bareme, BaremePrixDeVente::depuisTableau($bareme->versTableau()))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
