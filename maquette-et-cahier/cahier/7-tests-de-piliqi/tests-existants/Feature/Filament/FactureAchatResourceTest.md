# `tests/Feature/Filament/FactureAchatResourceTest.php`

- **Sort du fichier** : adapter
- **Module** : 5 (56)
- **Objet** : Écrans des produits, des achats et du stock.
- **Tests** : 56 ; **assertions** (développées dans les aides) : 391 ; sorts : adapter 56

## `test_la_facture_dachat_affiche_le_detail_des_avoirs_fournisseur_emis`

- **Ligne** : 55
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `User`, `Fournisseur`, `Produit` ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($proprietaire)`.
- **Geste** : `Livewire::test(CreateFactureAchat::class)` ; `->fillForm([ 'fournisseur_id' => $fournisseur->id, 'date_facture' => '2026-01-15', 'lignes' => [['produit_id' => $produit->id, 'description' => $prod…` ; `->call('create')` ; `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), $factureAchat)` ; `app(CreerAvoirFournisseurAction::class)` ; `->handle(self::auteur(), $factureAchat, [ ['ligne_achat_id' => $ligneAchat->id, 'quantite' => 5], ], 'Marchandise non conforme')` ; `app(EmettreAvoirFournisseurAction::class)` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertSuccessful()
3. ->assertSee('Avoirs fournisseur émis')
4. ->assertSee($avoir->fresh()->numero)
5. ->assertSee('Marchandise non conforme')
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_laction_avoir_fournisseur_sans_aucune_ligne_affiche_une_notification`

- **Ligne** : 95
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `User`, `Fournisseur`, `Produit` ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($proprietaire)`.
- **Geste** : `Livewire::test(CreateFactureAchat::class)` ; `->fillForm([ 'fournisseur_id' => $fournisseur->id, 'date_facture' => '2026-01-15', 'lignes' => [['produit_id' => $produit->id, 'description' => $prod…` ; `->call('create')` ; `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), $factureAchat)` ; `Livewire::test(ListFacturesAchat::class)` ; `->callTableAction('avoir_fournisseur', $factureAchat->fresh(), data: ['lignes' => [], 'motif' => 'Oups'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertNotified('Un avoir fournisseur doit porter sur au moins une ligne.')
3. $this->assertSame(0, AvoirFournisseur::query()->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_prix_de_vente_saisi_ne_change_jamais_le_prix_dachat`

- **Ligne** : 128
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(CreateFactureAchat::class)` ; `->fillForm(['fournisseur_id' => $fournisseur->id, 'date_facture' => '2026-01-15'])` ; `->callFormComponentAction('ajouterUnProduitAction', 'ajouterUnProduit', data: [ 'origine' => 'nouveau', 'reference' => 'CBL-USBC', 'nom' => 'Câble US…` ; `->call('create')` ; `Livewire::test(ListFacturesAchat::class)` ; `->callTableAction('valider', $factureAchat)`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (13) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureAchatResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasNoFormComponentActionErrors()
3. $this->assertSame('0.47', $ligne['prix_unitaire_ht'])
4. $this->assertSame('10.00', $ligne['produit']['prix_vente_ttc'])
5. ->assertHasNoFormErrors()
6. $this->assertSame(0, Produit::query()->count(), 'Le produit naît à la validation de la facture, pas avant.')
7. $this->assertSame(['0.47', '1.41', '10.00'], [$factureAchat->lignes->sole()->prix_unitaire_ht, $factureAchat->lignes->sole()->montant_ht, $factureAchat->lignes->sole()->nouveau_produit['prix_vente_ttc']])
8. $this->assertSame('Câble USB-C', $produit->nom)
9. $this->assertSame($fournisseur->id, $produit->fournisseur_id)
10. $this->assertSame(['0.4700', '10.00'], [$produit->cmup_ht, $produit->prix_vente_ttc])
11. $this->assertSame(['0.47', '1.41'], [$ligneAchat->prix_unitaire_ht, $ligneAchat->montant_ht])
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_ligne_separe_le_montant_paye_au_fournisseur_du_prix_de_vente`

- **Ligne** : 173
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(CreateFactureAchat::class)` ; `->fillForm(['fournisseur_id' => Fournisseur::factory()->create()->id, 'date_facture' => '2026-01-15'])` ; `->callFormComponentAction('ajouterUnProduitAction', 'ajouterUnProduit', data: [ 'origine' => 'nouveau', 'nom' => 'Coque Iphone 16', 'quantite' => 1, …`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureAchatResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertSee('Montant payé au fournisseur')
3. ->assertSee('0,56 € TTC')
4. ->assertSee('1 x 0,47 € HT = 0,47 € HT + 0,09 € de TVA')
5. ->assertSee('Vente en magasin')
6. ->assertSee("12,00 € TTC l'article · bénéfice 9,53 € HT par article")
7. ->assertSee("Total de la facture d'achat (à payer au fournisseur)")
8. ->assertSee('Total HT 0,47 € · TVA 0,09 € · Total TTC 0,56 €')
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_benefice_affiche_part_du_cout_exact`

- **Ligne** : 201
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(CreateFactureAchat::class)` ; `->fillForm(['fournisseur_id' => Fournisseur::factory()->create()->id, 'date_facture' => '2026-01-15'])` ; `->callFormComponentAction('ajouterUnProduitAction', 'ajouterUnProduit', data: [ 'origine' => 'nouveau', 'nom' => 'Câble USB-C', 'quantite' => 1, 'pri…`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureAchatResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertSee("13,20 € TTC l'article · bénéfice 10,00 € HT par article")
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_tva_dune_ligne_dachat_est_celle_de_son_total_ht`

- **Ligne** : 224
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(CreateFactureAchat::class)` ; `->fillForm(['fournisseur_id' => Fournisseur::factory()->create()->id, 'date_facture' => '2026-01-15'])` ; `->callFormComponentAction('ajouterUnProduitAction', 'ajouterUnProduit', data: [ 'origine' => 'nouveau', 'nom' => 'Coque Iphone 16', 'quantite' => 10,…`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureAchatResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertSee('14,16 € TTC')
3. ->assertSee('10 x 1,18 € HT = 11,80 € HT + 2,36 € de TVA')
4. ->assertSee('Total HT 11,80 € · TVA 2,36 € · Total TTC 14,16 €')
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_ligne_de_quantite_absurde_ne_remet_pas_a_zero_les_autres_lignes`

- **Ligne** : 249
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit`, `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(CreateFactureAchat::class)` ; `->fillForm([ 'fournisseur_id' => Fournisseur::factory()->create()->id, 'date_facture' => '2026-01-15', 'lignes' => [ ['produit_id' => $coque->id, 'qu…`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureAchatResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. $facture->assertSee('36,04 € TTC')
3. ->assertSee('3 x 10,01 € HT = 30,03 € HT + 6,01 € de TVA')
4. ->assertSee('Total HT 30,03 € · TVA 6,01 € · Total TTC 36,04 €')
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_totaux_d_une_facture_d_achat_a_deux_taux_tiennent_en_une_rangee`

- **Ligne** : 274
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit`, `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(CreateFactureAchat::class)` ; `->fillForm([ 'fournisseur_id' => Fournisseur::factory()->create()->id, 'date_facture' => '2026-01-15', 'lignes' => [ ['produit_id' => $coque->id, 'qu…`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureAchatResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. $facture->assertSee('Total HT 40,03 € · TVA 6,56 € · Total TTC 46,59 €')
3. ->assertDontSee('À 20 %')
4. ->assertDontSee('À 5,5 %')
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_choisir_un_produit_du_catalogue_reprend_sa_fiche_et_son_dernier_prix_dachat`

- **Ligne** : 294
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Fournisseur`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(CreateFactureAchat::class)` ; `->fillForm(['fournisseur_id' => $fournisseur->id, 'date_facture' => '2026-01-15'])` ; `->call('create')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureAchatResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertFormComponentActionDataSet(['nom' => 'Coque iPhone 15', 'prix_unitaire_ht' => '2.10', 'prix_vente_ttc' => '15.00', 'taux_tva' => '20'])
3. ->assertHasNoFormComponentActionErrors()
4. ->assertHasNoFormErrors()
5. $this->assertSame([$produit->id, 4, '2.10', '8.40'], [$ligne->produit_id, $ligne->quantite, $ligne->prix_unitaire_ht, $ligne->montant_ht])
6. $this->assertSame(1, Produit::query()->count())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_bareme_du_magasin_propose_le_prix_de_vente_dun_nouveau_produit`

- **Ligne** : 323
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(CreateFactureAchat::class)` ; `->fillForm(['fournisseur_id' => Fournisseur::factory()->create()->id, 'date_facture' => '2026-01-15'])` ; `->call('create')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureAchatResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertFormComponentActionDataSet(['prix_vente_ttc' => '12.56'])
3. ->assertSee('bénéfice 10,00 € HT par article')
4. ->assertHasNoFormComponentActionErrors()
5. $this->assertSame('15.00', collect($component->get('data.lignes'))->sole()['produit']['prix_vente_ttc'])
6. ->assertHasNoFormErrors()
7. $this->assertSame('15.00', FactureAchat::query()->sole()->lignes->sole()->nouveau_produit['prix_vente_ttc'])
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_remise_et_la_tva_font_recalculer_le_prix_de_vente_propose`

- **Ligne** : 350
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(CreateFactureAchat::class)` ; `->fillForm(['fournisseur_id' => Fournisseur::factory()->create()->id, 'date_facture' => '2026-01-15'])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureAchatResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertFormComponentActionDataSet(['prix_vente_ttc' => '54.00'])
3. ->assertFormComponentActionDataSet(['prix_vente_ttc' => '42.00'])
4. ->assertFormComponentActionDataSet(['prix_vente_ttc' => '36.93'])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_tva_videe_ne_fait_rien_proposer_et_est_demandee`

- **Ligne** : 370
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(CreateFactureAchat::class)` ; `->fillForm(['fournisseur_id' => Fournisseur::factory()->create()->id, 'date_facture' => '2026-01-15'])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureAchatResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertFormComponentActionDataSet(['prix_vente_ttc' => null])
3. ->assertFormComponentActionDataSet(['prix_vente_ttc' => '20.40'])
4. ->assertHasFormComponentActionErrors(['taux_tva' => 'required'])
5. $this->assertSame([], $component->get('data.lignes'))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_au_dela_du_dernier_palier_la_proposition_precedente_est_retiree`

- **Ligne** : 395
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit`, `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(CreateFactureAchat::class)` ; `->fillForm(['fournisseur_id' => Fournisseur::factory()->create()->id, 'date_facture' => '2026-01-15'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureAchatResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertFormComponentActionDataSet(['prix_vente_ttc' => '78.00'])
3. ->assertFormComponentActionDataSet(['prix_vente_ttc' => null])
4. ->assertFormComponentActionDataSet(['prix_vente_ttc' => '80'])
5. ->assertFormComponentActionDataSet(['prix_vente_ttc' => '74.40'])
6. ->assertFormComponentActionDataSet(['prix_vente_ttc' => '200.00'])
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_formule_du_magasin_s_applique_a_la_proposition_de_la_fenetre_d_un_produit`

- **Ligne** : 447
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : DataProvider ; fabriques : `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(CreateFactureAchat::class)` ; `->fillForm(['fournisseur_id' => Fournisseur::factory()->create()->id, 'date_facture' => '2026-01-15'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureAchatResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertFormComponentActionDataSet(['prix_vente_ttc' => $prixDeVente])
3. ->assertFormComponentActionDataSet(['prix_vente_ttc' => '15'])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_nouveau_prix_dachat_recalcule_le_prix_de_vente_dun_produit_du_catalogue`

- **Ligne** : 467
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit`, `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(CreateFactureAchat::class)` ; `->fillForm(['fournisseur_id' => Fournisseur::factory()->create()->id, 'date_facture' => '2026-01-15'])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureAchatResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertFormComponentActionDataSet(['prix_unitaire_ht' => '2.10', 'prix_vente_ttc' => '15.00'])
3. ->assertFormComponentActionDataSet(['prix_vente_ttc' => '21.60'])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_rouvrir_une_ligne_garde_la_proposition_du_bareme`

- **Ligne** : 487
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(CreateFactureAchat::class)` ; `->fillForm(['fournisseur_id' => Fournisseur::factory()->create()->id, 'date_facture' => '2026-01-15'])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureAchatResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertFormComponentActionDataSet(['prix_vente_ttc' => '8.40'])
3. ->assertHasNoFormComponentActionErrors()
4. ->assertFormComponentActionDataSet(['prix_vente_ttc' => '8.40'])
5. $component->assertFormComponentActionDataSet(['prix_vente_ttc' => null])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_calcul_automatique_le_prix_de_vente_se_saisit_a_la_main`

- **Ligne** : 514
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(CreateFactureAchat::class)` ; `->fillForm(['fournisseur_id' => Fournisseur::factory()->create()->id, 'date_facture' => '2026-01-15'])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureAchatResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertFormComponentActionDataSet(['prix_vente_ttc' => null])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_ligne_se_modifie_par_son_formulaire_et_non_en_direct`

- **Ligne** : 530
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Fournisseur`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(CreateFactureAchat::class)` ; `->fillForm(['fournisseur_id' => $fournisseur->id, 'date_facture' => '2026-01-15'])` ; `->callFormComponentAction('ajouterUnProduitAction', 'ajouterUnProduit', data: ['produit_id' => $produit->id, 'quantite' => 2])` ; `->call('create')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureAchatResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. $component->assertFormFieldIsDisabled("lignes.{$cle}.{$champ}")
3. ->assertFormComponentActionDataSet(['origine' => 'existant', 'produit_id' => $produit->id, 'nom' => 'Écran iPhone 13', 'quantite' => 2, 'prix_unitaire_ht' => '40.00'])
4. ->assertHasNoFormComponentActionErrors()
5. $this->assertSame([$cle], array_keys($lignes))
6. $this->assertSame([5, '38.50', 'Écran iPhone 13 OLED'], [$lignes[$cle]['quantite'], $lignes[$cle]['prix_unitaire_ht'], $lignes[$cle]['produit']['nom']])
7. ->assertHasNoFormErrors()
8. $this->assertSame('192.50', FactureAchat::query()->sole()->total_ht)
9. $this->assertSame('Écran iPhone 13 OLED', $produit->fresh()->nom, 'La fiche du produit se corrige depuis sa facture d\'achat.')
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_facture_dachat_sans_produit_est_refusee`

- **Ligne** : 563
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(CreateFactureAchat::class)` ; `->fillForm(['fournisseur_id' => Fournisseur::factory()->create()->id, 'date_facture' => '2026-01-15'])` ; `->call('create')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureAchatResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors(['lignes' => 'required'])
3. $this->assertSame(0, FactureAchat::query()->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_fournisseur_archive_n_est_plus_propose`

- **Ligne** : 579
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `$this->archiverLeFournisseurDeLaSociete(Fournisseur::factory()->create())` ; `Livewire::test(CreateFactureAchat::class)`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureAchatResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertFormFieldExists('fournisseur_id', fn (Select $champ): bool => array_keys($champ->getOptions()) === [$proposable->id])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_fournisseur_archive_est_refuse_a_la_creation_d_une_facture_dachat`

- **Ligne** : 593
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Fournisseur`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `$this->archiverLeFournisseurDeLaSociete($archive)` ; `Livewire::test(CreateFactureAchat::class)` ; `->fillForm([ 'fournisseur_id' => $archive->id, 'date_facture' => '2026-01-15', 'lignes' => [ ['produit_id' => $produit->id, 'description' => $produit…` ; `->call('create')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureAchatResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors(['fournisseur_id' => 'exists'])
3. $this->assertSame(0, FactureAchat::query()->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_fournisseur_archive_reste_celui_de_sa_facture_dachat`

- **Ligne** : 619
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Fournisseur`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), $fournisseur, [ ['produit_id' => $produit->id, 'quantite' => 5], ], ['date_facture' => '2026-01-15'])` ; `$this->archiverLeFournisseurDeLaSociete($fournisseur)` ; `Livewire::test(ViewFactureAchat::class, ['record' => $factureAchat->getRouteKey()])` ; `Livewire::test(EditFactureAchat::class, ['record' => $factureAchat->getRouteKey()])` ; `->call('save')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureAchatResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertSee('Grossiste fermé')
3. ->assertFormFieldExists('fournisseur_id', fn (Select $champ): bool => $champ->getOptionLabel() === 'Grossiste fermé')
4. ->assertHasNoFormErrors()
5. $this->assertSame($fournisseur->id, $factureAchat->fresh()->fournisseur_id)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fiche_dun_produit_recu_par_api_ne_se_corrige_pas_depuis_une_ligne`

- **Ligne** : 644
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Fournisseur`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `app(TenantContext::class)` ; `->set($magasin)` ; `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), $fournisseur, [['produit_id' => $produit->id, 'quantite' => 1]], ['source' => SourceFactureAchat::Api])` ; `Livewire::test(CreateFactureAchat::class)` ; `->fillForm(['fournisseur_id' => $fournisseur->id, 'date_facture' => '2026-01-15'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureAchatResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertFormFieldIsDisabled('nom', 'mountedFormComponentActionForm0')
3. ->assertFormFieldIsDisabled('reference', 'mountedFormComponentActionForm0')
4. ->assertFormFieldIsEnabled('prix_vente_ttc', 'mountedFormComponentActionForm0')
5. ->assertSee('Reçu sur une facture d\'achat récupérée automatiquement')
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_droit_sur_les_produits_un_produit_du_catalogue_s_achete_tel_quel`

- **Ligne** : 666
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Fournisseur`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterUnMembreQuiSaisitLesAchatsSansDroitProduit()`.
- **Geste** : `Livewire::test(CreateFactureAchat::class)` ; `->fillForm(['fournisseur_id' => $fournisseur->id, 'date_facture' => '2026-01-15'])` ; `->callFormComponentAction('ajouterUnProduitAction', 'ajouterUnProduit', data: ['produit_id' => $produit->id, 'quantite' => 4])` ; `->call('create')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureAchatResourceTest::connecterUnMembreQuiSaisitLesAchatsSansDroitProduit() → TestCase::ouvrirUneSociete()
2. ->assertHasNoFormComponentActionErrors()
3. ->assertHasNoFormErrors()
4. $this->assertSame($produit->id, FactureAchat::query()->sole()->lignes->sole()->produit_id)
5. $this->assertSame(['Coque iPhone 15', '15.00', 3], [$produit->nom, $produit->prix_vente_ttc, $produit->seuil_alerte])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_ligne_forgee_ne_change_pas_le_prix_d_un_produit_sans_droit_de_le_modifier`

- **Ligne** : 688
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit`, `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterUnMembreQuiSaisitLesAchatsSansDroitProduit()`.
- **Geste** : `Livewire::test(CreateFactureAchat::class)` ; `->fillForm([ 'fournisseur_id' => Fournisseur::factory()->create()->id, 'date_facture' => '2026-01-15', 'lignes' => [ ['produit_id' => $produit->id, '…` ; `->call('create')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureAchatResourceTest::connecterUnMembreQuiSaisitLesAchatsSansDroitProduit() → TestCase::ouvrirUneSociete()
2. ->assertNotified('Vous ne pouvez pas modifier la fiche du produit « Écran iPhone 13 » : seule la ligne se modifie ici.')
3. $this->assertSame('150.00', $produit->fresh()->prix_vente_ttc)
4. $this->assertSame(0, FactureAchat::query()->count())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_creer_une_facture_dachat_depuis_le_panneau`

- **Ligne** : 708
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `User`, `Fournisseur`, `Produit` ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($proprietaire)`.
- **Geste** : `Livewire::test(CreateFactureAchat::class)` ; `->fillForm([ 'fournisseur_id' => $fournisseur->id, 'date_facture' => '2026-01-15', 'numero_fournisseur' => 'INV-2026-42', 'lignes' => [ ['produit_id'…` ; `->call('create')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. $this->assertSame(StatutFactureAchat::Brouillon, $factureAchat->statut)
4. $this->assertSame('INV-2026-42', $factureAchat->numero_fournisseur)
5. $this->assertSame('100.00', $factureAchat->total_ht)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_ligne_forgee_de_moins_d_un_article_est_refusee_avec_un_message`

- **Ligne** : 742
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit`, `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(CreateFactureAchat::class)` ; `->fillForm([ 'fournisseur_id' => Fournisseur::factory()->create()->id, 'date_facture' => '2026-01-15', 'lignes' => [ ['produit_id' => $produit->id, '…` ; `->call('create')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureAchatResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. ->assertNotified("La quantité doit être un nombre entier d'articles, au moins 1.")
4. $this->assertSame(0, FactureAchat::query()->count(), "quantité {$quantite}")
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_prix_d_achat_illisible_est_refuse_plutot_qu_enregistre_a_zero`

- **Ligne** : 769
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit`, `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(CreateFactureAchat::class)` ; `->fillForm([ 'fournisseur_id' => Fournisseur::factory()->create()->id, 'date_facture' => '2026-01-15', 'lignes' => [ ['produit_id' => $produit->id, '…` ; `->call('create')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureAchatResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertNotified('Montant hors limites.')
3. $this->assertSame(0, FactureAchat::query()->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_lescompte_saisi_sur_la_facture_dachat_est_enregistre`

- **Ligne** : 788
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `User`, `Fournisseur`, `Produit` ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($proprietaire)`.
- **Geste** : `Livewire::test(CreateFactureAchat::class)` ; `->fillForm([ 'fournisseur_id' => $fournisseur->id, 'date_facture' => '2026-01-15', 'escompte_pourcentage' => 2, 'lignes' => [ ['produit_id' => $produ…` ; `->call('create')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. $this->assertSame('2.00', FactureAchat::query()->sole()->escompte_pourcentage)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_valider_une_facture_dachat_depuis_le_panneau_incremente_le_stock`

- **Ligne** : 812
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `User`, `Fournisseur`, `Produit` ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($proprietaire)`.
- **Geste** : `Livewire::test(CreateFactureAchat::class)` ; `->fillForm([ 'fournisseur_id' => $fournisseur->id, 'date_facture' => '2026-01-15', 'lignes' => [ ['produit_id' => $produit->id, 'description' => $pro…` ; `->call('create')` ; `Livewire::test(ListFacturesAchat::class)` ; `->callTableAction('valider', $factureAchat)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(StatutFactureAchat::Validee, $factureAchat->statut)
3. $this->assertNotNull($factureAchat->numero)
4. $this->assertSame(5, $produit->fresh()->stock_quantite)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_valider_un_brouillon_supprime_entre_temps_le_dit_au_lieu_d_une_page_introuvable`

- **Ligne** : 845
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `User`, `Produit`, `Fournisseur` ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($proprietaire)`.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle($proprietaire, Fournisseur::factory()->create(), [['produit_id' => $produit->id, 'quantite' => 5, 'prix_unitaire_ht' => 20, 'taux_tva' => 20…` ; `Livewire::test(ListFacturesAchat::class)` ; `->mountTableAction('valider', $factureAchat)` ; `app(SupprimerFactureAchatAction::class)` ; `->handle($proprietaire, FactureAchat::query()->findOrFail($factureAchat->getKey()))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertNotified(FactureAchat::REFUS_INTROUVABLE)
3. $this->assertTrue($supprimeEntreTemps)
4. $this->assertModelMissing($factureAchat)
5. $this->assertSame(0, $produit->fresh()->stock_quantite)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_brouillon_reste_modifiable_et_supprimable`

- **Ligne** : 869
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `User`, `Fournisseur`, `Produit` ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($proprietaire)`.
- **Geste** : `Livewire::test(CreateFactureAchat::class)` ; `->fillForm([ 'fournisseur_id' => $fournisseur->id, 'date_facture' => '2026-01-15', 'lignes' => [ ['produit_id' => $produit->id, 'description' => $pro…` ; `->call('create')` ; `Livewire::test(ListFacturesAchat::class)` ; `Livewire::test(EditFactureAchat::class, ['record' => $factureAchat->getRouteKey()])` ; `->fillForm([ 'lignes' => [ ['produit_id' => $produit->id, 'description' => $produit->nom, 'quantite' => 2, 'prix_unitaire_ht' => 20, 'taux_tva' => 20…` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertTableActionVisible('edit', $factureAchat)
3. ->assertTableActionVisible('delete', $factureAchat)
4. ->assertHasNoFormErrors()
5. ->assertRedirect(FactureAchatResource::getUrl('index'))
6. $this->assertSame('40.00', $factureAchat->fresh()->total_ht)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_facture_dachat_saisie_manuellement_reste_modifiable_apres_validation`

- **Ligne** : 913
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `User`, `Fournisseur`, `Produit` ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($proprietaire)`.
- **Geste** : `Livewire::test(CreateFactureAchat::class)` ; `->fillForm([ 'fournisseur_id' => $fournisseur->id, 'date_facture' => '2026-01-15', 'lignes' => [ ['produit_id' => $produit->id, 'description' => $pro…` ; `->call('create')` ; `Livewire::test(ListFacturesAchat::class)` ; `->callTableAction('valider', $factureAchat)` ; `Livewire::test(EditFactureAchat::class, ['record' => $factureAchat->getRouteKey()])` ; `->fillForm([ 'lignes' => [ ['produit_id' => $produit->id, 'description' => $produit->nom, 'quantite' => 8, 'prix_unitaire_ht' => 20, 'taux_tva' => 20…` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertTableActionVisible('edit', $factureAchat->fresh())
3. ->assertTableActionHidden('delete', $factureAchat->fresh())
4. ->assertHasNoFormErrors()
5. $this->assertSame(8, $produit->fresh()->stock_quantite, 'La correction doit recalculer le stock déjà incrémenté à la validation.')
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_facture_dachat_recuperee_par_api_nest_jamais_modifiable`

- **Ligne** : 949
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `User`, `FactureAchat` ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($proprietaire)`.
- **Geste** : `app(TenantContext::class)` ; `->set($magasin)` ; `Livewire::test(ListFacturesAchat::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertTableActionHidden('edit', $factureAchat)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_nouveau_produit_recu_a_la_meme_fiche_que_dans_la_page_produits`

- **Ligne** : 968
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(CreateFactureAchat::class)` ; `->fillForm(['fournisseur_id' => $fournisseur->id, 'date_facture' => '2026-01-15'])` ; `->callFormComponentAction('ajouterUnProduitAction', 'ajouterUnProduit', data: [ 'origine' => 'nouveau', 'reference' => 'ECR-IP17-PRO', 'code_barres' …` ; `->call('create')` ; `Livewire::test(ListFacturesAchat::class)` ; `->callTableAction('valider', FactureAchat::query()->sole())`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureAchatResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasNoFormComponentActionErrors()
3. ->assertHasNoFormErrors()
4. $this->assertDatabaseHas('produits', ['reference' => 'ECR-IP17-PRO', 'code_barres' => '3700000000017', 'nom' => 'Ecran Iphone 17 Pro', 'fournisseur_id' => $fournisseur->id, 'cmup_ht' => 80, 'prix_vente_ttc' => 180, 'seuil_alerte' => 1,])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_rouvrir_un_brouillon_affiche_son_nouveau_produit`

- **Ligne** : 1010
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), Fournisseur::factory()->create(), [ ['produit' => ['nom' => 'Câble USB-C', 'reference' => 'CBL-USBC', 'prix_vente_ttc' => 10…` ; `Livewire::test(ViewFactureAchat::class, ['record' => $brouillon->getRouteKey()])` ; `Livewire::test(EditFactureAchat::class, ['record' => $brouillon->getRouteKey()])` ; `->call('save')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureAchatResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertSee('Câble USB-C')
3. ->assertSee('Nouveau produit, créé à la validation')
4. ->assertFormComponentActionDataSet(['origine' => 'nouveau', 'produit_id' => null, 'reference' => 'CBL-USBC', 'nom' => 'Câble USB-C', 'prix_vente_ttc' => '10.00', 'taux_tva' => '20', 'seuil_alerte' => 2, 'quantite' => 3, 'prix_unitaire_ht' => '0.47'])
5. ->assertHasNoFormErrors()
6. $this->assertSame(0, Produit::query()->count())
7. $this->assertSame(['Câble USB-C', '1.41'], [$brouillon->lignes()->sole()->nouveau_produit['nom'], $brouillon->fresh()->total_ht])
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_droit_de_creer_des_produits_un_brouillon_qui_garde_le_nouveau_produit_d_un_collegue_se_corrige_sans_se_valider`

- **Ligne** : 1045
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit`, `Fournisseur` ; aides : `ouvrirUneSociete()`, `membre()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($this->membre($magasin, RoleMagasin::Observateur, [ PermissionRegistry::FACTURE_ACH…` ; `$this->actingAs($this->proprietaireDe($magasin))`.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), Fournisseur::factory()->create(), [ ['produit_id' => $existant->id, 'quantite' => 1, 'prix_unitaire_ht' => 2], ['produit' =>…` ; `Livewire::test(EditFactureAchat::class, ['record' => $brouillon->getRouteKey()])` ; `->call('save')` ; `Livewire::test(ListFacturesAchat::class)` ; `->callTableAction('valider', $brouillon)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasNoFormComponentActionErrors()
3. ->assertHasNoFormErrors()
4. ->assertNotNotified('Vous ne pouvez pas créer de produit : « Coque » ne peut être saisi que par une personne autorisée à créer des produits.')
5. $this->assertSame([2, 4], $brouillon->lignes()->orderBy('ordre')->pluck('quantite')->all())
6. ->assertNotified('Valider cette facture crée de nouveaux produits : il faut aussi le droit de créer des produits.')
7. $this->assertSame([StatutFactureAchat::Brouillon, 0], [$brouillon->fresh()->statut, Produit::query()->where('nom', 'Coque')->count()])
8. $this->assertSame(['15.00', true, 0, 4], [$coque->prix_vente_ttc, $coque->suivi_stock, $coque->seuil_alerte, $coque->stock_quantite])
9. $this->assertSame(2, $existant->fresh()->stock_quantite)
10. $this->assertSame(['16.00', '19.20'], [$brouillon->fresh()->total_ht, $brouillon->fresh()->total_ttc])
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_droit_de_valider_une_facture_dachat_validee_ne_se_corrige_pas`

- **Ligne** : 1091
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit`, `Fournisseur` ; aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($this->membre($magasin, RoleMagasin::Vendeur, [PermissionRegistry::FACTURE_ACHAT_VI…`.
- **Geste** : `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), app(CreerFactureAchatAction::class)->handle(self::auteur(), Fournisseur::factory()->create(), [ ['produit_id' => $produit->i…` ; `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), Fournisseur::factory()->create(), [ ['produit_id' => $produit->id, 'quantite' => 2, 'prix_unitaire_ht' => 5], ], ['date_fact…` ; `Livewire::test(ListFacturesAchat::class)` ; `Livewire::test(EditFactureAchat::class, ['record' => $factureAchat->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertTableActionHidden('edit', $factureAchat)
3. ->assertForbidden()
4. $this->assertSame(2, $produit->fresh()->stock_quantite)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_creer_une_facture_d_achat_exige_de_voir_et_de_creer`

- **Ligne** : 1114
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($sansVoir)` ; `$this->actingAs($voirSeulement)` ; `$this->actingAs($complet)`.
- **Geste** : `Livewire::test(ListFacturesAchat::class)` ; `Livewire::test(CreateFactureAchat::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertForbidden()
3. ->assertForbidden()
4. ->assertSuccessful()
5. ->assertActionHidden(CreateAction::class)
6. ->assertForbidden()
7. ->assertSuccessful()
8. ->assertActionVisible(CreateAction::class)
9. ->assertSuccessful()
10. $this->assertSame(0, FactureAchat::query()->count())
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_fournisseur_d_une_autre_societe_est_refuse_a_la_modification`

- **Ligne** : 1144
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Fournisseur`, `Produit` ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), app(CreerFactureAchatAction::class)->handle(self::auteur(), $fournisseur, [ ['produit_id' => $produit->id, 'quantite' => 5],…` ; `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), $fournisseur, [ ['produit_id' => $produit->id, 'quantite' => 5], ], ['date_facture' => '2026-01-15'])` ; `Livewire::test(EditFactureAchat::class, ['record' => $factureAchat->getRouteKey()])` ; `->fillForm(['fournisseur_id' => $fournisseurDUneAutreSociete->id, 'date_facture' => '2026-01-15'])` ; `->call('save')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureAchatResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
3. ->assertHasFormErrors(['fournisseur_id' => 'exists'])
4. $this->assertSame($fournisseur->id, $factureAchat->fresh()->fournisseur_id)
5. $this->assertSame($fournisseur->id, $produit->fresh()->fournisseur_id)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_facture_dachat_validee_ne_se_supprime_pas_depuis_sa_modification`

- **Ligne** : 1169
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit`, `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), app(CreerFactureAchatAction::class)->handle(self::auteur(), Fournisseur::factory()->create(), [ ['produit_id' => $produit->i…` ; `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), Fournisseur::factory()->create(), [ ['produit_id' => $produit->id, 'quantite' => 5], ], ['date_facture' => '2026-01-15'])` ; `Livewire::test(EditFactureAchat::class, ['record' => $factureAchat->getRouteKey()])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureAchatResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertActionHidden(DeleteAction::class)
3. $this->assertFalse(auth()->user()->can('delete', $factureAchat))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_avoir_fournisseur_plafonne_sa_ligne_au_stock_restant`

- **Ligne** : 1189
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit`, `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), app(CreerFactureAchatAction::class)->handle(self::auteur(), Fournisseur::factory()->create(), [ ['produit_id' => $produit->i…` ; `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), Fournisseur::factory()->create(), [ ['produit_id' => $produit->id, 'quantite' => 10, 'prix_unitaire_ht' => 20], ], ['date_fa…` ; `Livewire::test(ListFacturesAchat::class)` ; `->mountTableAction('avoir_fournisseur', $factureAchat)` ; `->set("mountedTableActionsData.0.lignes.{$ligne}.quantite", 10)` ; `->set('mountedTableActionsData.0.motif', 'Marchandise non conforme')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureAchatResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. $this->assertSame([6], array_column(array_values($lignes), 'quantite'))
3. ->assertHasTableActionErrors(["lignes.{$ligne}.quantite"])
4. $this->assertSame(0, AvoirFournisseur::query()->count())
5. $this->assertSame(6, $produit->fresh()->stock_quantite)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_corriger_une_reception_dont_le_produit_est_archive_affiche_pourquoi`

- **Ligne** : 1217
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit`, `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), app(CreerFactureAchatAction::class)->handle(self::auteur(), Fournisseur::factory()->create(), [ ['produit_id' => $produit->i…` ; `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), Fournisseur::factory()->create(), [ ['produit_id' => $produit->id, 'quantite' => 5, 'prix_unitaire_ht' => 2], ], ['date_fact…` ; `Livewire::test(EditFactureAchat::class, ['record' => $factureAchat->getRouteKey()])` ; `->call('save')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureAchatResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertNotified('Le produit « Câble USB-C » a été archivé : restaurez-le depuis le catalogue avant de corriger cette facture d\'achat.')
3. $this->assertSame(5, Produit::withTrashed()->find($produit->id)->stock_quantite)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_corriger_une_reception_dont_le_fournisseur_est_archive_affiche_pourquoi`

- **Ligne** : 1238
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Fournisseur`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), app(CreerFactureAchatAction::class)->handle(self::auteur(), $fournisseur, [ ['produit_id' => $produit->id, 'quantite' => 5, …` ; `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), $fournisseur, [ ['produit_id' => $produit->id, 'quantite' => 5, 'prix_unitaire_ht' => 2], ], ['date_facture' => '2026-01-15'…` ; `$this->archiverLeFournisseurDeLaSociete($fournisseur)` ; `Livewire::test(EditFactureAchat::class, ['record' => $factureAchat->getRouteKey()])` ; `->call('save')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureAchatResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertNotified('Le fournisseur « Grossiste fermé » a été archivé : sa restauration se demande dans l\'espace de la société avant de corriger cette facture d\'achat.')
3. $this->assertSame(5, $produit->fresh()->stock_quantite)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_rouvrir_la_ligne_d_un_produit_archive_n_affiche_aucune_erreur_de_reference`

- **Ligne** : 1260
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit`, `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), Fournisseur::factory()->create(), [ ['produit_id' => $produit->id, 'quantite' => 5, 'prix_unitaire_ht' => 2], ], ['date_fact…` ; `Livewire::test(EditFactureAchat::class, ['record' => $brouillon->getRouteKey()])` ; `->call('save')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureAchatResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasNoFormComponentActionErrors()
3. ->assertNotified('Le produit « Câble USB-C » a été archivé : restaurez-le depuis le catalogue, ou retirez-le de la facture.')
4. $this->assertSame(4, $component->get("data.lignes.{$cle}.quantite"))
5. $this->assertSame(5, $brouillon->fresh()->lignes->sole()->quantite)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_ligne_ouverte_avant_une_correction_dans_produits_ne_l_efface_pas`

- **Ligne** : 1290
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit` ; aides : `factureDAchatQuiAchete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(EditProduit::class, ['record' => $produit->getRouteKey()])` ; `->fillForm(['nom' => 'Coque iPhone 15 Pro', 'prix_vente_ttc' => '18', 'suivi_stock' => false])` ; `->call('save')` ; `->call('create')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureAchatResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasNoFormComponentActionErrors() ⟵ FactureAchatResourceTest::factureDAchatQuiAchete()
3. ->assertHasNoFormErrors()
4. ->assertHasNoFormErrors()
5. $this->assertSame(['Coque iPhone 15 Pro', '18.00', false], [$produit->nom, $produit->prix_vente_ttc, $produit->suivi_stock])
6. $this->assertSame($produit->id, FactureAchat::query()->sole()->lignes->sole()->produit_id)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_enregistrer_un_brouillon_rouvert_ne_retablit_pas_l_ancienne_fiche`

- **Ligne** : 1312
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit`, `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), Fournisseur::factory()->create(), [['produit_id' => $produit->id, 'quantite' => 4, 'prix_unitaire_ht' => '2.10']], ['date_fa…` ; `Livewire::test(EditFactureAchat::class, ['record' => $brouillon->getRouteKey()])` ; `Livewire::test(EditProduit::class, ['record' => $produit->getRouteKey()])` ; `->fillForm(['prix_vente_ttc' => '18'])` ; `->call('save')` ; `->fillForm(['notes' => 'Livrée en deux colis'])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureAchatResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. ->assertHasNoFormErrors()
4. $this->assertSame(['18.00', 'Livrée en deux colis'], [$produit->fresh()->prix_vente_ttc, $brouillon->fresh()->notes])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_droit_sur_les_produits_une_fiche_changee_entre_temps_ne_refuse_pas_la_facture`

- **Ligne** : 1331
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit` ; aides : `factureDAchatQuiAchete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterUnMembreQuiSaisitLesAchatsSansDroitProduit()`.
- **Geste** : `->call('create')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureAchatResourceTest::connecterUnMembreQuiSaisitLesAchatsSansDroitProduit() → TestCase::ouvrirUneSociete()
2. ->assertHasNoFormComponentActionErrors() ⟵ FactureAchatResourceTest::factureDAchatQuiAchete()
3. ->assertHasNoFormErrors()
4. $this->assertSame(1, FactureAchat::query()->count())
5. $this->assertSame('18.00', $produit->fresh()->prix_vente_ttc)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_taux_change_dans_produits_n_est_ni_retabli_ni_journalise_par_la_facture`

- **Ligne** : 1349
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit` ; aides : `factureDAchatQuiAchete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(EditProduit::class, ['record' => $produit->getRouteKey()])` ; `->fillForm(['taux_tva' => '5.5'])` ; `->call('save')` ; `->call('create')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureAchatResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasNoFormComponentActionErrors() ⟵ FactureAchatResourceTest::factureDAchatQuiAchete()
3. ->assertHasNoFormErrors()
4. ->assertHasNoFormErrors()
5. $this->assertSame('5.50', $produit->fresh()->taux_tva)
6. $this->assertSame([['20.00', '5.50']], $this->changementsDeTauxJournalises())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_corriger_dans_la_ligne_un_prix_change_entre_temps_est_refuse`

- **Ligne** : 1368
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit` ; aides : `factureDAchatQuiAchete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(EditProduit::class, ['record' => $produit->getRouteKey()])` ; `->fillForm(['prix_vente_ttc' => '18'])` ; `->call('save')` ; `->call('create')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureAchatResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasNoFormComponentActionErrors() ⟵ FactureAchatResourceTest::factureDAchatQuiAchete()
3. ->assertHasNoFormErrors()
4. ->assertNotified('La fiche du produit « Coque iPhone 15 » a été modifiée depuis que cette ligne l\'a lue : choisissez de nouveau ce produit dans la ligne pour repartir de sa fiche actuelle, puis refaites votre correction.')
5. $this->assertSame(0, FactureAchat::query()->count())
6. $this->assertSame('18.00', $produit->fresh()->prix_vente_ttc)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_corriger_dans_la_ligne_un_autre_attribut_garde_le_changement_d_un_collegue`

- **Ligne** : 1385
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit` ; aides : `factureDAchatQuiAchete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(EditProduit::class, ['record' => $produit->getRouteKey()])` ; `->fillForm(['prix_vente_ttc' => '18'])` ; `->call('save')` ; `->call('create')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureAchatResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasNoFormComponentActionErrors() ⟵ FactureAchatResourceTest::factureDAchatQuiAchete()
3. ->assertHasNoFormErrors()
4. ->assertHasNoFormErrors()
5. $this->assertSame(['Coque iPhone 15 noire', '18.00'], [$produit->nom, $produit->prix_vente_ttc])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_produit_ajoute_de_nouveau_rejoint_sa_ligne_au_prix_moyen`

- **Ligne** : 1406
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit`, `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(CreateFactureAchat::class)` ; `->fillForm(['fournisseur_id' => Fournisseur::factory()->create()->id, 'date_facture' => '2026-01-15'])` ; `->call('create')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureAchatResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertSee('Ce produit est déjà sur cette facture d\'achat, qui n\'a qu\'une ligne par produit')
3. ->assertHasNoFormComponentActionErrors()
4. ->assertNotified('« Câble USB-C » était déjà sur la facture : sa ligne compte désormais 12 articles à 3,333333 € HT, vendus 9,90 € TTC l\'article.')
5. $this->assertSame([[$cable->id, 12, '3.333333', null], [$chargeur->id, 3, '8.00', null]], array_map(fn (array $ligne): array => [$ligne['produit_id'], $ligne['quantite'], $ligne['prix_unitaire_ht'], $ligne['montant_ht']], array_values($page->get('data.lignes'))),)
6. ->assertHasNoFormErrors()
7. $this->assertSame([['Câble USB-C', 12, '3.333333', '40.00'], ['Chargeur', 4, '8.00', '32.00']], FactureAchat::query()->sole()->lignes->map(fn (LigneAchat $ligne): array => [$ligne->description, $ligne->quantite, $ligne->prix_unitaire_ht, $ligne->montant_ht])->all(),)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_avec_le_bareme_le_produit_ajoute_de_nouveau_prend_le_prix_de_vente_du_prix_moyen`

- **Ligne** : 1456
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit`, `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(CreateFactureAchat::class)` ; `->fillForm(['fournisseur_id' => Fournisseur::factory()->create()->id, 'date_facture' => '2026-01-15'])` ; `->call('create')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureAchatResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertFormComponentActionDataSet(['prix_vente_ttc' => '10.80'])
3. ->assertFormComponentActionDataSet(['prix_vente_ttc' => '10.80', 'prix_unitaire_ht' => '4.00'])
4. ->assertFormComponentActionDataSet(['prix_vente_ttc' => '10.00'])
5. ->assertSee('bénéfice 5,00 € HT par article, au prix d\'achat moyen de la ligne')
6. ->assertHasNoFormComponentActionErrors()
7. ->assertNotified('« Câble » était déjà sur la facture : sa ligne compte désormais 12 articles à 3,333333 € HT, vendus 10,00 € TTC l\'article.')
8. $this->assertSame([[12, '3.333333', '10.00']], array_map(fn (array $ligne): array => [$ligne['quantite'], $ligne['prix_unitaire_ht'], $ligne['produit']['prix_vente_ttc']], array_values($page->get('data.lignes')),))
9. ->assertHasNoFormErrors()
10. $this->assertSame('10.00', $cable->fresh()->prix_vente_ttc)
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fiche_corrigee_par_la_premiere_ligne_est_gardee_apres_la_reunion`

- **Ligne** : 1497
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit`, `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(CreateFactureAchat::class)` ; `->fillForm(['fournisseur_id' => Fournisseur::factory()->create()->id, 'date_facture' => '2026-01-15'])` ; `->call('create')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureAchatResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertFormComponentActionDataSet(['prix_vente_ttc' => '20.00', 'nom' => 'Câble USB-C 2 m'])
3. ->assertHasNoFormComponentActionErrors()
4. ->assertNotified('« Câble USB-C 2 m » était déjà sur la facture : sa ligne compte désormais 12 articles à 3,333333 € HT, vendus 20,00 € TTC l\'article.')
5. ->assertHasNoFormErrors()
6. $this->assertSame(['Câble USB-C 2 m', '20.00'], [$cable->fresh()->nom, $cable->fresh()->prix_vente_ttc])
7. $this->assertSame([12], FactureAchat::query()->sole()->lignes->pluck('quantite')->all())
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_ligne_modifiee_ne_prend_pas_le_produit_d_une_autre_ligne`

- **Ligne** : 1527
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit` ; aides : `factureDAchatQuiAchete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureAchatResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasNoFormComponentActionErrors() ⟵ FactureAchatResourceTest::factureDAchatQuiAchete()
3. ->assertNotified('« Câble USB-C » est déjà sur une autre ligne de cette facture d\'achat : modifiez cette ligne-là, une facture d\'achat n\'a qu\'une ligne par produit.')
4. ->assertFormComponentActionMounted('lignes', 'modifierLaLigne')
5. $this->assertSame(array_column(array_values($avant), 'produit_id'), array_column(array_values($page->get('data.lignes')), 'produit_id'))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_produit_force_sous_un_identifiant_ecrit_autrement_n_a_toujours_qu_une_ligne`

- **Ligne** : 1555
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit` ; aides : `factureDAchatQuiAchete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `->set("data.lignes.{$ligneDuChargeur}.produit_id", '+'.$cable->id)` ; `->call('create')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureAchatResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasNoFormComponentActionErrors() ⟵ FactureAchatResourceTest::factureDAchatQuiAchete()
3. ->assertNotified('« Câble USB-C » figure sur deux lignes : une facture d\'achat n\'a qu\'une ligne par produit. Faites-en une seule ligne de la quantité totale, au prix moyen si le fournisseur le facture à deux prix.')
4. $this->assertSame(0, FactureAchat::query()->count())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
