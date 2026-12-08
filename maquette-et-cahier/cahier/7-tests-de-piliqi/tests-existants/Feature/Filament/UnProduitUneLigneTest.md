# `tests/Feature/Filament/UnProduitUneLigneTest.php`

- **Sort du fichier** : adapter
- **Module** : 6 (19)
- **Objet** : Écrans des ventes, paiements, avoirs, caisse et clôtures.
- **Tests** : 19 ; **assertions** (développées dans les aides) : 124 ; sorts : adapter 19

## `test_une_nouvelle_facture_un_nouveau_devis_et_la_caisse_s_ouvrent_sans_ligne`

- **Ligne** : 88
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-27 10:00:00'))` ; comptes : `$this->connecter(self::responsableDeTest($this->magasin))`.
- **Geste** : `Livewire::test(CreateFacture::class)` ; `Livewire::test(CreateDevis::class)` ; `Livewire::test(Caisse::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertSet('data.lignes', [])
3. ->assertSet('data.lignes', [])
4. ->assertSet('data.lignes', [])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_chaque_clic_sur_un_produit_ajoute_un_a_sa_quantite_choisie`

- **Ligne** : 99
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-27 10:00:00'))` ; comptes : `$this->connecter(self::responsableDeTest($this->magasin))`.
- **Geste** : `Livewire::test(SelecteurDeProduits::class)` ; `->call('ajouterUnArticle', $cable->getKey())` ; `->call('retirer', $cable->getKey())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertSet('selection', [['produit_id' => $cable->getKey(), 'quantite' => 3]])
3. ->assertSee('Ajouter le produit')
4. ->assertSet('selection', [])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_second_envoi_de_la_selection_n_ajoute_pas_les_produits_deux_fois`

- **Ligne** : 120
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-27 10:00:00'))` ; comptes : `$this->connecter(self::responsableDeTest($this->magasin))`.
- **Geste** : `Livewire::test(SelecteurDeProduits::class)` ; `->call('ajouterUnArticle', $cable->getKey())` ; `->call('ajouterLaSelection')` ; `Livewire::test(CreateFacture::class)` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $cable->getKey(), 'quantite' => 1]], $envoi)` ; `->call('selectionAjoutee', 'un-autre-envoi')` ; `->call('selectionAjoutee', $envoi)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $tableau->assertDispatched(SelecteurDeProduits::EVENEMENT, selection: [['produit_id' => $cable->getKey(), 'quantite' => 1]], envoi: $envoi)
3. ->assertDispatched(SelecteurDeProduits::SELECTION_AJOUTEE, envoi: $envoi)
4. $this->assertSame([['Câble', 1, '0']], self::lignes($page->get('data.lignes')))
5. ->assertSet('selection', [['produit_id' => $cable->getKey(), 'quantite' => 1]])
6. ->assertSet('selection', [])
7. $this->assertNotSame($envoi, $tableau->get('envoi'))
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_apres_un_refus_de_la_page_la_selection_reste_et_le_reste_s_ajoute`

- **Ligne** : 149
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Produit`, `Client` ; aides : `ouvrirUneSociete()`, `responsableDeTest()`, `vendeurQuiVoitToutesLesFactures()` ; horloge : `$this->travelTo(self::aParis('2026-10-27 10:00:00'))` ; comptes : `$this->connecter(self::responsableDeTest($this->magasin))` ; `$this->connecter($this->vendeurQuiVoitToutesLesFactures())`.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [ ['produit_id' => $cable->getKey(), 'quantite' => 1, 'remise_pourcentage' => '10'], ])` ; `Livewire::test(SelecteurDeProduits::class)` ; `->call('ajouterUnArticle', $bougie->getKey())` ; `->call('ajouterUnArticle', $cable->getKey())` ; `->call('ajouterLaSelection')` ; `Livewire::test(EditFacture::class, ['record' => $brouillon->getRouteKey()])` ; `->call('recevoirLesProduitsChoisis', $tableau->get('selection'), $envoi)` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertNotified('« Câble » a une remise sur sa ligne : demandez à un responsable de changer sa quantité.')
3. ->assertNotDispatched(SelecteurDeProduits::SELECTION_AJOUTEE)
4. $tableau->assertSet('selection', [['produit_id' => $bougie->getKey(), 'quantite' => 2], ['produit_id' => $cable->getKey(), 'quantite' => 1]])
5. ->assertDispatched(SelecteurDeProduits::EVENEMENT, selection: [['produit_id' => $bougie->getKey(), 'quantite' => 2]], envoi: $envoi)
6. ->assertDispatched(SelecteurDeProduits::SELECTION_AJOUTEE, envoi: $envoi)
7. $this->assertSame([['Câble', 1, '10'], ['Bougie', 2, '0']], self::lignes($page->get('data.lignes')))
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_meme_produit_ajoute_deux_fois_donne_une_seule_ligne`

