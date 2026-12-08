# `tests/Feature/Filament/InventaireOuvertureResourceTest.php`

- **Sort du fichier** : adapter
- **Module** : 5 (11)
- **Objet** : Écrans des produits, des achats et du stock.
- **Tests** : 11 ; **assertions** (développées dans les aides) : 79 ; sorts : adapter 11

## `test_le_proprietaire_saisit_puis_valide_un_inventaire_depuis_ses_ecrans`

- **Ligne** : 71
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit` ; aides : `magasinDuProprietaire()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `->set('data.lignes.seconde', ['produit_id' => $tasse->id, 'produit' => [], 'quantite' => 4, 'cout_unitaire_ht' => '3.25'])` ; `->call('create')` ; `Livewire::test(ViewInventaireOuverture::class, ['record' => $inventaire->getRouteKey()])` ; `->callAction('valider')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (13) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ InventaireOuvertureResourceTest::magasinDuProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. $page->assertRedirect(InventaireOuvertureResource::getUrl('index'))
4. $this->assertSame([StatutInventaireOuverture::Brouillon, '33.00', 1], [$inventaire->statut, $inventaire->valeur_ht, Produit::query()->count()])
5. ->assertSee('Carnet A5')
6. ->assertSee('Générée à la validation')
7. ->assertHasNoActionErrors()
8. ->assertNotified("Inventaire d'ouverture {$inventaire->fresh()->numero} validé.")
9. ->assertRedirect(InventaireOuvertureResource::getUrl('view', ['record' => $inventaire]))
10. $this->assertSame(StatutInventaireOuverture::Valide, $inventaire->fresh()->statut)
11. $this->assertSame([['PRD-000001', 10, '2.0000'], ['TASSE', 4, '3.2500']], Produit::query()->orderBy('reference')->get()->map(fn (Produit $produit): array => [$produit->reference, $produit->stock_quantite, $produit->cmup_ht])->all(),)
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fiche_ecrit_le_cout_unitaire_comme_tout_prix_unitaire`

