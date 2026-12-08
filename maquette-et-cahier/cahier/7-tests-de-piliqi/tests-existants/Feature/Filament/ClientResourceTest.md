# `tests/Feature/Filament/ClientResourceTest.php`

- **Sort du fichier** : adapter
- **Module** : 4 (58)
- **Objet** : Écrans des clients, des fournisseurs et des services.
- **Tests** : 58 ; **assertions** (développées dans les aides) : 331 ; sorts : adapter 58

## `test_un_proprietaire_peut_afficher_la_liste_des_clients_de_son_magasin`

- **Ligne** : 64
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `User` ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($proprietaire)`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertSuccessful()
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_proprietaire_peut_creer_un_client_via_le_formulaire`

- **Ligne** : 74
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `User` ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($proprietaire)`.
- **Geste** : `Livewire::test()` ; `Livewire::test(CreateClient::class)` ; `->fillForm([ 'nom' => 'Jean Dupont', 'type_client' => TypeClient::Particulier->value, 'email' => 'jean@example.com', ])` ; `->call('create')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. ->assertRedirect(ClientResource::getUrl('index'))
4. $this->assertDatabaseHas('clients', ['nom' => 'Jean Dupont', 'magasin_id' => $magasin->id,])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_adresse_e_mail_que_le_serveur_d_envoi_refuserait_est_refusee`

- **Ligne** : 107
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `User` ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($proprietaire)`.
- **Geste** : `Livewire::test(CreateClient::class)` ; `->fillForm([ 'nom' => 'Jean Dupont', 'type_client' => TypeClient::Particulier->value, 'email' => 'jean(bureau)@example.com', ])` ; `->call('create')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors(['email' => 'Cette adresse e-mail n\'est pas valide.'])
3. $this->assertDatabaseMissing('clients', ['nom' => 'Jean Dupont'])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_proprietaire_peut_creer_un_client_professionnel_avec_ses_informations_legales`

- **Ligne** : 133
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `User` ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($proprietaire)`.
- **Geste** : `Livewire::test(CreateClient::class)` ; `->fillForm([ 'nom' => 'Acme Corp', 'type_client' => TypeClient::Professionnel->value, 'siret' => '12121212000012', 'numero_tva' => 'FR12345678900', ])` ; `->call('create')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. $this->assertDatabaseHas('clients', ['nom' => 'Acme Corp', 'siret' => '12121212000012', 'numero_tva' => 'FR12345678900',])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_solde_crediteur_du_client_est_visible_dans_la_liste`

- **Ligne** : 164
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `Client`, `Produit` ; aides : `ouvrirUneSociete()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `app(CreerAvoirAction::class)` ; `->handle(self::auteur(), $client, [ ['ligne_facture_id' => $facture->lignes->firstOrFail()->id, 'quantite' => 1], ])` ; `app(EmettreAvoirAction::class)` ; `->handle(self::auteur(), $avoir)` ; `Livewire::test(ListClients::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertSuccessful()
3. ->assertSee('60,00')
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_utilisateur_dun_autre_magasin_ne_peut_pas_acceder_a_la_liste`

- **Ligne** : 187
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `User` ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($proprietaireB)`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. ->assertNotFound()
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_observateur_n_archive_pas_de_clients_en_masse`

- **Ligne** : 207
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($observateur)`.
- **Geste** : `Livewire::test(ListClients::class)` ; `->call('mountTableBulkAction', 'archiver', $clients->modelKeys())` ; `->call('callMountedTableBulkAction')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertTableBulkActionHidden('archiver')
3. $this->assertNotSoftDeleted($client)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_recherche_de_la_liste_des_clients_ignore_la_casse_et_les_accents`

- **Ligne** : 232
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(ListClients::class)` ; `->searchTable('HELENE')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ClientResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
3. ->assertCanSeeTableRecords([$helene])
4. ->assertCanNotSeeTableRecords([$paul, $homonymeDUnAutreMagasin])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_recherche_du_client_de_la_caisse_ignore_la_casse_et_les_accents`

- **Ligne** : 250
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `Client` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeResponsable()`.
- **Geste** : `Livewire::test(Caisse::class)`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ClientResourceTest::connecterLeResponsable() → TestCase::ouvrirUneSociete()
2. ->assertFormFieldExists('client_id', fn (Select $champ): bool => $champ->getSearchResults('helene') === [$helene->id => 'Hélène Martin'])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_recherche_du_client_d_une_facture_ignore_la_casse_et_les_accents`