- **Ligne** : 199
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp, DataProvider ; fabriques : `Produit` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-27 10:00:00'))` ; comptes : `$this->connecter(self::responsableDeTest($this->magasin))`.
- **Geste** : `Livewire::test($page)` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $cable->getKey(), 'quantite' => 1], ['produit_id' => $chargeur->getKey(), 'quantite' => 1]])` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $cable->getKey(), 'quantite' => 1]])` ; `->set('data.douchette', '3760000000017')` ; `->call('scannerUneReference')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertNotified('Déjà sur une ligne : « Câble » (3), sa quantité a augmenté.')
3. $this->assertSame([['Câble', 3, '0'], ['Chargeur', 1, '0']], self::lignes($formulaire->get('data.lignes')))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_l_autorisation_l_ajout_a_une_ligne_remisee_ou_a_un_autre_prix_est_refuse`

- **Ligne** : 220
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Produit`, `Client` ; aides : `ouvrirUneSociete()`, `responsableDeTest()`, `vendeurQuiVoitToutesLesFactures()` ; horloge : `$this->travelTo(self::aParis('2026-10-27 10:00:00'))` ; comptes : `$this->connecter(self::responsableDeTest($this->magasin))` ; `$this->connecter($this->vendeurQuiVoitToutesLesFactures())`.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [ ['produit_id' => $cable->getKey(), 'quantite' => 1, 'remise_pourcentage' => '10'], ['produit_…` ; `Livewire::test(EditFacture::class, ['record' => $brouillon->getRouteKey()])` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $cable->getKey(), 'quantite' => 1]])` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $chargeur->getKey(), 'quantite' => 1]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertNotified('« Câble » a une remise sur sa ligne : demandez à un responsable de changer sa quantité.')
3. ->assertNotified('« Chargeur » est sur sa ligne au prix enregistré sur ce brouillon, différent de celui de sa fiche : demandez à un responsable de changer sa quantité.')
4. $this->assertSame([['Câble', 1, '10'], ['Chargeur', 1, '0']], self::lignes($page->get('data.lignes')))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_l_autorisation_une_ligne_au_prix_d_une_fiche_changee_reprend_le_prix_du_catalogue`

