# `tests/Feature/Filament/SelecteurDeProduitsTest.php`

- **Sort du fichier** : adapter
- **Module** : 5 (15)
- **Objet** : Écrans des produits, des achats et du stock.
- **Tests** : 15 ; **assertions** (développées dans les aides) : 155 ; sorts : adapter 15

## `test_le_tableau_affiche_cinquante_produits_puis_cinquante_de_plus`

- **Ligne** : 40
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirLeMagasinEnTantQueResponsable()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(SelecteurDeProduits::class)` ; `->call('voirPlus')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ SelecteurDeProduitsTest::ouvrirLeMagasinEnTantQueResponsable() → TestCase::ouvrirUneSociete()
2. ->assertCanSeeTableRecords($produits->take(50), inOrder: true)
3. ->assertCanNotSeeTableRecords($produits->slice(50))
4. ->assertSee('Voir 50 de plus')
5. ->assertCanSeeTableRecords($produits, inOrder: true)
6. ->assertDontSee('Voir 50 de plus')
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_recherche_trouve_par_nom_reference_et_code_barres_sans_accents`

- **Ligne** : 55
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirLeMagasinEnTantQueResponsable()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(SelecteurDeProduits::class)` ; `->searchTable('CREME')` ; `->searchTable('etiq')` ; `->searchTable('3456789012345')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ SelecteurDeProduitsTest::ouvrirLeMagasinEnTantQueResponsable() → TestCase::ouvrirUneSociete()
2. ->assertCanSeeTableRecords([$creme])
3. ->assertCanNotSeeTableRecords([$etiquette, $ecran])
4. ->assertCanSeeTableRecords([$etiquette])
5. ->assertCanNotSeeTableRecords([$creme, $ecran])
6. ->assertCanSeeTableRecords([$ecran])
7. ->assertCanNotSeeTableRecords([$creme, $etiquette])
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_colonnes_se_choisissent_et_le_choix_reste_pour_la_session`

- **Ligne** : 74
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirLeMagasinEnTantQueResponsable()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(SelecteurDeProduits::class)` ; `->set('toggledTableColumns.code_barres', true)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ SelecteurDeProduitsTest::ouvrirLeMagasinEnTantQueResponsable() → TestCase::ouvrirUneSociete()
2. ->assertCanNotRenderTableColumn('code_barres')
3. ->assertDontSee('3456789012345')
4. ->assertCanRenderTableColumn('code_barres')
5. ->assertSee('3456789012345')
6. ->assertCanRenderTableColumn('code_barres')
7. ->assertSee('3456789012345')
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_cout_et_le_benefice_ne_s_affichent_qu_avec_l_autorisation_de_voir_la_valeur_du_stock`

- **Ligne** : 99
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirLeMagasinEnTantQueResponsable()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($this->membre($magasin, RoleMagasin::Vendeur))` ; `$this->actingAs($this->membre($magasin, RoleMagasin::Vendeur, [...RoleMagasin::Vendeur->permissions…`.
- **Geste** : `Livewire::test(SelecteurDeProduits::class)` ; `->set('toggledTableColumns.cout_moyen', true)` ; `->set('toggledTableColumns.taux_de_marque', true)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (16) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ SelecteurDeProduitsTest::ouvrirLeMagasinEnTantQueResponsable() → TestCase::ouvrirUneSociete()
2. ->assertSee('20,83 €')
3. ->assertSee('8,33 €')
4. ->assertSee('12,50 €')
5. ->assertSee('60,01 %')
6. ->assertTableColumnHidden('cout_moyen')
7. ->assertTableColumnHidden('benefice')
8. ->assertTableColumnHidden('taux_de_marque')
9. ->assertSee('20,83 €')
10. ->assertDontSee('8,33 €')
11. ->assertDontSee('12,50 €')
12. ->assertDontSee('60,01 %')
13. ->assertTableColumnVisible('benefice')
14. ->assertSee('12,50 €')
15. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
16. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_filtre_hors_stock_n_existe_que_pour_qui_peut_vendre_sans_stock`