- **Ligne** : 265
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `Client` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeResponsable()`.
- **Geste** : `Livewire::test(CreateFacture::class)`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ClientResourceTest::connecterLeResponsable() → TestCase::ouvrirUneSociete()
2. ->assertFormFieldExists('client_id', fn (Select $champ): bool => $champ->getSearchResults('HÉLENE') === [$helene->id => 'Hélène Martin'])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_choix_proposable_sans_relation_vers_une_fiche_est_refuse`

- **Ligne** : 280
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (3) :

~~~~~
1. $this->assertThrows(fn () => AppServiceProvider::relationDuChoix(Select::make('client_id')), LogicException::class, 'Le choix « client_id » n\'est pas celui d\'une fiche liée (BelongsTo).',)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_client_comptoir_ne_se_renomme_ni_ne_change_de_type_ni_ne_s_archive`

- **Ligne** : 333
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `$this->get(ClientResource::getUrl('view', ['record' => $comptoir]))` ; `$this->get(ClientResource::getUrl('edit', ['record' => $comptoir]))`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ClientResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertForbidden()
3. ->assertForbidden()
4. $this->assertSame([false, false, false], [$proprietaire->can('view', $comptoir), $proprietaire->can('update', $comptoir), $proprietaire->can('delete', $comptoir)])
5. $this->fail('Le client comptoir s\'est renommé.')
6. $this->assertSame('Le client comptoir ne se renomme pas et reste un particulier.', $refus->getMessage())
7. $this->assertSame(['Client comptoir', TypeClient::Particulier], [$comptoir->nom, $comptoir->type_client])
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_client_comptoir_n_est_propose_qu_a_la_caisse`

- **Ligne** : 359
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `Client` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeResponsable()`.
- **Geste** : `Livewire::test(CreateFacture::class)` ; `Livewire::test(CreateDevis::class)` ; `Livewire::test(Caisse::class)`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ClientResourceTest::connecterLeResponsable() → TestCase::ouvrirUneSociete()
2. ->assertFormFieldExists('client_id', $sansLeComptoir)
3. ->assertFormFieldExists('client_id', $sansLeComptoir)
4. ->assertFormFieldExists('client_id', fn (Select $champ): bool => array_key_exists($comptoir->id, $champ->getSearchResults('comptoir')))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_archivage_en_masse_garde_le_client_comptoir`

- **Ligne** : 376
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `Client` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(ListClients::class)`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ClientResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertCanSeeTableRecords([$client])
3. ->assertCanNotSeeTableRecords([$comptoir])
4. $this->assertNotSoftDeleted($comptoir)
5. $this->assertSoftDeleted($client)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_ticket_d_un_client_archive_reste_lisible_et_telechargeable`

- **Ligne** : 395
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `Client`, `Produit` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : `$this->connecterLeResponsable()`.
- **Geste** : `Livewire::test(EditClient::class, ['record' => $client->getRouteKey()])` ; `->callAction('archiver')` ; `Livewire::test(ViewFacture::class, ['record' => $ticket->getRouteKey()])` ; `Livewire::test(ListFactures::class)` ; `->callTableAction('telecharger_pdf', $ticket)`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ClientResourceTest::connecterLeResponsable() → TestCase::ouvrirUneSociete()
2. ->assertNotified('Client archivé')
3. $this->assertSoftDeleted($client)
4. $this->assertSame(['TK-MABOUT-2026-000001', '12.00'], [$ticket->numero, $ticket->total_ttc])
5. ->assertSee('Jeanne Martin')
6. ->assertSee('12,00')
7. ->assertFileDownloaded('ticket-TK-MABOUT-2026-000001.pdf')
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_client_archive_n_est_plus_propose_puis_le_redevient_une_fois_restaure`

- **Ligne** : 421
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `Client (trashed)`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeResponsable()`.
- **Geste** : `Livewire::test(Caisse::class)` ; `Livewire::test(CreateFacture::class)` ; `->fillForm(['client_id' => $client->id])` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $produit->id, 'quantite' => 1]])` ; `->call('create')` ; `Livewire::test(ListClients::class)` ; `->callTableAction('restore', $client)`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ClientResourceTest::connecterLeResponsable() → TestCase::ouvrirUneSociete()
2. ->assertFormFieldExists('client_id', fn (Select $champ): bool => $champ->getSearchResults('Jeanne') === [])
3. ->assertFormFieldExists('client_id', fn (Select $champ): bool => ! array_key_exists($client->id, $champ->getOptions()))
4. ->assertHasFormErrors(['client_id' => 'exists'])
5. $this->assertSame(0, Facture::query()->count())
6. $this->assertNotSoftDeleted($client)
7. ->assertFormFieldExists('client_id', fn (Select $champ): bool => $champ->getSearchResults('Jeanne') === [$client->id => 'Jeanne Martin'])
8. ->assertFormFieldExists('client_id', fn (Select $champ): bool => array_key_exists($client->id, $champ->getOptions()))
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_vendeur_ne_restaure_pas_un_client_archive`

