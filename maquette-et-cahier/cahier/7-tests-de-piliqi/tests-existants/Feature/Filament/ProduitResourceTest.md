# `tests/Feature/Filament/ProduitResourceTest.php`

- **Sort du fichier** : adapter
- **Module** : 5 (42)
- **Objet** : Écrans des produits, des achats et du stock.
- **Tests** : 42 ; **assertions** (développées dans les aides) : 252 ; sorts : adapter 42

## `test_le_prix_de_vente_ttc_saisi_est_enregistre_tel_quel_et_son_ht_seulement_affiche`

- **Ligne** : 72
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterProprietaire()`.
- **Geste** : `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), app(CreerFactureAchatAction::class)->handle(self::auteur(), Fournisseur::factory()->create(), [ ['produit' => ['nom' => 'Ecr…` ; `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), Fournisseur::factory()->create(), [ ['produit' => ['nom' => 'Ecran Iphone 18 Pro', 'prix_vente_ttc' => 40, 'taux_tva' => 20]…` ; `Livewire::test(EditProduit::class, ['record' => $produit->getRouteKey()])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ProduitResourceTest::connecterProprietaire() → TestCase::ouvrirUneSociete()
2. $this->assertSame('40.00', $produit->prix_vente_ttc)
3. ->assertSee('Soit 33,33 € HT + 6,67 € de TVA')
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_modifier_le_prix_de_vente_ttc_affiche_son_nouveau_ht`

- **Ligne** : 87
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterProprietaire()`.
- **Geste** : `Livewire::test(EditProduit::class, ['record' => $produit->getRouteKey()])` ; `->fillForm(['prix_vente_ttc' => 144])` ; `->call('save')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ProduitResourceTest::connecterProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertFormSet(['prix_vente_ttc' => '120.00'])
3. ->assertHasNoFormErrors()
4. $this->assertSame('144.00', $produit->fresh()->prix_vente_ttc)
5. ->assertSee('Soit 120,00 € HT + 24,00 € de TVA')
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_changer_le_taux_de_tva_garde_le_prix_ttc_et_affiche_son_nouveau_ht`

- **Ligne** : 104
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterProprietaire()`.
- **Geste** : `Livewire::test(EditProduit::class, ['record' => $produit->getRouteKey()])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ProduitResourceTest::connecterProprietaire() → TestCase::ouvrirUneSociete()
2. $this->assertSame('12.00', $produit->fresh()->prix_vente_ttc)
3. ->assertSee('Soit 11,37 € HT + 0,63 € de TVA')
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_cle_de_signature_le_taux_de_tva_ne_change_pas_et_l_ecran_dit_pourquoi`

- **Ligne** : 122
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterProprietaire()`.
- **Geste** : `Livewire::test(EditProduit::class, ['record' => $produit->getRouteKey()])` ; `->fillForm(['taux_tva' => 5.5])` ; `->call('save')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ProduitResourceTest::connecterProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertNotified('Caisse sécurisée non configurée : la clé privée de signature (CAISSE_SECURISEE_CLE_PRIVEE) est absente.')
3. $this->assertSame('20.00', $produit->fresh()->taux_tva)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_produit_a_40_euros_ttc_vendu_par_2_totalise_80_euros_a_lecran_et_en_base`

- **Ligne** : 143
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit`, `Client` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeResponsable()`.
- **Geste** : `Livewire::test(CreateFacture::class)` ; `->fillForm(['client_id' => $client->id])` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $produit->id, 'quantite' => 1]])` ; `->set("data.lignes.{$cle}.quantite", '2')` ; `->call('create')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (14) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ProduitResourceTest::connecterLeResponsable() → TestCase::ouvrirUneSociete()
2. ->assertSet("data.lignes.{$cle}.prix_unitaire_ttc", '40.00')
3. ->assertSet("data.lignes.{$cle}.prix_unitaire_ht", '33.33')
4. ->assertSee('80,00 €')
5. ->assertDontSee('79,99 €')
6. ->assertHasNoFormErrors()
7. $this->assertSame('80.00', $ligne->montant_ttc)
8. $this->assertSame('40.00', $ligne->prix_unitaire_ttc)
9. $this->assertSame('33.333333', $ligne->prix_unitaire_ht)
10. $this->assertSame('80.00', $facture->total_ttc)
11. $this->assertSame('66.67', $facture->total_ht)
12. $this->assertSame('13.33', $facture->total_tva)
13. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
14. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_cmup_est_enregistre_au_dix_millieme`

- **Ligne** : 175
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterProprietaire()`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ProduitResourceTest::connecterProprietaire() → TestCase::ouvrirUneSociete()
2. $this->assertEquals(8.3334, DB::table('produits')->where('id', $produit->id)->value('cmup_ht'))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_fournisseur_et_le_cout_ne_se_modifient_pas_dans_produits`

- **Ligne** : 190
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Fournisseur`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterProprietaire()`.
- **Geste** : `Livewire::test(EditProduit::class, ['record' => $produit->getRouteKey()])` ; `->set('data.cmup_ht', '1.00')` ; `->set('data.fournisseur_id', $autreFournisseur->id)` ; `->call('save')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ProduitResourceTest::connecterProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertFormFieldIsDisabled('cmup_ht')
3. ->assertFormSet(['cmup_ht' => '6.80'])
4. ->assertSee('Grossiste du Sud')
5. ->assertHasNoFormErrors()
6. $this->assertSame(['6.8000', $fournisseur->id], [$produit->fresh()->cmup_ht, $produit->fresh()->fournisseur_id])
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_filtre_du_fournisseur_ne_propose_que_les_fournisseurs_des_produits_du_magasin`

- **Ligne** : 217
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->archiverLeFournisseurDeLaSociete($archive)` ; `app(TenantContext::class)` ; `Livewire::test(ListProduits::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->assertInstanceOf(SelectFilter::class, $filtre)
4. $this->assertSame(['Grossiste du Sud', 'Grossiste fermé'], $filtre->getRelationshipQuery()->pluck('fournisseurs.nom')->all())
5. $this->assertNotContains($deMarseille->nom, $filtre->getRelationshipQuery()->pluck('fournisseurs.nom')->all())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fiche_produit_affiche_le_fournisseur_de_sa_facture_dachat`

- **Ligne** : 249
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Fournisseur`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterProprietaire()`.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), $fournisseur, [ ['produit' => ['nom' => 'Câble USB-C', 'prix_vente_ttc' => 10, 'taux_tva' => 20], 'quantite' => 3, 'prix_uni…` ; `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), $factureAchat)` ; `Livewire::test(EditProduit::class, ['record' => $cable->getRouteKey()])` ; `Livewire::test(EditProduit::class, ['record' => Produit::factory()->create()->getRouteKey()])` ; `app(ModifierFactureAchatAction::class)` ; `->handle(self::auteur(), $factureAchat, $fournisseur, [ ['produit_id' => Produit::factory()->create(['taux_tva' => 20])->id, 'quantite' => 1, 'prix_u…`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ProduitResourceTest::connecterProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertFormSet(['cmup_ht' => '0.47'])
3. ->assertSee('Grossiste du Sud')
4. ->assertSee('Celui de sa dernière facture d\'achat validée, saisie à la main ou reçue automatiquement.')
5. ->assertSee('Aucun achat validé')
6. ->assertSee('Aucun achat validé')
7. ->assertDontSee('Grossiste du Sud')
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_produit_recu_par_api_garde_ce_que_son_fournisseur_en_dit`

- **Ligne** : 280
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit`, `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterProprietaire()`.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), Fournisseur::factory()->create(), [['produit_id' => $produit->id, 'quantite' => 1]], ['source' => SourceFactureAchat::Api])` ; `Livewire::test(EditProduit::class, ['record' => $produit->getRouteKey()])` ; `->fillForm(['prix_vente_ttc' => 110])` ; `->call('save')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ProduitResourceTest::connecterProprietaire() → TestCase::ouvrirUneSociete()
2. $component->assertFormFieldIsDisabled($champ)
3. $component ->assertFormFieldIsEnabled('prix_vente_ttc')
4. ->assertHasNoFormErrors()
5. $this->assertSame(['Ecran', '110.00'], [$produit->fresh()->nom, $produit->fresh()->prix_vente_ttc])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_produit_saisi_a_la_main_reste_entierement_modifiable`

- **Ligne** : 301
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit`, `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterProprietaire()`.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), Fournisseur::factory()->create(), [['produit_id' => $produit->id, 'quantite' => 1]], ['date_facture' => '2026-01-15'])` ; `Livewire::test(EditProduit::class, ['record' => $produit->getRouteKey()])` ; `->fillForm(['nom' => 'Écran OLED'])` ; `->call('save')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ProduitResourceTest::connecterProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertFormFieldIsEnabled('nom')
3. ->assertHasNoFormErrors()
4. $this->assertSame('Écran OLED', $produit->fresh()->nom)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_reference_deja_prise_est_refusee`

- **Ligne** : 316
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterProprietaire()` ; constantes lues : `MESSAGE_REFERENCE_PRISE`.
- **Geste** : `Livewire::test(EditProduit::class, ['record' => $autre->getRouteKey()])` ; `->fillForm(['reference' => 'ECR-1'])` ; `->call('save')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ProduitResourceTest::connecterProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors(['reference' => fn (array $reglesEnEchec, array $messages): bool => $messages === [self::MESSAGE_REFERENCE_PRISE]])
3. $this->assertSame('ECR-2', $autre->fresh()->reference)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_reference_deja_prise_sous_une_autre_casse_est_refusee`

- **Ligne** : 335
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterProprietaire()` ; constantes lues : `MESSAGE_REFERENCE_PRISE`.
- **Geste** : `Livewire::test(EditProduit::class, ['record' => $autre->getRouteKey()])` ; `->fillForm(['reference' => 'abc'])` ; `->call('save')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ProduitResourceTest::connecterProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors(['reference' => fn (array $reglesEnEchec, array $messages): bool => $messages === [self::MESSAGE_REFERENCE_PRISE]])
3. $this->assertSame(['ABC', 'XYZ-1'], Produit::query()->orderBy('reference')->pluck('reference')->all())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_reference_prise_juste_apres_la_validation_du_formulaire_est_refusee_par_une_notification`

- **Ligne** : 355
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterProprietaire()`.
- **Geste** : `app(TenantContext::class)` ; `DB::table('produits')` ; `Livewire::test(EditProduit::class, ['record' => $autre->getRouteKey()])` ; `->fillForm(['reference' => 'abc'])` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ProduitResourceTest::connecterProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. ->assertNotified('La référence « abc » est déjà celle d\'un autre produit.')
4. ->assertFormSet(['reference' => 'abc', 'nom' => 'Autre écran'])
5. $this->assertSame(['ABC', 'XYZ-1'], Produit::query()->orderBy('reference')->pluck('reference')->all())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_reference_prise_dans_un_autre_magasin_est_acceptee`

- **Ligne** : 383
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterProprietaire()`.
- **Geste** : `Livewire::test(EditProduit::class, ['record' => $produit->getRouteKey()])` ; `->fillForm(['reference' => 'abc'])` ; `->call('save')` ; `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ProduitResourceTest::connecterProprietaire() → TestCase::ouvrirUneSociete()
3. ->assertHasNoFormErrors()
4. $this->assertDatabaseHas('produits', ['reference' => 'abc', 'magasin_id' => app(TenantContext::class)->id()])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_reference_d_un_produit_archive_est_refusee_avec_un_message_qui_dit_ou_le_retrouver`

- **Ligne** : 404
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit (trashed)`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterProprietaire()` ; constantes lues : `MESSAGE_REFERENCE_PRISE`.
- **Geste** : `Livewire::test(EditProduit::class, ['record' => $autre->getRouteKey()])` ; `->fillForm(['reference' => 'ECR-1'])` ; `->call('save')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ProduitResourceTest::connecterProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors(['reference' => fn (array $reglesEnEchec, array $messages): bool => $messages === [self::MESSAGE_REFERENCE_PRISE]])
3. $this->assertSame('ECR-2', $autre->fresh()->reference)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_fournisseur_force_sur_la_fiche_est_ignore`

- **Ligne** : 424
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Fournisseur`, `Produit` ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterProprietaire()`.
- **Geste** : `Livewire::test(EditProduit::class, ['record' => $produit->getRouteKey()])` ; `->set('data.fournisseur_id', $fournisseurDUneAutreSociete->id)` ; `->call('save')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ProduitResourceTest::connecterProprietaire() → TestCase::ouvrirUneSociete()
3. ->assertHasNoFormErrors()
4. $this->assertNull($produit->fresh()->fournisseur_id)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_proprietaire_archive_des_produits_en_masse`

- **Ligne** : 439
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterProprietaire()`.
- **Geste** : `Livewire::test(ListProduits::class)`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ProduitResourceTest::connecterProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertNotified('Archivés')
3. $this->assertSoftDeleted($produit)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_vendeur_n_archive_pas_de_produits_en_masse`

- **Ligne** : 455
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($vendeur)`.
- **Geste** : `Livewire::test(ListProduits::class)` ; `->call('mountTableBulkAction', 'archiver', $produits->modelKeys())` ; `->call('callMountedTableBulkAction')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertTableBulkActionHidden('archiver')
3. $this->assertNotSoftDeleted($produit)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_taux_inhabituel_est_signale_et_s_enregistre`

- **Ligne** : 478
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterProprietaire()`.
- **Geste** : `Livewire::test(EditProduit::class, ['record' => $produit->getRouteKey()])` ; `->fillForm(['taux_tva' => '19.6'])` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ProduitResourceTest::connecterProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertSee('Taux inhabituel pour un magasin en métropole (en vigueur : 20 ; 10 ; 5,5 ; 2,1 %) : vérifiez votre saisie.')
3. ->assertHasNoFormErrors()
4. $this->assertSame('19.60', $produit->fresh()->taux_tva)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fiche_d_un_magasin_en_franchise_rappelle_qu_il_vend_sans_tva`

- **Ligne** : 496
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterProprietaire()`.
- **Geste** : `$this->reglerLaSociete(Filament::getTenant(), ['regime_tva' => RegimeTva::FranchiseEnBase])` ; `Livewire::test(EditProduit::class, ['record' => $produit->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ProduitResourceTest::connecterProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertFormSet(['taux_tva' => '20'])
3. ->assertSee('Votre société est en franchise en base : vos ventes sont facturées sans TVA (art. 293 B du CGI), au prix TTC indiqué.')
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_taux_de_tva_vide_est_demande_a_la_creation`

- **Ligne** : 512
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterProprietaire()`.
- **Geste** : `Livewire::test(CreateInventaireOuverture::class)` ; `->set("data.lignes.{$cle}.produit.nom", 'Écran')` ; `->set("data.lignes.{$cle}.produit.prix_vente_ttc", '12')` ; `->set("data.lignes.{$cle}.produit.taux_tva", '')` ; `->set("data.lignes.{$cle}.quantite", 1)` ; `->set("data.lignes.{$cle}.cout_unitaire_ht", '10')` ; `->call('create')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ProduitResourceTest::connecterProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors(["lignes.{$cle}.produit.taux_tva" => 'required'])
3. $this->assertSame(0, InventaireOuverture::query()->count())
4. $this->assertSame(0, Produit::query()->count())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_taux_de_tva_vide_est_demande_a_la_modification`

- **Ligne** : 531
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterProprietaire()`.
- **Geste** : `Livewire::test(EditProduit::class, ['record' => $produit->getRouteKey()])` ; `->fillForm(['taux_tva' => ''])` ; `->call('save')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ProduitResourceTest::connecterProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors(['taux_tva' => 'required'])
3. $this->assertSame('20.00', $produit->fresh()->taux_tva)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fiche_d_un_produit_montre_le_pu_ht_d_un_article`

- **Ligne** : 552
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterProprietaire()`.
- **Geste** : `Livewire::test(EditProduit::class, ['record' => $produit->getRouteKey()])` ; `->fillForm(['prix_vente_ttc' => $prix, 'taux_tva' => $taux])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ProduitResourceTest::connecterProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertSee('Soit 8,32 € HT + 1,67 € de TVA')
3. ->assertDontSee('8,33 € HT')
4. ->assertSee($detail)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_detail_du_prix_de_vente_attend_le_taux_de_tva`

- **Ligne** : 570
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterProprietaire()`.
- **Geste** : `Livewire::test(EditProduit::class, ['record' => $produit->getRouteKey()])` ; `->fillForm(['prix_vente_ttc' => '12', 'taux_tva' => '20'])` ; `->fillForm(['taux_tva' => ''])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ProduitResourceTest::connecterProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertSee('Soit 10,00 € HT + 2,00 € de TVA')
3. ->assertDontSee('€ de TVA')
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_prix_negatif_ou_demesure_est_refuse`

- **Ligne** : 599
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : DataProvider ; fabriques : `Produit` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterProprietaire()`.
- **Geste** : `Livewire::test(EditProduit::class, ['record' => $produit->getRouteKey()])` ; `->fillForm([$champ => $prix])` ; `->call('save')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ProduitResourceTest::connecterProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors([$champ => $regle])
3. $this->assertSame('12.00', $produit->fresh()->prix_vente_ttc)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_statut_du_stock_ne_retient_que_les_produits_suivis`

- **Ligne** : 617
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterProprietaire()`.
- **Geste** : `Livewire::test(ListProduits::class)`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ProduitResourceTest::connecterProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertCanSeeTableRecords([$epuise])
3. ->assertCanNotSeeTableRecords([$enStock, $sansSuiviAZero, $sansSuiviAvecQuantite])
4. ->assertCanSeeTableRecords([$enStock])
5. ->assertCanNotSeeTableRecords([$epuise, $sansSuiviAZero, $sansSuiviAvecQuantite])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_liste_ecrit_le_prix_de_vente_comme_tout_prix_unitaire`

- **Ligne** : 641
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterProprietaire()`.
- **Geste** : `Livewire::test(ListProduits::class)`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ProduitResourceTest::connecterProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertSee('1 234,50 €')
3. ->assertDontSee("1\u{202F}234,50")
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_proprietaire_archive_un_produit_depuis_sa_fiche`

- **Ligne** : 654
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterProprietaire()`.
- **Geste** : `Livewire::test(EditProduit::class, ['record' => $produit->getRouteKey()])` ; `->callAction('archiver')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ProduitResourceTest::connecterProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertNotified('Produit archivé')
3. ->assertRedirect(ProduitResource::getUrl('index'))
4. $this->assertSoftDeleted($produit)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_produit_archive_se_retrouve_et_se_restaure_depuis_la_liste`

- **Ligne** : 671
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit (trashed)` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterProprietaire()`.
- **Geste** : `Livewire::test(ListProduits::class)` ; `->callTableAction('restore', $produit)`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ProduitResourceTest::connecterProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertCanNotSeeTableRecords([$produit])
3. ->assertCanSeeTableRecords([$produit])
4. ->assertTableActionHidden('edit', $produit)
5. $this->assertNotSoftDeleted($produit)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_vendeur_ne_restaure_pas_un_produit_archive`

- **Ligne** : 690
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit (trashed)` ; aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($this->membre($magasin, RoleMagasin::Vendeur))`.
- **Geste** : `Livewire::test(ListProduits::class)` ; `->call('mountTableAction', 'restore', (string) $produit->getKey())` ; `->call('callMountedTableAction')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertTableActionHidden('restore', $produit)
3. $this->assertSoftDeleted($produit)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_ligne_d_un_produit_archive_ne_mene_a_aucune_page`

- **Ligne** : 710
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit`, `Produit (trashed)` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterProprietaire()`.
- **Geste** : `Livewire::test(ListProduits::class)`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ProduitResourceTest::connecterProprietaire() → TestCase::ouvrirUneSociete()
2. $this->assertSame(ProduitResource::getUrl('edit', ['record' => $produit]), $table->getRecordUrl($produit))
3. $this->assertNull($table->getRecordUrl($archive))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_recherche_de_produit_a_la_vente_ignore_la_casse_et_les_accents`

- **Ligne** : 730
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterProprietaire()`.
- **Geste** : `Livewire::test(SelecteurDeProduits::class)` ; `->searchTable('ecran')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ProduitResourceTest::connecterProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertCanSeeTableRecords([$ecran, $protection])
3. ->assertCanNotSeeTableRecords([$chargeur])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_produit_archive_n_est_plus_propose_a_la_vente`

- **Ligne** : 747
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit (trashed)` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterProprietaire()`.
- **Geste** : `Livewire::test(SelecteurDeProduits::class)` ; `->searchTable('Chargeur')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ProduitResourceTest::connecterProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertCanNotSeeTableRecords([$archive])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_ligne_forgee_avec_un_produit_archive_est_refusee_avec_un_message`

- **Ligne** : 761
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Client`, `Produit (trashed)` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeResponsable()`.
- **Geste** : `Livewire::test(CreateFacture::class)` ; `->fillForm([ 'client_id' => $client->id, 'lignes' => [['produit_id' => $produit->id, 'quantite' => 1, 'prix_unitaire_ttc' => 24, 'taux_tva' => 20, 'r…` ; `->call('create')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ProduitResourceTest::connecterLeResponsable() → TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. ->assertNotified('Le produit « Chargeur ancien modèle » est archivé : restaurez-le depuis le catalogue, ou retirez-le du document.')
4. $this->assertSame(0, Facture::query()->count())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_liste_des_produits_n_a_plus_de_bouton_nouveau`

- **Ligne** : 784
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterProprietaire()`.
- **Geste** : `Livewire::test(ListProduits::class)`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ProduitResourceTest::connecterProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertActionDoesNotExist('create')
3. ->assertSee('Un produit naît de la validation d\'une facture d\'achat ou d\'un inventaire d\'ouverture')
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_page_de_creation_d_un_produit_n_existe_plus`

- **Ligne** : 797
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `User` ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($proprietaire)`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertNotFound()
3. $this->assertSame(0, Produit::query()->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fiche_produit_garde_son_fournisseur_archive`

- **Ligne** : 811
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Fournisseur`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterProprietaire()`.
- **Geste** : `$this->archiverLeFournisseurDeLaSociete($fournisseur)` ; `Livewire::test(EditProduit::class, ['record' => $produit->getRouteKey()])` ; `->fillForm(['nom' => 'Écran OLED'])` ; `->call('save')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ProduitResourceTest::connecterProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertSee('Grossiste fermé')
3. ->assertHasNoFormErrors()
4. $this->assertSame(['Écran OLED', $fournisseur->id], [$produit->fresh()->nom, $produit->fresh()->fournisseur_id])
5. $this->assertSame('Grossiste fermé', $produit->fresh()->fournisseur->nom)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_page_ouverte_avant_une_correction_par_une_facture_d_achat_ne_l_efface_pas`

- **Ligne** : 834
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit`, `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterProprietaire()`.
- **Geste** : `Livewire::test(EditProduit::class, ['record' => $produit->getRouteKey()])` ; `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), Fournisseur::factory()->create(), [ ['produit_id' => $produit->id, 'produit' => ['prix_vente_ttc' => '18'], 'quantite' => 1,…` ; `->fillForm(['nom' => 'Coque iPhone 15 Pro'])` ; `->call('save')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ProduitResourceTest::connecterProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. $this->assertSame(['Coque iPhone 15 Pro', '18.00'], [$produit->nom, $produit->prix_vente_ttc])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_page_ouverte_refuse_de_reecrire_un_prix_change_depuis_son_ouverture`

- **Ligne** : 855
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterProprietaire()`.
- **Geste** : `Livewire::test(EditProduit::class, ['record' => $produit->getRouteKey()])` ; `->fillForm(['nom' => 'Coque iPhone 15 Pro', 'prix_vente_ttc' => '16'])` ; `->call('save')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ProduitResourceTest::connecterProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertNotified('Cette fiche a été modifiée par une autre personne depuis que vous l\'avez ouverte : rechargez la page pour repartir de la fiche actuelle, puis refaites votre correction.')
3. $this->assertSame(['Coque iPhone 15', '18.00'], [$produit->nom, $produit->prix_vente_ttc])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_taux_corrige_depuis_la_page_s_inscrit_une_fois_au_journal_des_evenements`

- **Ligne** : 875
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterProprietaire()`.
- **Geste** : `Livewire::test(EditProduit::class, ['record' => $produit->getRouteKey()])` ; `->fillForm(['taux_tva' => '5.5'])` ; `->call('save')` ; `->fillForm(['nom' => 'Livre de cuisine'])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ProduitResourceTest::connecterProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. ->assertHasNoFormErrors()
4. $this->assertSame(['5.50', 'Livre de cuisine'], [$produit->fresh()->taux_tva, $produit->fresh()->nom])
5. $this->assertSame([['parametre' => 'taux_tva', 'produit' => ['id' => $produit->id, 'reference' => 'LIV-01', 'nom' => 'Livre de recettes'], 'ancienne_valeur' => '20.00', 'nouvelle_valeur' => '5.50',]], EnregistrementFiscal::query() ->where('type', (string) CodeEvenement::ParametreDeConformite->value) ->get() ->map(fn (EnregistrementFiscal $evenement): array => $evenement->contenuSigne()['donnees']['details']) ->filter(fn (array $details): bool => $details['parametre'] === 'taux_tva') ->values() ->all())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_seul_un_changement_de_taux_verrouille_le_registre_avant_le_produit`

- **Ligne** : 904
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterProprietaire()`.
- **Geste** : `Livewire::test(EditProduit::class, ['record' => $produit->getRouteKey()])` ; `->fillForm(['nom' => 'Livre de cuisine'])` ; `->call('save')` ; `->fillForm(['taux_tva' => '5.5'])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ProduitResourceTest::connecterProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. ->assertHasNoFormErrors()
4. $this->assertSame([], array_values(array_filter($sansTaux, fn (string $sql): bool => str_contains($sql, '"tetes_registre_fiscal"'))))
5. $this->assertNotNull($verrouDuRegistre)
6. $this->assertLessThan($ecritureDuProduit, $verrouDuRegistre)
7. $this->assertSame(['Livre de cuisine', '5.50'], [$produit->fresh()->nom, $produit->fresh()->taux_tva])
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