- **Ligne** : 138
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirLeMagasinEnTantQueResponsable()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($this->membre($magasin, RoleMagasin::Vendeur))`.
- **Geste** : `Livewire::test(SelecteurDeProduits::class)` ; `->set('tableFilters.hors_stock', ['isActive' => true])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A14 : la donnée de départ « Carte cadeau » (ligne 146) prend un autre nom, sans toucher à une assertion (`catalogue.md`, « PILIQI ne vend ni carte cadeau ni bon d'achat »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ SelecteurDeProduitsTest::ouvrirLeMagasinEnTantQueResponsable() → TestCase::ouvrirUneSociete()
2. ->assertTableFilterVisible('hors_stock')
3. ->assertCanSeeTableRecords([$epuise, $negatif])
4. ->assertCanNotSeeTableRecords([$enStock, $sansSuivi])
5. ->assertCanSeeTableRecords([$enStock, $sansSuivi])
6. ->assertCanNotSeeTableRecords([$epuise, $negatif])
7. ->assertTableFilterHidden('hors_stock')
8. ->assertCanSeeTableRecords([$enStock, $epuise, $negatif, $sansSuivi])
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_produit_epuise_ne_se_selectionne_pas_sans_l_autorisation_meme_par_requete_forgee`

- **Ligne** : 173
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirLeMagasinEnTantQueResponsable()`, `membre()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($this->membre($magasin, RoleMagasin::Vendeur))` ; `$this->actingAs($this->responsableDeTest($magasin))`.
- **Geste** : `Livewire::test(SelecteurDeProduits::class)` ; `->call('ajouterUnArticle', $epuise->getKey())` ; `->call('ajouterUnArticle', $negatif->getKey())` ; `Livewire::test(Caisse::class)` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $epuise->getKey(), 'quantite' => 1]])` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $negatif->getKey(), 'quantite' => 1]])` ; `->set('data.douchette', 'CHG-1')` ; `->call('scannerUneReference')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (18) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ SelecteurDeProduitsTest::ouvrirLeMagasinEnTantQueResponsable() → TestCase::ouvrirUneSociete()
2. ->assertCanSeeTableRecords([$epuise, $negatif])
3. ->assertSee('Épuisé')
4. ->assertTableColumnHasDescription('nom', 'Épuisé', $epuise)
5. ->assertTableColumnHasDescription('nom', 'Épuisé', $negatif)
6. ->assertTableColumnHasDescription('stock_quantite', 'À régulariser', $negatif)
7. ->assertNotified($refus)
8. ->assertNotified($refusDuNegatif)
9. ->assertSet('selection', [])
10. ->assertNotified($refus)
11. ->assertNotified($refusDuNegatif)
12. ->assertNotified($refus)
13. $this->assertSame([], $caisse->get('data.lignes'))
14. ->assertTableColumnDoesNotHaveDescription('nom', 'Épuisé', $negatif)
15. ->assertTableColumnHasDescription('stock_quantite', 'À régulariser', $negatif)
16. ->assertSet('selection', [['produit_id' => $epuise->getKey(), 'quantite' => 1]])
17. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
18. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_produit_epuise_force_dans_le_champ_cache_d_une_ligne_ne_se_vend_jamais`