- **Ligne** : 452
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `Client (trashed)` ; aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($this->membre($magasin, RoleMagasin::Vendeur))`.
- **Geste** : `Livewire::test(ListClients::class)` ; `->call('mountTableAction', 'restore', (string) $client->getKey())` ; `->call('callMountedTableAction')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertTableActionHidden('restore', $client)
3. $this->assertSoftDeleted($client)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_client_sans_nom_est_refuse_avec_un_message_en_francais`

- **Ligne** : 472
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(CreateClient::class)` ; `->fillForm(['nom' => '', 'type_client' => TypeClient::Particulier->value])` ; `->call('create')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ClientResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors(['nom' => 'Le champ nom est obligatoire.'])
3. $this->assertSame(1, Client::query()->count(), 'Seul le client comptoir existe.')
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_siret_qui_ne_compte_pas_14_chiffres_est_refuse`

- **Ligne** : 487
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(CreateClient::class)` ; `->fillForm(['nom' => 'Acme Corp', 'type_client' => TypeClient::Professionnel->value, 'siret' => 'abc'])` ; `->call('create')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ClientResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors(['siret' => 'Le SIRET compte 14 chiffres, sans espace.'])
3. $this->assertDatabaseMissing('clients', ['nom' => 'Acme Corp'])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_professionnel_etabli_en_france_sans_siren_ni_siret_est_refuse`

- **Ligne** : 503
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()` ; constantes lues : `MESSAGE_SIREN_OBLIGATOIRE`.
- **Geste** : `Livewire::test(CreateClient::class)` ; `->fillForm(['nom' => 'Acme Corp', 'type_client' => TypeClient::Professionnel->value])` ; `->call('create')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ClientResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors(['siren' => self::MESSAGE_SIREN_OBLIGATOIRE])
3. $this->assertDatabaseMissing('clients', ['nom' => 'Acme Corp'])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_siren_qui_ne_compte_pas_9_chiffres_est_refuse`

- **Ligne** : 515
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(CreateClient::class)` ; `->fillForm(['nom' => 'Acme Corp', 'type_client' => TypeClient::Professionnel->value, 'siren' => '12345678'])` ; `->call('create')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ClientResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors(['siren' => 'Le SIREN compte 9 chiffres, sans espace.'])
3. $this->assertDatabaseMissing('clients', ['nom' => 'Acme Corp'])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_siret_qui_ne_commence_pas_par_le_siren_est_refuse`

- **Ligne** : 527
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(CreateClient::class)` ; `->fillForm(['nom' => 'Acme Corp', 'type_client' => TypeClient::Professionnel->value, 'siren' => '121212120', 'siret' => '98765432100011'])` ; `->call('create')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ClientResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors(['siret' => 'Le SIRET commence par les 9 chiffres du SIREN.'])
3. $this->assertDatabaseMissing('clients', ['nom' => 'Acme Corp'])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_siret_qui_commence_par_le_siren_est_accepte`

