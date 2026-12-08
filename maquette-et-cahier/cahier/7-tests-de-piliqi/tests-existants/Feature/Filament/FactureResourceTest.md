# `tests/Feature/Filament/FactureResourceTest.php`

- **Sort du fichier** : adapter
- **Module** : 6 (92)
- **Objet** : Écrans des ventes, paiements, avoirs, caisse et clôtures.
- **Tests** : 92 ; **assertions** (développées dans les aides) : 640 ; sorts : adapter 92

## `test_un_client_saisi_en_tableau_par_une_requete_forgee_est_refuse`

- **Ligne** : 75
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client`, `Produit` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($this->responsableDeTest($magasin))`.
- **Geste** : `Livewire::test(CreateFacture::class)` ; `->fillForm(['client_id' => [$premier->id, $second->id]])` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $produit->id, 'quantite' => 1]])` ; `->call('create')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => Livewire::test(CreateFacture::class)->fillForm(['client_id' => [$premier->id, $second->id]]) ->call('recevoirLesProduitsChoisis', [['produit_id' => $produit->id, 'quantite' => 1]])->call('create'), ViewException::class, sprintf(ValeursLues::REFUS_CLE, 'array'),)
3. $this->assertSame(0, Facture::query()->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_date_de_l_operation_se_saisit_dans_le_formulaire_et_se_lit_sur_la_fiche`

- **Ligne** : 99
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)`, `Produit` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : `$this->actingAs($this->responsableDeTest($magasin))`.
- **Geste** : `Livewire::test(CreateFacture::class)` ; `->fillForm(['client_id' => $client->id, ...$dates])` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $produit->id, 'quantite' => 1]])` ; `->call('create')` ; `Livewire::test(ViewFacture::class, ['record' => $facture->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([Facture::REFUS_DEBUT_SANS_FIN], $formulaire(['date_operation_debut' => '2026-10-08', 'date_operation_fin' => null]) ->assertHasFormErrors(['date_operation_debut'])->errors()->get('data.date_operation_debut'))
3. ->assertHasFormErrors(['date_operation_debut'])
4. $this->assertSame([Facture::REFUS_DEBUT_APRES_FIN], $formulaire(['date_operation_debut' => '2026-10-08', 'date_operation_fin' => '2026-10-05']) ->assertHasFormErrors(['date_operation_debut'])->errors()->get('data.date_operation_debut'))
5. ->assertHasFormErrors(['date_operation_debut'])
6. $this->assertSame(0, Facture::query()->count())
7. ->assertHasNoFormErrors()
8. $this->assertSame(['2026-10-05', '2026-10-08'], [$facture->date_operation_debut, $facture->date_operation_fin])
9. ->assertSeeText('Date de la livraison ou de la prestation')
10. ->assertSeeText('du 05/10/2026 au 08/10/2026')
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_facture_affiche_le_detail_des_produits_credites_par_un_avoir`

- **Ligne** : 133
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client`, `Produit` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `Livewire::test(CreateFacture::class)` ; `->fillForm(['client_id' => $client->id])` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $produit->id, 'quantite' => 1]])` ; `->call('create')` ; `Livewire::test(ListFactures::class)` ; `->callTableAction('emettre', $facture)` ; `app(CreerAvoirAction::class)` ; `->handle(self::auteur(), $client, [ ['ligne_facture_id' => $ligneFacture->id, 'quantite' => 1], ], 'Produit défectueux')` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertSuccessful()
3. ->assertSee('Avoirs émis')
4. ->assertSee($avoir->fresh()->numero)
5. ->assertSee('Produit défectueux')
6. ->assertSee('Écran iPhone 17 Pro')
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_laction_avoir_sans_aucune_ligne_affiche_une_notification`

- **Ligne** : 173
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client`, `Produit` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `Livewire::test(CreateFacture::class)` ; `->fillForm(['client_id' => $client->id])` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $produit->id, 'quantite' => 1]])` ; `->call('create')` ; `Livewire::test(ListFactures::class)` ; `->callTableAction('emettre', $facture)` ; `->callTableAction('avoir', $facture->fresh(), data: ['lignes' => [], 'motif' => 'Oups'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertNotified('Un avoir doit porter sur au moins une ligne.')
3. $this->assertSame(0, Avoir::query()->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_facture_affiche_le_credit_applique_automatiquement_par_un_avoir`

- **Ligne** : 200
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client`, `Produit` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `app(CreerAvoirAction::class)` ; `->handle(self::auteur(), $client, [ ['ligne_facture_id' => $ligneFacture->id, 'quantite' => 1], ])` ; `app(EmettreAvoirAction::class)` ; `->handle(self::auteur(), $avoir)` ; `Livewire::test(CreateFacture::class)` ; `->fillForm(['client_id' => $client->id])` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $produit->id, 'quantite' => 1]])` ; `->call('create')` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(StatutFacture::Payee, $nouvelleFacture->statut)
3. ->assertSuccessful()
4. ->assertSee('Crédité par avoir')
5. ->assertSee($avoir->fresh()->numero)
6. ->assertSee('60,00')
7. $this->assertStringContainsString(AvoirResource::getUrl('view', ['record' => $avoir->fresh()]), $html)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_des_conditions_de_paiement_de_plus_de_500_caracteres_sont_refusees`

- **Ligne** : 251
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit`, `Client` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `Livewire::test(CreateFacture::class)` ; `->fillForm([ 'client_id' => Client::factory()->create()->id, 'conditions_paiement' => str_repeat('a', 501), ])` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $produit->id, 'quantite' => 1]])` ; `->call('create')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors(['conditions_paiement' => 'max'])
3. $this->assertSame(0, Facture::query()->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_ligne_sans_produit_est_refusee`

- **Ligne** : 275
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `Livewire::test(CreateFacture::class)` ; `->fillForm([ 'client_id' => $client->id, 'lignes' => [['quantite' => 1, 'prix_unitaire_ttc' => 10, 'taux_tva' => 20, 'remise_pourcentage' => 0]], ])` ; `->call('create')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors(['lignes.0.produit_id' => 'required'])
3. $this->assertSame(0, Facture::query()->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_description_le_produit_et_le_pu_ht_dune_ligne_ne_se_modifient_pas`

- **Ligne** : 301
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `Livewire::test(CreateFacture::class)` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $produit->id, 'quantite' => 1]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertSet('data.lignes', [])
3. $component ->assertFormFieldIsDisabled("lignes.{$cle}.description")
4. ->assertFormFieldExists("lignes.{$cle}.produit_id", fn (Field $champ): bool => $champ instanceof Hidden)
5. ->assertSee('Référence : CAB-01')
6. ->assertFormFieldIsDisabled("lignes.{$cle}.prix_unitaire_ht")
7. ->assertFormFieldIsEnabled("lignes.{$cle}.prix_unitaire_ttc")
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_colonne_paye_de_la_liste_inclut_le_credit_applique_par_avoir`

- **Ligne** : 331
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client`, `Produit` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `app(CreerAvoirAction::class)` ; `->handle(self::auteur(), $client, [ ['ligne_facture_id' => $ligneFacture->id, 'quantite' => 1], ])` ; `app(EmettreAvoirAction::class)` ; `->handle(self::auteur(), $avoir)` ; `Livewire::test(CreateFacture::class)` ; `->fillForm(['client_id' => $client->id])` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $produitFacture->id, 'quantite' => 1]])` ; `->call('create')` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(StatutFacture::PartiellementPayee, $nouvelleFacture->statut)
3. $this->assertSame(0, $nouvelleFacture->montantPayeEnCentimes())
4. $this->assertSame(1000, $nouvelleFacture->montantCrediteParAvoirEnCentimes())
5. ->assertTableColumnStateSet('montant_paye', '10.00', $nouvelleFacture->getKey())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fiche_facture_affiche_le_paye_incluant_le_credit_applique_par_avoir`

- **Ligne** : 381
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client`, `Produit` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `app(CreerAvoirAction::class)` ; `->handle(self::auteur(), $client, [ ['ligne_facture_id' => $ligneFacture->id, 'quantite' => 1], ])` ; `app(EmettreAvoirAction::class)` ; `->handle(self::auteur(), $avoir)` ; `Livewire::test(CreateFacture::class)` ; `->fillForm(['client_id' => $client->id])` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $produitFacture->id, 'quantite' => 1]])` ; `->call('create')` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(StatutFacture::PartiellementPayee, $nouvelleFacture->statut)
3. $this->assertSame(0, $nouvelleFacture->montantPayeEnCentimes())
4. $this->assertSame(1300, $nouvelleFacture->montantCrediteParAvoirEnCentimes())
5. $this->assertSame(4820, $nouvelleFacture->montantRestantEnCentimes())
6. ->assertSuccessful()
7. ->assertSee('13,00')
8. ->assertDontSee('0,00')
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_paye_de_la_liste_se_somme_en_centimes`