- **Ligne** : 225
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit`, `Client` ; aides : `ouvrirLeMagasinEnTantQueResponsable()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($vendeur)`.
- **Geste** : `Livewire::test(CreateFacture::class)` ; `->fillForm(['client_id' => $client->getKey()])` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $cable->getKey(), 'quantite' => 1]])` ; `->set("data.lignes.{$cle}.produit_id", $chargeur->getKey())` ; `->call('create')` ; `->set("data.lignes.{$cle}.prix_unitaire_ttc", '30.00')` ; `app(EmettreFactureAction::class)` ; `->handle($vendeur, $brouillon)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ SelecteurDeProduitsTest::ouvrirLeMagasinEnTantQueResponsable() → TestCase::ouvrirUneSociete()
2. $page->assertFormFieldExists("lignes.{$cle}.produit_id", fn (Field $champ): bool => $champ instanceof Hidden)
3. ->assertNotified('Vendre « Chargeur » à 12,00 € au lieu de 30,00 €, le prix de sa fiche, '.DerogationsDePrix::AUTORISATION.'.')
4. $this->assertSame(0, Facture::query()->count())
5. ->assertHasNoFormErrors()
6. $this->assertThrows(fn () => app(EmettreFactureAction::class)->handle($vendeur, $brouillon), LogicException::class)
7. $this->assertNull($brouillon->fresh()->numero)
8. $this->assertSame(0, $chargeur->fresh()->stock_quantite)
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_stock_et_le_fournisseur_ne_s_affichent_qu_a_qui_voit_les_fiches_des_produits`

