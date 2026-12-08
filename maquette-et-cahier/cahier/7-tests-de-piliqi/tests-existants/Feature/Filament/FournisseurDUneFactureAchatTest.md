# `tests/Feature/Filament/FournisseurDUneFactureAchatTest.php`

- **Sort du fichier** : adapter
- **Module** : 5 (4)
- **Objet** : Écrans des produits, des achats et du stock.
- **Tests** : 4 ; **assertions** (développées dans les aides) : 31 ; sorts : adapter 4

## `test_le_fournisseur_d_un_autre_magasin_de_la_societe_est_propose_et_accepte_a_la_creation`

- **Ligne** : 57
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `User`, `Produit` ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(CreateFactureAchat::class)` ; `->fillForm($this->saisie($fournisseur, $produit))` ; `->call('create')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. ->assertFormFieldExists('fournisseur_id', fn (Select $champ): bool => array_keys($champ->getOptions()) === [$fournisseur->id] && ! array_key_exists($deMarseille->id, $champ->getOptions()))
4. ->assertHasNoFormErrors()
5. $this->assertSame([$fournisseur->id, $this->lyon2->id], [$facture->fournisseur_id, $facture->magasin_id])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_fournisseur_d_un_autre_magasin_de_la_societe_est_accepte_a_la_modification`

- **Ligne** : 77
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `User`, `Fournisseur`, `Produit` ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), $ancien, [['produit_id' => $produit->id, 'quantite' => 5]], ['date_facture' => '2026-10-09'])` ; `Livewire::test(EditFactureAchat::class, ['record' => $brouillon->getRouteKey()])` ; `->fillForm(['fournisseur_id' => $nouveau->id, 'date_facture' => '2026-10-09'])` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. ->assertHasNoFormErrors()
4. $this->assertSame($nouveau->id, $brouillon->fresh()?->fournisseur_id)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_fournisseur_d_une_autre_societe_forge_est_refuse_a_la_creation_et_a_la_modification`

- **Ligne** : 98
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `User`, `Fournisseur`, `Produit` ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(CreateFactureAchat::class)` ; `->fillForm($this->saisie($deMarseille, $produit))` ; `->call('create')` ; `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), $local, [['produit_id' => $produit->id, 'quantite' => 5]], ['date_facture' => '2026-10-09'])` ; `Livewire::test(EditFactureAchat::class, ['record' => $brouillon->getRouteKey()])` ; `->fillForm(['fournisseur_id' => $deMarseille->id, 'date_facture' => '2026-10-09'])` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. ->assertHasFormErrors(['fournisseur_id' => 'exists'])
4. $this->assertSame(0, FactureAchat::query()->count())
5. ->assertHasFormErrors(['fournisseur_id' => 'exists'])
6. $this->assertSame($local->id, $brouillon->fresh()?->fournisseur_id)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_fournisseur_archive_dans_un_autre_magasin_n_est_plus_propose_mais_reste_celui_de_sa_facture`

- **Ligne** : 126
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; fabriques : `User`, `Fournisseur`, `Produit` ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), $fournisseur, [['produit_id' => $produit->id, 'quantite' => 5]], ['date_facture' => '2026-10-09'])` ; `$this->archiverLeFournisseurDeLaSociete($fournisseur)` ; `$this->saisirDans($this->lyon2)` ; `Livewire::test(CreateFactureAchat::class)` ; `->fillForm($this->saisie($fournisseur, $produit))` ; `->call('create')` ; `Livewire::test(EditFactureAchat::class, ['record' => $brouillon->getRouteKey()])` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. ->assertFormFieldExists('fournisseur_id', fn (Select $champ): bool => array_keys($champ->getOptions()) === [$autre->id])
4. ->assertHasFormErrors(['fournisseur_id' => 'exists'])
5. ->assertFormFieldExists('fournisseur_id', fn (Select $champ): bool => $champ->getOptionLabel() === 'Grossiste fermé')
6. ->assertHasNoFormErrors()
7. $this->assertSame(1, FactureAchat::query()->count())
8. $this->assertSame($fournisseur->id, $brouillon->fresh()?->fournisseur_id)
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