- **Ligne** : 441
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client`, `Produit` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `app(EmettreAvoirAction::class)` ; `->handle(self::auteur(), app(CreerAvoirAction::class)->handle(self::auteur(), $client, [['ligne_facture_id' => $ticket->lignes->sole()->id, 'quantite…` ; `app(CreerAvoirAction::class)` ; `->handle(self::auteur(), $client, [['ligne_facture_id' => $ticket->lignes->sole()->id, 'quantite' => 1]])` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), app(CreerFactureAction::class)->handle(self::auteur(), $client, [['produit_id' => $cable->id, 'quantite' => 1]]))` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client, [['produit_id' => $cable->id, 'quantite' => 1]])` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(['0.10', '0.10', '0.20'], [$facture->allocationsAvoir()->sole()->montant_alloue, ...$facture->allocationsPaiement()->orderBy('id')->pluck('montant_alloue')->all()])
3. ->assertTableColumnStateSet('montant_paye', '0.40', $facture->getKey())
4. ->assertTableColumnStateSet('montant_paye', '0.10', $ticket->getKey())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fiche_montre_la_date_le_mode_et_la_reference_de_chaque_paiement`

- **Ligne** : 468
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-14 10:00:00'))` ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `Livewire::test(ViewFacture::class, ['record' => $ticket->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $fiche->assertSeeInOrder(['Paiements reçus', '14/10/2026', 'Carte bancaire', 'REF-XYZ-123'])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fiche_montre_les_paiements_et_leurs_contre_passations_dans_l_ordre_de_leur_enregistrement`

- **Ligne** : 491
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client`, `Produit` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-14 10:00:00'))` ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `app(EmettreFactureAction::class)` ; `->handle($responsable, app(CreerFactureAction::class)->handle($responsable, $client, [['produit_id' => $cable->id, 'quantite' => 1]]))` ; `app(CreerFactureAction::class)` ; `->handle($responsable, $client, [['produit_id' => $cable->id, 'quantite' => 1]])` ; `app(EnregistrerPaiementAction::class)` ; `->handle($responsable, $client, ['mode_paiement' => $mode->value, 'montant' => '10.00', 'reference' => $reference, 'recu_le' => '2026-10-14'], [['fac…` ; `app(ContrePasserPaiementAction::class)` ; `->handle($responsable, $cheque, 'Chèque saisi par erreur')` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([['Paiement', 'Chèque', 'CHQ-0001'], ['Contre-passation', 'Chèque', 'CHQ-0001'], ['Paiement', 'Virement', 'VIR-0002']], array_map(fn (array $ligne): array => array_slice($ligne, 1), $lignes),)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fiche_montre_les_avoirs_emis_dans_l_ordre_de_leur_emission`

- **Ligne** : 525
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client`, `Produit` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-14 10:00:00'))` ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `app(EmettreFactureAction::class)` ; `->handle($responsable, app(CreerFactureAction::class)->handle($responsable, $client, [['produit_id' => $cable->id, 'quantite' => 3]]))` ; `app(CreerFactureAction::class)` ; `->handle($responsable, $client, [['produit_id' => $cable->id, 'quantite' => 3]])` ; `app(CreerAvoirAction::class)` ; `->handle($responsable, $client, [['ligne_facture_id' => $facture->lignes()->sole()->id, 'quantite' => 1]], $motif)` ; `app(EmettreAvoirAction::class)` ; `->handle($responsable, $retourDUnCable('Retour A'))` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(['AV-MABOUT-2026-000001', 'Retour A', 'AV-MABOUT-2026-000002', 'Retour B', 'AV-MABOUT-2026-000003', 'Retour C'], $mentions[0])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_creer_une_facture_avec_une_ligne_de_service`

- **Ligne** : 552
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client`, `Service` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `Livewire::test(CreateFacture::class)` ; `->fillForm(['client_id' => $client->id, 'lignes' => []])` ; `->callFormComponentAction('ajouterUnServiceAction', 'ajouterUnService', data: ['services' => [$installation->id]])` ; `->set("data.lignes.{$cle}.quantite", '2')` ; `->set("data.lignes.{$cle}.prix_unitaire_ttc", '72')` ; `->call('create')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. $this->assertSame($installation->id, $ligne->service_id)
4. $this->assertSame('Installation', $ligne->description)
5. $this->assertSame('120.00', $facture->total_ht)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_saisir_le_prix_ttc_dune_ligne_totalise_exactement_a_quantite_2`

- **Ligne** : 585
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client`, `Produit` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `Livewire::test(CreateFacture::class)` ; `->fillForm(['client_id' => $client->id])` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $produit->id, 'quantite' => 1]])` ; `->set("data.lignes.{$cle}.quantite", '2')` ; `->set("data.lignes.{$cle}.prix_unitaire_ttc", '40')` ; `->call('create')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. $this->assertSame('80.00', $ligne->montant_ttc)
4. $this->assertSame('80.00', $facture->total_ttc)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_champs_calcules_en_direct_ne_sont_jamais_reecrits_pendant_la_frappe`

- **Ligne** : 618
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `Livewire::test(CreateFacture::class)` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => Produit::factory()->create(['prix_vente_ttc' => 12, 'taux_tva' => 20])->id, 'quantite' => 1]])` ; `$this->get(FactureResource::getUrl('create'))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/wire:model\.live\.unintrusive="data\.lignes\.[^"]+\.'.$champ.'"/', $html, "Le champ {$champ} doit rester tel que tapé pendant la frappe.",)
3. ->assertSuccessful()
4. ->assertSee("Livewire.hook('commit'", false)
5. ->assertSee("includes('unintrusive')", false)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_ligne_au_produit_choisi_par_un_booleen_garde_la_page_et_compte_la_fiche_1`

- **Ligne** : 649
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit`, `Client` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($this->responsableDeTest($magasin))`.
- **Geste** : `Livewire::test(CreateFacture::class)` ; `->fillForm(['client_id' => Client::factory()->create()->id])` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => 12, 'quantite' => 1]])` ; `->set('data.lignes.forgee', ['produit_id' => true, 'quantite' => '1'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $component->assertSee('Total HT 18,33 € · TVA 3,67 € · Total TTC 22,00 €')
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_taux_de_tva_en_cours_de_frappe_ne_fait_pas_tomber_la_ligne_a_zero`

- **Ligne** : 674
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Service`, `Client` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `Livewire::test(CreateFacture::class)` ; `->fillForm([ 'client_id' => Client::factory()->create()->id, 'lignes' => [['service_id' => $service->id, 'description' => 'Pose écran', 'quantite' =>…` ; `->set("data.lignes.{$cle}.taux_tva", '')` ; `->set("data.lignes.{$cle}.taux_tva", '5.5')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $component ->assertSee('Total HT 10,00 € · TVA 2,00 € · Total TTC 12,00 €')
3. ->assertSee('Total HT 10,00 € · TVA 2,00 € · Total TTC 12,00 €')
4. ->assertDontSee('Total HT 12,00 € · TVA 0,00 €')
5. ->assertSet("data.lignes.{$cle}.prix_unitaire_ttc", '12')
6. ->assertSee('Total HT 11,37 € · TVA 0,63 € · Total TTC 12,00 €')
7. ->assertSet("data.lignes.{$cle}.prix_unitaire_ttc", '12')
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_brouillon_rouvert_apres_le_passage_en_franchise_se_recalcule_a_zero_pour_cent`

- **Ligne** : 705
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit`, `Client` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [['produit_id' => $produit->id, 'quantite' => 3]])` ; `$this->reglerLaSociete($magasin, ['regime_tva' => RegimeTva::FranchiseEnBase])` ; `Livewire::test(EditFacture::class, ['record' => $brouillon->getRouteKey()])` ; `->call('save')` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), $brouillon->fresh())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $component ->assertSet("data.lignes.{$cle}.taux_tva", '0')
3. ->assertSet("data.lignes.{$cle}.prix_unitaire_ht", '12.00')
4. ->assertSee('Total HT 36,00 € · TVA 0,00 € · Total TTC 36,00 €')
5. ->assertHasNoFormErrors()
6. $this->assertTrue($facture->franchise_en_base)
7. $this->assertSame(['36.00', '0.00', '36.00'], [$facture->total_ht, $facture->total_tva, $facture->total_ttc])
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_service_enregistre_en_franchise_reprend_le_taux_du_territoire_apres_la_sortie_de_la_franchise`

- **Ligne** : 735
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client`, `Service` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `$this->reglerLaSociete($magasin, ['regime_tva' => RegimeTva::FranchiseEnBase])` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [ ['service_id' => Service::factory()->create(['nom' => 'Pose écran'])->id, 'prix_unitaire_ttc'…` ; `$this->reglerLaSociete($magasin, ['regime_tva' => RegimeTva::ReelNormalMensuel])` ; `Livewire::test(EditFacture::class, ['record' => $brouillon->getRouteKey()])` ; `->call('save')` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), $brouillon->fresh())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $component ->assertSet('data.lignes.'.array_key_first($component->get('data.lignes')).'.taux_tva', '20')
3. ->assertHasNoFormErrors()
4. $this->assertFalse($facture->franchise_en_base)
5. $this->assertSame('20.00', $facture->lignes->sole()->taux_tva)
6. $this->assertSame(['100.00', '20.00', '120.00'], [$facture->total_ht, $facture->total_tva, $facture->total_ttc])
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_frappe_lit_le_client_et_le_catalogue_autant_de_fois_pour_vingt_lignes_que_pour_une`

- **Ligne** : 777
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : DataProvider ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertSee($totauxAttendus) ⟵ FactureResourceTest::lecturesDUneFrappeDansUnBrouillonDe()
3. ->assertSee($totauxAttendus) ⟵ FactureResourceTest::lecturesDUneFrappeDansUnBrouillonDe()
4. $this->assertSame($lecturesPourUneLigne, $lecturesPourVingtLignes)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_taux_de_service_inhabituel_est_signale_sur_le_champ_du_taux`

- **Ligne** : 826
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Service`, `Client` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `Livewire::test(CreateFacture::class)` ; `->fillForm([ 'client_id' => Client::factory()->create()->id, 'lignes' => [['service_id' => $service->id, 'description' => 'Pose écran', 'quantite' =>…` ; `->call('create')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $formulaire ->assertSee($aide)
3. ->assertFormFieldExists("lignes.{$ligneSaisie}.taux_tva", fn (TextInput $taux): bool => $taux->getHelperText() === $aide)
4. ->assertHasNoFormErrors()
5. $this->assertSame(['19.60', '10.00', '1.96', '11.96'], [$ligne->taux_tva, $ligne->montant_ht, $ligne->montant_tva, $ligne->montant_ttc])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_totaux_du_bas_se_ventilent_par_taux`

- **Ligne** : 859
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client`, `Produit` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `Livewire::test(CreateFacture::class)` ; `->fillForm(['client_id' => $client->id, 'lignes' => [$ligneDuTshirt]])` ; `->fillForm(['client_id' => $client->id, 'lignes' => [$ligneDuTshirt, $ligneDuLivre]])` ; `->call('create')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertSee('Total HT 41,67 € · TVA 8,33 € · Total TTC 50,00 €')
3. ->assertDontSee('À 20 %')
4. ->assertSee('À 20 % : 41,67 € HT + 8,33 € de TVA = 50,00 € TTC')
5. ->assertSee('À 5,5 % : 9,48 € HT + 0,52 € de TVA = 10,00 € TTC')
6. ->assertSee('Total HT 51,15 € · TVA 8,85 € · Total TTC 60,00 €')
7. ->assertHasNoFormErrors()
8. $this->assertSame(['51.15', '8.85', '60.00'], [$facture->total_ht, $facture->total_tva, $facture->total_ttc])
9. $this->assertEqualsCanonicalizing([['taux_tva' => '20.00', 'montant_ht' => '41.67', 'montant_tva' => '8.33', 'montant_ttc' => '50.00'], ['taux_tva' => '5.50', 'montant_ht' => '9.48', 'montant_tva' => '0.52', 'montant_ttc' => '10.00'],], $facture->ventilation_tva)
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_facture_du_magasin_totalise_85_ht_et_le_montre_ligne_par_ligne`

- **Ligne** : 899
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client`, `Produit` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client, [ ['produit_id' => $ecran->id, 'quantite' => 2], ['produit_id' => $cable->id, 'quantite' => 1], ['produit_id' => $c…` ; `Livewire::test(ViewFacture::class, ['record' => $facture->getRouteKey()])` ; `app(FacturePdfGenerator::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (17) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(['85.00', '15.00', '100.00'], [$facture->total_ht, $facture->total_tva, $facture->total_ttc])
3. $this->assertSame([['taux_tva' => '20.00', 'montant_ht' => '75.00', 'montant_tva' => '15.00', 'montant_ttc' => '90.00'], ['taux_tva' => '0.00', 'montant_ht' => '10.00', 'montant_tva' => '0.00', 'montant_ttc' => '10.00'],], $facture->ventilation_tva)
4. ->assertSuccessful()
5. ->assertSee('66,67')
6. ->assertSee('13,33')
7. ->assertSee('85,00')
8. ->assertSee('15,00')
9. ->assertSee('TVA par taux')
10. ->assertSee('75,00')
11. ->assertDontSee('84,99')
12. $this->assertStringContainsString('<td class="montant total-de-la-ligne">80,00 €</td>', $pdf)
13. $this->assertStringContainsString('75,00', $pdf)
14. $this->assertStringContainsString('85,00', $pdf)
15. $this->assertStringNotContainsString('84,99', $pdf)
16. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
17. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_meme_facture_a_un_professionnel_totalise_85_ht_et_explique_son_calcul`

- **Ligne** : 948
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit`, `Client (professionnel)` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->professionnel()->create(), [ ['produit_id' => $ecran->id, 'quantite' => 2], ['produit_id' => $cable->id, …` ; `Livewire::test(ViewFacture::class, ['record' => $facture->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([['66.67', '13.33', '80.00'], ['10.00', '0.00', '10.00'], ['8.33', '1.67', '10.00']], $facture->lignes->map(fn (LigneFacture $ligne): array => [$ligne->montant_ht, $ligne->montant_tva, $ligne->montant_ttc])->all())
3. $this->assertSame(['85.00', '15.00', '100.00'], [$facture->total_ht, $facture->total_tva, $facture->total_ttc])
4. ->assertSee('66,67')
5. ->assertSee('13,33')
6. ->assertSee('85,00')
7. ->assertSee('Montants calculés depuis les prix TTC : pour chaque ligne, la TVA est le TTC × taux ÷ (1 + taux), arrondie une fois au centime, et le HT est le TTC moins cette TVA ; un centime peut être ajusté sur une ligne pour que la TVA de chaque taux soit celle de son TTC total, calculée de même.')
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fiche_d_une_facture_a_un_professionnel_montre_le_pu_ht_d_un_article`

- **Ligne** : 984
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `factureDeVisEtDEcran()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ViewFacture::class, ['record' => $facture->getRouteKey()])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureResourceTest::factureDeVisEtDEcran() → TestCase::ouvrirUneSociete()
2. ->assertSeeInOrder(['0,83 €', '1,00 €', '833,33', '100,00 €', '120,00 €', '100,00'])
3. ->assertDontSee('0,833333')
4. ->assertSee('Le PU HT affiché est celui d\'un article : prix TTC moins sa TVA arrondie au centime (9,99 € TTC à 20 % : 8,32 € HT). La quantité × ce prix peut différer de quelques centimes du total HT de la ligne, calculé sur toute la quantité.')
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fiche_d_une_facture_montre_le_pu_ht_d_un_savon_a_9_99_euros_8_32_euros`

- **Ligne** : 1002
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit`, `Client (professionnel)` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($this->responsableDeTest($magasin))`.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->professionnel()->create(), [['produit_id' => $savon->id, 'quantite' => 3]])` ; `Livewire::test(ViewFacture::class, ['record' => $facture->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertSeeInOrder(['Savon', '8,32 €', '9,99 €', '24,97'])
3. ->assertDontSee('8,325')
4. ->assertDontSee('8,33 €')
5. $this->assertSame(['8.325000', '24.97'], [$facture->lignes()->sole()->prix_unitaire_ht, $facture->lignes()->sole()->montant_ht])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fiche_d_un_ticket_montre_le_pu_ht_d_un_article_et_explique_son_ecart`

- **Ligne** : 1028
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `factureDeVisEtDEcran()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ViewFacture::class, ['record' => $ticket->getRouteKey()])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureResourceTest::factureDeVisEtDEcran() → TestCase::ouvrirUneSociete()
2. ->assertSeeInOrder(['0,83 €', '1,00 €', '833,33', '100,00 €', '120,00 €', '100,00'])
3. ->assertDontSee('0,833333')
4. ->assertSee('Montants calculés depuis les prix TTC : pour chaque ligne, la TVA est le TTC × taux ÷ (1 + taux), arrondie une fois au centime, et le HT est le TTC moins cette TVA ; un centime peut être ajusté sur une ligne pour que la TVA de chaque taux soit celle de son TTC total, calculée de même.')
5. ->assertSee('Le PU HT affiché est celui d\'un article : prix TTC moins sa TVA arrondie au centime (9,99 € TTC à 20 % : 8,32 € HT). La quantité × ce prix peut différer de quelques centimes du total HT de la ligne, calculé sur toute la quantité.')
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_champ_du_pu_ht_d_une_facture_a_un_professionnel_montre_celui_d_un_article_et_la_ligne_garde_le_millionieme`

- **Ligne** : 1067
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(EditFacture::class, ['record' => $facture->getRouteKey()])` ; `->call('save')` ; `Livewire::test(ViewFacture::class, ['record' => $facture->getRouteKey()])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureResourceTest::brouillonDeQuatreEcrans() → TestCase::ouvrirUneSociete()
2. $formulaire ->assertFormFieldIsDisabled("lignes.{$cle}.prix_unitaire_ht")
3. ->assertSet("data.lignes.{$cle}.prix_unitaire_ht", '54.17')
4. ->assertFormFieldIsEnabled("lignes.{$cle}.prix_unitaire_ttc")
5. ->assertSet("data.lignes.{$cle}.prix_unitaire_ttc", '65.00')
6. ->assertHasNoFormErrors()
7. ->assertSeeInOrder(['54,17 €', '65,00 €', '216,67'])
8. ->assertDontSee('54,166667')
9. $this->assertSame(['54.166667', '216.67', '260.00'], [$facture->lignes()->sole()->prix_unitaire_ht, $facture->fresh()->total_ht, $facture->fresh()->total_ttc])
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_champ_du_pu_ht_d_un_ticket_montre_le_centime_et_la_ligne_garde_le_millionieme`

- **Ligne** : 1094
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(EditFacture::class, ['record' => $ticket->getRouteKey()])` ; `->call('save')` ; `Livewire::test(ViewFacture::class, ['record' => $ticket->getRouteKey()])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureResourceTest::brouillonDeQuatreEcrans() → TestCase::ouvrirUneSociete()
2. $formulaire ->assertSet("data.lignes.{$cle}.prix_unitaire_ht", '54.17')
3. ->assertSet("data.lignes.{$cle}.prix_unitaire_ttc", '65.00')
4. ->assertHasNoFormErrors()
5. ->assertSeeInOrder(['54,17 €', '65,00 €', '216,67'])
6. ->assertDontSee('54,166667')
7. $this->assertSame(['54.166667', '216.67', '260.00'], [$ticket->lignes()->sole()->prix_unitaire_ht, $ticket->fresh()->total_ht, $ticket->fresh()->total_ttc])
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_champ_du_pu_ht_est_celui_d_un_article_quels_que_soient_le_client_et_la_nature_de_la_vente`

- **Ligne** : 1120
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client`, `Client (professionnel)`, `Produit` ; aides : `magasinQuiVendHorsDeFrance()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(CreateFacture::class)` ; `->fillForm(['client_id' => $particulier->id])` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $savon->id, 'quantite' => 1], ['produit_id' => $ecran->id, 'quantite' => 1]])` ; `->set('data.client_id', $professionnel->id)` ; `->set('data.client_id', $particulier->id)` ; `->set('data.nature_operation', NatureOperation::ExportHorsUe->value)` ; `->set('data.nature_operation', NatureOperation::VenteEnFrance->value)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureResourceTest::magasinQuiVendHorsDeFrance() → TestCase::ouvrirUneSociete()
2. $this->assertSame(['8.32', '54.17'], $puHt())
3. $this->assertSame(['8.32', '54.17'], $puHt())
4. $this->assertSame(['8.32', '54.17'], $puHt())
5. $this->assertSame(['8.32', '54.17'], $puHt())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_quantites_et_taux_saffichent_sans_zeros_inutiles_partout`

- **Ligne** : 1163
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client`, `Produit` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client, [ ['produit_id' => $ecran->id, 'quantite' => 2], ['produit_id' => $cable->id, 'quantite' => 1], ])` ; `Livewire::test(ViewFacture::class, ['record' => $facture->getRouteKey()])` ; `app(FacturePdfGenerator::class)` ; `Livewire::test(EditFacture::class, ['record' => $facture->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (18) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(2, $facture->lignes->firstOrFail()->quantite)
3. ->assertSuccessful()
4. ->assertSee('20 %')
5. ->assertSee('0 %')
6. ->assertDontSee('2.000')
7. ->assertDontSee('1.000')
8. ->assertDontSee('20.00 %')
9. ->assertDontSee('0.00 %')
10. $this->assertStringContainsString('<td class="montant">2</td>', $pdf)
11. $this->assertStringContainsString('<td class="montant">20 %</td>', $pdf)
12. $this->assertStringContainsString('<td class="montant">0 %</td>', $pdf)
13. $this->assertStringNotContainsString('2.000', $pdf)
14. $component ->assertSet("data.lignes.{$cle}.quantite", 2)
15. ->assertSet("data.lignes.{$cle}.taux_tva", '20')
16. ->assertSet("data.lignes.{$cle}.remise_pourcentage", '0')
17. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
18. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_quantite_non_entiere_est_refusee_par_le_formulaire`

- **Ligne** : 1204
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client`, `Produit` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `Livewire::test(CreateFacture::class)` ; `->fillForm(['client_id' => $client->id])` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $produit->id, 'quantite' => 1]])` ; `->set("data.lignes.{$cle}.quantite", '1.5')` ; `->call('create')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors(["lignes.{$cle}.quantite" => 'integer'])
3. $this->assertSame(0, Facture::query()->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_pu_ttc_saisi_est_garde_tel_quel`

- **Ligne** : 1233
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client`, `Produit` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `Livewire::test(CreateFacture::class)` ; `->fillForm(['client_id' => $client->id])` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $produit->id, 'quantite' => 1]])` ; `->set("data.lignes.{$cle}.quantite", '3')` ; `->set("data.lignes.{$cle}.prix_unitaire_ttc", '10.05')` ; `->call('create')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertSet("data.lignes.{$cle}.prix_unitaire_ht", '8.37')
3. ->assertSee('30,15 €')
4. ->assertHasNoFormErrors()
5. $this->assertSame(['25.12', '5.03', '30.15'], [$facture->total_ht, $facture->total_tva, $facture->total_ttc])
6. $this->assertSame(['10.05', '8.375000'], [$facture->lignes()->sole()->prix_unitaire_ttc, $facture->lignes()->sole()->prix_unitaire_ht])
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_produit_vise_a_un_prix_ttc_rond_totalise_exactement_a_quantite_2`

- **Ligne** : 1269
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client`, `Produit` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `Livewire::test(CreateFacture::class)` ; `->fillForm([ 'client_id' => $client->id, 'lignes' => [ ['produit_id' => $produit->id, 'description' => $produit->nom, 'quantite' => 2, 'prix_unitaire…` ; `->call('create')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. $this->assertSame('80.00', $ligne->montant_ttc)
4. $this->assertSame('80.00', $facture->total_ttc)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_client_archive_n_est_plus_propose_pour_une_nouvelle_facture`

- **Ligne** : 1300
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `Livewire::test(CreateFacture::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertFormFieldExists('client_id', fn (Select $champ): bool => array_key_exists($proposable->id, $champ->getOptions()) && ! array_key_exists($archive->id, $champ->getOptions()))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_client_archive_d_un_brouillon_reste_affiche_a_sa_modification`

- **Ligne** : 1319
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client`, `Produit` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client, [['produit_id' => $produit->id, 'quantite' => 1]])` ; `Livewire::test(EditFacture::class, ['record' => $facture->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertFormFieldExists('client_id', fn (Select $champ): bool => $champ->getOptionLabel() === 'Client archivé')
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_credit_du_client_archive_d_un_brouillon_reste_annonce_a_sa_modification`

- **Ligne** : 1339
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client`, `Produit` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `app(EmettreAvoirAction::class)` ; `->handle(self::auteur(), app(CreerAvoirAction::class)->handle(self::auteur(), $client, [ ['ligne_facture_id' => $ticket->lignes->firstOrFail()->id, '…` ; `app(CreerAvoirAction::class)` ; `->handle(self::auteur(), $client, [ ['ligne_facture_id' => $ticket->lignes->firstOrFail()->id, 'quantite' => 1], ])` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client, [['produit_id' => $produit->id, 'quantite' => 1]])` ; `Livewire::test(EditFacture::class, ['record' => $brouillon->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertSee('Crédit disponible pour ce client : 12,00 € (sera appliqué automatiquement).')
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_echeance_s_annonce_fixee_a_l_emission_avec_le_delai_du_client`

- **Ligne** : 1363
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `Livewire::test(CreateFacture::class)` ; `->fillForm(['client_id' => $client->id])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertSee('Fixée à l&#039;émission : date d&#039;émission + 30 jours', escape: false)
3. ->assertSee('Fixée à l&#039;émission : date d&#039;émission + 45 jours', escape: false)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_brouillon_cree_depuis_le_panneau_prend_son_echeance_a_son_emission`

- **Ligne** : 1382
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client`, `Produit` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-01 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `Livewire::test(CreateFacture::class)` ; `->fillForm(['client_id' => $client->id])` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $produit->id, 'quantite' => 1]])` ; `->call('create')` ; `Livewire::test(ListFactures::class)` ; `->callTableAction('emettre', $brouillon)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. $this->assertNull($brouillon->date_echeance)
4. $this->assertSame('2026-11-08', $brouillon->fresh()->date_echeance)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_creer_et_emettre_une_facture_depuis_le_panneau`

- **Ligne** : 1405
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client`, `Produit` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `Livewire::test(CreateFacture::class)` ; `->fillForm(['client_id' => $client->id])` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $produit->id, 'quantite' => 2]])` ; `->call('create')` ; `Livewire::test(ListFactures::class)` ; `->callTableAction('emettre', $facture)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. $this->assertSame(StatutFacture::Brouillon, $facture->statut)
4. $this->assertSame($responsable->id, $facture->cree_par)
5. $this->assertSame(StatutFacture::Emise, $facture->statut)
6. $this->assertNotNull($facture->numero)
7. $this->assertSame(8, $produit->fresh()->stock_quantite)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_cle_de_signature_l_emission_est_refusee_avec_un_message`

- **Ligne** : 1439
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit`, `Client` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [['produit_id' => $produit->id, 'quantite' => 1]])` ; `Livewire::test(ListFactures::class)` ; `->callTableAction('emettre', $facture)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertNotified('Caisse sécurisée non configurée : la clé privée de signature (CAISSE_SECURISEE_CLE_PRIVEE) est absente.')
3. Exceptions::assertReported(ModuleFiscalNonConfigureException::class)
4. $this->assertSame([StatutFacture::Brouillon, null], [$facture->fresh()->statut, $facture->fresh()->numero])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_facture_emise_ne_s_annule_pas_depuis_le_panneau_elle_se_corrige_par_un_avoir`

- **Ligne** : 1464
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client`, `Produit` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `Livewire::test(CreateFacture::class)` ; `->fillForm(['client_id' => $client->id])` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $produit->id, 'quantite' => 3]])` ; `->call('create')` ; `Livewire::test(ListFactures::class)` ; `->callTableAction('emettre', $facture)` ; `->callTableAction('avoir', $facture->fresh(), data: ['motif' => 'Erreur de saisie'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(7, $produit->fresh()->stock_quantite)
3. ->assertTableActionDoesNotExist('annuler')
4. ->assertTableActionVisible('avoir', $facture->fresh())
5. $this->assertSame([StatutFacture::Payee, $numero], [$facture->statut, $facture->numero])
6. $this->assertSame(10, $produit->fresh()->stock_quantite)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_telecharger_le_pdf_dune_facture_emise`

- **Ligne** : 1494
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client`, `Produit` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `Livewire::test(CreateFacture::class)` ; `->fillForm(['client_id' => $client->id])` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $produit->id, 'quantite' => 1]])` ; `->call('create')` ; `Livewire::test(ListFactures::class)` ; `->callTableAction('emettre', $facture)` ; `->callTableAction('telecharger_pdf', $facture->fresh())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertFileDownloaded("ticket-{$facture->fresh()->numero}.pdf")
3. $this->assertStringStartsWith('%PDF', base64_decode($telechargement->effects['download']['content']))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_brouillon_est_supprimable_mais_plus_une_fois_emis`

- **Ligne** : 1517
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client`, `Produit` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `Livewire::test(CreateFacture::class)` ; `->fillForm(['client_id' => $client->id])` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $produit->id, 'quantite' => 1]])` ; `->call('create')` ; `Livewire::test(ListFactures::class)` ; `->callTableAction('delete', $facture)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertTableActionVisible('delete', $facture)
3. $this->assertModelMissing($facture)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_cle_de_signature_la_suppression_d_un_brouillon_est_refusee_avec_un_message`

- **Ligne** : 1543
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client`, `Produit` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [['produit_id' => Produit::factory()->create()->id, 'quantite' => 1]])` ; `Livewire::test(ListFactures::class)` ; `->callTableAction('delete', $brouillon)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertNotified('Caisse sécurisée non configurée : la clé privée de signature (CAISSE_SECURISEE_CLE_PRIVEE) est absente.')
3. $this->assertModelExists($brouillon)
4. Exceptions::assertReported(ModuleFiscalNonConfigureException::class)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_cle_de_signature_la_suppression_groupee_garde_le_brouillon_et_le_signale`

- **Ligne** : 1562
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client`, `Produit` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [['produit_id' => Produit::factory()->create()->id, 'quantite' => 1]])` ; `Livewire::test(ListFactures::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertNotified('1 ligne cochée n\'a pas été supprimée')
3. $this->assertModelExists($brouillon)
4. Exceptions::assertReported(ModuleFiscalNonConfigureException::class)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_brouillon_coche_supprime_entre_temps_est_signale_sans_s_inscrire_deux_fois`

- **Ligne** : 1588
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client`, `Produit` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [['produit_id' => Produit::factory()->create()->id, 'quantite' => 1]])` ; `Livewire::test(ListFactures::class)` ; `app(SupprimerFactureAction::class)` ; `->handle($responsable, Facture::query()->findOrFail($brouillon->getKey()))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertNotified('1 ligne cochée n\'a pas été supprimée')
3. ->assertDispatched(FactureResource::LIGNES_GARDEES, composant: $ecran->id(), cles: [])
4. ->assertNotDispatched('deselectAllTableRecords')
5. $this->assertTrue($supprimeEntreTemps)
6. $this->assertModelMissing($brouillon)
7. $this->assertSame(1, EnregistrementFiscal::query()->where('chaine', ChaineFiscale::Evenement->value)->where('type', '320')->count())
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_suppression_groupee_en_partie_refusee_ne_garde_cochee_que_la_ligne_refusee`

- **Ligne** : 1621
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client`, `Produit` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle($responsable, $client, [['produit_id' => $produit->id, 'quantite' => 1]])` ; `app(EmettreFactureAction::class)` ; `->handle($responsable, app(CreerFactureAction::class)->handle($responsable, $client, [['produit_id' => $produit->id, 'quantite' => 1]]))` ; `Livewire::test(ListFactures::class)` ; `$this->get(FactureResource::getUrl('index', tenant: $magasin))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertNotified('1 ligne cochée n\'a pas été supprimée')
3. ->assertDispatched(FactureResource::LIGNES_GARDEES, composant: $ecran->id(), cles: [(string) $emise->getKey()])
4. ->assertNotDispatched('deselectAllTableRecords')
5. $this->assertModelMissing($brouillon)
6. $this->assertModelExists($emise)
7. ->assertOk()
8. ->assertSee('x-on:lignes-cochees-gardees.window="if ($event.detail.composant === livewireId) { selectedRecords = $event.detail.cles }"', false)
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_modifier_un_brouillon_depuis_le_panneau_remplace_les_lignes_et_recalcule_les_totaux`

- **Ligne** : 1650
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client`, `Produit` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `Livewire::test(CreateFacture::class)` ; `->fillForm(['client_id' => $client->id])` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $produit->id, 'quantite' => 1]])` ; `->call('create')` ; `Livewire::test(EditFacture::class, ['record' => $facture->getRouteKey()])` ; `->fillForm(['client_id' => $autreClient->id])` ; `->set('data.lignes', [])` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $produit->id, 'quantite' => 3]])` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. ->assertRedirect(FactureResource::getUrl('index'))
4. $this->assertSame($autreClient->id, $facture->client_id)
5. $this->assertSame(1, $facture->lignes()->count())
6. $this->assertSame('150.00', $facture->total_ht)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_reenregistrer_un_brouillon_sans_modification_garde_exactement_son_total`

- **Ligne** : 1690
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client`, `Produit` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client, [ ['produit_id' => $produit->id, 'quantite' => 2], ])` ; `Livewire::test(EditFacture::class, ['record' => $facture->getRouteKey()])` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame('80.00', $facture->total_ttc)
3. $component ->assertSet("data.lignes.{$cle}.prix_unitaire_ttc", '40.00')
4. ->assertSet("data.lignes.{$cle}.prix_unitaire_ht", '33.33')
5. ->assertHasNoFormErrors()
6. $this->assertSame('80.00', $facture->fresh()->total_ttc)
7. $this->assertSame('33.333333', $facture->lignes()->sole()->prix_unitaire_ht)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_laction_modifier_disparait_des_quune_facture_est_emise`

