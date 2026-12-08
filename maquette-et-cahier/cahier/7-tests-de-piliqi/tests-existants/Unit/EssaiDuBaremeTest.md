# `tests/Unit/EssaiDuBaremeTest.php`

- **Sort du fichier** : garder
- **Module** : 5 (7)
- **Objet** : Barème du prix de vente et ses arrondis (paramètres des produits).
- **Tests** : 7 ; **assertions** (développées dans les aides) : 38 ; sorts : garder 7

## `test_un_essai_lisible_avec_arrondi_montre_le_prix_avant_et_apres_et_le_detail`

- **Ligne** : 31
- **Sort** : garder
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. $this->assertSame('12,56 €', $lecture['avant'])
2. $this->assertSame('9,00 €', $lecture['apres'])
3. $this->assertSame([['texte' => '(0,47 € + 10,00 €) × (1 + 20 %) = 12,56 €', 'grise' => false], ['texte' => 'Le prix exact est 12,564 € ; l\'arrondi se fait sur ce prix exact, pas sur 12,56 €.', 'grise' => true], ['texte' => 'Bénéfice du barème : 10,00 € HT, palier « inférieur à 2,00 € ».', 'grise' => true], ['texte' => 'Bénéfice réel 7,03 € HT (visé 10,00 €).', 'grise' => true],], $lecture['lignes'])
4. $this->assertSame(['12,56 €', '13,00 €'], [$alEuro['avant'], $alEuro['apres']])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_prix_exact_se_dit_quand_il_a_plus_de_deux_decimales_et_seulement_avec_un_arrondi`

- **Ligne** : 49
- **Sort** : garder
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new BaremePrixDeVente([['jusqu_a' => 1000, 'benefice' => 400]], null, ArrondiDuPrixDeVente::Aucun), 47467, 2000)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (9) :

~~~~~
1. $this->assertSame(['10,50 €', '10,00 €'], [$lecture['avant'], $lecture['apres']])
2. $this->assertSame('(4,7467 € + 4,00 €) × (1 + 20 %) = 10,50 €', self::textes($lecture)[0])
3. $this->assertContains('Le prix exact est 10,49604 € ; l\'arrondi se fait sur ce prix exact, pas sur 10,50 €.', self::textes($lecture))
4. $this->assertNotContains('Le prix exact est 10,49604 € ; l\'arrondi se fait sur ce prix exact, pas sur 10,50 €.', self::textes($sansArrondi))
5. $this->assertCount(3, $sansArrondi['lignes'], 'Sans arrondi : le calcul, le bénéfice du barème, le bénéfice réel.')
6. $this->assertCount(3, $auCentime['lignes'], 'Un prix exact de 10,50 € n\'a rien de plus à dire.')
7. $this->assertSame('11,00 €', $auCentime['apres'], '10,50 € exactement monte.')
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_prix_d_achat_s_ecrit_au_dix_millieme_sans_zero_perdu_et_un_taux_sans_zero_inutile`

- **Ligne** : 67
- **Sort** : garder
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertSame('(0,1234 € + 10,00 €) × (1 + 8,5 %) = 10,98 €', self::textes(EssaiDuBareme::lire(self::bareme(ArrondiDuPrixDeVente::Aucun), 1234, 850))[0])
2. $this->assertSame('(0,12 € + 10,00 €) × (1 + 5,5 %) = 10,68 €', self::textes(EssaiDuBareme::lire(self::bareme(ArrondiDuPrixDeVente::Aucun), 1200, 550))[0])
3. $this->assertSame('(1 234,50 € + 60,00 €) × (1 + 20 %) = 1 553,40 €', self::textes(EssaiDuBareme::lire(self::bareme(ArrondiDuPrixDeVente::Aucun), 12345000, 2000))[0])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_palier_ou_le_dela_du_dernier_palier_se_dit`

- **Ligne** : 74
- **Sort** : garder
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertContains('Bénéfice du barème : 10,00 € HT, palier « inférieur à 2,00 € ».', self::textes(EssaiDuBareme::lire(self::bareme(ArrondiDuPrixDeVente::Aucun), 4700, 2000)))
2. $this->assertContains('Bénéfice du barème : 60,00 € HT, au-delà du dernier palier.', self::textes(EssaiDuBareme::lire(self::bareme(ArrondiDuPrixDeVente::Aucun), 990000, 2000)))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_prix_que_la_formule_n_arrondit_pas_le_dit`

- **Ligne** : 80
- **Sort** : garder
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new BaremePrixDeVente([], 0, ArrondiDuPrixDeVente::UnPrixEn9), 49900, 0)` ; `(new BaremePrixDeVente([], 0, ArrondiDuPrixDeVente::EuroLePlusProche), 400, 0)` ; `(new BaremePrixDeVente([], 0, ArrondiDuPrixDeVente::EuroLePlusProche), 185000, 0)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (8) :

~~~~~
1. $this->assertSame('4,99 €', $enNeuf['apres'])
2. $this->assertContains('Pas d\'arrondi à ce prix : sous 5 €, le prix reste tel quel.', self::textes($enNeuf))
3. $this->assertSame('0,04 €', $alEuro['apres'])
4. $this->assertContains('Pas d\'arrondi à ce prix : l\'arrondi donnerait 0 €, le prix reste tel quel.', self::textes($alEuro))
5. $this->assertSame('19,00 €', $arrondi['apres'])
6. $this->assertNotContains('Pas d\'arrondi à ce prix : sous 5 €, le prix reste tel quel.', self::textes($arrondi))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_benefice_prevu_l_essai_le_dit_et_ne_montre_aucun_prix`

- **Ligne** : 94
- **Sort** : garder
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new BaremePrixDeVente([['jusqu_a' => 5000, 'benefice' => 2000]], null, ArrondiDuPrixDeVente::Aucun), 800000, 2000)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame(['avant' => '—', 'apres' => '—', 'lignes' => [['texte' => 'Aucun bénéfice prévu à ce prix d\'achat : le prix de vente se saisit à la main.', 'grise' => false]],], $lecture)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_essai_illisible_demande_les_montants`

- **Ligne** : 105
- **Sort** : garder
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame(['avant' => '—', 'apres' => '—', 'lignes' => [['texte' => 'Saisissez un prix d\'achat HT, une TVA et un barème lisibles : des montants au centime (au dix-millième pour le prix d\'achat), sans lettre.', 'grise' => true]],], EssaiDuBareme::illisible())
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
