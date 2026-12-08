# `tests/Feature/Societe/ParametresFiscauxSocieteTest.php`

- **Sort du fichier** : adapter
- **Module** : 3 (10)
- **Objet** : Identité et paramètres fiscaux de la société, régime de TVA.
- **Tests** : 10 ; **assertions** (développées dans les aides) : 64 ; sorts : adapter 10

## `test_le_regime_de_la_societe_s_applique_a_tous_ses_magasins`

- **Ligne** : 53
- **Sort** : adapter
- **Module** : 3
- **Clé** : à reprendre par le module 3
- **Données de départ** : fabriques : `Client`, `Produit` ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `ouvrirLAdministration()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ParametresFiscauxSociete::class)` ; `->fillForm(['regime_tva' => RegimeTva::FranchiseEnBase->value, 'option_debits_tva' => false, 'mois_fin_exercice' => 12])` ; `->call('save')` ; `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. ->assertNotified('Paramètres fiscaux enregistrés')
4. $this->assertSame(RegimeTva::FranchiseEnBase, $lyon->societe->fresh()->regime_tva)
5. $this->assertSame([true, '0.00', '12.00'], [$ticket->franchise_en_base, $ticket->total_tva, $ticket->total_ttc])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_changement_de_regime_s_inscrit_au_journal_de_chaque_magasin_avec_l_ancienne_et_la_nouvelle_valeur`

- **Ligne** : 78
- **Sort** : adapter
- **Module** : 3
- **Clé** : à reprendre par le module 3
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `ouvrirLAdministration()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ParametresFiscauxSociete::class)` ; `->fillForm(['regime_tva' => RegimeTva::ReelNormalMensuel->value, 'option_debits_tva' => true, 'mois_fin_exercice' => 12])` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. $this->assertSame([['parametre' => 'regime_tva', 'ancienne_valeur' => 'reel_normal_trimestriel', 'nouvelle_valeur' => 'reel_normal_mensuel'], ['parametre' => 'option_debits_tva', 'ancienne_valeur' => false, 'nouvelle_valeur' => true],], $this->parametresJournalises($magasin))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_refus_de_l_action_s_affiche_sous_son_champ`

- **Ligne** : 103
- **Sort** : adapter
- **Module** : 3
- **Clé** : à reprendre par le module 3
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirLAdministration()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ParametresFiscauxSociete::class)` ; `->fillForm(['regime_tva' => RegimeTva::FranchiseEnBase->value, 'option_debits_tva' => false, 'mois_fin_exercice' => 12])` ; `->call('save')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $action->shouldReceive('handle')->once()->andThrow(ValidationException::withMessages(['regime_tva' => 'Ce régime de TVA est refusé.']))
3. ->assertHasFormErrors(['regime_tva'])
4. ->assertSee('Ce régime de TVA est refusé.')
5. $this->assertSame(RegimeTva::ReelNormalTrimestriel, $lyon->societe->fresh()->regime_tva)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_regime_simplifie_n_existe_plus_et_le_regime_ne_redevient_jamais_vide`

- **Ligne** : 126
- **Sort** : adapter
- **Module** : 3
- **Clé** : à reprendre par le module 3
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirLAdministration()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ParametresFiscauxSociete::class)` ; `->fillForm(['regime_tva' => 'reel_simplifie', 'option_debits_tva' => false, 'mois_fin_exercice' => 12])` ; `->call('save')` ; `->fillForm(['regime_tva' => null, 'option_debits_tva' => false, 'mois_fin_exercice' => 12])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertSee(ParametresFiscauxSociete::AIDE_DU_REGIME)
3. ->assertHasFormErrors(['regime_tva'])
4. ->assertHasFormErrors(['regime_tva' => 'required'])
5. $this->assertSame(RegimeTva::ReelNormalTrimestriel, $lyon->societe->fresh()->regime_tva)
6. $this->assertSame(['reel_normal_mensuel', 'reel_normal_trimestriel', 'franchise_en_base'], array_map(fn (RegimeTva $regime): string => $regime->value, RegimeTva::cases()))
7. $this->assertSame(['Réel normal, déclaration mensuelle (CA3)', 'Réel normal, déclaration trimestrielle (CA3)', 'Franchise en base de TVA'], array_map(fn (RegimeTva $regime): string => $regime->getLabel(), RegimeTva::cases()))
8. $this->assertNull(RegimeTva::tryFrom('reel_simplifie'))
9. $this->assertStringContainsString('Le régime simplifié n\'existe plus depuis le 1er janvier 2027 (loi n° 2025-127, art. 38).', ParametresFiscauxSociete::AIDE_DU_REGIME)
10. $this->assertStringContainsString('ne dépasse pas 1 000 000 € l\'année précédente et 1 100 000 € l\'année en cours ; mensuelle au-delà, ou sur option.', ParametresFiscauxSociete::AIDE_DU_REGIME)
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_parametre_inchange_n_est_pas_journalise`

- **Ligne** : 148
- **Sort** : adapter
- **Module** : 3
- **Clé** : à reprendre par le module 3
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirLAdministration()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ParametresFiscauxSociete::class)` ; `->fillForm(['regime_tva' => RegimeTva::ReelNormalTrimestriel->value, 'option_debits_tva' => true, 'mois_fin_exercice' => 12])` ; `->call('save')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([['parametre' => 'option_debits_tva', 'ancienne_valeur' => false, 'nouvelle_valeur' => true],], $this->parametresJournalises($lyon))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_cle_de_signature_rien_n_est_enregistre_dans_aucun_magasin`