- **Ligne** : 1718
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client`, `Produit` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `Livewire::test(CreateFacture::class)` ; `->fillForm(['client_id' => $client->id])` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $produit->id, 'quantite' => 1]])` ; `->call('create')` ; `Livewire::test(ListFactures::class)` ; `->callTableAction('emettre', $facture)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertTableActionVisible('edit', $facture)
3. ->assertTableActionHidden('edit', $facture->fresh())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_suppression_en_masse_ignore_les_factures_deja_emises`

- **Ligne** : 1739
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client`, `Produit` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `Livewire::test(CreateFacture::class)` ; `->fillForm(['client_id' => $client->id])` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $produit->id, 'quantite' => 1]])` ; `->call('create')` ; `Livewire::test(ListFactures::class)` ; `->callTableAction('emettre', $factureEmise)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertModelMissing($factureBrouillon)
3. $this->assertModelExists($factureEmise)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_page_de_detail_affiche_leg_reporting_pour_un_client_particulier`

- **Ligne** : 1765
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `$this->emettreFactureDepuisLePanneau($client)` ; `Livewire::test(ViewFacture::class, ['record' => $facture->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertSuccessful()
3. ->assertSee($facture->numero)
4. ->assertSee('e-reporting agrégé')
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_page_de_detail_affiche_le_statut_pdp_pour_un_client_professionnel`