- **Ligne** : 249
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp, DataProvider ; fabriques : `Client` ; aides : `ouvrirUneSociete()`, `responsableDeTest()`, `membre()` ; horloge : `$this->travelTo(self::aParis('2026-10-27 10:00:00'))` ; comptes : `$this->connecter(self::responsableDeTest($this->magasin))` ; `$this->connecter($this->membre($this->magasin, RoleMagasin::Vendeur))`.
- **Geste** : `Livewire::test($page)` ; `->fillForm(['client_id' => Client::factory()->create()->id])` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $cable->getKey(), 'quantite' => 1]])` ; `->call('create')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertNotified('Déjà sur une ligne : « Câble » (2) au prix du catalogue d\'aujourd\'hui, 12,00 €, sa quantité a augmenté.')
3. ->assertHasNoFormErrors()
4. $this->assertSame([[2, '12.00']], array_map(fn (array $ligne): array => [$ligne['quantite'], $ligne['prix_unitaire_ttc']], array_values($formulaire->get('data.lignes'))))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sur_un_brouillon_rouvert_une_ligne_ajoutee_au_prix_d_une_fiche_changee_reprend_le_prix_du_catalogue`

- **Ligne** : 287
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp, DataProvider ; fabriques : `Produit`, `Client` ; aides : `ouvrirUneSociete()`, `responsableDeTest()`, `membre()` ; horloge : `$this->travelTo(self::aParis('2026-10-27 10:00:00'))` ; comptes : `$this->connecter(self::responsableDeTest($this->magasin))` ; `$this->connecter($vendeur)`.
- **Geste** : `->handle($vendeur, Client::factory()->create(), [['produit_id' => $chargeur->getKey(), 'quantite' => 1]])` ; `Livewire::test($page, ['record' => $document->getRouteKey()])` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $cable->getKey(), 'quantite' => 1]])` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertNotified('Déjà sur une ligne : « Câble » (2) au prix du catalogue d\'aujourd\'hui, 12,00 €, sa quantité a augmenté.')
3. ->assertHasNoFormErrors()
4. $this->assertSame([['Chargeur', 1, '20.00'], ['Câble', 2, '12.00']], $document->fresh()->lignes->map(fn ($ligne): array => [$ligne->description, $ligne->quantite, $ligne->prix_unitaire_ttc])->all())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_ligne_reprise_du_devis_ne_change_de_quantite_qu_avec_l_autorisation`

- **Ligne** : 322
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Client` ; aides : `ouvrirUneSociete()`, `responsableDeTest()`, `vendeurQuiVoitToutesLesFactures()` ; horloge : `$this->travelTo(self::aParis('2026-10-27 10:00:00'))` ; comptes : `$this->connecter(self::responsableDeTest($this->magasin))` ; `$this->connecter($this->vendeurQuiVoitToutesLesFactures())`.
- **Geste** : `app(AccepterDevisAction::class)` ; `->handle(self::auteur(), app(EmettreDevisAction::class)->handle(self::auteur(), app(CreerDevisAction::class)->handle(self::auteur(), Client::factory(…` ; `app(EmettreDevisAction::class)` ; `->handle(self::auteur(), app(CreerDevisAction::class)->handle(self::auteur(), Client::factory()->create(), [['produit_id' => $cable->getKey(), 'quant…` ; `app(CreerDevisAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [['produit_id' => $cable->getKey(), 'quantite' => 2]])` ; `app(CreerFactureDepuisDevisAction::class)` ; `->handle(self::auteur(), $devis)` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertSame([['Câble', 3, '0']], self::lignes($autorise->get('data.lignes')))
3. ->assertNotified('« Câble » est sur une ligne reprise du devis accepté par le client : demandez à un responsable de changer sa quantité.')
4. $this->assertSame([['Câble', 2, '0']], self::lignes($page->get('data.lignes')))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_ajout_pendant_la_frappe_d_une_quantite_ne_cree_pas_de_seconde_ligne`

- **Ligne** : 344
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-27 10:00:00'))` ; comptes : `$this->connecter(self::responsableDeTest($this->magasin))`.
- **Geste** : `Livewire::test(Caisse::class)` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $cable->getKey(), 'quantite' => 1]])` ; `->set("data.lignes.{$cle}.quantite", '')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertNotified('Terminez d\'abord la ligne « Câble » : sa quantité, son prix ou sa remise n\'est pas encore un nombre valable.')
3. $this->assertCount(1, $caisse->get('data.lignes'))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_apres_un_changement_du_prix_de_la_fiche_l_article_ajoute_rejoint_sa_ligne_au_nouveau_prix`

- **Ligne** : 362
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `responsableDeTest()`, `membre()` ; horloge : `$this->travelTo(self::aParis('2026-10-27 10:00:00'))` ; comptes : `$this->connecter(self::responsableDeTest($this->magasin))` ; `$this->connecter($this->membre($this->magasin, RoleMagasin::Vendeur))`.
- **Geste** : `Livewire::test(Caisse::class)` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $cable->getKey(), 'quantite' => 1]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertSame([[2, '12.00']], array_map(fn (array $ligne): array => [$ligne['quantite'], $ligne['prix_unitaire_ttc']], $ligne))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_completer_une_ligne_n_inscrit_rien_au_journal_des_evenements`