- **Ligne** : 539
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(CreateClient::class)` ; `->fillForm(['nom' => 'Acme Corp', 'type_client' => TypeClient::Professionnel->value, 'siren' => '121212120', 'siret' => '12121212000020'])` ; `->call('create')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ClientResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. $this->assertDatabaseHas('clients', ['nom' => 'Acme Corp', 'siren' => '121212120', 'siret' => '12121212000020'])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_siret_seul_enregistre_le_siren_qu_il_contient`

- **Ligne** : 555
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(CreateClient::class)` ; `->fillForm(['nom' => 'Acme Corp', 'type_client' => TypeClient::Professionnel->value, 'siret' => '12121212000020'])` ; `->call('create')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ClientResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. $this->assertDatabaseHas('clients', ['nom' => 'Acme Corp', 'siren' => '121212120', 'siret' => '12121212000020'])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_siren_d_une_entreprise_du_bac_a_sable_super_pdp_est_accepte`

- **Ligne** : 571
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(CreateClient::class)` ; `->fillForm(['nom' => 'Burger Queen', 'type_client' => TypeClient::Professionnel->value, 'siren' => '000000002'])` ; `->call('create')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ClientResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. $this->assertDatabaseHas('clients', ['nom' => 'Burger Queen', 'siren' => '000000002'])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_professionnel_etabli_hors_de_france_sans_tva_ni_autre_identifiant_est_refuse`

- **Ligne** : 587
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(CreateClient::class)` ; `->fillForm(['nom' => 'Brasserie de Namur', 'type_client' => TypeClient::Professionnel->value, 'pays' => 'BE'])` ; `->call('create')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ClientResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertFormSet(['etabli_en_france' => false])
3. ->assertHasFormErrors(['identifiant_etranger' => 'Indiquez le n° de TVA ou un autre identifiant de ce client établi hors de France.'])
4. $this->assertDatabaseMissing('clients', ['nom' => 'Brasserie de Namur'])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_numero_de_tva_d_un_professionnel_etranger_s_enregistre_sans_separateurs`

- **Ligne** : 600
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(CreateClient::class)` ; `->fillForm(['nom' => 'Brasserie de Namur', 'type_client' => TypeClient::Professionnel->value, 'pays' => 'BE', 'numero_tva' => 'be 0123.456.789'])` ; `->call('create')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ClientResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. $this->assertSame(['BE', false, 'BE0123456789', null], [$client->pays, $client->etabli_en_france, $client->numero_tva, $client->siren])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_numero_de_tva_qui_ne_commence_pas_par_le_code_du_pays_est_refuse`

- **Ligne** : 613
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(CreateClient::class)` ; `->fillForm(['nom' => 'Brasserie de Namur', 'type_client' => TypeClient::Professionnel->value, 'pays' => 'BE', 'numero_tva' => '0123456789'])` ; `->call('create')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ClientResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors(['numero_tva' => 'Le n° de TVA commence par les deux lettres du pays (FR...), suivies de 2 à 13 chiffres ou lettres ; les espaces, points et tirets ne comptent pas.'])
3. $this->assertDatabaseMissing('clients', ['nom' => 'Brasserie de Namur'])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_professionnel_suisse_s_enregistre_avec_un_autre_identifiant`