- **Ligne** : 1781
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `MandatPdp`, `Client (professionnel)` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($this->responsableDeTest($magasin))`.
- **Geste** : `$this->emettreFactureDepuisLePanneau($client)` ; `Livewire::test(ViewFacture::class, ['record' => $facture->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertSuccessful()
3. ->assertSee('Acceptée par le PDP')
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fiche_d_une_facture_non_transmise_explique_l_incident_et_propose_de_la_relancer`

- **Ligne** : 1803
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `MandatPdp`, `Client (professionnel)` ; aides : `ouvrirUneSociete()`, `responsableDeTest()`, `administrateur()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)` ; `$this->actingAs($permis)`.
- **Geste** : `$this->emettreFactureDepuisLePanneau(Client::factory()->professionnel()->create())` ; `Livewire::test(ViewFacture::class, ['record' => $facture->getRouteKey()])` ; `->callAction('relancerLaTransmission')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertSee('Non transmise : incident technique')
3. ->assertSee("c'est un incident technique, pas un refus de la facture")
4. ->assertActionHidden('relancerLaTransmission')
5. ->assertActionVisible('relancerLaTransmission')
6. ->assertNotified('La transmission est relancée.')
7. Queue::assertPushed(SubmitFactureToPdpJob::class, fn (SubmitFactureToPdpJob $job): bool => $job->factureId === $facture->id && $job->magasinId === $magasin->id)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_enregistrer_un_brouillon_garde_le_service_de_ses_lignes_de_service`

- **Ligne** : 1842
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Service`, `Client` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [ ['service_id' => $service->id, 'prix_unitaire_ttc' => 15, 'taux_tva' => 20, 'quantite' => 1],…` ; `Livewire::test(EditFacture::class, ['record' => $facture->getRouteKey()])` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. $this->assertSame($service->id, $ligne->service_id)
4. $this->assertSame('15.00', $ligne->montant_ttc)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_encaisser_preselectionne_le_mode_de_paiement_prefere_du_client`

- **Ligne** : 1867
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `$this->emettreFactureDepuisLePanneau(Client::factory()->create(['mode_paiement_prefere' => ModePaiement::CarteBancaire]))` ; `Livewire::test(ListFactures::class)` ; `->mountTableAction('encaisser', $facture)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $liste->assertTableActionDataSet(["parts.{$part}.mode" => ModePaiement::CarteBancaire->value, "parts.{$part}.montant" => '60.00'])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_liste_montre_le_client_fige_et_la_recherche_trouve_aussi_la_fiche_actuelle`

- **Ligne** : 1899
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client`, `Produit` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `$this->emettreFactureDepuisLePanneau($client)` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client->fresh(), [['produit_id' => $produit->id, 'quantite' => 1]])` ; `->handle(self::auteur(), Client::factory()->create(['nom' => 'Paul Tiers']), [['produit_id' => $produit->id, 'quantite' => 1]])` ; `Livewire::test(ListFactures::class)` ; `->searchTable('Jean Ancien')` ; `->searchTable('Marc Nouveau')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $liste->assertTableColumnStateSet('client_nom', 'Jean Ancien', $emise)
3. ->assertTableColumnStateSet('client_nom', 'Marc Nouveau', $brouillon)
4. ->assertCanSeeTableRecords([$emise])
5. ->assertCanNotSeeTableRecords([$brouillon, $autre])
6. ->assertCanSeeTableRecords([$emise, $brouillon])
7. ->assertCanNotSeeTableRecords([$autre])
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_document_numerote_en_base_sans_copie_du_client_n_empeche_pas_l_affichage`

- **Ligne** : 1930
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit`, `Client` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->create(['nom' => 'Jean Ancien']), [['produit_id' => $produit->id, 'quantite' => 1]])` ; `$this->emettreFactureDepuisLePanneau(Client::factory()->create(['nom' => 'Paul Tiers']))` ; `DB::table('factures')` ; `Livewire::test(ListFactures::class)` ; `Livewire::test(ViewFacture::class, ['record' => $numerote->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertCanSeeTableRecords([$numerote, $intacte])
3. ->assertTableColumnStateSet('client_nom', null, $numerote)
4. ->assertTableColumnStateSet('client_nom', 'Paul Tiers', $intacte)
5. ->assertSee('TK-MABOUT-2026-000009')
6. ->assertDontSee('Jean Ancien')
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_liste_ne_montre_que_les_factures_du_vendeur_sans_vue_totale`

- **Ligne** : 1952
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client`, `Produit` ; aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($vendeurA)` ; `$this->actingAs($vendeurB)`.
- **Geste** : `Livewire::test(CreateFacture::class)` ; `->fillForm(['client_id' => $client->id])` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $produit->id, 'quantite' => 1]])` ; `->call('create')` ; `Livewire::test(ListFactures::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertCanSeeTableRecords(Facture::where('cree_par', $vendeurB->id)->get())
3. ->assertCanNotSeeTableRecords(Facture::where('cree_par', $vendeurA->id)->get())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_creer_un_nouveau_client_a_la_volee_depuis_le_formulaire_facture`

- **Ligne** : 1976
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `Livewire::test(CreateFacture::class)` ; `->callFormComponentAction('client_id', 'createOption', data: [ 'nom' => 'Client Créé En Direct', 'type_client' => 'professionnel', 'siren' => '123456…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasNoFormComponentActionErrors()
3. $this->assertDatabaseHas('clients', ['nom' => 'Client Créé En Direct', 'type_client' => 'professionnel', 'siren' => '123456789'])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_creation_rapide_refuse_un_professionnel_etabli_en_france_sans_siren`

- **Ligne** : 1998
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `Livewire::test(CreateFacture::class)` ; `->callFormComponentAction('client_id', 'createOption', data: [ 'nom' => 'Client Créé En Direct', 'type_client' => 'professionnel', ])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasFormComponentActionErrors(['siren' => 'Le SIREN (ou le SIRET) est obligatoire pour un client professionnel établi en France.'])
3. $this->assertDatabaseMissing('clients', ['nom' => 'Client Créé En Direct'])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_avoir_sur_plusieurs_factures_ne_montre_que_ce_qui_credite_cette_facture`

- **Ligne** : 2020
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client`, `Produit` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), app(CreerFactureAction::class)->handle(self::auteur(), $client, [['produit_id' => $coque->id, 'quantite' => 1]]))` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client, [['produit_id' => $coque->id, 'quantite' => 1]])` ; `->handle(self::auteur(), app(CreerFactureAction::class)->handle(self::auteur(), $client, [['produit_id' => $casque->id, 'quantite' => 1]]))` ; `->handle(self::auteur(), $client, [['produit_id' => $casque->id, 'quantite' => 1]])` ; `app(EmettreAvoirAction::class)` ; `->handle(self::auteur(), app(CreerAvoirAction::class)->handle(self::auteur(), $client, [ ['ligne_facture_id' => $premiere->lignes->firstOrFail()->id,…` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame('100.00', $avoir->total_ttc)
3. ->assertSuccessful()
4. ->assertSee('Crédité sur cette facture (TTC)')
5. ->assertSee('Coque bleue')
6. ->assertDontSee('Casque sans fil')
7. ->assertDontSee('100,00')
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_taux_de_tva_hors_bornes_ne_fait_rien_planter_et_est_refuse`

- **Ligne** : 2051
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Service`, `Client` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `Livewire::test(CreateFacture::class)` ; `->fillForm([ 'client_id' => Client::factory()->create()->id, 'lignes' => [['service_id' => $service->id, 'description' => 'Réparation', 'quantite' =>…` ; `->set("data.lignes.{$cle}.prix_unitaire_ttc", '12')` ; `->set("data.lignes.{$cle}.taux_tva", '-100')` ; `->set("data.lignes.{$cle}.prix_unitaire_ttc", '15')` ; `->set("data.lignes.{$cle}.remise_pourcentage", '150')` ; `->call('create')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertSuccessful()
3. ->assertHasFormErrors(["lignes.{$cle}.taux_tva" => 'min', "lignes.{$cle}.remise_pourcentage" => 'max',])
4. $this->assertSame(0, Facture::query()->count())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_colonne_de_la_remise_montre_la_remise_ou_un_tiret`

- **Ligne** : 2086
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client`, `Produit` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client, [['produit_id' => $produit->id, 'quantite' => 2, 'remise_pourcentage' => 12.5]])` ; `->handle(self::auteur(), $client, [['produit_id' => $produit->id, 'quantite' => 2]])` ; `app(FacturePdfGenerator::class)` ; `Livewire::test(ViewFacture::class, ['record' => $avecRemise->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertStringContainsString('<th class="montant">Rem.</th>', $pdf)
3. $this->assertStringContainsString('<td class="montant">12,5 %</td>', $pdf)
4. $this->assertStringContainsString('<th class="montant">Rem.</th>', $rendre($sansRemise))
5. $this->assertStringContainsString('<td class="montant">—</td>', $rendre($sansRemise))
6. $this->assertStringNotContainsString('<td class="montant">—</td>', $pdf)
7. ->assertSee('12,5 %')
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_client_d_un_autre_magasin_est_refuse_a_la_modification_d_un_brouillon`

- **Ligne** : 2115
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client`, `Produit` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client, [['produit_id' => $produit->id, 'quantite' => 1]])` ; `Livewire::test(EditFacture::class, ['record' => $facture->getRouteKey()])` ; `->fillForm(['client_id' => $clientDUnAutreMagasin->id])` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. ->assertHasFormErrors(['client_id' => 'exists'])
4. $this->assertSame($client->id, $facture->fresh()->client_id)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_client_comptoir_est_refuse_par_une_facture_ou_un_devis_forge`

- **Ligne** : 2142
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(CreateFacture::class)` ; `->fillForm(['client_id' => $comptoir->id])` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $produit->id, 'quantite' => 1]])` ; `->call('create')` ; `Livewire::test(CreateDevis::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors(['client_id' => 'exists'])
3. ->assertHasFormErrors(['client_id' => 'exists'])
4. $this->assertSame([0, 0], [Facture::query()->count(), Devis::query()->count()])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_client_archive_ne_peut_pas_etre_choisi_pour_un_brouillon`

- **Ligne** : 2163
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client`, `Produit` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client, [['produit_id' => $produit->id, 'quantite' => 1]])` ; `Livewire::test(EditFacture::class, ['record' => $facture->getRouteKey()])` ; `->fillForm(['client_id' => $clientArchive->id])` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors(['client_id' => 'exists'])
3. $this->assertSame($client->id, $facture->fresh()->client_id)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_client_archive_deja_rattache_reste_celui_du_brouillon_modifie`

