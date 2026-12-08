# `tests/Feature/Filament/SelecteurDeClientsTest.php`

- **Sort du fichier** : adapter
- **Module** : 4 (10)
- **Objet** : Écrans des clients, des fournisseurs et des services.
- **Tests** : 10 ; **assertions** (développées dans les aides) : 86 ; sorts : adapter 10

## `test_la_recherche_trouve_un_client_par_siren_email_ou_telephone_sans_accents`

- **Ligne** : 35
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirLeMagasinEnTantQueResponsable()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(SelecteurDeClients::class)` ; `->searchTable($recherche)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ SelecteurDeClientsTest::ouvrirLeMagasinEnTantQueResponsable() → TestCase::ouvrirUneSociete()
2. ->assertCanSeeTableRecords([$elephant])
3. ->assertCanNotSeeTableRecords([$dupont, $comptoir])
4. ->assertCanSeeTableRecords([$dupont])
5. ->assertCanNotSeeTableRecords([$elephant, $comptoir])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_clients_se_trient_du_plus_recent_au_plus_ancien`

- **Ligne** : 68
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirLeMagasinEnTantQueResponsable()` ; horloge : `$this->travelTo(self::aParis('2026-09-01 09:00'))` ; `$this->travelTo(self::aParis('2026-09-15 09:00'))` ; `$this->travelBack()` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(SelecteurDeClients::class, ['avecLeComptoir' => true])` ; `->sortTable('created_at', 'asc')` ; `Livewire::test(SelecteurDeClients::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ SelecteurDeClientsTest::ouvrirLeMagasinEnTantQueResponsable() → TestCase::ouvrirUneSociete()
2. ->assertCanSeeTableRecords([$comptoir, $recent, $ancien], inOrder: true)
3. ->assertCanSeeTableRecords([$comptoir, $ancien, $recent], inOrder: true)
4. ->assertCanSeeTableRecords([$recent, $ancien], inOrder: true)
5. ->assertCanNotSeeTableRecords([$comptoir])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_choisir_un_client_le_pose_dans_la_caisse_avec_son_mode_prefere`

- **Ligne** : 92
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirLeMagasinEnTantQueResponsable()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(SelecteurDeClients::class)` ; `->call('choisir', $client->getKey())` ; `Livewire::test(Caisse::class)` ; `->call('recevoirLeClientChoisi', $client->getKey())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ SelecteurDeClientsTest::ouvrirLeMagasinEnTantQueResponsable() → TestCase::ouvrirUneSociete()
2. ->assertDispatched(SelecteurDeClients::EVENEMENT, clientId: $client->getKey())
3. ->assertSeeLivewire(SelecteurDeClients::class)
4. ->assertFormComponentActionNotMounted('client_id', 'chercherUnClient')
5. ->assertSet('data.client_id', $client->getKey())
6. $this->assertSame([ModePaiement::CarteBancaire->value], array_column($caisse->get('data.parts'), 'mode'))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_client_comptoir_reste_choisi_par_defaut`

- **Ligne** : 116
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirLeMagasinEnTantQueResponsable()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-10 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(SelecteurDeClients::class, ['avecLeComptoir' => true])` ; `Livewire::test(Caisse::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ SelecteurDeClientsTest::ouvrirLeMagasinEnTantQueResponsable() → TestCase::ouvrirUneSociete()
2. ->assertCanSeeTableRecords([$comptoir, $recent], inOrder: true)
3. ->assertSee('Vente anonyme')
4. ->assertSet('data.client_id', $comptoir->getKey())
5. ->assertSet('data.client_id', $comptoir->getKey())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_client_archive_ou_d_un_autre_magasin_n_apparait_jamais`

- **Ligne** : 140
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirUneSociete()`, `ouvrirLeMagasinEnTantQueResponsable()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(SelecteurDeClients::class)` ; `->searchTable('contact@martin.fr')` ; `->call('choisir', $autreMagasin->getKey())` ; `->call('choisir', $archive->getKey())` ; `Livewire::test(Caisse::class)` ; `->call('recevoirLeClientChoisi', $autreMagasin->getKey())` ; `->call('recevoirLeClientChoisi', $archive->getKey())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (14) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ SelecteurDeClientsTest::ouvrirLeMagasinEnTantQueResponsable() → TestCase::ouvrirUneSociete()
3. ->assertCanNotSeeTableRecords([$archive, $autreMagasin])
4. ->assertCanSeeTableRecords([$actif])
5. ->assertCanNotSeeTableRecords([$archive, $autreMagasin])
6. ->assertNotified(ClientResource::CLIENT_INTROUVABLE)
7. ->assertNotified(ClientResource::CLIENT_INTROUVABLE)
8. ->assertNotDispatched(SelecteurDeClients::EVENEMENT)
9. ->assertNotified(ClientResource::CLIENT_INTROUVABLE)
10. ->assertNotified(ClientResource::CLIENT_INTROUVABLE)
11. ->assertSet('data.client_id', $comptoir->getKey())
12. $this->assertSame([$actif->getKey() => 'Martin Boutique'], $champ->getSearchResults('CONTACT@MARTIN'))
13. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
14. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_nouveau_client_cree_le_client_dans_le_magasin_et_le_choisit`

- **Ligne** : 177
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : aides : `ouvrirLeMagasinEnTantQueResponsable()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($this->membre($magasin, RoleMagasin::Vendeur, array_values(array_diff(RoleMagasin::…`.
- **Geste** : `Livewire::test(SelecteurDeClients::class)` ; `->callTableAction('nouveauClient', data: ['nom' => 'Lucie Bernard', 'type_client' => TypeClient::Particulier->value, 'email' => 'lucie@exemple.fr'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ SelecteurDeClientsTest::ouvrirLeMagasinEnTantQueResponsable() → TestCase::ouvrirUneSociete()
2. ->assertHasNoTableActionErrors()
3. $this->assertSame($magasin->getKey(), $client->magasin_id)
4. $tableau->assertDispatched(SelecteurDeClients::EVENEMENT, clientId: $client->getKey())
5. ->assertTableActionHidden('nouveauClient')
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_filtre_avec_un_credit_d_avoir_ne_garde_que_les_clients_qui_en_ont_un`

- **Ligne** : 199
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `Produit`, `Client` ; aides : `ouvrirLeMagasinEnTantQueResponsable()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(SelecteurDeClients::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ SelecteurDeClientsTest::ouvrirLeMagasinEnTantQueResponsable() → TestCase::ouvrirUneSociete()
2. ->assertTableColumnFormattedStateSet('credit_d_avoir', '60,00 €', $avecCredit)
3. ->assertTableColumnFormattedStateNotSet('credit_d_avoir', '60,00 €', $creditUtilise)
4. ->assertCanSeeTableRecords([$avecCredit])
5. ->assertCanNotSeeTableRecords([$creditUtilise, $sansAvoir])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_credit_d_avoir_et_son_filtre_se_lisent_en_un_nombre_fixe_de_requetes`

- **Ligne** : 225
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirLeMagasinEnTantQueResponsable()`, `clientsAvecUnAvoir()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(SelecteurDeClients::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ SelecteurDeClientsTest::ouvrirLeMagasinEnTantQueResponsable() → TestCase::ouvrirUneSociete()
2. $this->assertSame($avant, $apres)
3. $tableau->assertTableColumnFormattedStateSet('credit_d_avoir', '33,33 €', $client)
4. ->assertCanSeeTableRecords($avecCredit)
5. ->assertCanNotSeeTableRecords($creditUtilise)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_l_autorisation_de_voir_les_clients_la_loupe_ne_montre_ni_coordonnees_ni_recherche_par_e_mail`

- **Ligne** : 260
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirLeMagasinEnTantQueResponsable()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($this->membre($magasin, RoleMagasin::Vendeur, array_values(array_diff(RoleMagasin::…`.
- **Geste** : `Livewire::test(SelecteurDeClients::class)` ; `->searchTable('jean.secret@exemple.fr')` ; `->searchTable('06 98 76')` ; `->searchTable('secret')` ; `Livewire::test($page)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (15) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ SelecteurDeClientsTest::ouvrirLeMagasinEnTantQueResponsable() → TestCase::ouvrirUneSociete()
2. ->assertCanSeeTableRecords([$client])
3. ->assertSee('Jean Secret')
4. ->assertTableFilterHidden('avec_credit')
5. $tableau->assertTableColumnHidden($colonne)
6. $tableau->assertDontSee('jean.secret@exemple.fr')
7. ->assertDontSee('06 98 76 54 32')
8. ->assertDontSee('732829320')
9. ->assertCanNotSeeTableRecords([$client])
10. ->assertCanNotSeeTableRecords([$client])
11. ->assertCanSeeTableRecords([$client])
12. $this->assertSame([], $champ->getSearchResults('jean.secret@'))
13. $this->assertSame([$client->getKey() => 'Jean Secret'], $champ->getSearchResults('SECRET'))
14. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
15. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_loupe_sert_aussi_aux_factures_et_aux_devis`

- **Ligne** : 298
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirLeMagasinEnTantQueResponsable()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test($page)` ; `->call('recevoirLeClientChoisi', $client->getKey())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ SelecteurDeClientsTest::ouvrirLeMagasinEnTantQueResponsable() → TestCase::ouvrirUneSociete()
2. ->assertSeeLivewire(SelecteurDeClients::class)
3. ->assertFormComponentActionNotMounted('client_id', 'chercherUnClient')
4. ->assertSet('data.client_id', $client->getKey())
5. $this->assertSame([$client->getKey() => 'Société Éléphant'], $champ->getSearchResults('732829320'))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
