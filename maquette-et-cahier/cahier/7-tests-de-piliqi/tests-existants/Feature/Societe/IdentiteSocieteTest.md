# `tests/Feature/Societe/IdentiteSocieteTest.php`

- **Sort du fichier** : adapter
- **Module** : 3 (22)
- **Objet** : Identité et paramètres fiscaux de la société, régime de TVA.
- **Tests** : 22 ; **assertions** (développées dans les aides) : 148 ; sorts : adapter 18, garder 4

## `test_le_proprietaire_enregistre_l_identite_legale_de_la_societe`

- **Ligne** : 43
- **Sort** : adapter
- **Module** : 3
- **Clé** : à reprendre par le module 3
- **Données de départ** : aides : `ouvrirLAdministration()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(IdentiteSociete::class)` ; `->fillForm([ ...self::identiteComplete(), 'assurance_assureur' => 'Mutuelle du Littoral', 'assurance_adresse' => '4 rue Paradis, 13001 Marseille', 'a…` ; `->call('save')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ IdentiteSocieteTest::ouvrirLAdministration() → TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. ->assertNotified('Identité de la société enregistrée')
4. $this->assertSame(['raison_sociale' => 'Martin et Fils', 'forme_juridique' => FormeJuridique::Sarl, 'capital_social' => '10000.00', 'immatriculation' => 'RCS Marseille', 'numero_tva' => 'FR56121212120', 'siege_adresse' => '1 rue de la République', 'siege_code_postal' => '13001', 'siege_ville' => 'Marseille', 'assurance_assureur' => 'Mutuelle du Littoral', 'assurance_adresse' => '4 rue Paradis, 13001 Marseille', 'assurance_contrat' => 'RC-2026-118', 'assurance_couverture' => 'France métropolitaine',], $societe->fresh()->only(['raison_sociale', 'forme_juridique', 'capital_social', 'immatriculation', 'numero_tva', 'siege_adresse', 'siege_code_postal', 'siege_ville', 'assurance_assureur', 'assurance_adresse', 'assurance_contrat', 'assurance_couverture']))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_proprietaire_ouvre_la_page_de_l_identite`

- **Ligne** : 75
- **Sort** : adapter
- **Module** : 3
- **Clé** : à reprendre par le module 3
- **Données de départ** : aides : `ouvrirLAdministration()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->get(IdentiteSociete::getUrl(panel: 'societe', tenant: $societe))`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ IdentiteSocieteTest::ouvrirLAdministration() → TestCase::ouvrirUneSociete()
2. ->assertOk()
3. ->assertSee('Identité légale')
4. ->assertSee($societe->siren)
5. ->assertSeeText(['Type d\'activité', 'Commerce ou atelier', 'Choisi à l\'inscription, il ne change jamais.'])
6. ->assertSeeText(['Assurance professionnelle', 'Assureur ou garant', 'Adresse de l\'assureur ou du garant', 'N° de contrat', 'Couverture géographique'])
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_siren_ne_se_saisit_dans_aucun_ecran_de_magasin`

- **Ligne** : 93
- **Sort** : adapter
- **Module** : 3
- **Clé** : à reprendre par le module 3
- **Données de départ** : aides : `ouvrirLAdministration()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(IdentiteSociete::class)` ; `->set('data.siren', '200000008')` ; `->fillForm(self::identiteComplete())` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ IdentiteSocieteTest::ouvrirLAdministration() → TestCase::ouvrirUneSociete()
2. ->assertFormFieldDoesNotExist('siren')
3. ->assertHasNoFormErrors()
4. $this->assertSame($siren, $societe->fresh()->siren)
5. $this->assertSame([false, false], [Route::has('filament.app.pages.identite-magasin'), Route::has('filament.app.pages.parametres-fiscaux')])
6. $this->assertFalse(Schema::hasColumns('magasins', ['siren']))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_identite_incomplete_bloque_les_factures_professionnelles_de_tous_les_magasins_mais_pas_les_tickets`