- **Ligne** : 263
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Fournisseur`, `Produit` ; aides : `ouvrirLeMagasinEnTantQueResponsable()`, `membre()` ; horloge : `$this->travelTo(self::aParis('2026-09-03 10:00'))` ; `$this->travelBack()` ; comptes : `$this->actingAs($this->membre($magasin, RoleMagasin::Vendeur, array_values(array_diff(RoleMagasin::…`.
- **Geste** : `Livewire::test(SelecteurDeProduits::class)` ; `->set('toggledTableColumns', ['seuil_alerte' => true, 'fournisseur' => ['nom' => true], 'created_at' => true])` ; `->call('ajouterUnArticle', $cable->getKey())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (14) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ SelecteurDeProduitsTest::ouvrirLeMagasinEnTantQueResponsable() → TestCase::ouvrirUneSociete()
2. $tableau->assertTableColumnVisible($colonne)
3. $tableau->assertSee(['Grossiste Secret', '03/09/2026'])
4. ->assertTableColumnFormattedStateSet('stock_quantite', '37', $cable)
5. ->assertTableColumnFormattedStateSet('seuil_alerte', '11', $cable)
6. $tableau->assertTableColumnHidden($colonne)
7. $tableau->assertCanSeeTableRecords([$cable, $epuise])
8. ->assertSee(['CAB-1', 'Câble', '12,00 €'])
9. ->assertTableColumnHasDescription('nom', 'Épuisé', $epuise)
10. ->assertDontSee('Grossiste Secret')
11. ->assertDontSee('03/09/2026')
12. ->assertSet('selection', [['produit_id' => $cable->getKey(), 'quantite' => 1]])
13. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
14. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_totaux_de_la_selection_egalent_ceux_du_document_apres_l_ajout`

- **Ligne** : 306
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit`, `Client` ; aides : `ouvrirLeMagasinEnTantQueResponsable()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(Caisse::class)` ; `->call('recevoirLesProduitsChoisis', $selection)` ; `->call('encaisser')` ; `Livewire::test(CreateFacture::class)` ; `->fillForm(['client_id' => $professionnel->getKey()])` ; `->call('create')` ; `Livewire::test(CreateDevis::class)` ; `->fillForm(['client_id' => $professionnel->getKey(), 'nature_operation' => NatureOperation::ExportHorsUe->value])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (13) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ SelecteurDeProduitsTest::ouvrirLeMagasinEnTantQueResponsable() → TestCase::ouvrirUneSociete()
2. ->assertSee('2 produits sélectionnés · Total HT 95,11 € · Total TTC 112,40 €')
3. ->assertSee('Total HT 95,11 € · TVA 17,29 € · Total TTC 112,40 €')
4. ->assertHasNoFormErrors()
5. $this->assertSame(['95.11', '17.29', '112.40'], [$ticket->total_ht, $ticket->total_tva, $ticket->total_ttc])
6. ->assertSee('2 produits sélectionnés · Total HT 95,11 € · Total TTC 112,40 €')
7. ->assertHasNoFormErrors()
8. $this->assertSame(['95.11', '17.29', '112.40'], [$facture->total_ht, $facture->total_tva, $facture->total_ttc])
9. ->assertSee('2 produits sélectionnés · Total HT 95,11 € · Total TTC 95,11 €')
10. ->assertHasNoFormErrors()
11. $this->assertSame(['95.11', '0.00', '95.11'], [$devis->total_ht, $devis->total_tva, $devis->total_ttc])
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_ajouter_la_selection_cree_une_ligne_par_produit_au_prix_de_sa_fiche`

- **Ligne** : 353
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit`, `Client` ; aides : `ouvrirLeMagasinEnTantQueResponsable()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(SelecteurDeProduits::class, ['clientId' => $client->getKey()])` ; `->call('ajouterUnArticle', $cable->getKey())` ; `->call('ajouterUnArticle', $livre->getKey())` ; `->call('changerLaQuantite', $livre->getKey(), '3')` ; `->call('ajouterLaSelection')` ; `Livewire::test(CreateFacture::class)` ; `->fillForm(['client_id' => $client->getKey()])` ; `->call('recevoirLesProduitsChoisis', [ ['produit_id' => $cable->getKey(), 'quantite' => 1], ['produit_id' => $livre->getKey(), 'quantite' => 3], ])` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ SelecteurDeProduitsTest::ouvrirLeMagasinEnTantQueResponsable() → TestCase::ouvrirUneSociete()
2. ->assertDispatched(SelecteurDeProduits::EVENEMENT, selection: [['produit_id' => $cable->getKey(), 'quantite' => 1], ['produit_id' => $livre->getKey(), 'quantite' => 3],])
3. ->assertSet('data.lignes', [])
4. ->assertFormComponentActionNotMounted('ajouterUnProduitAction', 'ajouterUnProduit')
5. $this->assertSame([['CAB-1', 'Câble', 1, '49.90', '20', '0'], ['LIV-1', 'Livre', 3, '4.20', '5.5', '0'],], array_map(fn (array $ligne): array => [$ligne['reference'], $ligne['description'], $ligne['quantite'], $ligne['prix_unitaire_ttc'], $ligne['taux_tva'], $ligne['remise_pourcentage']], array_values($page->get('data.lignes')),))
6. ->assertHasNoFormErrors()
7. $this->assertSame([['49.90', 1], ['4.20', 3]], Facture::query()->sole()->lignes->map(fn ($ligne): array => [$ligne->prix_unitaire_ttc, $ligne->quantite])->all(),)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_produit_deja_present_voit_sa_quantite_augmenter_meme_sur_une_ligne_remisee`

- **Ligne** : 403
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirLeMagasinEnTantQueResponsable()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(Caisse::class)` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $cable->getKey(), 'quantite' => 1], ['produit_id' => $chargeur->getKey(), 'quantite' => 1]])` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $cable->getKey(), 'quantite' => 2]])` ; `->set("data.lignes.{$cle}.remise_pourcentage", '10')` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $cable->getKey(), 'quantite' => 1]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ SelecteurDeProduitsTest::ouvrirLeMagasinEnTantQueResponsable() → TestCase::ouvrirUneSociete()
2. ->assertNotified('Déjà sur une ligne : « Câble » (3), sa quantité a augmenté.')
3. $this->assertSame([3, 1], array_column(array_values($caisse->get('data.lignes')), 'quantite'))
4. $this->assertSame([['Câble', 4, '10'], ['Chargeur', 1, '0']], array_map(fn (array $ligne): array => [$ligne['description'], $ligne['quantite'], $ligne['remise_pourcentage']], array_values($caisse->get('data.lignes'))),)
5. $this->assertSame('56.00', DevisResource::apercuDesLignes($caisse->get('data.lignes'), $caisse->get('data.client_id'))->totaux['total_ttc'])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_produit_archive_ou_d_un_autre_magasin_n_est_jamais_propose`

- **Ligne** : 427
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirUneSociete()`, `ouvrirLeMagasinEnTantQueResponsable()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(SelecteurDeProduits::class)` ; `->searchTable('cable')` ; `->call('ajouterUnArticle', $autreMagasin->getKey())` ; `->call('ajouterUnArticle', $archive->getKey())` ; `Livewire::test(Caisse::class)` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $autreMagasin->getKey(), 'quantite' => 1]])` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $archive->getKey(), 'quantite' => 1]])` ; `->set('data.douchette', 'CONC-1')` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (16) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ SelecteurDeProduitsTest::ouvrirLeMagasinEnTantQueResponsable() → TestCase::ouvrirUneSociete()
3. ->assertCanSeeTableRecords([$actif])
4. ->assertCanNotSeeTableRecords([$archive, $autreMagasin])
5. ->assertCanSeeTableRecords([$actif])
6. ->assertCanNotSeeTableRecords([$archive, $autreMagasin])
7. ->assertNotified(DevisResource::PRODUIT_INTROUVABLE)
8. ->assertNotified(DevisResource::PRODUIT_INTROUVABLE)
9. ->assertSet('selection', [])
10. ->assertNotified(DevisResource::PRODUIT_INTROUVABLE)
11. ->assertNotified(DevisResource::PRODUIT_INTROUVABLE)
12. ->assertNotified('Aucun produit du magasin n\'a le code-barres ni la référence « CONC-1 ».')
13. ->assertNotified('Aucun produit du magasin n\'a le code-barres ni la référence « HDMI-1 ».')
14. $this->assertSame([], $caisse->get('data.lignes'))
15. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
16. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_tri_plus_recents_d_abord_suit_la_date_d_entree_du_produit`