- **Ligne** : 167
- **Sort** : adapter
- **Module** : 3
- **Clé** : à reprendre par le module 3
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `ouvrirLAdministration()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ParametresFiscauxSociete::class)` ; `->fillForm(['regime_tva' => RegimeTva::ReelNormalMensuel->value, 'option_debits_tva' => false, 'mois_fin_exercice' => 12])` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertNotified('Caisse sécurisée non configurée : la clé privée de signature (CAISSE_SECURISEE_CLE_PRIVEE) est absente.')
3. $this->assertSame(RegimeTva::ReelNormalTrimestriel, $lyon->societe->fresh()->regime_tva)
4. $this->assertSame([[], []], [$this->parametresJournalises($lyon), $this->parametresJournalises($villeurbanne)])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_mois_de_fin_d_exercice_se_verrouille_des_la_premiere_vente_d_un_magasin`

- **Ligne** : 189
- **Sort** : adapter
- **Module** : 3
- **Clé** : à reprendre par le module 3
- **Données de départ** : fabriques : `Client`, `Produit` ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `ouvrirLAdministration()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(ModifierParametresFiscauxSocieteAction::class)` ; `->handle($proprietaire, $lyon->societe, ['mois_fin_exercice' => 6])` ; `->handle($proprietaire, $lyon->societe->fresh(), ['mois_fin_exercice' => 3])` ; `Livewire::test(ParametresFiscauxSociete::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(ModifierParametresFiscauxSocieteAction::class)->handle($proprietaire, $lyon->societe->fresh(), ['mois_fin_exercice' => 3]), LogicException::class, 'Le mois de fin d\'exercice est verrouillé depuis la première vente de l\'un de vos magasins',)
3. $this->assertSame(6, $lyon->societe->fresh()->mois_fin_exercice)
4. ->assertFormFieldIsDisabled('mois_fin_exercice')
5. ->assertSee('Verrouillé depuis la première vente de l\'un de vos magasins.')
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_emission_lit_le_regime_de_la_societe_apres_son_verrou`

- **Ligne** : 218
- **Sort** : adapter
- **Module** : 3
- **Clé** : à reprendre par le module 3
- **Données de départ** : fabriques : `Client`, `Produit` ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [['produit_id' => Produit::factory()->create(['prix_vente_ttc' => 12, 'taux_tva' => 20, 'suivi_…` ; `DB::table('societes')` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), $brouillon)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(EmettreFactureAction::class)->handle(self::auteur(), $brouillon), LogicException::class, 'Le régime de TVA de la société a changé depuis l\'enregistrement de ce brouillon',)
3. $this->assertTrue($regimeChange)
4. $this->assertSame([StatutFacture::Brouillon, null], [$brouillon->fresh()->statut, $brouillon->fresh()->numero])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_magasin_de_la_martinique_propose_8_5_pour_cent_sur_un_service`

- **Ligne** : 245
- **Sort** : adapter
- **Module** : 3
- **Clé** : à reprendre par le module 3
- **Données de départ** : fabriques : `Service` ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($this->responsableDeTest($martinique))`.
- **Geste** : `app(RepertoireSirene::class)` ; `Livewire::test(CreateFacture::class)` ; `->callFormComponentAction('ajouterUnServiceAction', 'ajouterUnService', data: ['services' => [$service->id]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame('97200', $martinique->code_postal)
3. $this->assertSame('8.5', collect($component->get('data.lignes'))->firstWhere('service_id', $service->id)['taux_tva'])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_nature_d_operation_lit_la_franchise_de_la_societe`

- **Ligne** : 267
- **Sort** : adapter
- **Module** : 3
- **Clé** : à reprendre par le module 3
- **Données de départ** : fabriques : `Produit`, `Client` ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->reglerLaSociete($villeurbanne, ['regime_tva' => RegimeTva::FranchiseEnBase])` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [['produit_id' => $produit->id, 'quantite' => 1]], [ 'nature_operation' => NatureOperation::Exp…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(CreerFactureAction::class)->handle(self::auteur(), Client::factory()->create(), [['produit_id' => $produit->id, 'quantite' => 1]], ['nature_operation' => NatureOperation::ExportHorsUe, 'livraison_adresse' => '1 Main Street', 'livraison_code_postal' => '10001', 'livraison_ville' => 'New York', 'livraison_pays' => 'US',]), LogicException::class, 'votre société est en franchise en base de TVA, qui couvre aussi ses ventes hors de France',)
3. $this->assertSame(0, Facture::query()->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
