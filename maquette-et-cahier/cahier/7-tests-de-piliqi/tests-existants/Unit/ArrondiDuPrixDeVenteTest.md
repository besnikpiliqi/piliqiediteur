# `tests/Unit/ArrondiDuPrixDeVenteTest.php`

- **Sort du fichier** : garder
- **Module** : 5 (5)
- **Objet** : Barème du prix de vente et ses arrondis (paramètres des produits).
- **Tests** : 5 ; **assertions** (développées dans les aides) : 23 ; sorts : garder 5

## `test_chaque_exemple_de_l_editeur_dans_sa_formule`

- **Ligne** : 42
- **Sort** : garder
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new BaremePrixDeVente([], 0, $formule))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertSame($apres, (new BaremePrixDeVente([], 0, $formule))->prixDeVente($avant * 100, 0)['prix_vente_ttc'])
2. $this->assertSame($apres, $formule->arrondir($multiple))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_milieu_monte`

- **Ligne** : 66
- **Sort** : garder
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new BaremePrixDeVente([], 0, $formule))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame($apres, (new BaremePrixDeVente([], 0, $formule))->prixDeVente($avant * 100, 0)['prix_vente_ttc'])
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_prix_qui_deviendrait_zero_reste_tel_quel`

- **Ligne** : 88
- **Sort** : garder
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new BaremePrixDeVente([], 0, $formule))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertSame($prix, (new BaremePrixDeVente([], 0, $formule))->prixDeVente($prix * 100, 0)['prix_vente_ttc'])
2. $this->assertNull($formule->arrondir(0))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_formule_rien_ne_s_arrondit`

- **Ligne** : 94
- **Sort** : garder
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertNull(ArrondiDuPrixDeVente::Aucun->pasEnCentimes())
2. $this->assertNull(ArrondiDuPrixDeVente::Aucun->arrondir(1000))
3. $this->assertNull(ArrondiDuPrixDeVente::Aucun->raisonDuPrixLaisseTel())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_choisie_refuse_une_formule_inconnue`

- **Ligne** : 101
- **Sort** : garder
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (7) :

~~~~~
1. $this->assertThrows(fn () => ArrondiDuPrixDeVente::choisie(true, $formule), InvalidArgumentException::class, ArrondiDuPrixDeVente::REFUS_FORMULE_INCONNUE)
2. $this->assertSame(ArrondiDuPrixDeVente::Aucun, ArrondiDuPrixDeVente::choisie(false, 'dix'), 'Case décochée, aucune formule : le champ masqué n\'est pas lu.')
3. $this->assertSame(ArrondiDuPrixDeVente::EuroLePlusProche, ArrondiDuPrixDeVente::choisie(true, 'euro'))
4. $this->assertSame([ArrondiDuPrixDeVente::UnPrixEn9, ArrondiDuPrixDeVente::EuroLePlusProche, ArrondiDuPrixDeVente::MultipleDeCinq], ArrondiDuPrixDeVente::formules())
5. $this->assertSame(['aucun', 'x9', 'euro', 'cinq'], array_map(fn (ArrondiDuPrixDeVente $formule): string => $formule->value, ArrondiDuPrixDeVente::cases()))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