- **Ligne** : 2187
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client`, `Produit` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client, [['produit_id' => $produit->id, 'quantite' => 1]])` ; `Livewire::test(EditFacture::class, ['record' => $facture->getRouteKey()])` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $produit->id, 'quantite' => 2]])` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. $this->assertSame($client->id, $facture->client_id)
4. $this->assertSame('120.00', $facture->total_ttc)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_client_archive_est_refuse_a_la_creation_d_une_facture`

- **Ligne** : 2212
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (trashed)`, `Produit` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `Livewire::test(CreateFacture::class)` ; `->fillForm(['client_id' => $archive->id])` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $produit->id, 'quantite' => 1]])` ; `->call('create')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors(['client_id' => 'exists'])
3. $this->assertSame(0, Facture::query()->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_emettre_une_livraison_intracommunautaire_verifie_d_abord_le_numero_sur_vies`

- **Ligne** : 2263
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (etranger)` ; aides : `magasinQuiVendHorsDeFrance()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListFactures::class)` ; `->callTableAction('emettre', $brouillon)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureResourceTest::magasinQuiVendHorsDeFrance() → TestCase::ouvrirUneSociete()
2. $this->assertSame([StatutFacture::Emise, ConsultationVies::query()->sole()->id], [$facture->statut, $facture->consultation_vies_id])
3. $this->assertSame(['250.00', '0.00', '250.00'], [$facture->total_ht, $facture->total_tva, $facture->total_ttc])
4. Http::assertSentCount(1)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_verification_vies_valide_du_jour_evite_une_nouvelle_consultation`

- **Ligne** : 2278
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (etranger)` ; aides : `magasinQuiVendHorsDeFrance()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListFactures::class)` ; `->callTableAction('emettre', $brouillon)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureResourceTest::magasinQuiVendHorsDeFrance() → TestCase::ouvrirUneSociete()
2. $this->assertSame([StatutFacture::Emise, $consultation->id], [$brouillon->fresh()->statut, $brouillon->fresh()->consultation_vies_id])
3. Http::assertNothingSent()
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_vies_indisponible_laisse_la_livraison_intracommunautaire_en_brouillon_et_le_dit`