- **Ligne** : 379
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-27 10:00:00'))` ; comptes : `$this->connecter(self::responsableDeTest($this->magasin))`.
- **Geste** : `Livewire::test(Caisse::class)` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $cable->getKey(), 'quantite' => 1]])` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $cable->getKey(), 'quantite' => 2]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertSame($avant, $this->evenementsDuMagasin())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_service_n_a_qu_une_ligne_par_prix_et_par_taux`

- **Ligne** : 401
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Service (auPrixDe)`, `Service`, `Client` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-27 10:00:00'))` ; comptes : `$this->connecter(self::responsableDeTest($this->magasin))`.
- **Geste** : `Livewire::test(CreateFacture::class)` ; `->fillForm(['client_id' => Client::factory()->create()->id])` ; `->callFormComponentAction('ajouterUnServiceAction', 'ajouterUnService', data: ['services' => [$service->id]])` ; `->set("data.lignes.{$premiere}.prix_unitaire_ttc", '60.00')` ; `->set("data.lignes.{$seconde}.prix_unitaire_ttc", '60.00')` ; `->call('create')` ; `->set("data.lignes.{$seconde}.prix_unitaire_ttc", '80.00')` ; `->call('reunirLesLignesIdentiques')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertSame([['Pose', 2, '0'], ['Réparation', 1, '0'], ['Réparation', 1, '0']], self::lignes($page->get('data.lignes')))
3. ->assertHasFormErrors(['lignes'])
4. $this->assertSame(0, Facture::query()->count())
5. ->assertHasNoFormErrors()
6. $this->assertSame([['Pose', 2], ['Réparation', 1], ['Réparation', 1]], Facture::query()->sole()->lignes->map(fn ($ligne): array => [$ligne->description, $ligne->quantite])->all())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_ligne_devenue_identique_a_une_autre_est_reunie_a_l_ecran`

