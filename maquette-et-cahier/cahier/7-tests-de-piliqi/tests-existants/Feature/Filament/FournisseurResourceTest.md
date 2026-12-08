# `tests/Feature/Filament/FournisseurResourceTest.php`

- **Sort du fichier** : adapter
- **Module** : 4 (24)
- **Objet** : Écrans des clients, des fournisseurs et des services.
- **Tests** : 24 ; **assertions** (développées dans les aides) : 152 ; sorts : adapter 24

## `test_le_siret_d_un_autre_fournisseur_du_magasin_est_refuse`

- **Ligne** : 68
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(CreateFournisseur::class)` ; `->fillForm(['nom' => 'Grossiste B', 'siret' => '12121212000012'])` ; `->call('create')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FournisseurResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors(['siret' => self::siretPris()])
3. $this->assertSame(1, Fournisseur::query()->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_siret_d_un_fournisseur_archive_est_refuse`

- **Ligne** : 81
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `$this->archiverLeFournisseurDeLaSociete(Fournisseur::factory()->create(['siret' => '12121212000012']))` ; `Livewire::test(CreateFournisseur::class)` ; `->fillForm(['nom' => 'Grossiste B', 'siret' => '12121212000012'])` ; `->call('create')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FournisseurResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors(['siret' => self::siretPris()])
3. $this->assertSame(1, Fournisseur::withTrashed()->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_modification_refuse_le_siret_d_un_autre_fournisseur_et_garde_le_sien`

- **Ligne** : 94
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(EditFournisseur::class, ['record' => $fournisseur->getRouteKey()])` ; `->fillForm(['siret' => '12121212000012'])` ; `->call('save')` ; `->fillForm(['nom' => 'Grossiste renommé'])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FournisseurResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors(['siret' => self::siretPris()])
3. ->assertHasNoFormErrors()
4. $this->assertSame(['Grossiste renommé', '98765432100019'], [$fournisseur->fresh()->nom, $fournisseur->fresh()->siret])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_siret_d_un_fournisseur_d_une_autre_societe_est_accepte`

- **Ligne** : 116
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `Fournisseur` ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(CreateFournisseur::class)` ; `->fillForm(['nom' => 'Grossiste A', 'siret' => '12121212000012'])` ; `->call('create')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FournisseurResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
3. ->assertHasNoFormErrors()
4. $this->assertSame(1, Fournisseur::query()->where('siret', '12121212000012')->count())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_siret_qui_ne_compte_pas_14_chiffres_est_refuse`

- **Ligne** : 130
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(CreateFournisseur::class)` ; `->fillForm(['nom' => 'Grossiste A', 'siret' => '1212121200001'])` ; `->call('create')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FournisseurResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors(['siret' => 'Le SIRET compte 14 chiffres, sans espace.'])
3. $this->assertSame(0, Fournisseur::query()->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_numero_de_tva_sans_le_code_du_pays_est_refuse`

- **Ligne** : 142
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(CreateFournisseur::class)` ; `->fillForm(['nom' => 'Grossiste A', 'numero_tva' => '32 123 456 789'])` ; `->call('create')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FournisseurResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors(['numero_tva' => 'Le n° de TVA commence par les deux lettres du pays (FR...), suivies de 2 à 13 chiffres ou lettres ; les espaces, points et tirets ne comptent pas.'])
3. $this->assertSame(0, Fournisseur::query()->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_numero_de_tva_s_enregistre_sans_separateurs`

- **Ligne** : 158
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(CreateFournisseur::class)` ; `->fillForm(['nom' => 'Brasserie de Namur', 'numero_tva' => 'be 0123.456.789'])` ; `->call('create')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FournisseurResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. $this->assertDatabaseHas('fournisseurs', ['nom' => 'Brasserie de Namur', 'numero_tva' => 'BE0123456789'])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_numero_de_tva_de_l_entreprise_du_magasin_est_refuse`

- **Ligne** : 174
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($proprietaire)`.
- **Geste** : `Livewire::test(CreateFournisseur::class)` ; `->fillForm(['nom' => 'Ma Boutique Lyon', 'numero_tva' => 'FR88100000009'])` ; `->call('create')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors(['numero_tva' => fn (array $reglesEnEchec, array $messages): bool => $messages === ['Ce n° de TVA est celui de votre propre entreprise : un achat entre magasins d\'une même société n\'est pas un achat.']])
3. $this->assertSame(0, Fournisseur::query()->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_numero_de_tva_au_format_est_accepte`

- **Ligne** : 189
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(CreateFournisseur::class)` ; `->fillForm(['nom' => 'Grossiste A', 'numero_tva' => 'FR56121212120'])` ; `->call('create')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FournisseurResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. $this->assertDatabaseHas('fournisseurs', ['nom' => 'Grossiste A', 'numero_tva' => 'FR56121212120'])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_siret_d_un_etablissement_de_l_entreprise_du_magasin_est_refuse`

- **Ligne** : 204
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($proprietaire)` ; constantes lues : `MESSAGE_PROPRE_ENTREPRISE`.
- **Geste** : `Livewire::test(CreateFournisseur::class)` ; `->fillForm(['nom' => 'Ma Boutique Lyon', 'siret' => '10000000900025'])` ; `->call('create')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors(['siret' => fn (array $reglesEnEchec, array $messages): bool => $messages === [self::MESSAGE_PROPRE_ENTREPRISE]])
3. $this->assertSame(0, Fournisseur::query()->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_siret_d_un_fournisseur_d_un_autre_magasin_de_la_societe_est_refuse`

- **Ligne** : 224
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : aides : `fournisseurCreeDans()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->archiverLeFournisseurDeLaSociete($this->fournisseurCreeDans($lyon1, ['siret' => '98765432100019']))` ; `Livewire::test(CreateFournisseur::class)` ; `->fillForm(['nom' => 'Grossiste B', 'siret' => $siret])` ; `->call('create')` ; `Livewire::test(EditFournisseur::class, ['record' => $propre->getRouteKey()])` ; `->fillForm(['siret' => $siret])` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FournisseurResourceTest::lyonEtSesDeuxMagasins() → TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors(['siret' => self::siretPris()])
3. ->assertHasFormErrors(['siret' => self::siretPris()])
4. $this->assertSame(3, Fournisseur::withTrashed()->count())
5. $this->assertNull($propre->fresh()->siret)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_modification_garde_son_propre_siret_et_ne_garde_que_lui`

- **Ligne** : 252
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : aides : `fournisseurCreeDans()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(EditFournisseur::class, ['record' => $fiche->getRouteKey()])` ; `->fillForm(['siret' => '12121212000012', 'telephone' => '0400000000'])` ; `->call('save')` ; `->fillForm(['siret' => '98765432100019'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FournisseurResourceTest::lyonEtSesDeuxMagasins() → TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. ->assertHasFormErrors(['siret' => self::siretPris()])
4. $this->assertSame(['12121212000012', '0400000000'], [$fiche->fresh()->siret, $fiche->fresh()->telephone])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_fournisseur_d_un_autre_magasin_de_la_societe_se_modifie_depuis_ce_magasin_sans_s_archiver`

- **Ligne** : 278
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : aides : `fournisseurCreeDans()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(EditFournisseur::class, ['record' => $fiche->getRouteKey()])` ; `->fillForm(['telephone' => '0400000000'])` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FournisseurResourceTest::lyonEtSesDeuxMagasins() → TestCase::ouvrirUneSociete()
2. ->assertSuccessful()
3. ->assertActionDoesNotExist('archiver')
4. ->assertHasNoFormErrors()
5. $this->assertSame(['0400000000', $lyon1->id, $lyon2->id], [$modifiee->telephone, $modifiee->cree_dans_magasin_id, $modifiee->modifie_dans_magasin_id])
6. $this->assertNotSoftDeleted($fiche)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_page_de_modification_ne_garde_ni_les_auteurs_ni_le_magasin_des_ecritures_de_la_fiche`

- **Ligne** : 306
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : aides : `fournisseurCreePar()`, `membre()`, `fournisseurModifiePar()`, `responsable()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(EditFournisseur::class, ['record' => $fiche->getRouteKey()])` ; `->fillForm(['ville' => 'Villeurbanne'])` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FournisseurResourceTest::lyonEtSesDeuxMagasins() → TestCase::ouvrirUneSociete()
2. ->assertSuccessful()
3. ->assertFormSet(['nom' => 'Grossiste Lyonnais', 'telephone' => '04 72 00 00 00'])
4. $this->assertSame([], array_values(array_diff(array_map(strval(...), array_keys($valeurs)), $champs)), "L'état « {$propriete} » de la page ne garde que les champs de la fiche.") ⟵ TestCase::assertQueLaPageNeGardeQueLesChampsDuFournisseur()
5. $this->assertNotContains($magasin, $valeurs) ⟵ TestCase::assertQueLaPageNeGardeQueLesChampsDuFournisseur()
6. $this->assertNotContains((string) $magasin, $valeurs) ⟵ TestCase::assertQueLaPageNeGardeQueLesChampsDuFournisseur()
7. $this->assertStringNotContainsString($absent, $html) ⟵ TestCase::assertQueLaPageNeGardeQueLesChampsDuFournisseur()
8. $this->assertQueLaPageNeGardeQueLesChampsDuFournisseur($page, [$lyon1->id], ['Odile Marchand', 'Victor Renaud', 'Lyon 1'])
9. ->assertHasNoFormErrors()
10. $this->assertSame(['Villeurbanne', 'Grossiste Lyonnais', '04 72 00 00 00', $lyon1->id, $lyon2->id, $vendeur->id], [$modifiee->ville, $modifiee->nom, $modifiee->telephone, $modifiee->cree_dans_magasin_id, $modifiee->modifie_dans_magasin_id, $modifiee->modifie_par],)
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sauvegarder_sans_rien_changer_depuis_un_autre_magasin_n_ecrit_rien`

- **Ligne** : 339
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : aides : `membre()`, `fournisseurCreePar()`, `responsable()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 10:10:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(EditFournisseur::class, ['record' => $fiche->getRouteKey()])` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FournisseurResourceTest::lyonEtSesDeuxMagasins() → TestCase::ouvrirUneSociete()
2. ->assertSuccessful()
3. ->assertHasNoFormErrors()
4. ->assertRedirect(FournisseurResource::getUrl('index'))
5. $this->assertSame($avant, $this->instantaneDesTables('fournisseurs', 'journal_audit'))
6. $this->assertSame([$odile->id, 'Odile Marchand', $lyon1->id], [$relue->modifie_par, $relue->modifie_par_nom, $relue->modifie_dans_magasin_id])
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_page_d_un_fournisseur_d_une_autre_societe_repond_404`

- **Ligne** : 366
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : aides : `ouvrirUneSociete()`, `fournisseurCreeDans()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsableDeLyon2)` ; `$this->actingAs($responsableDeMarseille)`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FournisseurResourceTest::lyonEtSesDeuxMagasins() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. ->assertSuccessful()
4. ->assertNotFound()
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_liste_montre_les_fournisseurs_de_la_societe_et_jamais_ceux_d_une_autre`

- **Ligne** : 389
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : aides : `ouvrirUneSociete()`, `fournisseurCreeDans()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListFournisseurs::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FournisseurResourceTest::lyonEtSesDeuxMagasins() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. ->assertCanSeeTableRecords([$deLyon1, $deLyon2])
4. ->assertCanNotSeeTableRecords([$deMarseille])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_refus_du_siret_pris_dit_de_demander_a_la_societe_sans_nommer_aucun_magasin`

- **Ligne** : 408
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : aides : `fournisseurCreeDans()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(CreateFournisseur::class)` ; `->fillForm(['nom' => 'Grossiste B', 'siret' => '12121212000012'])` ; `->call('create')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FournisseurResourceTest::lyonEtSesDeuxMagasins() → TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors(['siret' => fn (array $reglesEnEchec, array $messages): bool => $messages === [$message]])
3. $this->assertSame($message, DoublonDUneFiche::SIRET_PRIS)
4. $this->assertStringNotContainsStringIgnoringCase('lyon', implode(' ', $page->errors()->get('data.siret')))
5. $this->assertStringNotContainsStringIgnoringCase('magasin', DoublonDUneFiche::SIRET_PRIS)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_page_d_un_fournisseur_n_offre_aucun_archivage`

- **Ligne** : 429
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(EditFournisseur::class, ['record' => $fournisseur->getRouteKey()])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FournisseurResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertSuccessful()
3. ->assertActionDoesNotExist('archiver')
4. $this->assertNotSoftDeleted($fournisseur)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_liste_ne_montre_pas_les_fournisseurs_archives_et_n_offre_ni_archivage_ni_restauration`

- **Ligne** : 447
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `$this->archiverLeFournisseurDeLaSociete($archive)` ; `Livewire::test(ListFournisseurs::class)`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FournisseurResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertCanSeeTableRecords([$actif])
3. ->assertCanNotSeeTableRecords([$archive])
4. ->assertTableActionDoesNotExist('restore')
5. ->assertTableActionDoesNotExist('delete')
6. ->assertTableBulkActionDoesNotExist('delete')
7. $this->assertNull($table->getFilter('trashed'))
8. $this->assertSame([], $table->getFilters())
9. $this->assertSame([], $table->getBulkActions())
10. $this->assertSoftDeleted($archive)
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_observateur_ne_restaure_pas_un_fournisseur_archive`

- **Ligne** : 474
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `Fournisseur` ; aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($observateur)`.
- **Geste** : `$this->archiverLeFournisseurDeLaSociete($creee)` ; `Livewire::test(ListFournisseurs::class)` ; `app(ArchiverUneFicheAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertCanNotSeeTableRecords([$fournisseur])
3. ->assertTableActionDoesNotExist('restore')
4. $this->assertThrows(fn () => app(ArchiverUneFicheAction::class)->restaurer($observateur, $fournisseur), LogicException::class, ArchiverUneFicheAction::REFUS_FOURNISSEUR)
5. $this->assertSoftDeleted($fournisseur)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_page_ouverte_avant_la_correction_d_un_collegue_ne_l_efface_pas`

- **Ligne** : 499
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(EditFournisseur::class, ['record' => $fournisseur->getRouteKey()])` ; `->fillForm(['telephone' => '04 72 00 00 00'])` ; `->call('save')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FournisseurResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. $this->assertSame(['commandes@grossiste.test', '04 72 00 00 00'], [$fournisseur->email, $fournisseur->telephone])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_correction_sur_un_attribut_change_entre_temps_est_refusee`

- **Ligne** : 517
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(EditFournisseur::class, ['record' => $fournisseur->getRouteKey()])` ; `->fillForm(['email' => 'contact@grossiste.test', 'telephone' => '04 72 00 00 00'])` ; `->call('save')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FournisseurResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertNotified(ModifierUneFicheAction::REFUS_PERIMEE)
3. $this->assertSame(['commandes@grossiste.test', '01 02 03 04 05'], [$fournisseur->email, $fournisseur->telephone])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_siret_pris_entre_la_validation_et_l_ecriture_est_refuse_et_le_dit`

- **Ligne** : 539
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `Fournisseur` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(EditFournisseur::class, ['record' => $fournisseur->getRouteKey()])` ; `->fillForm(['siret' => '73282932000074'])` ; `->call('save')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ FournisseurResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertNotified(DoublonDUneFiche::SIRET_PRIS)
3. $this->assertNull($fournisseur->fresh()->siret)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