- **Ligne** : 112
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : aides : `magasinDuProprietaire()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `->call('create')` ; `Livewire::test(ViewInventaireOuverture::class, ['record' => InventaireOuverture::query()->sole()->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ InventaireOuvertureResourceTest::magasinDuProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. ->assertSee('1 234,50 €')
4. ->assertDontSee("1\u{202F}234,50")
5. ->assertSee("2\u{202F}469,00")
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_brouillon_se_corrige_depuis_sa_page_de_modification`

- **Ligne** : 136
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : aides : `magasinDuProprietaire()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerInventaireOuvertureAction::class)` ; `->handle(self::auteur(), [ ['produit' => ['nom' => 'Carnet A5', 'prix_vente_ttc' => '4.90', 'taux_tva' => '20'], 'quantite' => 10, 'cout_unitaire_ht'…` ; `Livewire::test(EditInventaireOuverture::class, ['record' => $inventaire->getRouteKey()])` ; `->set("data.lignes.{$cle}.quantite", 12)` ; `->set('data.notes', 'Recompté le soir')` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ InventaireOuvertureResourceTest::magasinDuProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. ->assertRedirect(InventaireOuvertureResource::getUrl('index'))
4. $this->assertSame([StatutInventaireOuverture::Brouillon, '24.00', 'Recompté le soir', 0], [$inventaire->statut, $inventaire->valeur_ht, $inventaire->notes, Produit::query()->count()])
5. $this->assertSame([12], LigneInventaireOuverture::query()->pluck('quantite')->all())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_brouillon_se_supprime_depuis_la_liste_et_depuis_sa_page_de_modification`

- **Ligne** : 160
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : aides : `magasinDuProprietaire()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerInventaireOuvertureAction::class)` ; `->handle(self::auteur(), [$ligne])` ; `Livewire::test(ListInventairesOuverture::class)` ; `->callTableAction('delete', $premier)` ; `Livewire::test(EditInventaireOuverture::class, ['record' => $second->getRouteKey()])` ; `->callAction('delete')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ InventaireOuvertureResourceTest::magasinDuProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasNoTableActionErrors()
3. $this->assertSame([$second->id], InventaireOuverture::query()->pluck('id')->all())
4. ->assertHasNoActionErrors()
5. ->assertRedirect(InventaireOuvertureResource::getUrl('index'))
6. $this->assertSame([0, 0, 0], [InventaireOuverture::query()->count(), LigneInventaireOuverture::query()->count(), Produit::query()->count()])
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fiche_dit_qu_un_produit_qui_ne_suit_pas_son_stock_ne_recoit_que_son_cout`

- **Ligne** : 188
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : aides : `magasinDuProprietaire()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerInventaireOuvertureAction::class)` ; `->handle(self::auteur(), [ ['produit' => ['nom' => 'Carnet A5', 'prix_vente_ttc' => '4.90', 'taux_tva' => '20', 'suivi_stock' => false], 'quantite' =…` ; `Livewire::test(ViewInventaireOuverture::class, ['record' => $inventaire->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ InventaireOuvertureResourceTest::magasinDuProprietaire() → TestCase::ouvrirUneSociete()
2. $fiche->assertSeeInOrder(['Valeur du stock HT', "15,00\u{00A0}€", 'Carnet A5', '2,00 €', '–', InventaireOuvertureResource::AIDE_SANS_SUIVI_DU_STOCK, 'Stylo bleu', '0,30 €', "15,00\u{00A0}€",])
3. $this->assertSame(1, substr_count($fiche->html(), e(InventaireOuvertureResource::AIDE_SANS_SUIVI_DU_STOCK)))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_menu_et_le_bouton_nouveau_disparaissent_apres_la_premiere_vente`

- **Ligne** : 212
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit` ; aides : `magasinDuProprietaire()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListInventairesOuverture::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ InventaireOuvertureResourceTest::magasinDuProprietaire() → TestCase::ouvrirUneSociete()
2. $this->assertTrue(InventaireOuvertureResource::shouldRegisterNavigation())
3. ->assertActionVisible('create')
4. $this->assertFalse(InventaireOuvertureResource::shouldRegisterNavigation())
5. ->assertActionHidden('create')
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_brouillon_reste_consultable_apres_la_premiere_vente_sans_se_valider`

- **Ligne** : 229
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit` ; aides : `magasinDuProprietaire()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerInventaireOuvertureAction::class)` ; `->handle(self::auteur(), [ ['produit' => ['nom' => 'Carnet A5', 'prix_vente_ttc' => '4.90', 'taux_tva' => '20'], 'quantite' => 10, 'cout_unitaire_ht'…` ; `Livewire::test(ViewInventaireOuverture::class, ['record' => $brouillon->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ InventaireOuvertureResourceTest::magasinDuProprietaire() → TestCase::ouvrirUneSociete()
2. $this->assertTrue(InventaireOuvertureResource::shouldRegisterNavigation())
3. ->assertSee('Carnet A5')
4. ->assertActionHidden('valider')
5. $this->assertSame([StatutInventaireOuverture::Brouillon, 1], [$brouillon->fresh()->statut, Produit::query()->count()])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_membre_sans_les_droits_ne_saisit_ni_ne_valide_un_inventaire`

- **Ligne** : 252
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerInventaireOuvertureAction::class)` ; `->handle($this->proprietaireDe($magasin), [ ['produit' => ['nom' => 'Carnet A5', 'prix_vente_ttc' => '4.90', 'taux_tva' => '20'], 'quantite' => 10, '…` ; `Livewire::test(ListInventairesOuverture::class)` ; `Livewire::test(ViewInventaireOuverture::class, ['record' => $brouillon->getRouteKey()])` ; `$this->get(InventaireOuvertureResource::getUrl('create', ['tenant' => $magasin]))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertActionHidden('create')
3. ->assertSee('Carnet A5')
4. ->assertActionHidden('valider')
5. ->assertForbidden()
6. $this->assertSame([1, StatutInventaireOuverture::Brouillon, 0], [InventaireOuverture::query()->count(), $brouillon->fresh()->statut, Produit::query()->count()])
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_cout_negatif_ou_demesure_est_refuse`

- **Ligne** : 286
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : DataProvider ; aides : `magasinDuProprietaire()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `->call('create')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ InventaireOuvertureResourceTest::magasinDuProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors(["lignes.{$cle}.cout_unitaire_ht" => $regle])
3. $this->assertSame(0, InventaireOuverture::query()->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_produit_deja_recu_ne_se_choisit_pas`

- **Ligne** : 308
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit`, `Fournisseur` ; aides : `magasinDuProprietaire()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), app(CreerFactureAchatAction::class)->handle(self::auteur(), Fournisseur::factory()->create(), [['produit_id' => $cable->id, …` ; `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), Fournisseur::factory()->create(), [['produit_id' => $cable->id, 'quantite' => 2, 'prix_unitaire_ht' => 1]], ['date_facture' …` ; `->call('create')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ InventaireOuvertureResourceTest::magasinDuProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors(["lignes.{$cle}.produit_id" => fn (array $reglesEnEchec, array $messages): bool => $messages === ['Choisissez un produit du magasin jamais reçu.']])
3. $this->assertSame(0, InventaireOuverture::query()->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_produit_choisi_sur_une_seconde_ligne_rejoint_sa_ligne`

- **Ligne** : 328
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit` ; aides : `magasinDuProprietaire()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `->set('data.lignes.seconde', ['produit_id' => null, 'produit' => [], 'quantite' => 2, 'cout_unitaire_ht' => '3.00'])` ; `->set('data.lignes.seconde.produit_id', $tasse->id)` ; `->call('create')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ InventaireOuvertureResourceTest::magasinDuProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertNotified('« Tasse » était déjà sur une ligne de cet inventaire, qui n\'a qu\'une ligne par produit : sa quantité passe à 6. Vérifiez son coût unitaire.')
3. $this->assertSame([[$tasse->id, 6, '3.25']], array_map(fn (array $ligne): array => [$ligne['produit_id'], $ligne['quantite'], $ligne['cout_unitaire_ht']], array_values($page->get('data.lignes'))))
4. ->assertHasNoFormErrors()
5. $this->assertSame([[$tasse->id, 6]], InventaireOuverture::query()->sole()->lignes->map(fn ($ligne): array => [$ligne->produit_id, $ligne->quantite])->all())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