- **Ligne** : 629
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(CreateClient::class)` ; `->fillForm(['nom' => 'Horlogerie de Genève', 'type_client' => TypeClient::Professionnel->value, 'pays' => 'CH', 'identifiant_etranger' => 'CHE-123.45…` ; `->call('create')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ClientResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. $this->assertDatabaseHas('clients', ['nom' => 'Horlogerie de Genève', 'pays' => 'CH', 'etabli_en_france' => false, 'identifiant_etranger' => 'CHE-123.456.789', 'numero_tva' => null])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_professionnel_de_guadeloupe_est_propose_comme_etabli_en_france_et_doit_avoir_un_siren`

- **Ligne** : 644
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()` ; constantes lues : `MESSAGE_SIREN_OBLIGATOIRE`.
- **Geste** : `Livewire::test(CreateClient::class)` ; `->fillForm(['nom' => 'Distillerie de Basse-Terre', 'type_client' => TypeClient::Professionnel->value, 'pays' => 'BE'])` ; `->fillForm(['pays' => 'GP'])` ; `->call('create')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ClientResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertFormSet(['etabli_en_france' => true])
3. ->assertHasFormErrors(['siren' => self::MESSAGE_SIREN_OBLIGATOIRE])
4. $this->assertDatabaseMissing('clients', ['nom' => 'Distillerie de Basse-Terre'])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_entreprise_dont_l_adresse_est_en_france_y_est_etablie_et_doit_avoir_un_siren`

- **Ligne** : 663
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()` ; constantes lues : `MESSAGE_SIREN_OBLIGATOIRE`.
- **Geste** : `Livewire::test(CreateClient::class)` ; `->fillForm(['nom' => 'Garage Martin', 'type_client' => TypeClient::Professionnel->value, 'pays' => 'FR'])` ; `->set('data.etabli_en_france', false)` ; `->set('data.identifiant_etranger', 'x')` ; `->call('create')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ClientResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertFormFieldIsDisabled('etabli_en_france')
3. ->assertHasFormErrors(['siren' => self::MESSAGE_SIREN_OBLIGATOIRE])
4. $this->assertDatabaseMissing('clients', ['nom' => 'Garage Martin'])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_entreprise_etrangere_qui_a_un_etablissement_en_france_s_enregistre_avec_son_siren`

- **Ligne** : 682
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(CreateClient::class)` ; `->fillForm(['nom' => 'Brasserie de Namur', 'type_client' => TypeClient::Professionnel->value, 'pays' => 'BE'])` ; `->fillForm(['etabli_en_france' => true, 'siren' => '121212120'])` ; `->call('create')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ClientResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertFormFieldIsEnabled('etabli_en_france')
3. ->assertHasNoFormErrors()
4. $this->assertDatabaseHas('clients', ['nom' => 'Brasserie de Namur', 'pays' => 'BE', 'etabli_en_france' => true, 'siren' => '121212120'])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_particulier_a_l_etranger_qui_passe_en_professionnel_s_enregistre_avec_son_seul_numero_de_tva`

- **Ligne** : 701
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `Client` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(EditClient::class, ['record' => $client->getRouteKey()])` ; `->fillForm(['type_client' => TypeClient::Professionnel->value])` ; `->fillForm(['numero_tva' => 'BE0123456789'])` ; `->call('save')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ClientResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertFormSet(['etabli_en_france' => false])
3. ->assertHasNoFormErrors()
4. $this->assertSame([TypeClient::Professionnel, false, 'BE0123456789', null], [$client->type_client, $client->etabli_en_france, $client->numero_tva, $client->siren])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_etablissement_en_france_force_a_vide_est_refuse_par_le_formulaire`

- **Ligne** : 733
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(CreateClient::class)` ; `->fillForm(['nom' => 'Garage Martin', 'type_client' => TypeClient::Professionnel->value, 'pays' => $pays, 'identifiant_etranger' => 'X'])` ; `->set('data.etabli_en_france', null)` ; `->call('create')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ClientResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors(['etabli_en_france' => 'required'])
3. $this->assertDatabaseMissing('clients', ['nom' => 'Garage Martin'])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_code_du_pays_s_enregistre_en_majuscules`

- **Ligne** : 746
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(CreateClient::class)` ; `->fillForm(['nom' => 'Jean Dupont', 'type_client' => TypeClient::Particulier->value, 'pays' => 'fr'])` ; `->call('create')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ClientResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. $this->assertDatabaseHas('clients', ['nom' => 'Jean Dupont', 'pays' => 'FR'])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_code_de_pays_qui_ne_compte_pas_deux_lettres_est_refuse`

- **Ligne** : 758
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(CreateClient::class)` ; `->fillForm(['nom' => 'Jean Dupont', 'type_client' => TypeClient::Particulier->value, 'pays' => 'F1'])` ; `->call('create')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ClientResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors(['pays' => fn (array $reglesEnEchec, array $messages): bool => $messages === ['Le code du pays compte deux lettres : FR, BE, CH...']])
3. $this->assertDatabaseMissing('clients', ['nom' => 'Jean Dupont'])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_client_de_l_entreprise_du_magasin_est_refuse`

- **Ligne** : 787
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : DataProvider ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($proprietaire)` ; constantes lues : `MESSAGE_PROPRE_ENTREPRISE`.
- **Geste** : `Livewire::test(CreateClient::class)` ; `->fillForm(['nom' => 'Ma Boutique Lyon', 'type_client' => TypeClient::Professionnel->value, ...$identifiant])` ; `->call('create')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors([$champ => fn (array $reglesEnEchec, array $messages): bool => $messages === [self::MESSAGE_PROPRE_ENTREPRISE]])
3. $this->assertDatabaseMissing('clients', ['nom' => 'Ma Boutique Lyon'])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_client_qui_porte_le_numero_de_tva_de_l_entreprise_du_magasin_est_refuse`

- **Ligne** : 819
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : DataProvider ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($proprietaire)` ; constantes lues : `MESSAGE_PROPRE_NUMERO_TVA`.
- **Geste** : `Livewire::test(CreateClient::class)` ; `->fillForm(['nom' => 'Ma Boutique Bruxelles', 'type_client' => TypeClient::Professionnel->value, 'pays' => 'BE', 'numero_tva' => $numeroTva])` ; `->call('create')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors(['numero_tva' => fn (array $reglesEnEchec, array $messages): bool => $messages === [self::MESSAGE_PROPRE_NUMERO_TVA]])
3. $this->assertDatabaseMissing('clients', ['nom' => 'Ma Boutique Bruxelles'])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_entreprise_d_un_autre_magasin_du_logiciel_peut_etre_cliente`

- **Ligne** : 838
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(CreateClient::class)` ; `->fillForm(['nom' => 'Autre boutique SAS', 'type_client' => TypeClient::Professionnel->value, 'siren' => '100000009'])` ; `->call('create')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ClientResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
3. ->assertHasNoFormErrors()
4. $this->assertDatabaseHas('clients', ['nom' => 'Autre boutique SAS', 'siren' => '100000009'])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_client_repasse_en_particulier_perd_ses_identifiants_d_entreprise`

- **Ligne** : 855
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `Client (professionnel)` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(EditClient::class, ['record' => $client->getRouteKey()])` ; `->fillForm(['type_client' => TypeClient::Particulier->value])` ; `->call('save')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ClientResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. $this->assertSame([TypeClient::Particulier, null, null, null], [$client->type_client, $client->siren, $client->siret, $client->numero_tva])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_particulier_s_enregistre_sans_siren`

- **Ligne** : 873
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(CreateClient::class)` ; `->fillForm(['nom' => 'Jean Dupont', 'type_client' => TypeClient::Particulier->value, 'siren' => '121212120'])` ; `->call('create')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ClientResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. $this->assertDatabaseHas('clients', ['nom' => 'Jean Dupont', 'siren' => null])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_mode_de_paiement_prefere_se_choisit_parmi_les_modes_de_paiement`

- **Ligne** : 885
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(CreateClient::class)` ; `->fillForm(['nom' => 'Jean Dupont', 'type_client' => TypeClient::Particulier->value, 'mode_paiement_prefere' => 'carte_bancaire'])` ; `->call('create')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ClientResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. $this->assertSame(ModePaiement::CarteBancaire, Client::query()->where('nom', 'Jean Dupont')->sole()->mode_paiement_prefere)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_mode_de_paiement_prefere_inconnu_est_refuse`

- **Ligne** : 897
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(CreateClient::class)` ; `->fillForm(['nom' => 'Jean Dupont', 'type_client' => TypeClient::Particulier->value, 'mode_paiement_prefere' => 'bitcoin'])` ; `->call('create')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ClientResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors(['mode_paiement_prefere' => 'La valeur choisie pour mode de paiement préféré n\'est pas valide.'])
3. $this->assertDatabaseMissing('clients', ['nom' => 'Jean Dupont'])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_delai_de_paiement_hors_de_0_a_365_jours_entiers_est_refuse`

- **Ligne** : 922
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(CreateClient::class)` ; `->fillForm(['nom' => 'Jean Dupont', 'type_client' => TypeClient::Particulier->value, 'delai_paiement_jours' => $delai])` ; `->call('create')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ClientResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors(['delai_paiement_jours' => $regle])
3. $this->assertDatabaseMissing('clients', ['nom' => 'Jean Dupont'])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_bouton_verifier_sur_vies_n_apparait_que_pour_un_professionnel_de_l_union`

- **Ligne** : 939
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `Client (etranger)`, `Client` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(ListClients::class)` ; `Livewire::test(ViewClient::class, ['record' => $allemand->getRouteKey()])` ; `Livewire::test(ViewClient::class, ['record' => $particulier->getRouteKey()])` ; `Livewire::test(EditClient::class, ['record' => $allemand->getRouteKey()])` ; `Livewire::test(EditClient::class, ['record' => $particulier->getRouteKey()])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ClientResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertTableActionVisible('verifier_sur_vies', $allemand)
3. ->assertTableActionHidden('verifier_sur_vies', $particulier)
4. ->assertTableActionHidden('verifier_sur_vies', $suisse)
5. ->assertActionVisible('verifier_sur_vies')
6. ->assertActionHidden('verifier_sur_vies')
7. ->assertActionVisible('verifier_sur_vies')
8. ->assertActionHidden('verifier_sur_vies')
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_observateur_ne_verifie_pas_sur_vies`

- **Ligne** : 961
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `Client (etranger)` ; aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($this->membre($magasin, RoleMagasin::Observateur))` ; constantes lues : `URL_VIES`.
- **Geste** : `Livewire::test(ListClients::class)` ; `->call('mountTableAction', 'verifier_sur_vies', (string) $allemand->getKey())` ; `->call('callMountedTableAction')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertTableActionHidden('verifier_sur_vies', $allemand)
3. Http::assertNothingSent()
4. $this->assertSame(0, ConsultationVies::query()->count())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_numero_valide_sur_vies_est_annonce_et_apparait_dans_les_verifications_de_la_fiche`

- **Ligne** : 979
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `Client (etranger)` ; horloge : `$this->travelTo(self::aParis('2026-10-09 14:32:10'))` ; comptes : `$this->connecterLeProprietaire()` ; constantes lues : `URL_VIES`.
- **Geste** : `Livewire::test(EditClient::class, ['record' => $allemand->getRouteKey()])` ; `->callAction('verifier_sur_vies')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ClientResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertNotified('N° de TVA DE123456789 valide sur VIES (consultation WAPIAAAAW1234567 du 09/10/2026 à 14:32).')
3. ->assertSeeText('Le n° DE123456789 est valide sur VIES selon la consultation WAPIAAAAW1234567 du 09/10/2026 à 14:32.')
4. ->assertSeeText('ACME GMBH')
5. $this->assertSame(1, $allemand->consultationsVies()->count())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_numero_inconnu_de_vies_laisse_la_vente_a_la_tva_francaise`

- **Ligne** : 996
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `Client (etranger)` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()` ; constantes lues : `URL_VIES`.
- **Geste** : `Livewire::test(ListClients::class)` ; `->callTableAction('verifier_sur_vies', $allemand)`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ClientResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertNotified('N° de TVA DE999999999 inconnu de VIES : la vente reste à la TVA française.')
3. $this->assertFalse($allemand->consultationsVies()->sole()->valide)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_vies_indisponible_est_annonce_sans_rien_conserver`

- **Ligne** : 1010
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `Client (etranger)` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()` ; constantes lues : `URL_VIES`.
- **Geste** : `Livewire::test(ListClients::class)` ; `->callTableAction('verifier_sur_vies', $allemand)`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ClientResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertNotified('Le service européen VIES ne répond pas pour ce pays : réessayez dans quelques minutes. Sans n° de TVA vérifié, la vente reste à la TVA française.')
3. $this->assertSame(0, ConsultationVies::query()->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_numero_modifie_sans_etre_enregistre_n_est_pas_verifie_sur_vies`

- **Ligne** : 1029
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `Client (etranger)` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()` ; constantes lues : `URL_VIES`.
- **Geste** : `Livewire::test(EditClient::class, ['record' => $allemand->getRouteKey()])` ; `->fillForm(['numero_tva' => 'DE 999 999 999'])` ; `->callAction('verifier_sur_vies')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ClientResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertNotified('Enregistrez d\'abord le n° de TVA modifié : VIES vérifie le n° enregistré sur la fiche, DE123456789.')
3. ->assertFormSet(['numero_tva' => 'DE 999 999 999'])
4. Http::assertNothingSent()
5. $this->assertSame(0, ConsultationVies::query()->count())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_numero_enregistre_ressaisi_avec_ses_separateurs_se_verifie_sur_vies`

- **Ligne** : 1050
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `Client (etranger)` ; horloge : `$this->travelTo(self::aParis('2026-10-09 14:32:10'))` ; comptes : `$this->connecterLeProprietaire()` ; constantes lues : `URL_VIES`.
- **Geste** : `Livewire::test(EditClient::class, ['record' => $allemand->getRouteKey()])` ; `->fillForm(['numero_tva' => 'de 123.456.789'])` ; `->callAction('verifier_sur_vies')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ClientResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertNotified('N° de TVA DE123456789 valide sur VIES (consultation WAPI1 du 09/10/2026 à 14:32).')
3. $this->assertSame('DE123456789', $allemand->consultationsVies()->sole()->numero_tva)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_membre_qui_voit_les_clients_sans_les_modifier_consulte_leurs_verifications_vies`

- **Ligne** : 1075
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : DataProvider ; fabriques : `Client (etranger)` ; aides : `ouvrirUneSociete()`, `collaborateurDuCabinetLie()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($membre)` ; constantes lues : `PREUVE_VIES`.
- **Geste** : `Livewire::test(ViewClient::class, ['record' => $allemand->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
  - A8 : aucun compte d'un cabinet n'ouvre un établissement du client ; il lit dans le dossier du client (`cabinets.md`, 07/12/2026).
  - A11 : ce que le test permet au cabinet chez son client hors des huit cases devient refusé ; ses refus restent, sans condition (`cabinets.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. ->assertOk()
5. ->assertSeeText(self::PREUVE_VIES)
6. ->assertActionHidden('edit')
7. ->assertActionHidden('verifier_sur_vies')
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_verifications_vies_restent_consultables_dans_un_magasin_en_lecture_seule`

- **Ligne** : 1111
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : DataProvider ; fabriques : `User`, `Client (etranger)` ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($proprietaire)` ; constantes lues : `URL_VIES`, `PREUVE_VIES`.
- **Geste** : `Livewire::test(ViewClient::class, ['record' => $allemand->getRouteKey()])` ; `->call('mountAction', 'verifier_sur_vies')` ; `->call('callMountedAction')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertOk()
3. ->assertSeeText(self::PREUVE_VIES)
4. ->assertActionHidden('verifier_sur_vies')
5. Http::assertNothingSent()
6. $this->assertSame(1, ConsultationVies::query()->count())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_verifications_vies_d_un_client_archive_restent_consultables`

- **Ligne** : 1151
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `Client (etranger, trashed)` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()` ; constantes lues : `PREUVE_VIES`.
- **Geste** : `Livewire::test(ListClients::class)` ; `$this->get(ClientResource::getUrl('view', ['record' => $allemand]))`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ClientResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertTableActionVisible('view', $allemand)
3. ->assertTableActionHidden('edit', $allemand)
4. ->assertTableActionHidden('verifier_sur_vies', $allemand)
5. ->assertOk()
6. ->assertSeeText('Client archivé : il n\'est plus proposé pour une nouvelle vente. Restaurez-le depuis la liste des clients archivés pour le modifier.')
7. ->assertSeeText(self::PREUVE_VIES)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fiche_du_client_archive_d_un_autre_magasin_est_introuvable`

- **Ligne** : 1172
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `Client (trashed)`, `User` ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($proprietaireB)`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->assertSame($magasinA->id, $clientA->magasin_id)
4. ->assertNotFound()
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_nom_renvoye_par_vies_s_affiche_comme_du_texte`

- **Ligne** : 1189
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `User`, `Client (etranger)` ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($proprietaire)`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $reponse->assertSee('&lt;script&gt;alert(1)&lt;/script&gt;', false)
3. ->assertDontSee('<script>alert(1)</script>', false)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_page_ouverte_avant_la_correction_d_un_collegue_ne_l_efface_pas`

- **Ligne** : 1214
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `Client` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(EditClient::class, ['record' => $client->getRouteKey()])` ; `->fillForm(['telephone' => '06 11 22 33 44'])` ; `->call('save')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ClientResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. $this->assertSame(['06 11 22 33 44', 45], [$client->telephone, $client->delai_paiement_jours])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_correction_sur_un_attribut_change_entre_temps_est_refusee`

- **Ligne** : 1232
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `Client` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(EditClient::class, ['record' => $client->getRouteKey()])` ; `->fillForm(['telephone' => '06 11 22 33 44', 'delai_paiement_jours' => 60])` ; `->call('save')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ClientResourceTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertNotified(ModifierUneFicheAction::REFUS_PERIMEE)
3. $this->assertSame(['01 02 03 04 05', 45], [$client->telephone, $client->delai_paiement_jours])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
