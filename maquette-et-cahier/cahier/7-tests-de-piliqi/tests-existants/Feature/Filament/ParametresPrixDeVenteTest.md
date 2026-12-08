# `tests/Feature/Filament/ParametresPrixDeVenteTest.php`

- **Sort du fichier** : adapter
- **Module** : 5 (27)
- **Objet** : Écrans des produits, des achats et du stock.
- **Tests** : 27 ; **assertions** (développées dans les aides) : 212 ; sorts : adapter 27

## `test_chaque_magasin_voit_le_bareme_d_exemple_desactive`

- **Ligne** : 34
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(ParametresPrixDeVente::class)` ; `->fillForm(['actif' => true])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ParametresPrixDeVenteTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($magasin->prix_vente_automatique)
3. $this->assertNull($magasin->fresh()->baremePrixDeVenteActif())
4. $this->assertEquals(BaremePrixDeVente::parDefaut(), $magasin->fresh()->bareme_prix_vente)
5. ->assertFormSet(['actif' => false, 'benefice_au_dela' => 60.0, 'arrondi' => false, 'formule' => 'x9'])
6. ->assertCount('data.paliers', 7)
7. ->assertFormFieldIsDisabled('paliers')
8. ->assertFormFieldIsDisabled('benefice_au_dela')
9. ->assertSee('Voici un exemple de barème')
10. ->assertFormFieldIsEnabled('benefice_au_dela')
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_proprietaire_active_et_regle_son_bareme`

- **Ligne** : 52
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(ParametresPrixDeVente::class)` ; `->fillForm(['actif' => true, 'benefice_au_dela' => 80, 'arrondi' => true, 'formule' => 'euro'])` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ParametresPrixDeVenteTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. $this->assertSame(BaremePrixDeVente::parDefaut()->paliers, $bareme->paliers)
4. $this->assertSame([8000, ArrondiDuPrixDeVente::EuroLePlusProche], [$bareme->beneficeAuDela, $bareme->arrondi])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_desactiver_le_calcul_garde_le_bareme_pour_plus_tard`

- **Ligne** : 70
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(ParametresPrixDeVente::class)` ; `->fillForm(['actif' => true])` ; `->set('data.paliers', [['jusqu_a' => '10', 'benefice' => '20']])` ; `->call('save')` ; `->fillForm(['actif' => false])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ParametresPrixDeVenteTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. $this->assertFalse($magasin->prix_vente_automatique)
4. $this->assertNull($magasin->baremePrixDeVenteActif())
5. ->assertFormSet(['actif' => false])
6. ->assertCount('data.paliers', 1)
7. $this->assertSame([['jusqu_a' => 1000, 'benefice' => 2000]], $magasin->fresh()->baremePrixDeVenteActif()->paliers)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_magasin_remplace_l_exemple_par_ses_propres_paliers`

