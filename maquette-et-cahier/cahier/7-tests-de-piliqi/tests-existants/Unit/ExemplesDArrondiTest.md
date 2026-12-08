# `tests/Unit/ExemplesDArrondiTest.php`

- **Sort du fichier** : garder
- **Module** : 5 (5)
- **Objet** : Barème du prix de vente et ses arrondis (paramètres des produits).
- **Tests** : 5 ; **assertions** (développées dans les aides) : 25 ; sorts : garder 5

## `test_la_phrase_de_chaque_formule_est_celle_de_la_maquette`

- **Ligne** : 18
- **Sort** : garder
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertSame('77,60 € devient 79 €, 74,00 € devient 69 €, 134,40 € devient 129 €. Un prix sous 5 € reste tel quel.', ExemplesDArrondi::phrase(ArrondiDuPrixDeVente::UnPrixEn9))
2. $this->assertSame('18,40 € devient 18 €, 18,50 € devient 19 €, 18,55 € devient 19 €.', ExemplesDArrondi::phrase(ArrondiDuPrixDeVente::EuroLePlusProche))
3. $this->assertSame('11,00 € devient 10 €, 12,50 € devient 15 €, 17,00 € devient 15 €, 17,50 € devient 20 €.', ExemplesDArrondi::phrase(ArrondiDuPrixDeVente::MultipleDeCinq))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_page_propose_les_trois_formules_dans_leur_ordre`

- **Ligne** : 25
- **Sort** : garder
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. $this->assertSame(['x9' => 'Un prix en 9', 'euro' => 'L\'euro le plus proche', 'cinq' => 'Le multiple de 5 € le plus proche'], ExemplesDArrondi::libelles())
2. $this->assertSame(['x9', 'euro', 'cinq'], array_keys(ExemplesDArrondi::phrases()))
3. $this->assertSame(ExemplesDArrondi::phrase(ArrondiDuPrixDeVente::EuroLePlusProche), ExemplesDArrondi::phrases()['euro'])
4. $this->assertSame('L\'euro le plus proche. Prix de vente TTC avant et après l\'arrondi.', ExemplesDArrondi::legende(ArrondiDuPrixDeVente::EuroLePlusProche))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_tableau_de_chaque_formule_est_celui_de_la_maquette`

- **Ligne** : 64
- **Sort** : garder
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertSame($attendu, array_map(fn (array $ligne): array => [$ligne['avant'], $ligne['apres'], $ligne['ecart']], $tableau))
2. $this->assertSame(array_map(fn (array $ligne): bool => $ligne[2] === '–', $attendu), array_map(fn (array $ligne): bool => $ligne['inchange'], $tableau), 'Une ligne est inchangée quand son prix l\'est : son écart est « – ».',)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_note_grise_dit_les_regles`

- **Ligne** : 76
- **Sort** : garder
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame('Pour « L\'euro le plus proche » et « Le multiple de 5 € le plus proche », un prix pile au milieu monte : 18,50 € devient 19 € à l\'euro près ; 12,50 € devient 15 € et 17,50 € devient 20 € au multiple de 5 €. ' .'Le milieu se juge sur le prix exact, avant son arrondi au centime : un prix exact de 10,495 €, qui s\'écrit 10,50 € au centime, n\'atteint pas le milieu et devient 10 € à l\'euro près. ' .'Un prix qui deviendrait 0 € reste tel quel : 0,40 € reste 0,40 € à l\'euro près, 2,40 € reste 2,40 € au multiple de 5 €. ' .'Pour un prix en 9, le milieu monte aussi : 75,00 € devient 79 €.', ExemplesDArrondi::regles(),)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_prix_exact_s_ecrit_sans_zero_inutile_au_dela_du_centime`

- **Ligne** : 87
- **Sort** : garder
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (7) :

~~~~~
1. $this->assertSame('10,495 €', ExemplesDArrondi::enEurosExact(1_049_500_000))
2. $this->assertSame('10,49604 €', ExemplesDArrondi::enEurosExact(1_049_604_000))
3. $this->assertSame('12,56 €', ExemplesDArrondi::enEurosExact(1_256_000_000))
4. $this->assertSame('1 234,00 €', ExemplesDArrondi::enEurosExact(123_400_000_000))
5. $this->assertSame('0,00000001 €', ExemplesDArrondi::enEurosExact(1))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
