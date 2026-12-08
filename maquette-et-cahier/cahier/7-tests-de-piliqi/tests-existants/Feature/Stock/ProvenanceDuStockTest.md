# `tests/Feature/Stock/ProvenanceDuStockTest.php`

- **Sort du fichier** : adapter
- **Module** : 5 (7)
- **Objet** : Achats, avoirs des fournisseurs et stock.
- **Tests** : 7 ; **assertions** (développées dans les aides) : 91 ; sorts : adapter 7

## `test_la_base_refuse_un_mouvement_sans_document`

- **Ligne** : 164
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp, DataProvider ; fabriques : `Produit` ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-10-10 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertThrows($this->inserer($colonnes), QueryException::class, $refus) ⟵ ProvenanceDuStockTest::assertMouvementRefuse()
3. $this->assertSame($avant, $this->instantaneDesTables('mouvements_stock', 'produits')) ⟵ ProvenanceDuStockTest::assertMouvementRefuse()
4. $this->assertMouvementRefuse($colonnes, GardesDuStock::REFUS_SANS_JUSTIFICATIF)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_un_mouvement_justifie_par_un_document_qui_ne_le_justifie_pas`

- **Ligne** : 178
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Produit`, `Client` ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `vente()` ; horloge : `$this->travelTo(self::aParis('2026-10-10 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set($this->magasin)` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [['produit_id' => $this->produit->id, 'quantite' => 3]])` ; `DB::table('factures')` ; `app(StockLedgerService::class)` ; `app(CreerAvoirAction::class)` ; `->handle(self::auteur(), $venteRetournee->client()->firstOrFail(), [['ligne_facture_id' => $venteRetournee->lignes()->sole()->id, 'quantite' => 1]])` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->assertThrows($this->inserer($colonnes), QueryException::class, $refus) ⟵ ProvenanceDuStockTest::assertMouvementRefuse()
4. $this->assertSame($avant, $this->instantaneDesTables('mouvements_stock', 'produits')) ⟵ ProvenanceDuStockTest::assertMouvementRefuse()
5. $this->assertMouvementRefuse(['type' => $type->value, 'source_type' => $document->getMorphClass(), 'source_id' => $document->getKey()], GardesDuStock::REFUS_SANS_JUSTIFICATIF)
6. $this->assertThrows($this->inserer($colonnes), QueryException::class, $refus) ⟵ ProvenanceDuStockTest::assertMouvementRefuse()
7. $this->assertSame($avant, $this->instantaneDesTables('mouvements_stock', 'produits')) ⟵ ProvenanceDuStockTest::assertMouvementRefuse()
8. $this->assertMouvementRefuse(['type' => TypeMouvementStock::RetourClient->value, 'produit_id' => $ligneDeRegularisation->getAttribute('produit_id'), 'source_type' => $ligneDeRegularisation->getMorphClass(), 'source_id' => $ligneDeRegularisation->getKey()], GardesDuStock::REFUS_SANS_JUSTIFICATIF)
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_un_mouvement_au_dela_de_son_document`