- **Ligne** : 116
- **Sort** : adapter
- **Module** : 3
- **Clé** : à reprendre par le module 3
- **Données de départ** : fabriques : `Produit`, `Client (professionnel)`, `Client` ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->reglerLaSociete($lyon, ['immatriculation' => null])` ; `app(TenantContext::class)` ; `->set($magasin->fresh())` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->professionnel()->create(), [['produit_id' => $produit->id, 'quantite' => 1]])` ; `->handle(self::auteur(), Client::factory()->create(), [['produit_id' => $produit->id, 'quantite' => 1]])` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), $facture)` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(EmettreFactureAction::class)->handle(self::auteur(), $facture), IdentiteDeLaSocieteIncompleteException::class, 'Pour émettre une facture à un professionnel, complétez d\'abord l\'identité de la société (Administration de la société > Identité) : immatriculation.',)
3. $this->assertNotNull(app(EmettreFactureAction::class)->handle(self::auteur(), $ticket)->numero)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_capital_est_exige_pour_toute_societe_commerciale`

- **Ligne** : 154
- **Sort** : adapter
- **Module** : 3
- **Clé** : à reprendre par le module 3
- **Données de départ** : préparation : DataProvider ; aides : `ouvrirLAdministration()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(IdentiteSociete::class)` ; `->fillForm([...self::identiteComplete(), 'forme_juridique' => $forme->value, 'capital_social' => ''])` ; `->call('save')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ IdentiteSocieteTest::ouvrirLAdministration() → TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors(['capital_social'])
3. ->assertSee(ModifierIdentiteSocieteAction::MESSAGE_CAPITAL_EXIGE)
4. $this->assertNotSame('Martin et Fils', $societe->fresh()->raison_sociale)
5. $this->assertContains('capital social', $societe->fresh()->forceFill(['forme_juridique' => $forme, 'capital_social' => null])->mentionsLegalesManquantes())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_selarl_et_une_sa_cooperative_exigent_leur_capital`

- **Ligne** : 173
- **Sort** : adapter
- **Module** : 3
- **Clé** : à reprendre par le module 3
- **Données de départ** : aides : `ouvrirLAdministration()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(IdentiteSociete::class)` ; `->fillForm([...self::identiteComplete(), 'forme_juridique' => $forme->value, 'forme_juridique_autre' => $libelle, 'capital_social' => ''])` ; `->call('save')` ; `->fillForm([...self::identiteComplete(), 'forme_juridique' => $selarl->value, 'forme_juridique_autre' => 'SELARL'])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ IdentiteSocieteTest::ouvrirLAdministration() → TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors(['capital_social'])
3. ->assertSee(ModifierIdentiteSocieteAction::MESSAGE_CAPITAL_EXIGE)
4. ->assertHasNoFormErrors()
5. $this->assertSame([FormeJuridique::Sarl, FormeJuridique::Sa], [$selarl, $saCooperative])
6. $this->assertSame('SELARL', $societe->fresh()->formeImprimee())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_forme_autre_exige_de_dire_si_la_societe_est_commerciale`

- **Ligne** : 200
- **Sort** : adapter
- **Module** : 3
- **Clé** : à reprendre par le module 3
- **Données de départ** : aides : `ouvrirLAdministration()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(IdentiteSociete::class)` ; `->fillForm($autre)` ; `->call('save')` ; `->fillForm([...$autre, 'societe_commerciale' => true])` ; `->fillForm([...$autre, 'societe_commerciale' => false])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ IdentiteSocieteTest::ouvrirLAdministration() → TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors(['societe_commerciale'])
3. ->assertSee(ModifierIdentiteSocieteAction::MESSAGE_SOCIETE_COMMERCIALE)
4. ->assertHasFormErrors(['capital_social'])
5. ->assertSee(ModifierIdentiteSocieteAction::MESSAGE_CAPITAL_EXIGE)
6. ->assertHasNoFormErrors()
7. $this->assertSame([FormeJuridique::Autre, false, null], [$societe->fresh()->forme_juridique, $societe->fresh()->societe_commerciale, $societe->fresh()->capital_social])
8. $this->assertNotContains('capital social', $societe->fresh()->mentionsLegalesManquantes())
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_entrepreneur_individuel_n_a_pas_de_capital`

