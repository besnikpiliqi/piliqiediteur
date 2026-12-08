# `tests/Feature/Filament/AvoirFournisseurResourceTest.php`

- **Sort du fichier** : adapter
- **Module** : 5 (14)
- **Objet** : Écrans des produits, des achats et du stock.
- **Tests** : 14 ; **assertions** (développées dans les aides) : 131 ; sorts : adapter 14

## `test_laction_avoir_fournisseur_cree_et_emet_un_retour_total`

- **Ligne** : 61
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `User`, `Fournisseur`, `Produit` ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($proprietaire)`.
- **Geste** : `Livewire::test(ListFacturesAchat::class)` ; `->callTableAction('avoir_fournisseur', $factureAchat, data: ['motif' => 'Marchandise non conforme'])` ; `Livewire::test(ListAvoirsFournisseur::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(5, $produit->fresh()->stock_quantite)
3. $this->assertNotNull($avoir->numero)
4. $this->assertSame($factureAchat->total_ttc, $avoir->total_ttc)
5. $this->assertSame(0, $produit->fresh()->stock_quantite)
6. ->assertCanSeeTableRecords([$avoir])
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_laction_avoir_fournisseur_ne_propose_que_la_quantite_encore_en_stock`

- **Ligne** : 90
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Client`, `Fournisseur`, `Produit` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `Livewire::test(CreateFacture::class)` ; `->fillForm(['client_id' => $client->id])` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $produit->id, 'quantite' => 3]])` ; `->call('create')` ; `Livewire::test(ListFactures::class)` ; `->callTableAction('emettre', $facture)` ; `Livewire::test(ListFacturesAchat::class)` ; `->mountTableAction('avoir_fournisseur', $factureAchat->fresh())` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(StatutFacture::Emise, $facture->fresh()->statut)
3. $this->assertSame(2, $produit->fresh()->stock_quantite)
4. $this->assertSame(0, $produit->fresh()->stock_quantite)
5. $this->assertSame(0, $ligneAchat->fresh()->quantiteRetournableRestante())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fiche_de_lavoir_fournisseur_montre_chaque_ligne_et_la_tva_par_taux`