- **Ligne** : 225
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Produit`, `Client` ; aides : `ouvrirUneSociete()`, `vente()` ; horloge : `$this->travelTo(self::aParis('2026-10-10 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ModifierFactureAchatAction::class)` ; `->handle(self::auteur(), $achat->fresh() ?? $achat, $achat->fournisseur()->firstOrFail(), [['produit_id' => $this->produit->id, 'quantite' => 8, 'pri…` ; `app(StockLedgerService::class)` ; `app(EnregistrerAvoirAction::class)` ; `->handle(self::auteur(), $venteSansSuivi->client()->firstOrFail(), [['ligne_facture_id' => $venteSansSuivi->lignes()->sole()->id, 'quantite' => 2]])` ; `->handle(self::auteur(), $venduPuisRendu->client()->firstOrFail(), [['ligne_facture_id' => $venduPuisRendu->lignes()->sole()->id, 'quantite' => 2]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (17) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertSame(8, $this->produit->fresh()?->stock_quantite)
3. $this->assertSame(1, MouvementStock::query()->where('type', TypeMouvementStock::RetourClient->value)->count())
4. $this->assertThrows($this->inserer($colonnes), QueryException::class, $refus) ⟵ ProvenanceDuStockTest::assertMouvementRefuse()
5. $this->assertSame($avant, $this->instantaneDesTables('mouvements_stock', 'produits')) ⟵ ProvenanceDuStockTest::assertMouvementRefuse()
6. $this->assertMouvementRefuse(['type' => TypeMouvementStock::Vente->value, 'source_type' => $vente->getMorphClass(), 'source_id' => $vente->id], GardesDuStock::REFUS_AU_DELA_DU_DOCUMENT)
7. $this->assertThrows($this->inserer($colonnes), QueryException::class, $refus) ⟵ ProvenanceDuStockTest::assertMouvementRefuse()
8. $this->assertSame($avant, $this->instantaneDesTables('mouvements_stock', 'produits')) ⟵ ProvenanceDuStockTest::assertMouvementRefuse()
9. $this->assertMouvementRefuse(['quantite' => 3, 'source_type' => $achat->getMorphClass(), 'source_id' => $achat->id], GardesDuStock::REFUS_AU_DELA_DU_DOCUMENT)
10. $this->assertThrows($this->inserer($colonnes), QueryException::class, $refus) ⟵ ProvenanceDuStockTest::assertMouvementRefuse()
11. $this->assertSame($avant, $this->instantaneDesTables('mouvements_stock', 'produits')) ⟵ ProvenanceDuStockTest::assertMouvementRefuse()
12. $this->assertMouvementRefuse(['type' => TypeMouvementStock::RetourClient->value, 'produit_id' => $sansSuivi->id, 'quantite' => 2, 'source_type' => 'ligne_avoir', 'source_id' => $avoirSansSuivi->lignes()->sole()->id], GardesDuStock::REFUS_AU_DELA_DU_DOCUMENT)
13. $this->assertThrows($this->inserer($colonnes), QueryException::class, $refus) ⟵ ProvenanceDuStockTest::assertMouvementRefuse()
14. $this->assertSame($avant, $this->instantaneDesTables('mouvements_stock', 'produits')) ⟵ ProvenanceDuStockTest::assertMouvementRefuse()
15. $this->assertMouvementRefuse(['type' => TypeMouvementStock::RetourClient->value, 'source_type' => 'ligne_avoir', 'source_id' => $avoir->lignes()->sole()->id], GardesDuStock::REFUS_AU_DELA_DU_DOCUMENT)
16. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
17. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_ajustement_ne_ramene_une_facture_d_achat_qu_a_ses_lignes`

- **Ligne** : 253
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Produit` ; aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-10 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(StockLedgerService::class)` ; `app(ModifierFactureAchatAction::class)` ; `->handle(self::auteur(), $achat->fresh() ?? $achat, $achat->fournisseur()->firstOrFail(), [['produit_id' => $this->produit->id, 'quantite' => 12, 'pr…` ; `DB::statement('SET CONSTRAINTS ALL IMMEDIATE')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (13) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertThrows($this->inserer($colonnes), QueryException::class, $refus) ⟵ ProvenanceDuStockTest::assertMouvementRefuse()
3. $this->assertSame($avant, $this->instantaneDesTables('mouvements_stock', 'produits')) ⟵ ProvenanceDuStockTest::assertMouvementRefuse()
4. $this->assertMouvementRefuse(['type' => TypeMouvementStock::AjustementEntree->value, 'quantite' => 100_000, 'cree_par' => null, ...$parLAchat], GardesDuStock::REFUS_SANS_JUSTIFICATIF)
5. $this->assertThrows($this->inserer($colonnes), QueryException::class, $refus) ⟵ ProvenanceDuStockTest::assertMouvementRefuse()
6. $this->assertSame($avant, $this->instantaneDesTables('mouvements_stock', 'produits')) ⟵ ProvenanceDuStockTest::assertMouvementRefuse()
7. $this->assertMouvementRefuse(['type' => TypeMouvementStock::AjustementEntree->value, 'cree_par' => $this->proprietaireDe($this->magasin)->id, 'note' => 'Correction', ...$parLAchat], GardesDuStock::REFUS_AU_DELA_DU_DOCUMENT)
8. $this->assertThrows(fn () => $this->commeAuteurDuDocument(fn () => app(StockLedgerService::class)->enregistrer($this->produit, TypeMouvementStock::ReceptionAchat, 1, $achat)), MouvementDeStockInjustifieException::class, MouvementDeStockInjustifieException::AU_DELA_DU_DOCUMENT)
9. $this->assertSame([2, $achat->id, self::auteur()->id], [$ajustement->quantite, (int) $ajustement->source_id, (int) $ajustement->cree_par])
10. $this->assertSame(12, $this->produit->fresh()?->stock_quantite)
11. $this->assertTrue(DB::statement('SET CONSTRAINTS ALL IMMEDIATE'))
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_cession_et_son_annulation_ne_sortent_et_ne_rentrent_que_tout_le_stock_une_fois`

- **Ligne** : 276
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Produit` ; aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-10 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-10 11:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(FermerMagasinAction::class)` ; `->handle($this->proprietaireDe($this->magasin), $this->magasin->fresh() ?? $this->magasin, MotifFermeture::Cession, 'password', 'Ma Boutique')` ; `->set($this->magasin)` ; `DB::statement('SET CONSTRAINTS ALL IMMEDIATE')` ; `app(AnnulerCessionAction::class)` ; `->handle($this->magasin->fresh() ?? $this->magasin, new InterventionDeLEditeur('Cession saisie par erreur', 'DOSSIER-2026-0091', ['alice', 'bruno']))` ; `DB::table('magasins')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (19) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertThrows($this->inserer($colonnes), QueryException::class, $refus) ⟵ ProvenanceDuStockTest::assertMouvementRefuse()
3. $this->assertSame($avant, $this->instantaneDesTables('mouvements_stock', 'produits')) ⟵ ProvenanceDuStockTest::assertMouvementRefuse()
4. $this->assertMouvementRefuse(['type' => TypeMouvementStock::SortieCession->value, ...$parLeMagasin], GardesDuStock::REFUS_SANS_JUSTIFICATIF)
5. $this->assertThrows($this->inserer($colonnes), QueryException::class, $refus) ⟵ ProvenanceDuStockTest::assertMouvementRefuse()
6. $this->assertSame($avant, $this->instantaneDesTables('mouvements_stock', 'produits')) ⟵ ProvenanceDuStockTest::assertMouvementRefuse()
7. $this->assertMouvementRefuse(['type' => TypeMouvementStock::EntreeAnnulationCession->value, 'cree_par' => null, ...$parLeMagasin], GardesDuStock::REFUS_SANS_JUSTIFICATIF)
8. $this->assertSame([11, '2.0000', $this->proprietaireDe($this->magasin)->id], [$sortie->quantite, $sortie->cout_unitaire_ht, (int) $sortie->cree_par])
9. $this->assertTrue(DB::statement('SET CONSTRAINTS ALL IMMEDIATE'))
10. $this->assertThrows($this->inserer($colonnes), QueryException::class, $refus) ⟵ ProvenanceDuStockTest::assertMouvementRefuse()
11. $this->assertSame($avant, $this->instantaneDesTables('mouvements_stock', 'produits')) ⟵ ProvenanceDuStockTest::assertMouvementRefuse()
12. $this->assertMouvementRefuse(['type' => TypeMouvementStock::EntreeAnnulationCession->value, 'cree_par' => null, ...$parLeMagasin, ...$autre], GardesDuStock::REFUS_AU_DELA_DU_DOCUMENT)
13. $this->assertSame(11, $this->produit->fresh()?->stock_quantite)
14. $this->assertTrue(DB::statement('SET CONSTRAINTS ALL IMMEDIATE'))
15. $this->assertThrows($this->inserer($colonnes), QueryException::class, $refus) ⟵ ProvenanceDuStockTest::assertMouvementRefuse()
16. $this->assertSame($avant, $this->instantaneDesTables('mouvements_stock', 'produits')) ⟵ ProvenanceDuStockTest::assertMouvementRefuse()
17. $this->assertMouvementRefuse(['type' => TypeMouvementStock::EntreeAnnulationCession->value, 'cree_par' => null, ...$parLeMagasin], GardesDuStock::REFUS_AU_DELA_DU_DOCUMENT)
18. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
19. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_mouvement_survient_a_l_instant_de_son_document_au_nom_de_son_auteur`

- **Ligne** : 310
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Produit`, `Client` ; aides : `ouvrirUneSociete()`, `membre()` ; horloge : `$this->travelTo(self::aParis('2026-10-10 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::statement('SET CONSTRAINTS '.GardesDuStock::AUTEUR_DES_MOUVEMENTS.' IMMEDIATE')` ; `DB::table('users')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (19) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertTrue($controlerLAuteur())
3. $this->assertThrows($this->inserer($colonnes), QueryException::class, $refus) ⟵ ProvenanceDuStockTest::assertMouvementRefuse()
4. $this->assertSame($avant, $this->instantaneDesTables('mouvements_stock', 'produits')) ⟵ ProvenanceDuStockTest::assertMouvementRefuse()
5. $this->assertMouvementRefuse(['survenu_le' => self::enUtc('2020-01-01 00:00:00'), 'created_at' => self::enUtc('2020-01-01 00:00:00'), ...$parLaVente], GardesDuStock::REFUS_INSTANT)
6. $this->assertThrows($this->inserer($colonnes), QueryException::class, $refus) ⟵ ProvenanceDuStockTest::assertMouvementRefuse()
7. $this->assertSame($avant, $this->instantaneDesTables('mouvements_stock', 'produits')) ⟵ ProvenanceDuStockTest::assertMouvementRefuse()
8. $this->assertMouvementRefuse(['survenu_le' => self::enUtc('2026-10-10 08:30:00'), ...$parLaVente], GardesDuStock::REFUS_INSTANT)
9. $this->assertThrows($this->inserer($colonnes), QueryException::class, $refus) ⟵ ProvenanceDuStockTest::assertMouvementRefuse()
10. $this->assertSame($avant, $this->instantaneDesTables('mouvements_stock', 'produits')) ⟵ ProvenanceDuStockTest::assertMouvementRefuse()
11. $this->assertMouvementRefuse(['cree_par' => $this->membre($this->magasin, RoleMagasin::Vendeur)->id, ...$parLaVente], GardesDuStock::REFUS_AUTEUR)
12. $this->assertThrows($this->inserer($colonnes), QueryException::class, $refus) ⟵ ProvenanceDuStockTest::assertMouvementRefuse()
13. $this->assertSame($avant, $this->instantaneDesTables('mouvements_stock', 'produits')) ⟵ ProvenanceDuStockTest::assertMouvementRefuse()
14. $this->assertMouvementRefuse(['cree_par' => null, ...$parLaVente], GardesDuStock::REFUS_AUTEUR)
15. $this->assertSame(-3, $this->produit->fresh()?->stock_quantite)
16. $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): int => DB::table('users')->where('id', $auteur->id)->delete()), QueryException::class)
17. $this->assertTrue(User::query()->whereKey($auteur->id)->exists())
18. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
19. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_actions_inscrivent_des_mouvements_que_la_base_accepte`

- **Ligne** : 339
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `Produit`, `Client` ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-10-10 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerInventaireOuvertureAction::class)` ; `->handle(self::auteur(), [['produit' => ['nom' => 'Stylo', 'reference' => 'STYLO', 'prix_vente_ttc' => '2.40', 'taux_tva' => '20'], 'quantite' => 6, …` ; `app(ValiderInventaireOuvertureAction::class)` ; `->handle(self::auteur(), $inventaire)` ; `app(ModifierFactureAchatAction::class)` ; `->handle(self::auteur(), $achat->fresh() ?? $achat, $achat->fournisseur()->firstOrFail(), [['produit_id' => $this->produit->id, 'quantite' => 9, 'pri…` ; `app(CreerAvoirFournisseurAction::class)` ; `->handle(self::auteur(), $achat->fresh() ?? $achat, [['ligne_achat_id' => $achat->lignes()->sole()->id, 'quantite' => 1]], 'Abîmé')` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertTrue(DB::statement('SET CONSTRAINTS ALL IMMEDIATE'))
3. $this->assertSame(['inventaire_ouverture', 'reception_achat', 'ajustement_sortie', 'retour_fournisseur', 'vente', 'retour_client'], MouvementStock::query()->orderBy('id')->pluck('type')->map(fn (TypeMouvementStock $type): string => $type->value)->all(),)
4. $this->assertSame($produit->stock_quantite, MouvementStock::query()->where('produit_id', $produit->id)->get()->sum(fn (MouvementStock $mouvement): int => $mouvement->type->variation($mouvement->quantite)))
5. $this->assertSame(6, $this->produit->fresh()?->stock_quantite)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