- **Ligne** : 228
- **Sort** : garder
- **Module** : 3
- **Clé** : à reprendre par le module 3
- **Données de départ** : aides : `ouvrirLAdministration()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ModifierIdentiteSocieteAction::class)` ; `->handle($proprietaire, $societe, ['forme_juridique' => FormeJuridique::EntrepreneurIndividuel->value, 'capital_social' => '1000'])` ; `->handle($proprietaire, $societe, [...self::identiteComplete(), 'raison_sociale' => 'Jean Martin'])` ; `->handle($proprietaire, $societe->fresh(), ['forme_juridique' => FormeJuridique::EntrepreneurIndividuel->value, 'capital_social' => ''])`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ IdentiteSocieteTest::ouvrirLAdministration() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(ModifierIdentiteSocieteAction::class)->handle($proprietaire, $societe, ['forme_juridique' => FormeJuridique::EntrepreneurIndividuel->value, 'capital_social' => '1000']), fn (ValidationException $refus): bool => $refus->errors() === ['capital_social' => [ModifierIdentiteSocieteAction::MESSAGE_CAPITAL_D_UN_ENTREPRENEUR]],)
3. $this->assertSame([FormeJuridique::EntrepreneurIndividuel, null, false], [$societe->fresh()->forme_juridique, $societe->fresh()->capital_social, $societe->fresh()->capital_variable])
4. $this->assertSame([], $societe->fresh()->mentionsLegalesManquantes())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_choisir_entrepreneur_individuel_a_l_ecran_efface_le_capital_d_avant`

- **Ligne** : 249
- **Sort** : adapter
- **Module** : 3
- **Clé** : à reprendre par le module 3
- **Données de départ** : aides : `ouvrirLAdministration()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(IdentiteSociete::class)` ; `->fillForm(self::identiteComplete())` ; `->call('save')` ; `->fillForm(['raison_sociale' => 'Jean Martin', 'forme_juridique' => FormeJuridique::EntrepreneurIndividuel->value])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ IdentiteSocieteTest::ouvrirLAdministration() → TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. ->assertHasNoFormErrors()
4. $this->assertSame([FormeJuridique::EntrepreneurIndividuel, null, false], [$societe->fresh()->forme_juridique, $societe->fresh()->capital_social, $societe->fresh()->capital_variable])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_forme_juridique_est_preremplie_depuis_la_famille_de_la_categorie_insee`

- **Ligne** : 293
- **Sort** : garder
- **Module** : 3
- **Clé** : à reprendre par le module 3
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame($forme, FormeJuridique::depuisCategorieInsee($categorie))
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_numero_de_tva_s_enregistre_sans_separateurs`

- **Ligne** : 303
- **Sort** : adapter
- **Module** : 3
- **Clé** : à reprendre par le module 3
- **Données de départ** : aides : `ouvrirLAdministration()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(IdentiteSociete::class)` ; `->fillForm([...self::identiteComplete(), 'numero_tva' => 'fr 56 121.212.120'])` ; `->call('save')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ IdentiteSocieteTest::ouvrirLAdministration() → TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. ->assertFormSet(['numero_tva' => 'FR56121212120'])
4. $this->assertSame('FR56121212120', $societe->fresh()->numero_tva)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_capital_social_s_enregistre_puis_se_vide`

- **Ligne** : 320
- **Sort** : adapter
- **Module** : 3
- **Clé** : à reprendre par le module 3
- **Données de départ** : aides : `ouvrirLAdministration()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(IdentiteSociete::class)` ; `->fillForm([...$civile, 'capital_social' => '10000'])` ; `->call('save')` ; `->fillForm(['capital_social' => ''])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ IdentiteSocieteTest::ouvrirLAdministration() → TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. $this->assertSame('10000.00', $societe->fresh()->capital_social)
4. ->assertFormSet(['capital_social' => '10000.00'])
5. ->assertHasNoFormErrors()
6. $this->assertNull($societe->fresh()->capital_social)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_capital_maximum_s_enregistre_quel_que_soit_le_reglage_de_php`

