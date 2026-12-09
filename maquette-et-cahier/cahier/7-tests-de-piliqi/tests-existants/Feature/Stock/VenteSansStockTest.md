# `tests/Feature/Stock/VenteSansStockTest.php`

- **Sort du fichier** : adapter
- **Module** : 5 (14)
- **Objet** : Achats, avoirs des fournisseurs et stock.
- **Tests** : 14 ; **assertions** (développées dans les aides) : 112 ; sorts : adapter 14

## `test_sans_l_autorisation_une_vente_au_dela_du_stock_est_refusee_sans_numero_ni_signature`

- **Ligne** : 63
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : aides : `ouvrirUneSociete()`, `membre()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle($vendeur, $this->comptoir(), [['produit_id' => $cable->id, 'quantite' => 3]])` ; `app(EmettreFactureAction::class)` ; `->handle($vendeur, $brouillon)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(EmettreFactureAction::class)->handle($vendeur, $brouillon), StockInsuffisantException::class, 'Stock insuffisant : Câble USB, reste 1, demandé 3.',)
3. $this->assertSame([StatutFacture::Brouillon, null], [$brouillon->fresh()->statut, $brouillon->fresh()->numero])
4. $this->assertSame(0, EnregistrementFiscal::query()->where('chaine', ChaineFiscale::Vente->value)->count())
5. $this->assertSame([1, 0], [$cable->fresh()->stock_quantite, MouvementStock::query()->where('type', 'vente')->count()])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_avec_l_autorisation_la_vente_exige_la_confirmation_de_l_avertissement`

- **Ligne** : 81
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : aides : `ouvrirUneSociete()`, `produit()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendre($this->responsableDeTest($magasin), $cable, 3)` ; `$this->vendre($this->responsableDeTest($magasin), $cable, 3, ConfirmationVenteSansStock::de($avertissement->manques))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail('La vente aurait dû demander la confirmation de l\'avertissement.') ⟵ VenteSansStockTest::avertissementDe()
3. $this->assertSame('Le stock de Câble USB passera à −2 : confirmer la vente ?', $avertissement->getMessage())
4. $this->assertSame([0, 1], [Facture::query()->count(), $cable->fresh()->stock_quantite])
5. $this->assertSame([StatutFacture::Payee, -2], [$ticket->statut, $cable->fresh()->stock_quantite])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_confirmation_devenue_insuffisante_redemande_l_avertissement`

- **Ligne** : 96
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : aides : `ouvrirUneSociete()`, `responsableDeTest()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendre($responsable, $cable, 3)` ; `$this->vendre($responsable, $cable, 1)` ; `$this->vendre($responsable, $cable, 3, $confirmation)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail('La vente aurait dû demander la confirmation de l\'avertissement.') ⟵ VenteSansStockTest::avertissementDe()
3. $this->fail('La vente aurait dû demander la confirmation de l\'avertissement.') ⟵ VenteSansStockTest::avertissementDe()
4. $this->assertSame('Le stock de Câble USB passera à −3 : confirmer la vente ?', $nouvelAvertissement->getMessage())
5. $this->assertSame([1, 0], [Facture::query()->count(), $cable->fresh()->stock_quantite])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_vente_confirmee_rend_le_stock_negatif_alerte_et_se_journalise`

