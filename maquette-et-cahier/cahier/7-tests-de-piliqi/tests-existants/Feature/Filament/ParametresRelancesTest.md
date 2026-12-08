# `tests/Feature/Filament/ParametresRelancesTest.php`

- **Sort du fichier** : adapter
- **Module** : 7 (13)
- **Objet** : Écrans des devis, des envois et des relances.
- **Tests** : 13 ; **assertions** (développées dans les aides) : 91 ; sorts : adapter 13

## `test_chaque_magasin_voit_les_delais_d_exemple_desactives`

- **Ligne** : 28
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(ParametresRelances::class)` ; `->fillForm(['actif' => true])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ParametresRelancesTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($magasin->fresh()->relances_automatiques)
3. $this->assertSame([7, 15, 30], $magasin->fresh()->delais_relance)
4. ->assertFormSet(['actif' => false])
5. ->assertCount('data.delais', 3)
6. ->assertFormFieldIsDisabled('delais')
7. ->assertSee('Voici un exemple')
8. ->assertFormFieldIsEnabled('delais')
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_relancer_aussi_les_particuliers_se_coche_et_s_inscrit_au_journal_d_audit`

- **Ligne** : 53
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : aides : `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(ParametresRelances::class)` ; `->fillForm(['actif' => true, 'particuliers' => true])` ; `->call('save')` ; `->fillForm(['particuliers' => false])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (13) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ParametresRelancesTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertFormSet(['actif' => false, 'particuliers' => false])
3. ->assertFormFieldIsDisabled('particuliers')
4. ->assertHasNoFormErrors()
5. ->assertNotified('Relances automatiques enregistrées')
6. $this->assertTrue($magasin->fresh()->relancer_aussi_les_particuliers)
7. $this->assertSame([$magasin->id, ['relancer_aussi_les_particuliers' => false, 'relances_automatiques' => false], ['relancer_aussi_les_particuliers' => true, 'relances_automatiques' => true]], [$entree->magasin_id, $parNom($entree->anciennes_valeurs), $parNom($entree->nouvelles_valeurs)])
8. ->assertFormSet(['actif' => true, 'particuliers' => true])
9. ->assertHasNoFormErrors()
10. $this->assertFalse($magasin->fresh()->relancer_aussi_les_particuliers)
11. $this->assertCount(2, $this->entreesDAudit($magasin->societe, ActionAuditee::ParametresDuMagasinModifies))
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_proprietaire_active_et_regle_ses_delais`

- **Ligne** : 90
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(ParametresRelances::class)` ; `->fillForm(['actif' => true])` ; `->set('data.delais', $this->delais('45', '10'))` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ParametresRelancesTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. ->assertNotified('Relances automatiques enregistrées')
4. $this->assertTrue($magasin->relances_automatiques)
5. $this->assertSame([10, 45], $magasin->delais_relance)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_desactiver_garde_les_delais_enregistres`

- **Ligne** : 111
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(ParametresRelances::class)` ; `->fillForm(['actif' => true])` ; `->set('data.delais', $this->delais('5'))` ; `->call('save')` ; `->set('data.delais', [])` ; `->fillForm(['actif' => false])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ParametresRelancesTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertCount('data.delais', 1)
3. ->assertHasNoFormErrors()
4. ->assertNotified('Relances automatiques désactivées')
5. $this->assertFalse($magasin->relances_automatiques)
6. $this->assertSame([5], $magasin->delais_relance)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_delai_invalide_est_refuse`

- **Ligne** : 146
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(ParametresRelances::class)` ; `->fillForm(['actif' => true])` ; `->set('data.delais', $this->delais(...$delais))` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ParametresRelancesTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors(['delais.0.jours' => $message])
3. $this->assertFalse($magasin->fresh()->relances_automatiques)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_magasin_range_ses_delais_et_refuse_un_delai_de_moins_d_un_jour`

- **Ligne** : 164
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Magasin` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertSame([7, 15, 30], $magasin->fresh()->delais_relance)
2. $this->assertThrows(fn () => $magasin->update(['delais_relance' => [7, 0]]), InvalidArgumentException::class, 'Une relance part au moins un jour après l\'échéance.',)
3. $this->assertSame([7, 15, 30], $magasin->fresh()->delais_relance)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_activer_les_relances_sans_aucun_delai_est_refuse`

- **Ligne** : 179
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(ParametresRelances::class)` ; `->fillForm(['actif' => true])` ; `->set('data.delais', [])` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ParametresRelancesTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors(['delais' => 'min'])
3. ->assertSee('Indiquez au moins un délai de relance.')
4. $this->assertFalse($magasin->fresh()->relances_automatiques)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_proprietaire_ouvre_la_page_des_relances`

- **Ligne** : 196
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `$this->get(ParametresRelances::getUrl(tenant: $magasin))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ParametresRelancesTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertOk()
3. ->assertSee('Relances des factures impayées')
4. ->assertSeeLivewire(DatabaseNotifications::class)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_vendeur_n_accede_pas_aux_relances`

- **Ligne** : 211
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($vendeur)`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertForbidden()
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_reglages_restent_ceux_du_magasin_actif`

- **Ligne** : 224
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(ParametresRelances::class)` ; `->fillForm(['actif' => true])` ; `->set('data.delais', $this->delais('3'))` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ParametresRelancesTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
3. $this->assertSame([3], $magasin->fresh()->delais_relance)
4. $this->assertSame([7, 15, 30], $autreMagasin->fresh()->delais_relance)
5. $this->assertFalse($autreMagasin->fresh()->relances_automatiques)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_page_qui_n_a_rien_corrige_n_annonce_pas_l_etat_qu_elle_montrait`

- **Ligne** : 243
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(ParametresRelances::class)` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ParametresRelancesTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertFormSet(['actif' => false])
3. ->assertNotified(ParametresRelances::RIEN_N_EST_MODIFIE)
4. ->assertFormSet(['actif' => true])
5. $this->assertTrue($magasin->fresh()->relances_automatiques)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_page_ne_garde_que_les_parametres_des_relances`

- **Ligne** : 263
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ParametresRelances::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(['relances_automatiques', 'delais_relance', 'relancer_aussi_les_particuliers'], array_keys($page->get('parametresLus')))
3. $page->assertDontSee('bareme_prix_vente')
4. ->assertDontSee('benefice_au_dela')
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_page_ouverte_avant_la_correction_d_une_autre_personne_ne_l_efface_pas`

- **Ligne** : 302
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(ParametresRelances::class)` ; `->fillForm(['actif' => true])` ; `->call('save')` ; `->set('data.delais', $this->delais('45', '10'))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ParametresRelancesTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertNotified(ParametresRelances::AUTRES_PARAMETRES_CHANGES)
3. $this->assertSame([['jours' => 5], ['jours' => 20]], array_values($page->get('data.delais')))
4. ->assertNotified(ModifierLesParametresDuMagasinAction::REFUS_PERIMES)
5. $this->assertSame([true, [5, 20]], [$magasin->relances_automatiques, $magasin->delais_relance])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