- **Ligne** : 344
- **Sort** : garder
- **Module** : 3
- **Clé** : à reprendre par le module 3
- **Données de départ** : aides : `ouvrirLAdministration()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `->run([ PHP_BINARY, '-d', 'precision=17', '-r', 'require "vendor/autoload.php"; echo "max:".'.ModifierIdentiteSocieteAction::class.'::CAPITAL_MAXIMUM…` ; `app(ModifierIdentiteSocieteAction::class)` ; `->handle($societe->proprietaire, $societe, [...self::identiteComplete(), 'capital_social' => '1000000000000.00'])` ; `->handle($societe->proprietaire, $societe, [...self::identiteComplete(), 'capital_social' => '999999999999.99'])`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ IdentiteSocieteTest::ouvrirLAdministration() → TestCase::ouvrirUneSociete()
2. $this->assertSame('max:999999999999.99', $regle->output(), $regle->errorOutput())
3. $this->assertThrows(fn () => app(ModifierIdentiteSocieteAction::class)->handle($societe->proprietaire, $societe, [...self::identiteComplete(), 'capital_social' => '1000000000000.00']), fn (ValidationException $refus): bool => $refus->errors() === ['capital_social' => ['Le capital social ne peut pas dépasser 999 999 999 999,99 €.']],)
4. $this->assertSame('999999999999.99', $societe->fresh()->capital_social)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_saisie_invalide_est_refusee_sans_rien_enregistrer`

- **Ligne** : 382
- **Sort** : adapter
- **Module** : 3
- **Clé** : à reprendre par le module 3
- **Données de départ** : préparation : DataProvider ; aides : `ouvrirLAdministration()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(IdentiteSociete::class)` ; `->fillForm([...self::identiteComplete(), ...$saisie])` ; `->call('save')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ IdentiteSocieteTest::ouvrirLAdministration() → TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors([$champ])
3. ->assertSee($message)
4. $this->assertEquals($avant, $societe->fresh()->only(ModifierIdentiteSocieteAction::CHAMPS))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_encadre_liste_les_mentions_qui_manquent_pour_facturer_un_professionnel`

- **Ligne** : 402
- **Sort** : adapter
- **Module** : 3
- **Clé** : à reprendre par le module 3
- **Données de départ** : aides : `ouvrirLAdministration()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(IdentiteSociete::class)` ; `->fillForm([...self::identiteComplete(), 'immatriculation' => ''])` ; `->call('save')` ; `->fillForm(self::identiteComplete())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ IdentiteSocieteTest::ouvrirLAdministration() → TestCase::ouvrirUneSociete()
2. ->assertSee('Identité incomplète pour facturer un professionnel')
3. ->assertSee('dans aucun de vos magasins, tant que ces mentions manquent : capital social, immatriculation.')
4. ->assertSee('ces mentions manquent : immatriculation.')
5. ->assertDontSee('Identité incomplète pour facturer un professionnel')
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_avis_de_l_identite_incomplete_dit_vrai_dans_chaque_etat_de_la_societe`

- **Ligne** : 449
- **Sort** : adapter
- **Module** : 3
- **Clé** : à reprendre par le module 3
- **Données de départ** : préparation : DataProvider ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame($avis, $societe->avisDIdentiteIncomplete())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_aucun_avis_pour_une_identite_complete_ni_pour_un_cabinet`

- **Ligne** : 457
- **Sort** : garder
- **Module** : 3
- **Clé** : à reprendre par le module 3
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertSame([], $societe->mentionsLegalesManquantes())
5. $this->assertNull($societe->avisDIdentiteIncomplete())
6. $this->assertNotSame([], $cabinet->mentionsLegalesManquantes())
7. $this->assertNull($cabinet->avisDIdentiteIncomplete())
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_page_identite_et_le_tableau_de_bord_d_une_societe_en_cours_de_verification_n_annoncent_aucune_vente`

- **Ligne** : 475
- **Sort** : adapter
- **Module** : 3
- **Clé** : à reprendre par le module 3
- **Données de départ** : aides : `ouvrirLAdministration()`, `inscrireUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(IdentiteSociete::class)` ; `Livewire::test(TableauDeBord::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ IdentiteSocieteTest::ouvrirLAdministration() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($societe->estValidee())
3. ->assertSee('Identité incomplète pour facturer un professionnel')
4. ->assertSee($avis)
5. ->assertDontSee('tickets de caisse restent possibles')
6. ->assertSee('Identité incomplète pour facturer un professionnel')
7. ->assertSee($avis)
8. ->assertDontSee('tickets de caisse restent possibles')
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_page_identite_et_le_tableau_de_bord_d_une_societe_validee_disent_que_ses_tickets_restent_possibles`

- **Ligne** : 495
- **Sort** : adapter
- **Module** : 3
- **Clé** : à reprendre par le module 3
- **Données de départ** : aides : `ouvrirLAdministration()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(IdentiteSociete::class)` ; `Livewire::test(TableauDeBord::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ IdentiteSocieteTest::ouvrirLAdministration() → TestCase::ouvrirUneSociete()
2. ->assertSee($avis)
3. ->assertSee($avis)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_champ_vide_est_enregistre_sans_valeur`

- **Ligne** : 508
- **Sort** : adapter
- **Module** : 3
- **Clé** : à reprendre par le module 3
- **Données de départ** : aides : `ouvrirLAdministration()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ModifierIdentiteSocieteAction::class)` ; `->handle($societe->proprietaire, $societe, [...self::identiteComplete(), 'siege_complement_adresse' => 'Bâtiment B'])` ; `Livewire::test(IdentiteSociete::class)` ; `->fillForm(['siege_complement_adresse' => '', 'immatriculation' => ''])` ; `->call('save')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ IdentiteSocieteTest::ouvrirLAdministration() → TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. $this->assertSame([null, null], [$societe->fresh()->siege_complement_adresse, $societe->fresh()->immatriculation])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_ecart_avec_la_denomination_du_repertoire_est_signale`

- **Ligne** : 525
- **Sort** : adapter
- **Module** : 3
- **Clé** : à reprendre par le module 3
- **Données de départ** : aides : `ouvrirLAdministration()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(IdentiteSociete::class)` ; `->fillForm(self::identiteComplete())` ; `->call('save')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ IdentiteSocieteTest::ouvrirLAdministration() → TestCase::ouvrirUneSociete()
2. ->assertDontSee('Le répertoire Sirene de l\'INSEE indique')
3. ->assertSee("Le répertoire Sirene de l'INSEE indique « SOCIETE FICTIVE {$societe->siren} ».")
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_aucun_magasin_n_a_de_privilege_sur_les_reglages`

- **Ligne** : 546
- **Sort** : adapter
- **Module** : 3
- **Clé** : à reprendre par le module 3
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `ouvrirLAdministration()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(IdentiteSociete::class)` ; `->fillForm(self::identiteComplete())` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ IdentiteSocieteTest::ouvrirLAdministration() → TestCase::ouvrirUneSociete()
3. ->assertHasNoFormErrors()
4. $this->assertSame([['Martin et Fils', 'SARL', 1000000, 'RCS Marseille', 'FR56121212120'], ['Martin et Fils', 'SARL', 1000000, 'RCS Marseille', 'FR56121212120']], $emetteurs->map(fn (Emetteur $emetteur): array => [$emetteur->raisonSociale, $emetteur->formeJuridique, $emetteur->capitalSocial, $emetteur->immatriculation, $emetteur->numeroTva])->all(),)
5. $this->assertSame([$lyon->siret, $villeurbanne->siret], $emetteurs->map(fn (Emetteur $emetteur): string => $emetteur->siret)->all())
6. $this->assertFalse(Schema::hasColumns('magasins', ['raison_sociale']))
7. $this->assertFalse(Schema::hasColumns('magasins', ['regime_tva']))
8. $this->assertSame(['est_etablissement_principal'], array_values(preg_grep('/principal/', Schema::getColumnListing('magasins'))))
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