- **Ligne** : 110
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `responsable()`, `membre()`, `responsableDeTest()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendre($responsableQuiVend, $cable, 3, ConfirmationVenteSansStock::de($this->avertissementDe(fn () => $this->vendre($responsableQuiVend, $cabl…` ; `$this->vendre($responsableQuiVend, $cable, 3)` ; `app(VerificateurIntegrite::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail('La vente aurait dû demander la confirmation de l\'avertissement.') ⟵ VenteSansStockTest::avertissementDe()
3. $this->assertSame(-2, $cable->fresh()->stock_quantite)
4. $this->assertSame("Vente facture {$ticket->numero} (vente sans stock confirmée : stock négatif à régulariser)", MouvementStock::query()->where('produit_id', $cable->id)->where('type', 'vente')->sole()->note)
5. $this->assertSame([$magasin->id, $responsableQuiVend->id, ['produits' => [['quantite' => 3, 'reference' => 'CABLE-USB', 'stock_avant' => 1]], 'vente' => $ticket->numero]], [(int) $entree->magasin_id, (int) $entree->auteur_id, $entree->nouvelles_valeurs],)
6. Notification::assertSentTo([$proprietaire, $responsable, $responsableQuiVend], StockNegatif::class, fn (StockNegatif $alerte): bool => $alerte->produit->is($cable) && $alerte->numeroDeLaVente === $ticket->numero)
7. Notification::assertNotSentTo($vendeur, StockNegatif::class)
8. $this->assertSame([], app(VerificateurIntegrite::class)->verifier($magasin)->anomalies())
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_stock_negatif_reste_visible_jusqu_a_un_achat_qui_le_regularise`