- **Ligne** : 435
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Service`, `Service (auPrixDe)`, `Client` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-27 10:00:00'))` ; comptes : `$this->connecter(self::responsableDeTest($this->magasin))`.
- **Geste** : `Livewire::test(CreateFacture::class)` ; `->fillForm(['client_id' => Client::factory()->create()->id])` ; `->callFormComponentAction('ajouterUnServiceAction', 'ajouterUnService', data: ['services' => [$service->id]])` ; `->set("data.lignes.{$premiere}.prix_unitaire_ttc", '60.00')` ; `->set("data.lignes.{$premiere}.quantite", 2)` ; `->set("data.lignes.{$seconde}.prix_unitaire_ttc", '60.00')` ; `->set("data.lignes.{$troisieme}.prix_unitaire_ttc", '60.00')` ; `->set("data.lignes.{$troisieme}.remise_pourcentage", '10')` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertNotified('« Réparation » : ses lignes au même prix sont réunies (quantité 3).')
3. $this->assertSame([$premiere, array_keys($page->get('data.lignes'))[1], $troisieme], array_keys($page->get('data.lignes')))
4. $this->assertSame([['Réparation', 3, '0'], ['Pose', 1, '0'], ['Réparation', 1, '10']], self::lignes($page->get('data.lignes')))
5. $this->assertSame($avant, $this->evenementsDuMagasin())
6. ->assertHasFormErrors(['lignes'])
7. ->assertHasNoFormErrors()
8. $this->assertSame([['Réparation', 4], ['Pose', 1]], Facture::query()->sole()->lignes->map(fn ($ligne): array => [$ligne->description, $ligne->quantite])->all())
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_seule_une_ligne_de_service_demande_la_reunion_une_fois_son_prix_saisi`

- **Ligne** : 473
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Service`, `Client` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-27 10:00:00'))` ; comptes : `$this->connecter(self::responsableDeTest($this->magasin))`.
- **Geste** : `Livewire::test(CreateFacture::class)` ; `->fillForm(['client_id' => Client::factory()->create()->id])` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $cable->getKey(), 'quantite' => 1]])` ; `->callFormComponentAction('ajouterUnServiceAction', 'ajouterUnService', data: ['services' => [$reparation->id]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertSame(0, substr_count($page->html(), 'x-on:change="$wire.reunirLesLignesIdentiques()"'))
3. $this->assertSame(3, substr_count($page->html(), 'x-on:change="$wire.reunirLesLignesIdentiques()"'))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_service_refuse_garde_la_fenetre_ouverte_avec_ses_cases`

- **Ligne** : 496
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Service (auPrixDe)`, `Client` ; aides : `ouvrirUneSociete()`, `responsableDeTest()`, `vendeurQuiVoitToutesLesFactures()` ; horloge : `$this->travelTo(self::aParis('2026-10-27 10:00:00'))` ; comptes : `$this->connecter(self::responsableDeTest($this->magasin))` ; `$this->connecter($this->vendeurQuiVoitToutesLesFactures())`.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [ ['service_id' => $pose->id, 'quantite' => 1, 'remise_pourcentage' => '10'], ])` ; `Livewire::test(EditFacture::class, ['record' => $brouillon->getRouteKey()])` ; `->set('mountedFormComponentActionsData.0.services', [$livraison->id])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertNotified('« Pose » a une remise sur sa ligne : demandez à un responsable de changer sa quantité.')
3. ->assertFormComponentActionMounted('ajouterUnServiceAction', 'ajouterUnService')
4. ->assertFormComponentActionDataSet(['services' => [$livraison->id, $pose->id]])
5. $this->assertSame([['Pose', 1, '10']], self::lignes($page->get('data.lignes')))
6. ->assertHasNoFormComponentActionErrors()
7. $this->assertSame([['Pose', 1, '10'], ['Livraison', 1, '0']], self::lignes($page->get('data.lignes')))
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_dans_une_societe_de_services_cocher_un_service_deja_present_ajoute_un_a_sa_quantite`

- **Ligne** : 524
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Service (auPrixDe)` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-27 10:00:00'))` ; comptes : `$this->connecter(self::responsableDeTest($this->magasin))`.
- **Geste** : `Livewire::test(Caisse::class)` ; `->callFormComponentAction('ajouterUnServiceAction', 'ajouterUnService', data: ['services' => [$pose->id]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->assertSame([['Pose', 2, '0']], self::lignes($caisse->get('data.lignes')))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_produit_d_un_autre_magasin_force_dans_une_ligne_est_refuse`

- **Ligne** : 541
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Client` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-27 10:00:00'))` ; comptes : `$this->connecter(self::responsableDeTest($this->magasin))`.
- **Geste** : `app(TenantContext::class)` ; `->set($this->magasin)` ; `Livewire::test(CreateFacture::class)` ; `->fillForm(['client_id' => Client::factory()->create()->id])` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $cable->getKey(), 'quantite' => 1]])` ; `->set("data.lignes.{$cle}.produit_id", $ailleurs->getKey())` ; `->call('create')` ; `->set("data.lignes.{$cle}.produit_id", 'abc')` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. ->assertHasFormErrors(["lignes.{$cle}.produit_id" => 'exists'])
4. $this->assertSame(0, Facture::query()->count())
5. ->assertHasFormErrors(["lignes.{$cle}.produit_id"])
6. $this->assertSame([DevisResource::PRODUIT_INTROUVABLE], $page->errors()->get("data.lignes.{$cle}.produit_id"))
7. $this->assertSame(0, Facture::query()->count())
8. ->assertHasFormErrors(["lignes.{$cleALaCaisse}.produit_id"])
9. $this->assertSame(0, Facture::query()->count())
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_brouillon_rouvert_garde_ses_lignes`

- **Ligne** : 579
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; fabriques : `Service`, `Client` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-27 10:00:00'))` ; comptes : `$this->connecter(self::responsableDeTest($this->magasin))`.
- **Geste** : `app(CreerDevisAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [ ['service_id' => $reparation->id, 'quantite' => 1, 'prix_unitaire_ttc' => '60.00', 'taux_tva'…` ; `Livewire::test(EditDevis::class, ['record' => $devis->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertSame(['60.00', '80.00'], array_column(array_values($page->get('data.lignes')), 'prix_unitaire_ttc'))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
