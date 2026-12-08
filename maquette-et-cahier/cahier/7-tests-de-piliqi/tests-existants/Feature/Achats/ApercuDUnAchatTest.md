# `tests/Feature/Achats/ApercuDUnAchatTest.php`

- **Sort du fichier** : garder
- **Module** : 5 (4)
- **Objet** : Achats, avoirs des fournisseurs et stock.
- **Tests** : 4 ; **assertions** (développées dans les aides) : 17 ; sorts : garder 4

## `test_une_ligne_incomplete_ou_hors_bornes_est_ignoree_et_les_autres_se_calculent_sans_elle`

- **Ligne** : 18
- **Sort** : garder
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ConstructeurLigneAchat::class)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertSame(['valable'], array_keys($apercu->lignes))
2. $this->assertSame(['total_ht' => '20.00', 'total_tva' => '4.00', 'total_ttc' => '24.00'], $apercu->totaux)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_lignes_qui_suivent_une_ligne_ignoree_se_calculent_et_gardent_leur_produit`

- **Ligne** : 39
- **Sort** : garder
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ConstructeurLigneAchat::class)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertSame(['sans taux'], array_keys($apercu->lignes))
2. $this->assertSame(['Carnet', 'CARNET'], [$apercu->lignes['sans taux']['description'], $apercu->lignes['sans taux']['reference']])
3. $this->assertSame(['total_ht' => '10.00', 'total_tva' => '0.00', 'total_ttc' => '10.00'], $apercu->totaux)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_tva_ecrite_pour_un_taux_sans_ligne_laisse_la_proposition_de_piliqi`

- **Ligne** : 52
- **Sort** : garder
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ConstructeurLigneAchat::class)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame(['total_ht' => '10.00', 'total_tva' => '2.00', 'total_ttc' => '12.00'], $apercu->totaux)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_des_lignes_valables_dont_le_total_deborde_ne_donnent_aucun_apercu`

- **Ligne** : 62
- **Sort** : garder
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertSame('720000000000.00', $constructeur->apercu([$ligne])->totaux['total_ttc'])
2. $this->assertSame([], $apercu->lignes)
3. $this->assertSame(['total_ht' => '0.00', 'total_tva' => '0.00', 'total_ttc' => '0.00'], $apercu->totaux)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