- **Ligne** : 134
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Fournisseur` ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `responsableDeTest()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($proprietaire)`.
- **Geste** : `$this->vendre($responsable, $cable, 3, ConfirmationVenteSansStock::de($this->avertissementDe(fn () => $this->vendre($responsable, $cable, 3))->manque…` ; `$this->vendre($responsable, $cable, 3)` ; `Livewire::test(ListProduits::class)` ; `Livewire::test(AFaireApercu::class)` ; `app(ValiderFactureAchatAction::class)` ; `->handle($proprietaire, app(CreerFactureAchatAction::class)->handle($proprietaire, Fournisseur::factory()->create(), [ ['produit_id' => $cable->id, '…` ; `app(CreerFactureAchatAction::class)` ; `->handle($proprietaire, Fournisseur::factory()->create(), [ ['produit_id' => $cable->id, 'quantite' => 5, 'prix_unitaire_ht' => '4.00', 'taux_tva' =>…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail('La vente aurait dû demander la confirmation de l\'avertissement.') ⟵ VenteSansStockTest::avertissementDe()
3. ->assertCanSeeTableRecords([$cable])
4. ->assertCanNotSeeTableRecords([$enStock])
5. ->assertSee('À régulariser')
6. ->assertSee('« Câble USB » est en stock négatif (-2) : régularisez-le par un achat ou un inventaire.', false)
7. $this->assertSame(3, $cable->fresh()->stock_quantite)
8. ->assertCanNotSeeTableRecords([$cable, $enStock])
9. ->assertDontSee('À régulariser')
10. ->assertDontSee('stock négatif')
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_produit_sans_suivi_du_stock_n_est_jamais_bloque`

- **Ligne** : 164
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendre($vendeur, $service, 3)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A14 : la donnée de départ « Carte cadeau » (ligne 168) prend un autre nom, sans toucher à une assertion (`catalogue.md`, « PILIQI ne vend ni carte cadeau ni bon d'achat »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([StatutFacture::Payee, 0], [$ticket->statut, $service->fresh()->stock_quantite])
3. $this->assertSame([], $this->entreesDAudit($magasin->societe, ActionAuditee::VenteSansStock))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_autorisation_retiree_entre_l_ecran_et_la_validation_refuse_la_vente`

- **Ligne** : 182
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : aides : `ouvrirUneSociete()`, `membre()`, `produit()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendre($vendeur, $cable, 3)` ; `app(ModifierMembreAction::class)` ; `->handle($this->proprietaireDe($magasin), $vendeur, RoleMagasin::Vendeur, RoleMagasin::Vendeur->permissionsParDefaut(TypeDActivite::Commerce))` ; `app(TenantContext::class)` ; `->set($magasin->fresh())` ; `$this->vendre($vendeur, $cable, 3, $confirmation)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail('La vente aurait dû demander la confirmation de l\'avertissement.') ⟵ VenteSansStockTest::avertissementDe()
3. $this->assertThrows(fn () => $this->vendre($vendeur, $cable, 3, $confirmation), StockInsuffisantException::class, 'Stock insuffisant : Câble USB, reste 1, demandé 3.')
4. $this->assertSame([0, 1], [Facture::query()->count(), $cable->fresh()->stock_quantite])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_requete_forgee_sans_confirmation_est_refusee`

- **Ligne** : 204
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : aides : `ouvrirUneSociete()`, `responsableDeTest()`, `membre()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($vendeur)` ; `$this->actingAs($responsable)`.
- **Geste** : `Livewire::test(Caisse::class)` ; `->fillForm($panier)` ; `->call('recevoirLesProduitsChoisis', $troisCables)` ; `->mountAction('confirmerLaVenteSansStock', ['confirmation' => [$cable->id => -100]])` ; `->callMountedAction()` ; `->call('encaisser')` ; `->set('mountedActionsArguments.0.confirmation', [$cable->id => -1])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertNotified('Stock insuffisant : Câble USB, reste 1, demandé 3.')
3. $this->assertSame(0, Facture::query()->whereNotNull('numero')->count())
4. ->assertActionMounted('confirmerLaVenteSansStock')
5. ->assertSee('Le stock de Câble USB passera à −2.')
6. ->assertActionMounted('confirmerLaVenteSansStock')
7. $this->assertSame([0, 1], [Facture::query()->whereNotNull('numero')->count(), $cable->fresh()->stock_quantite])
8. $this->assertSame([1, -2], [Facture::query()->whereNotNull('numero')->count(), $cable->fresh()->stock_quantite])
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_liste_des_factures_avertit_avant_d_emettre_une_vente_sans_stock`

- **Ligne** : 244
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : aides : `ouvrirUneSociete()`, `responsableDeTest()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle($responsable, $this->comptoir(), [['produit_id' => $cable->id, 'quantite' => 3]])` ; `Livewire::test(ListFactures::class)` ; `->callTableAction('emettre', $brouillon)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertTableActionMounted('emettre')
3. ->assertSee('Le stock de Câble USB passera à −2.')
4. $this->assertSame(StatutFacture::Brouillon, $brouillon->fresh()->statut)
5. $this->assertSame([StatutFacture::Emise, -2], [$brouillon->fresh()->statut, $cable->fresh()->stock_quantite])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fiche_d_un_brouillon_avertit_avant_d_emettre_une_vente_sans_stock`

- **Ligne** : 269
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : aides : `ouvrirUneSociete()`, `responsableDeTest()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle($responsable, $this->comptoir(), [['produit_id' => $cable->id, 'quantite' => 3]])` ; `Livewire::test(ViewFacture::class, ['record' => $brouillon->getRouteKey()])` ; `->callAction('emettre')` ; `->callMountedAction()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertActionMounted('emettre')
3. ->assertSee('Le stock de Câble USB passera à −2.')
4. $this->assertSame(StatutFacture::Brouillon, $brouillon->fresh()->statut)
5. $this->assertSame([StatutFacture::Emise, -2], [$brouillon->fresh()->statut, $cable->fresh()->stock_quantite])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_emettre_et_encaisser_avertit_avant_une_vente_sans_stock`

- **Ligne** : 294
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : aides : `ouvrirUneSociete()`, `responsableDeTest()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle($responsable, $this->comptoir(), [['produit_id' => $cable->id, 'quantite' => 3]])` ; `Livewire::test(ViewFacture::class, ['record' => $brouillon->getRouteKey()])` ; `->mountAction('emettre_et_encaisser')` ; `->set("mountedActionsData.0.parts.{$premiere}.mode", ModePaiement::Especes->value)` ; `->callMountedAction()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertActionMounted('emettre_et_encaisser')
3. ->assertSee('Vendre sans stock ?')
4. ->assertSee('Le stock de Câble USB passera à −2.')
5. $this->assertSame(StatutFacture::Brouillon, $brouillon->fresh()->statut)
6. $this->assertSame([StatutFacture::Payee, -2], [$brouillon->fresh()->statut, $cable->fresh()->stock_quantite])
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_responsable_vend_sans_stock_apres_l_avertissement`

- **Ligne** : 317
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : aides : `ouvrirUneSociete()`, `responsable()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendre($responsable, $cable, 2)` ; `$this->vendre($responsable, $cable, 2, ConfirmationVenteSansStock::de($avertissement->manques))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail('La vente aurait dû demander la confirmation de l\'avertissement.') ⟵ VenteSansStockTest::avertissementDe()
3. $this->assertSame([(int) $responsable->id, -2], [(int) $ticket->cree_par, $cable->fresh()->stock_quantite])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_vendeur_a_qui_le_responsable_coche_vendre_sans_stock_vend_apres_l_avertissement`

- **Ligne** : 329
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : aides : `ouvrirUneSociete()`, `responsable()`, `membre()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendre($vendeur, $cable, 1)` ; `app(ModifierMembreAction::class)` ; `->handle($responsable, $vendeur, RoleMagasin::Vendeur, [...RoleMagasin::Vendeur->permissionsParDefaut(TypeDActivite::Commerce), PermissionRegistry::S…` ; `app(TenantContext::class)` ; `->set($magasin->fresh())` ; `$this->vendre($vendeur, $cable, 1, ConfirmationVenteSansStock::de($avertissement->manques))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $this->vendre($vendeur, $cable, 1), StockInsuffisantException::class)
3. $this->fail('La vente aurait dû demander la confirmation de l\'avertissement.') ⟵ VenteSansStockTest::avertissementDe()
4. $this->assertSame([(int) $vendeur->id, -1], [(int) $ticket->cree_par, $cable->fresh()->stock_quantite])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_vendre_sans_stock_n_est_precoche_dans_aucun_modele_et_jamais_accordee_a_un_cabinet_lie`

- **Ligne** : 352
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `responsable()`, `administrateur()`, `membre()`, `collaborateurDuCabinetLie()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ReglerLesAutorisationsDuCabinetAction::class)` ; `->handle($this->proprietaireDe($magasin), $lien, [PermissionRegistry::STOCK_VENDRE_SANS_STOCK])` ; `DB::table('autorisations_cabinet')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (15) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($this->proprietaireDe($magasin)->can(PermissionRegistry::STOCK_VENDRE_SANS_STOCK))
3. $this->assertTrue($this->responsable($magasin)->can(PermissionRegistry::STOCK_VENDRE_SANS_STOCK))
4. $this->assertFalse($this->administrateur($magasin)->can(PermissionRegistry::STOCK_VENDRE_SANS_STOCK))
5. $this->assertFalse($this->membre($magasin, RoleMagasin::Vendeur)->can(PermissionRegistry::STOCK_VENDRE_SANS_STOCK))
6. $this->assertFalse($this->membre($magasin, RoleMagasin::Observateur)->can(PermissionRegistry::STOCK_VENDRE_SANS_STOCK))
7. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
8. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
9. $this->assertFalse($collaborateur->can(PermissionRegistry::STOCK_VENDRE_SANS_STOCK))
10. $this->assertThrows(fn () => app(ReglerLesAutorisationsDuCabinetAction::class)->handle($this->proprietaireDe($magasin), $lien, [PermissionRegistry::STOCK_VENDRE_SANS_STOCK]), InvalidArgumentException::class)
11. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('autorisations_cabinet')->insert(['societe_id' => $magasin->societe_id, 'lien_id' => $lien->id, 'autorisation' => PermissionRegistry::STOCK_VENDRE_SANS_STOCK])), QueryException::class, GardesDesCabinets::AUTORISATIONS)
12. $this->assertNotContains(PermissionRegistry::STOCK_VENDRE_SANS_STOCK, $lien->fresh()->autorisations())
13. $this->assertFalse($collaborateur->fresh()->can(PermissionRegistry::STOCK_VENDRE_SANS_STOCK))
14. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
15. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