- **Ligne** : 466
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirLeMagasinEnTantQueResponsable()` ; horloge : `$this->travelTo(self::aParis('2026-10-01 09:00'))` ; `$this->travelTo(self::aParis('2026-10-10 09:00'))` ; `$this->travelBack()` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(SelecteurDeProduits::class)` ; `->set('tri', SelecteurDeProduits::TRI_PLUS_RECENTS)` ; `->set('tri', 'stock_quantite desc; drop table produits')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ SelecteurDeProduitsTest::ouvrirLeMagasinEnTantQueResponsable() → TestCase::ouvrirUneSociete()
2. ->assertCanSeeTableRecords([$ancien, $recent], inOrder: true)
3. ->assertCanSeeTableRecords([$recent, $ancien], inOrder: true)
4. ->assertSet('tri', SelecteurDeProduits::TRI_PAR_NOM)
5. ->assertCanSeeTableRecords([$ancien, $recent], inOrder: true)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_nom_d_un_produit_s_affiche_echappe_dans_le_tableau_et_la_selection`

- **Ligne** : 484
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirLeMagasinEnTantQueResponsable()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(SelecteurDeProduits::class)` ; `->call('ajouterUnArticle', $piege->getKey())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ SelecteurDeProduitsTest::ouvrirLeMagasinEnTantQueResponsable() → TestCase::ouvrirUneSociete()
2. ->assertSee('&lt;script&gt;alert', escape: false)
3. ->assertDontSee('<script>alert("piège")</script>', escape: false)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_tableau_ne_s_ouvre_qu_a_qui_saisit_une_vente`

- **Ligne** : 499
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : aides : `ouvrirLeMagasinEnTantQueResponsable()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($this->membre($magasin, RoleMagasin::Observateur))`.
- **Geste** : `Livewire::test(SelecteurDeProduits::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ SelecteurDeProduitsTest::ouvrirLeMagasinEnTantQueResponsable() → TestCase::ouvrirUneSociete()
2. ->assertForbidden()
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