- **Ligne** : 101
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(ParametresPrixDeVente::class)` ; `->fillForm(['actif' => true, 'benefice_au_dela' => null])` ; `->set('data.paliers', [ ['jusqu_a' => '50', 'benefice' => '25'], ['jusqu_a' => '5', 'benefice' => '12'], ['jusqu_a' => '200', 'benefice' => '40'], ])` ; `->call('save')` ; `->fillForm(['essai_prix_achat_ht' => '250'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ParametresPrixDeVenteTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. $this->assertSame([['jusqu_a' => 500, 'benefice' => 1200], ['jusqu_a' => 5000, 'benefice' => 2500], ['jusqu_a' => 20000, 'benefice' => 4000],], $bareme->paliers)
4. $this->assertNull($bareme->beneficeAuDela)
5. ->assertCount('data.paliers', 3)
6. ->assertSee('Aucun bénéfice prévu à ce prix d\'achat')
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_bareme_s_essaie_avant_d_etre_enregistre`

- **Ligne** : 129
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(ParametresPrixDeVente::class)` ; `->fillForm(['actif' => true, 'arrondi' => true, 'formule' => 'x9', 'essai_prix_achat_ht' => '0.47', 'essai_taux_tva' => '20'])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ParametresPrixDeVenteTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertSee(['Prix de vente TTC avant arrondi', 'Prix de vente TTC arrondi'])
3. ->assertSee('Bénéfice réel 7,03 € HT (visé 10,00 €).')
4. ->assertSee('(0,47 € + 10,00 €) × (1 + 20 %) = 12,56 €')
5. $this->assertSame(['12,56 €', '9,00 €'], [self::prixDeLEssai($page, 'avant'), self::prixDeLEssai($page, 'apres')])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_deux_paliers_au_meme_prix_dachat_sont_refuses`

- **Ligne** : 142
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(ParametresPrixDeVente::class)` ; `->fillForm(['actif' => true])` ; `->set('data.paliers', [['jusqu_a' => '5', 'benefice' => '10'], ['jusqu_a' => '5', 'benefice' => '20']])` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ParametresPrixDeVenteTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors(['paliers.0.jusqu_a', 'paliers.1.jusqu_a'])
3. $this->assertEquals(BaremePrixDeVente::parDefaut(), $magasin->fresh()->bareme_prix_vente)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_montant_du_bareme_a_trois_decimales_est_refuse_et_l_essai_ne_propose_aucun_prix`

- **Ligne** : 163
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(ParametresPrixDeVente::class)` ; `->fillForm(['actif' => true, 'benefice_au_dela' => '60.001', 'essai_prix_achat_ht' => '1', 'essai_taux_tva' => '20'])` ; `->set('data.paliers', [['jusqu_a' => '2.555', 'benefice' => '1'], ['jusqu_a' => '50', 'benefice' => '0.125']])` ; `->call('save')` ; `->set('data.paliers', [['jusqu_a' => '2.55', 'benefice' => '1'], ['jusqu_a' => '50', 'benefice' => '0.12']])` ; `->set('data.benefice_au_dela', '60')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ParametresPrixDeVenteTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. $page->assertDontSee('Bénéfice réel')
3. ->assertHasFormErrors(['paliers.0.jusqu_a' => SaisieDecimale::REFUS_MONTANT_TROP_PRECIS, 'paliers.1.benefice' => SaisieDecimale::REFUS_MONTANT_TROP_PRECIS, 'benefice_au_dela' => SaisieDecimale::REFUS_MONTANT_TROP_PRECIS,])
4. ->assertSee('(1,00 € + 1,00 €) × (1 + 20 %) = 2,40 €')
5. $this->assertFalse($magasin->prix_vente_automatique)
6. $this->assertEquals(BaremePrixDeVente::parDefaut(), $magasin->bareme_prix_vente)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_palier_a_un_centime_s_enregistre_quel_que_soit_le_reglage_de_php`

- **Ligne** : 192
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(ParametresPrixDeVente::class)` ; `->fillForm(['actif' => true, 'benefice_au_dela' => '60'])` ; `->set('data.paliers', [['jusqu_a' => '0.01', 'benefice' => '1']])` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ParametresPrixDeVenteTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. $this->assertSame([['jusqu_a' => 1, 'benefice' => 100]], $magasin->fresh()->baremePrixDeVenteActif()->paliers)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_bareme_sans_palier_ni_benefice_est_refuse`

- **Ligne** : 212
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(ParametresPrixDeVente::class)` ; `->fillForm(['actif' => true, 'benefice_au_dela' => null])` ; `->set('data.paliers', [])` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ParametresPrixDeVenteTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors(['benefice_au_dela' => 'required'])
3. $this->assertEquals(BaremePrixDeVente::parDefaut(), $magasin->fresh()->bareme_prix_vente)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_desactiver_remet_le_bareme_enregistre_meme_apres_une_saisie_invalide`

- **Ligne** : 230
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(ParametresPrixDeVente::class)` ; `->fillForm(['actif' => true, 'benefice_au_dela' => null])` ; `->set('data.paliers', [])` ; `->fillForm(['actif' => false])` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ParametresPrixDeVenteTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertFormSet(['benefice_au_dela' => 60.0])
3. ->assertCount('data.paliers', 7)
4. ->assertHasNoFormErrors()
5. $this->assertFalse($magasin->prix_vente_automatique)
6. $this->assertEquals(BaremePrixDeVente::parDefaut(), $magasin->bareme_prix_vente)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_desactiver_le_calcul_efface_les_erreurs_de_la_saisie_abandonnee`

- **Ligne** : 252
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(ParametresPrixDeVente::class)` ; `->fillForm(['actif' => true, 'benefice_au_dela' => null])` ; `->set('data.paliers', [])` ; `->call('save')` ; `->fillForm(['actif' => false])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ParametresPrixDeVenteTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors(['benefice_au_dela' => 'required'])
3. ->assertHasNoFormErrors()
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_essai_du_bareme_ne_calcule_rien_tant_que_la_tva_est_vide`

- **Ligne** : 270
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(ParametresPrixDeVente::class)` ; `->fillForm(['essai_prix_achat_ht' => '0.47', 'essai_taux_tva' => ''])` ; `->fillForm(['essai_taux_tva' => '20'])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ParametresPrixDeVenteTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertDontSee('10,47 €')
3. ->assertDontSee('Bénéfice réel')
4. $this->assertSame('—', self::prixDeLEssai($page, 'apres'))
5. ->assertSee('Prix de vente TTC (sans arrondi)')
6. $this->assertSame('12,56 €', self::prixDeLEssai($page, 'apres'))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_essai_du_bareme_part_d_une_tva_de_20_pourcent`

- **Ligne** : 284
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(ParametresPrixDeVente::class)` ; `->fillForm(['essai_prix_achat_ht' => '0.47'])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ParametresPrixDeVenteTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertFormSet(['essai_taux_tva' => 20])
3. ->assertSee('Prix de vente TTC (sans arrondi)')
4. $this->assertSame('12,56 €', self::prixDeLEssai($page, 'apres'))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_vendeur_sans_la_permission_ne_peut_pas_acceder_a_la_page`

- **Ligne** : 296
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($vendeur)`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse(ParametresPrixDeVente::canAccess())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_page_qui_n_a_rien_corrige_n_annonce_pas_l_etat_qu_elle_montrait`

- **Ligne** : 324
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(ParametresPrixDeVente::class)` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ParametresPrixDeVenteTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertFormSet(['actif' => false])
3. ->assertNotified(ParametresPrixDeVente::RIEN_N_EST_MODIFIE)
4. ->assertFormSet(['actif' => true])
5. $this->assertTrue($magasin->fresh()->prix_vente_automatique)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_page_ouverte_avant_la_correction_d_une_autre_personne_ne_l_efface_pas`

- **Ligne** : 344
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(ParametresPrixDeVente::class)` ; `->fillForm(['actif' => true])` ; `->call('save')` ; `->fillForm(['actif' => true, 'benefice_au_dela' => 80])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ParametresPrixDeVenteTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertNotified(ParametresPrixDeVente::AUTRES_PARAMETRES_CHANGES)
3. ->assertFormSet(['benefice_au_dela' => 20.0])
4. ->assertNotified(ModifierLesParametresDuMagasinAction::REFUS_PERIMES)
5. $this->assertTrue($magasin->fresh()->prix_vente_automatique)
6. $this->assertEquals($bareme, $magasin->fresh()->bareme_prix_vente)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_choix_de_la_formule_ne_se_montre_que_la_case_cochee`

- **Ligne** : 391
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(ParametresPrixDeVente::class)` ; `->fillForm(['actif' => true, 'arrondi' => true])` ; `->fillForm(['formule' => 'cinq'])` ; `->fillForm(['arrondi' => false])` ; `->fillForm(['arrondi' => true])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (16) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ParametresPrixDeVenteTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertFormSet(['arrondi' => false])
3. ->assertDontSee('Formule d\'arrondi')
4. ->assertDontSee('Exemples de la formule choisie')
5. ->assertSee('Case décochée : aucun arrondi')
6. ->assertSee('Formule d\'arrondi')
7. ->assertSee(['Un prix en 9', 'L\'euro le plus proche', 'Le multiple de 5 € le plus proche'])
8. ->assertSee(array_values(ExemplesDArrondi::phrases()))
9. ->assertSee('Exemples de la formule choisie')
10. ->assertDontSee('Case décochée')
11. ->assertDontSee('Formule d\'arrondi')
12. ->assertSee('Case décochée : aucun arrondi')
13. ->assertFormSet(['formule' => 'cinq'])
14. ->assertFormSet(['formule' => 'cinq'])
15. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
16. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_chaque_formule_s_enregistre_et_se_relit`

- **Ligne** : 425
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(ParametresPrixDeVente::class)` ; `->fillForm(['actif' => true, 'arrondi' => true, 'formule' => $formule])` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ParametresPrixDeVenteTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. ->assertNotified('Barème de prix de vente enregistré')
4. $this->assertSame(ArrondiDuPrixDeVente::from($formule), $magasin->fresh()->baremePrixDeVenteActif()->arrondi)
5. ->assertFormSet(['actif' => true, 'arrondi' => true, 'formule' => $formule])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_case_decochee_enregistre_aucun_arrondi_et_garde_le_reste`

- **Ligne** : 440
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(ParametresPrixDeVente::class)` ; `->fillForm(['actif' => true, 'arrondi' => true, 'formule' => 'euro'])` ; `->call('save')` ; `->fillForm(['arrondi' => false])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ParametresPrixDeVenteTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertFormSet(['arrondi' => true, 'formule' => 'euro'])
3. ->assertHasNoFormErrors()
4. $this->assertSame(ArrondiDuPrixDeVente::Aucun, $bareme->arrondi)
5. $this->assertSame(BaremePrixDeVente::parDefaut()->paliers, $bareme->paliers)
6. $this->assertSame(6000, $bareme->beneficeAuDela)
7. ->assertFormSet(['arrondi' => false, 'formule' => 'x9'])
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_formule_inconnue_est_refusee`

- **Ligne** : 466
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(ParametresPrixDeVente::class)` ; `->fillForm(['actif' => true, 'arrondi' => true])` ; `->set('data.formule', $formule)` ; `->call('save')` ; `->set('data.formule', 'dix')` ; `->fillForm(['arrondi' => false])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ParametresPrixDeVenteTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors(['formule'])
3. $this->assertFalse($magasin->fresh()->prix_vente_automatique)
4. $this->assertEquals(BaremePrixDeVente::parDefaut(), $magasin->fresh()->bareme_prix_vente)
5. ->assertHasNoFormErrors()
6. $this->assertTrue($magasin->fresh()->prix_vente_automatique)
7. $this->assertSame(ArrondiDuPrixDeVente::Aucun, $magasin->fresh()->bareme_prix_vente->arrondi)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_essai_montre_le_prix_avant_et_apres_l_arrondi_et_le_tableau_d_exemples`

- **Ligne** : 501
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(ParametresPrixDeVente::class)` ; `->fillForm(['actif' => true, 'arrondi' => true, 'formule' => $formule, 'essai_prix_achat_ht' => '0.47', 'essai_taux_tva' => '20'])` ; `->fillForm(['arrondi' => false])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ParametresPrixDeVenteTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertSee('Exemples de la formule choisie')
3. ->assertSee(ExemplesDArrondi::legende(ArrondiDuPrixDeVente::from($formule)))
4. ->assertDontSee('Prix de vente TTC (sans arrondi)')
5. $this->assertSame(['12,56 €', $apres], [self::prixDeLEssai($page, 'avant'), self::prixDeLEssai($page, 'apres')])
6. $this->assertSame($tableau, self::lignesDuTableau($page))
7. ->assertSee('Prix de vente TTC (sans arrondi)')
8. ->assertDontSee('Prix de vente TTC avant arrondi')
9. $this->assertSame(['12,56 €', []], [self::prixDeLEssai($page, 'apres'), self::lignesDuTableau($page)])
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_case_cochee_une_saisie_illisible_garde_les_exemples_de_la_formule`

- **Ligne** : 526
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(ParametresPrixDeVente::class)` ; `->fillForm(['actif' => true, 'arrondi' => true, 'formule' => 'euro', 'essai_prix_achat_ht' => '1', 'essai_taux_tva' => '20'])` ; `->set('data.paliers', [['jusqu_a' => '2.555', 'benefice' => '1']])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ParametresPrixDeVenteTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertSee('Exemples de la formule choisie')
3. ->assertSee('Prix de vente TTC avant arrondi')
4. ->assertSee('Prix de vente TTC arrondi')
5. ->assertSee('Saisissez un prix d\'achat HT')
6. ->assertDontSee('Case décochée')
7. ->assertDontSee('Prix de vente TTC (sans arrondi)')
8. $this->assertSame(['—', '—'], [self::prixDeLEssai($page, 'avant'), self::prixDeLEssai($page, 'apres')])
9. $this->assertSame(ExemplesDArrondiTest::tableaux()['l\'euro le plus proche'][1], self::lignesDuTableau($page))
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_prix_exact_se_juge_avant_le_prix_au_centime_dans_l_essai`

- **Ligne** : 549
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(ParametresPrixDeVente::class)` ; `->fillForm(['essai_prix_achat_ht' => '4.7467', 'essai_taux_tva' => '20'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ParametresPrixDeVenteTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertSee('Le prix exact est 10,49604 € ; l\'arrondi se fait sur ce prix exact, pas sur 10,50 €.')
3. $this->assertSame(['10,50 €', '10,00 €'], [self::prixDeLEssai($page, 'avant'), self::prixDeLEssai($page, 'apres')])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_changer_la_formule_s_inscrit_au_journal_d_audit`

- **Ligne** : 567
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(ParametresPrixDeVente::class)` ; `->fillForm(['actif' => true, 'arrondi' => true, 'formule' => 'euro'])` ; `->call('save')` ; `->fillForm(['formule' => 'cinq'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ParametresPrixDeVenteTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. $this->assertSame($magasin->id, $entree->magasin_id)
4. $this->assertSame(['bareme_prix_vente', 'prix_vente_automatique'], collect(array_keys($entree->nouvelles_valeurs))->sort()->values()->all())
5. $this->assertSame(['aucun', false], [$entree->anciennes_valeurs['bareme_prix_vente']['arrondi'], $entree->anciennes_valeurs['prix_vente_automatique']])
6. $this->assertSame(['euro', true], [$entree->nouvelles_valeurs['bareme_prix_vente']['arrondi'], $entree->nouvelles_valeurs['prix_vente_automatique']])
7. ->assertNotified('Barème de prix de vente enregistré')
8. $this->assertCount(1, $this->entreesDAudit($magasin->societe, ActionAuditee::ParametresDuMagasinModifies))
9. $this->assertSame(['bareme_prix_vente'], array_keys($deuxieme->nouvelles_valeurs))
10. $this->assertSame(['euro', 'cinq'], [$deuxieme->anciennes_valeurs['bareme_prix_vente']['arrondi'], $deuxieme->nouvelles_valeurs['bareme_prix_vente']['arrondi']])
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_personne_sans_l_autorisation_ne_change_pas_la_formule`

- **Ligne** : 591
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ModifierLesParametresDuMagasinAction::class)` ; `->handle($vendeur, PermissionRegistry::PRIX_VENTE_REGLER, FicheLue::de($magasin->fresh())->valeurs(), [ 'prix_vente_automatique' => true, 'bareme_pri…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(ModifierLesParametresDuMagasinAction::class)->handle($vendeur, PermissionRegistry::PRIX_VENTE_REGLER, FicheLue::de($magasin->fresh())->valeurs(), ['prix_vente_automatique' => true, 'bareme_prix_vente' => new BaremePrixDeVente(BaremePrixDeVente::parDefaut()->paliers, 6000, ArrondiDuPrixDeVente::EuroLePlusProche),]), AuthorizationException::class,)
3. $this->assertFalse($magasin->fresh()->prix_vente_automatique)
4. $this->assertEquals(BaremePrixDeVente::parDefaut(), $magasin->fresh()->bareme_prix_vente)
5. $this->assertSame([], $this->entreesDAudit($magasin->societe, ActionAuditee::ParametresDuMagasinModifies))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_formule_d_un_magasin_ne_change_pas_celle_d_un_autre`

- **Ligne** : 615
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : aides : `ouvrirUnAutreMagasin()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(ParametresPrixDeVente::class)` ; `->fillForm(['actif' => true, 'arrondi' => true, 'formule' => 'cinq'])` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ParametresPrixDeVenteTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. ->assertFormSet(['actif' => false, 'arrondi' => false, 'formule' => 'x9'])
4. $this->assertSame(ArrondiDuPrixDeVente::Aucun, $second->fresh()->bareme_prix_vente->arrondi)
5. $this->assertSame(ArrondiDuPrixDeVente::MultipleDeCinq, $premier->fresh()->bareme_prix_vente->arrondi)
6. $this->assertSame([$premier->id], array_map(fn ($entree): int => $entree->magasin_id, $this->entreesDAudit($premier->societe, ActionAuditee::ParametresDuMagasinModifies)))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_page_ouverte_avant_la_formule_d_une_autre_personne_ne_l_efface_pas`

- **Ligne** : 638
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(ParametresPrixDeVente::class)` ; `->fillForm(['actif' => true, 'arrondi' => true, 'formule' => 'cinq'])` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ParametresPrixDeVenteTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertNotified(ModifierLesParametresDuMagasinAction::REFUS_PERIMES)
3. $this->assertFalse($magasin->fresh()->prix_vente_automatique)
4. $this->assertEquals($bareme, $magasin->fresh()->bareme_prix_vente)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