- **Ligne** : 2292
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (etranger)` ; aides : `magasinQuiVendHorsDeFrance()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListFactures::class)` ; `->callTableAction('emettre', $brouillon)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureResourceTest::magasinQuiVendHorsDeFrance() → TestCase::ouvrirUneSociete()
2. ->assertNotified('Le service européen VIES ne répond pas pour ce pays : réessayez dans quelques minutes. Sans n° de TVA vérifié, la vente reste à la TVA française.')
3. $this->assertSame([StatutFacture::Brouillon, null], [$brouillon->fresh()->statut, $brouillon->fresh()->numero])
4. $this->assertSame(0, ConsultationVies::query()->count())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_numero_inconnu_de_vies_refuse_la_livraison_intracommunautaire`

- **Ligne** : 2307
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (etranger)` ; aides : `magasinQuiVendHorsDeFrance()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListFactures::class)` ; `->callTableAction('emettre', $brouillon)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureResourceTest::magasinQuiVendHorsDeFrance() → TestCase::ouvrirUneSociete()
2. ->assertNotified('Impossible d\'émettre en « Livraison intracommunautaire à un professionnel » : le n° de TVA DE999999999 n\'a pas été trouvé valide sur VIES le 09/10/2026. Choisissez « Vente en France » (TVA française) si ces conditions ne sont pas remplies.')
3. $this->assertSame(StatutFacture::Brouillon, $brouillon->fresh()->statut)
4. $this->assertFalse(ConsultationVies::query()->sole()->valide)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_creer_un_export_depuis_le_panneau_enregistre_sa_nature_et_sa_livraison`