- **Ligne** : 134
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `User`, `Produit`, `Fournisseur` ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($proprietaire)`.
- **Geste** : `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), app(CreerFactureAchatAction::class)->handle(self::auteur(), Fournisseur::factory()->create(), [ ['produit_id' => $produit->i…` ; `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), Fournisseur::factory()->create(), [ ['produit_id' => $produit->id, 'quantite' => 2, 'prix_unitaire_ht' => '33.65', 'taux_tva…` ; `app(EmettreAvoirFournisseurAction::class)` ; `->handle(self::auteur(), app(CreerAvoirFournisseurAction::class)->handle(self::auteur(), $factureAchat, [ ['ligne_achat_id' => $factureAchat->lignes-…` ; `app(CreerAvoirFournisseurAction::class)` ; `->handle(self::auteur(), $factureAchat, [ ['ligne_achat_id' => $factureAchat->lignes->firstOrFail()->id, 'quantite' => 1], ], 'Écran fêlé')` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertTableActionVisible('view', $avoir)
3. ->assertSuccessful()
4. ->assertSee('Ecran Iphone 18')
5. ->assertSee('33,65')
6. ->assertSee('6,73')
7. ->assertSee('40,38')
8. ->assertDontSee('PU TTC')
9. ->assertSee('TVA par taux')
10. ->assertSee('20 %')
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_avoir_fournisseur_se_cree_depuis_le_menu_avoirs_fournisseur`

- **Ligne** : 201
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit` ; horloge : `$this->travelTo(self::aParis('2026-10-17 10:32:00'))` ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(ListAvoirsFournisseur::class)` ; `->mountAction('creer_avoir_fournisseur')` ; `->set('mountedActionsData.0.lignes.'.array_key_first($lignes).'.quantite', 4)` ; `->callMountedAction()`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (15) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ AvoirFournisseurResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. $this->assertSame('15.0000', $cable->fresh()->cmup_ht)
3. ->assertActionVisible('creer_avoir_fournisseur')
4. ->assertFormFieldExists('facture_achat_id', 'mountedActionForm', fn (Select $champ): bool => array_keys($champ->getOptions()) === [$seconde->id, $premiere->id])
5. $this->assertSame([['ligne_achat_id' => $premiere->lignes->sole()->id, 'description' => 'Câble USB-C', 'quantite' => 10]], array_values($lignes))
6. ->assertHasNoActionErrors()
7. ->assertNotified(Notification::make()->title('Avoir fournisseur AF-MABOUT-2026-000001 émis.')->success())
8. $this->assertSame(['AF-MABOUT-2026-000001', 'AV-2026-0042', 'Cartons abîmés', $premiere->id, ['40.00', '8.00', '48.00']], [$avoir->numero, $avoir->numero_fournisseur, $avoir->motif, (int) $avoir->facture_achat_id, [$avoir->total_ht, $avoir->total_tva, $avoir->total_ttc]],)
9. $this->assertSame([[(int) $premiere->lignes->sole()->id, 4]], $avoir->lignes->map(fn ($ligne): array => [(int) $ligne->ligne_achat_id, $ligne->quantite])->all())
10. $this->assertSame([16, '16.2500'], [$cable->fresh()->stock_quantite, $cable->fresh()->cmup_ht])
11. $this->assertSame([10, 10], [$premiere->lignes->sole()->fresh()->quantite, $seconde->lignes->sole()->fresh()->quantite])
12. ->assertSee('N° de l\'avoir du fournisseur')
13. ->assertTableColumnStateSet('numero_fournisseur', 'AV-2026-0042', $avoir)
14. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
15. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_liste_et_le_formulaire_disent_qu_une_ristourne_ne_se_saisit_pas_encore`

- **Ligne** : 242
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit` ; horloge : `$this->travelTo(self::aParis('2026-10-17 10:32:00'))` ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(ListAvoirsFournisseur::class)` ; `->mountAction('creer_avoir_fournisseur')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ AvoirFournisseurResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertSee($phrase)
3. ->assertSee($phrase)
4. $this->assertNotNull($formulaire)
5. $this->assertContains($phrase, collect($formulaire->getFlatComponents())->filter(fn ($composant): bool => $composant instanceof Placeholder)->map(fn (Placeholder $information): mixed => $information->getContent())->values()->all())
6. $this->assertSame($phrase, AvoirFournisseurResource::INFORMATION_RISTOURNE)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_avoir_fournisseur_se_cree_depuis_la_fiche_de_la_facture_d_achat`

- **Ligne** : 267
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit` ; horloge : `$this->travelTo(self::aParis('2026-10-17 10:32:00'))` ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(ViewFactureAchat::class, ['record' => $factureAchat->getRouteKey()])` ; `->mountAction('creer_avoir_fournisseur')` ; `->set('mountedInfolistActionsData.0.lignes.'.array_key_first($lignes).'.quantite', 1)`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (14) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ AvoirFournisseurResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. $this->assertSame([['ligne_achat_id' => $factureAchat->lignes[0]->id, 'description' => 'Câble USB-C', 'quantite' => 5, 'montant_ht' => null], ['ligne_achat_id' => $factureAchat->lignes[2]->id, 'description' => 'Écran', 'quantite' => 2, 'montant_ht' => null]], array_values($page->get('mountedActionsData.0.lignes')),)
3. ->assertInfolistActionVisible('lignes.0.retourner_ce_produitAction', 'retourner_ce_produit')
4. ->assertInfolistActionVisible('lignes.2.retourner_ce_produitAction', 'retourner_ce_produit')
5. ->assertDontSeeHtml('lignes.1.retourner_ce_produitAction')
6. ->assertSet('mountedInfolistActions', [])
7. $this->assertSame([['ligne_achat_id' => $factureAchat->lignes[2]->id, 'description' => 'Écran', 'quantite' => 2, 'montant_ht' => null]], array_values($lignes))
8. ->assertHasNoInfolistActionErrors()
9. ->assertNotified(Notification::make()->title('Avoir fournisseur AF-MABOUT-2026-000001 émis.')->success())
10. $this->assertSame([$factureAchat->id, 'AV-77', ['30.00', '6.00', '36.00']], [(int) $avoir->facture_achat_id, $avoir->numero_fournisseur, [$avoir->total_ht, $avoir->total_tva, $avoir->total_ttc]])
11. $this->assertSame([[(int) $factureAchat->lignes[2]->id, 1]], $avoir->lignes->map(fn ($ligne): array => [(int) $ligne->ligne_achat_id, $ligne->quantite])->all())
12. $this->assertSame([5, 0, 1], [$cable->fresh()->stock_quantite, $chargeur->fresh()->stock_quantite, $ecran->fresh()->stock_quantite])
13. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
14. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_choix_d_une_facture_d_achat_se_limite_au_magasin_et_aux_factures_validees_retournables`

- **Ligne** : 312
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit`, `Fournisseur` ; aides : `ouvrirUnAutreMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()` ; constantes lues : `CHOISIR_UNE_FACTURE_RETOURNABLE`.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), Fournisseur::factory()->create(), [['produit_id' => $cable->id, 'quantite' => 2, 'prix_unitaire_ht' => '12.00']], ['date_fac…` ; `app(TenantContext::class)` ; `->set($magasin)` ; `Livewire::test(ListAvoirsFournisseur::class)` ; `->mountAction('creer_avoir_fournisseur')` ; `->set('mountedActionsData.0.lignes', ['forgee' => ['ligne_achat_id' => $refusee->lignes()->withoutGlobalScopes()->value('id'), 'quantite' => 1]])` ; `->callMountedAction()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ AvoirFournisseurResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertFormFieldExists('facture_achat_id', 'mountedActionForm', fn (Select $champ): bool => array_keys($champ->getOptions()) === [$retournable->id] && array_keys($champ->getSearchResults('FA-')) === [$retournable->id] && $champ->getSearchResults($factureDeLyon->numero) === [])
3. $this->assertSame([self::CHOISIR_UNE_FACTURE_RETOURNABLE], $component->errors()->get('mountedActionsData.0.facture_achat_id'), $refusee->numero ?? 'brouillon')
4. $this->assertSame([(int) $retourneeEnEntier->id], AvoirFournisseur::query()->withoutGlobalScopes()->pluck('facture_achat_id')->map(fn (mixed $id): int => (int) $id)->all())
5. $this->assertSame([5, 0, 0, 4], [$cable->fresh()->stock_quantite, $chargeur->fresh()->stock_quantite, $ecran->fresh()->stock_quantite, $lampe->fresh()->stock_quantite])
6. $this->assertSame((int) $autreMagasin->id, (int) $factureDeLyon->magasin_id)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_chaque_retour_s_affiche_en_orange_sous_sa_ligne_avec_le_numero_de_l_avoir`

- **Ligne** : 354
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit` ; horloge : `$this->travelTo(self::aParis('2026-10-17 10:32:00'))` ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(ViewFactureAchat::class, ['record' => $factureAchat->getRouteKey()])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ AvoirFournisseurResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. $page->assertSeeHtml('<span class="piliqi-en-evidence">Retourné : '.$quantite.' (avoir <a href="'.e(AvoirFournisseurResource::getUrl('view', ['record' => $avoir])).'" style="text-decoration: underline;">'.$avoir->numero.'</a> du 17/10/2026)</span>')
3. $this->assertSame(['AF-MABOUT-2026-000001', 'AF-MABOUT-2026-000002'], [$premier->numero, $second->numero])
4. $this->assertSame(2, substr_count($page->html(), 'Retourné :'))
5. $page->assertSeeInOrder(['Total après avoirs fournisseur', '54,00 €'])
6. ->assertInfolistActionVisible('lignes.0.retourner_ce_produitAction', 'retourner_ce_produit')
7. ->assertInfolistActionVisible('lignes.1.retourner_ce_produitAction', 'retourner_ce_produit')
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_avoirs_et_les_retours_se_lisent_dans_l_ordre_de_leur_emission`

- **Ligne** : 384
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit` ; horloge : `$this->travelTo(self::aParis('2026-10-17 10:32:00'))` ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `app(CreerAvoirFournisseurAction::class)` ; `->handle(self::auteur(), $factureAchat, [ ['ligne_achat_id' => $factureAchat->lignes[0]->id, 'quantite' => 1], ], $motif)` ; `app(EmettreAvoirFournisseurAction::class)` ; `->handle(self::auteur(), $retourDUnCable('Retour A'))` ; `->handle(self::auteur(), $brouillon)` ; `->handle(self::auteur(), $retourDUnCable('Retour C'))` ; `Livewire::test(ViewFactureAchat::class, ['record' => $factureAchat->getRouteKey()])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ AvoirFournisseurResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. $this->assertSame(['AF-MABOUT-2026-000001', 'AF-MABOUT-2026-000002', 'AF-MABOUT-2026-000003'], $retours[1])
3. $this->assertSame(['Retour A', 'Retour B', 'Retour C'], $motifs[0])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_retours_d_une_ligne_restent_dans_l_ordre_de_leur_emission_quand_l_heure_de_paris_se_repete`

- **Ligne** : 415
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit` ; horloge : `$this->travelTo(self::aParis('2026-10-24 10:32:00'))` ; `$this->travelTo(self::enUtc('2026-10-25 00:50:00'))` ; `$this->travelTo(self::enUtc('2026-10-25 01:10:00'))` ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(ViewFactureAchat::class, ['record' => $factureAchat->getRouteKey()])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ AvoirFournisseurResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. $page->assertSeeHtmlInOrder(['Retourné : 1 (avoir', 'AF-MABOUT-2026-000001</a> du 25/10/2026)', 'Retourné : 2 (avoir', 'AF-MABOUT-2026-000002</a> du 25/10/2026)'])
3. $this->assertSame(['2026-10-25 02:50:00 +02:00', '2026-10-25 02:10:00 +01:00'], [Calendrier::deParis()->afficher($premier->fresh()->date_emission, 'Y-m-d H:i:s P'), Calendrier::deParis()->afficher($second->fresh()->date_emission, 'Y-m-d H:i:s P')],)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_vendeur_sans_l_autorisation_ne_voit_pas_le_bouton`

- **Ligne** : 442
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit` ; aides : `membre()` ; horloge : `$this->travelTo(self::aParis('2026-10-17 10:32:00'))` ; comptes : `$this->connecterLeProprietaire()` ; `$this->actingAs($vendeur)` ; `$this->actingAs($sansLesAvoirs)`.
- **Geste** : `Livewire::test(ListAvoirsFournisseur::class)` ; `->call('mountAction', 'creer_avoir_fournisseur')` ; `Livewire::test(ListFacturesAchat::class)` ; `Livewire::test(ViewFactureAchat::class, ['record' => $factureAchat->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (14) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ AvoirFournisseurResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertActionHidden('creer_avoir_fournisseur')
3. ->assertSet('mountedActions', [])
4. ->assertTableActionHidden('avoir_fournisseur', $factureAchat)
5. ->assertActionHidden('creer_avoir_fournisseur')
6. ->assertDontSee('Retourner ce produit')
7. ->assertSeeHtml('(avoir <a href="'.e(AvoirFournisseurResource::getUrl('view', ['record' => $avoir])).'"')
8. ->assertSet('mountedInfolistActions', [])
9. ->assertSeeHtml('Retourné : 2 (avoir AF-MABOUT-2026-000001 du 17/10/2026)')
10. ->assertDontSeeHtml('/avoir-fournisseurs/')
11. $this->assertSame(1, AvoirFournisseur::query()->count())
12. $this->assertSame(3, $cable->fresh()->stock_quantite)
13. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
14. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_l_autorisation_de_voir_les_factures_d_achat_le_menu_n_offre_pas_le_bouton`

- **Ligne** : 479
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit`, `Fournisseur` ; aides : `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()` ; `$this->actingAs($this->membre($magasin, RoleMagasin::Vendeur, [...RoleMagasin::Vendeur->permissions…`.
- **Geste** : `Livewire::test(ListAvoirsFournisseur::class)` ; `->call('mountAction', 'creer_avoir_fournisseur')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ AvoirFournisseurResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertSuccessful()
3. ->assertActionHidden('creer_avoir_fournisseur')
4. ->assertSet('mountedActions', [])
5. ->assertDontSee('Grossiste Confidentiel')
6. $this->assertSame(0, AvoirFournisseur::query()->count())
7. $this->assertSame(5, $cable->fresh()->stock_quantite)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_ligne_forgee_a_l_identifiant_illisible_est_refusee_par_la_validation`

- **Ligne** : 503
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(ListAvoirsFournisseur::class)` ; `->mountAction('creer_avoir_fournisseur')` ; `->set('mountedActionsData.0.lignes', [ 'vraie' => ['ligne_achat_id' => $factureAchat->lignes->sole()->id, 'quantite' => 1], 'forgee' => ['ligne_achat…` ; `->callMountedAction()`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ AvoirFournisseurResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. $this->assertSame(['Le champ quantité à retourner doit être inférieur ou égal à 0.'], $component->errors()->get('mountedActionsData.0.lignes.forgee.quantite'))
3. $this->assertSame([], $component->errors()->get('mountedActionsData.0.lignes.vraie.quantite'))
4. $this->assertSame(0, AvoirFournisseur::query()->count())
5. $this->assertSame(5, $cable->fresh()->stock_quantite)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_avoir_sans_numero_du_fournisseur_avertit_sans_refuser`

- **Ligne** : 528
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit` ; horloge : `$this->travelTo(self::aParis('2026-10-17 10:32:00'))` ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(ViewFactureAchat::class, ['record' => $factureAchat->getRouteKey()])` ; `->mountAction('creer_avoir_fournisseur')` ; `->callMountedAction()`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ AvoirFournisseurResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertSee(FactureAchatResource::AVERTISSEMENT_SANS_NUMERO_FOURNISSEUR)
3. ->assertDontSee(FactureAchatResource::AVERTISSEMENT_SANS_NUMERO_FOURNISSEUR)
4. ->assertSee(FactureAchatResource::AVERTISSEMENT_SANS_NUMERO_FOURNISSEUR)
5. ->assertHasNoActionErrors()
6. ->assertNotified(Notification::make()->title('Avoir fournisseur AF-MABOUT-2026-000001 émis.')->warning()->body(FactureAchatResource::AVERTISSEMENT_SANS_NUMERO_FOURNISSEUR))
7. $this->assertSame(['AF-MABOUT-2026-000001', null, '72.00'], [$avoir->numero, $avoir->numero_fournisseur, $avoir->total_ttc])
8. $this->assertSame(0, $cable->fresh()->stock_quantite)
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