- **Ligne** : 2327
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client`, `Produit` ; aides : `magasinQuiVendHorsDeFrance()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(CreateFacture::class)` ; `->fillForm([ 'client_id' => $client->id, 'nature_operation' => NatureOperation::ExportHorsUe->value, 'livraison_adresse' => '1 Main Street', 'livrais…` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $produit->id, 'quantite' => 1000]])` ; `->call('create')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureResourceTest::magasinQuiVendHorsDeFrance() → TestCase::ouvrirUneSociete()
2. ->assertFormFieldIsHidden('transport_par')
3. ->assertSeeText('Total HT 833,33 € · TVA 0,00 € · Total TTC 833,33 €')
4. ->assertHasNoFormErrors()
5. $this->assertSame([NatureOperation::ExportHorsUe, 'US', 'New York', TransportPar::Magasin], [$facture->nature_operation, $facture->livraison_pays, $facture->livraison_ville, $facture->transport_par])
6. $this->assertSame(['833.33', '0.00', '833.33'], [$facture->total_ht, $facture->total_tva, $facture->total_ttc])
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_natures_proposees_dependent_du_client_et_du_regime_du_magasin`

- **Ligne** : 2369
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : DataProvider ; fabriques : `Client (professionnel)`, `Client` ; aides : `magasinQuiVendHorsDeFrance()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->reglerLaSociete($this->magasinQuiVendHorsDeFrance(), ['regime_tva' => $regime])` ; `Livewire::test(CreateFacture::class)` ; `->fillForm(['client_id' => $client->id])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureResourceTest::magasinQuiVendHorsDeFrance() → TestCase::ouvrirUneSociete()
2. ->assertFormFieldExists('nature_operation', fn (Select $champ): bool => array_keys($champ->getOptions()) === $natures)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_choisir_un_particulier_ramene_une_nature_reservee_aux_professionnels_a_la_vente_en_france`

- **Ligne** : 2383
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)`, `Client` ; aides : `magasinQuiVendHorsDeFrance()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(CreateFacture::class)` ; `->fillForm(['client_id' => Client::factory()->professionnel()->create()->id, 'nature_operation' => NatureOperation::PrestationHorsUe->value])` ; `->fillForm(['client_id' => Client::factory()->create()->id])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureResourceTest::magasinQuiVendHorsDeFrance() → TestCase::ouvrirUneSociete()
2. ->assertSet('data.nature_operation', NatureOperation::VenteEnFrance->value)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_choisir_une_nature_avec_livraison_preremplit_l_adresse_du_client`

- **Ligne** : 2393
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (etranger)` ; aides : `magasinQuiVendHorsDeFrance()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(CreateFacture::class)` ; `->fillForm(['client_id' => $client->id])` ; `->fillForm(['nature_operation' => NatureOperation::LivraisonIntracommunautaire->value])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureResourceTest::magasinQuiVendHorsDeFrance() → TestCase::ouvrirUneSociete()
2. ->assertSet('data.livraison_adresse', 'Musterstraße 1')
3. ->assertSet('data.livraison_code_postal', '10115')
4. ->assertSet('data.livraison_ville', 'Berlin')
5. ->assertSet('data.livraison_pays', 'DE')
6. ->assertFormFieldIsVisible('transport_par')
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_prix_d_un_service_se_saisit_sans_tva_hors_de_la_vente_en_france`

- **Ligne** : 2408
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Service`, `Client (etranger)` ; aides : `magasinQuiVendHorsDeFrance()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(CreateFacture::class)` ; `->fillForm(['client_id' => $client->id, 'nature_operation' => NatureOperation::PrestationUeAutoliquidation->value, 'lignes' => [['service_id' => $ser…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureResourceTest::magasinQuiVendHorsDeFrance() → TestCase::ouvrirUneSociete()
2. $page->assertFormFieldExists("lignes.{$cle}.prix_unitaire_ttc", fn (TextInput $champ): bool => $champ->getLabel() === 'Prix (sans TVA)')
3. ->assertFormFieldIsHidden("lignes.{$cle}.taux_tva")
4. ->assertSeeText('Total HT 500,00 € · TVA 0,00 € · Total TTC 500,00 €')
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_reenregistrer_une_livraison_intracommunautaire_sans_modification_garde_sa_nature_et_son_total`

- **Ligne** : 2428
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (etranger)` ; aides : `magasinQuiVendHorsDeFrance()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(EditFacture::class, ['record' => $brouillon->getRouteKey()])` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureResourceTest::magasinQuiVendHorsDeFrance() → TestCase::ouvrirUneSociete()
2. ->assertSet('data.nature_operation', NatureOperation::LivraisonIntracommunautaire->value)
3. ->assertSet('data.transport_par', TransportPar::Magasin->value)
4. ->assertHasNoFormErrors()
5. $this->assertSame([NatureOperation::LivraisonIntracommunautaire, 'Berlin', '2026-10-12', TransportPar::Magasin], [$brouillon->nature_operation, $brouillon->livraison_ville, $brouillon->date_operation_fin, $brouillon->transport_par])
6. $this->assertSame(['250.00', '0.00', '250.00'], [$brouillon->total_ht, $brouillon->total_tva, $brouillon->total_ttc])
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fiche_d_une_livraison_intracommunautaire_montre_sa_nature_sa_livraison_et_sa_verification`

- **Ligne** : 2444
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (etranger)` ; aides : `magasinQuiVendHorsDeFrance()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), $this->brouillonDeLivraisonIntracommunautaire($client))` ; `Livewire::test(ViewFacture::class, ['record' => $facture->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureResourceTest::magasinQuiVendHorsDeFrance() → TestCase::ouvrirUneSociete()
2. ->assertSeeText('Livraison intracommunautaire à un professionnel')
3. ->assertSeeText('Exonération de TVA, article 262 ter I du CGI')
4. ->assertSeeText('Musterstraße 1')
5. ->assertSeeText('Date de la livraison ou de la prestation')
6. ->assertSeeText('12/10/2026')
7. ->assertSeeText('consultation WAPIAAAAW1234567 du 09/10/2026 à 09:15')
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_repasser_un_export_en_vente_en_france_convertit_le_prix_sans_tva_d_un_service_en_prix_ttc`

- **Ligne** : 2472
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit`, `Service (fraisAccessoires)` ; aides : `magasinQuiVendHorsDeFrance()`, `clientAmericain()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client, [ ['produit_id' => $produit->id, 'quantite' => 1000], ['service_id' => $port->id, 'prix_unitaire_ttc' => '15.00', '…` ; `Livewire::test(EditFacture::class, ['record' => $brouillon->getRouteKey()])` ; `->set('data.nature_operation', NatureOperation::VenteEnFrance->value)` ; `->keys()` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureResourceTest::magasinQuiVendHorsDeFrance() → TestCase::ouvrirUneSociete()
2. $page->assertSet("data.lignes.{$lignePort}.prix_unitaire_ttc", '18.00')
3. ->assertNotified('Prix des services convertis')
4. ->assertHasNoFormErrors()
5. $this->assertSame(['15.00', '18.00', '20.00'], [$fraisDePort->montant_ht, $fraisDePort->prix_unitaire_ttc, $fraisDePort->taux_tva])
6. $this->assertSame(['848.33', '169.67', '1018.00'], [$brouillon->total_ht, $brouillon->total_tva, $brouillon->total_ttc])
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sortir_une_vente_de_la_tva_francaise_convertit_le_prix_ttc_d_un_service_en_prix_sans_tva`

- **Ligne** : 2502
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Service` ; aides : `magasinQuiVendHorsDeFrance()`, `clientAmericain()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $this->clientAmericain(), [['service_id' => $conseil->id, 'prix_unitaire_ttc' => '18.00', 'taux_tva' => 20, 'quantite' => 1]…` ; `Livewire::test(EditFacture::class, ['record' => $brouillon->getRouteKey()])` ; `->set('data.nature_operation', NatureOperation::PrestationHorsUe->value)` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureResourceTest::magasinQuiVendHorsDeFrance() → TestCase::ouvrirUneSociete()
2. $page->assertSet('data.lignes.'.array_key_first($page->get('data.lignes')).'.prix_unitaire_ttc', '15.00')
3. ->assertNotified('Prix des services convertis')
4. ->assertHasNoFormErrors()
5. $this->assertSame(NatureOperation::PrestationHorsUe, $brouillon->nature_operation)
6. $this->assertSame(['15.00', '0.00', '15.00'], [$brouillon->total_ht, $brouillon->total_tva, $brouillon->total_ttc])
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sortir_de_la_tva_francaise_garde_le_montant_d_un_service_a_9_99_euros_ttc`

- **Ligne** : 2528
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Service` ; aides : `magasinQuiVendHorsDeFrance()`, `clientAmericain()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $this->clientAmericain(), [['service_id' => $conseil->id, 'prix_unitaire_ttc' => '9.99', 'taux_tva' => 20, 'quantite' => 1]])` ; `Livewire::test(EditFacture::class, ['record' => $brouillon->getRouteKey()])` ; `->set('data.nature_operation', NatureOperation::PrestationHorsUe->value)` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureResourceTest::magasinQuiVendHorsDeFrance() → TestCase::ouvrirUneSociete()
2. $this->assertSame(['8.32', '1.67', '9.99'], [$brouillon->total_ht, $brouillon->total_tva, $brouillon->total_ttc])
3. $page->assertSet('data.lignes.'.array_key_first($page->get('data.lignes')).'.prix_unitaire_ttc', '8.32')
4. ->assertNotified('Prix des services convertis')
5. ->assertHasNoFormErrors()
6. $this->assertSame(NatureOperation::PrestationHorsUe, $brouillon->nature_operation)
7. $this->assertSame(['8.32', '0.00', '8.32'], [$brouillon->total_ht, $brouillon->total_tva, $brouillon->total_ttc])
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_service_a_son_prix_de_reference_sorti_de_la_tva_francaise_garde_son_montant`

- **Ligne** : 2555
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Service (auPrixDe)` ; aides : `magasinQuiVendHorsDeFrance()`, `clientAmericain()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $this->clientAmericain(), [['service_id' => $savonnage->id, 'quantite' => 1]])` ; `Livewire::test(EditFacture::class, ['record' => $brouillon->getRouteKey()])` ; `->set('data.nature_operation', NatureOperation::PrestationHorsUe->value)` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureResourceTest::magasinQuiVendHorsDeFrance() → TestCase::ouvrirUneSociete()
2. $page->assertSet('data.lignes.'.array_key_first($page->get('data.lignes')).'.prix_unitaire_ttc', '8.32')
3. ->assertHasNoFormErrors()
4. $this->assertSame([NatureOperation::PrestationHorsUe, '9.99', '20.00'], [$brouillon->nature_operation, $ligne->prix_unitaire_ttc, $ligne->taux_tva_du_prix])
5. $this->assertSame(['8.32', '0.00', '8.32'], [$brouillon->total_ht, $brouillon->total_tva, $brouillon->total_ttc])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_service_a_prix_de_reference_rouvert_hors_de_la_tva_francaise_revient_en_france_a_son_prix_et_a_son_taux`

- **Ligne** : 2589
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : DataProvider ; fabriques : `Service (auPrixDe)` ; aides : `magasinQuiVendHorsDeFrance()`, `membre()`, `responsableDeTest()`, `clientAmericain()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($auteur)`.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle($auteur, $this->clientAmericain(), [['service_id' => $travaux->id, 'quantite' => 1]], ['nature_operation' => NatureOperation::PrestationHors…` ; `Livewire::test(EditFacture::class, ['record' => $brouillon->getRouteKey()])` ; `->set('data.nature_operation', NatureOperation::VenteEnFrance->value)` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureResourceTest::magasinQuiVendHorsDeFrance() → TestCase::ouvrirUneSociete()
2. $page->assertSet("data.lignes.{$cle}.prix_unitaire_ttc", '10.00')
3. ->assertSet("data.lignes.{$cle}.taux_tva", '10')
4. ->assertSet("data.lignes.{$cle}.prix_unitaire_ttc", '11.00')
5. ->assertSet("data.lignes.{$cle}.taux_tva", '10')
6. ->assertHasNoFormErrors()
7. $this->assertSame([NatureOperation::VenteEnFrance, '11.00', '10.00', '11.00'], [$brouillon->nature_operation, $ligne->prix_unitaire_ttc, $ligne->taux_tva, $brouillon->total_ttc])
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_choisir_un_particulier_convertit_le_prix_du_service_en_ramenant_la_vente_en_france`

- **Ligne** : 2618
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Service`, `Client` ; aides : `magasinQuiVendHorsDeFrance()`, `clientAmericain()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(CreateFacture::class)` ; `->fillForm(['client_id' => $this->clientAmericain()->id, 'nature_operation' => NatureOperation::PrestationHorsUe->value, 'lignes' => [['service_id' =…` ; `->fillForm(['client_id' => Client::factory()->create()->id])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureResourceTest::magasinQuiVendHorsDeFrance() → TestCase::ouvrirUneSociete()
2. $page->assertSet('data.nature_operation', NatureOperation::VenteEnFrance->value)
3. ->assertSet('data.lignes.'.array_key_first($page->get('data.lignes')).'.prix_unitaire_ttc', '18.00')
4. ->assertNotified('Prix des services convertis')
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_brouillon_rouvert_dans_une_nature_qui_n_est_plus_permise_repasse_en_vente_en_france`

- **Ligne** : 2637
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (etranger)`, `Service` ; aides : `magasinQuiVendHorsDeFrance()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client, [['service_id' => Service::factory()->create()->id, 'prix_unitaire_ttc' => '500.00', 'quantite' => 1]], ['nature_op…` ; `Livewire::test(EditFacture::class, ['record' => $brouillon->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureResourceTest::magasinQuiVendHorsDeFrance() → TestCase::ouvrirUneSociete()
2. ->assertSet('data.nature_operation', NatureOperation::VenteEnFrance->value)
3. ->assertNotified('« Prestation à un professionnel de l\'UE (autoliquidation) » n\'est plus possible')
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_verification_vies_invalide_plus_recente_fait_verifier_de_nouveau_avant_d_emettre`

- **Ligne** : 2654
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (etranger)` ; aides : `magasinQuiVendHorsDeFrance()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListFactures::class)` ; `->callTableAction('emettre', $brouillon)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureResourceTest::magasinQuiVendHorsDeFrance() → TestCase::ouvrirUneSociete()
2. $this->assertSame(StatutFacture::Emise, $facture->statut)
3. $this->assertSame('WAPIAAAAW1234567', $facture->consultationVies->identifiant_consultation)
4. Http::assertSentCount(1)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fiche_d_un_export_montre_le_prix_catalogue_et_la_tva_retiree_sans_pu_ttc`

- **Ligne** : 2677
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Produit` ; aides : `magasinQuiVendHorsDeFrance()`, `clientAmericain()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), app(CreerFactureAction::class)->handle(self::auteur(), $this->clientAmericain(), [['produit_id' => $produit->id, 'quantite' …` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $this->clientAmericain(), [['produit_id' => $produit->id, 'quantite' => 3]], [ 'nature_operation' => NatureOperation::Export…` ; `Livewire::test(ViewFacture::class, ['record' => $facture->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FactureResourceTest::magasinQuiVendHorsDeFrance() → TestCase::ouvrirUneSociete()
2. ->assertSeeText('Prix catalogue TTC')
3. ->assertSeeText('TVA retirée')
4. ->assertSeeText('se vend à son prix catalogue TTC moins la TVA française de son taux')
5. ->assertDontSeeText('PU TTC')
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
