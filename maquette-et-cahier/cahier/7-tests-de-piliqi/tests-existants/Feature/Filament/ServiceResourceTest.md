# `tests/Feature/Filament/ServiceResourceTest.php`

- **Sort du fichier** : adapter
- **Module** : 4 (16)
- **Objet** : Écrans des clients, des fournisseurs et des services.
- **Tests** : 16 ; **assertions** (développées dans les aides) : 88 ; sorts : adapter 16

## `test_la_liste_montre_les_services_du_magasin_et_jamais_ceux_d_un_autre`

- **Ligne** : 20
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `User`, `Service` ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterProprietaire()`.
- **Geste** : `Livewire::test(ManageServices::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ServiceResourceTest::connecterProprietaire() → TestCase::ouvrirUneSociete()
3. ->assertCanSeeTableRecords([$service])
4. ->assertCanNotSeeTableRecords([$serviceAutreMagasin])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_liste_ecrit_le_prix_de_reference_comme_tout_prix_unitaire`

- **Ligne** : 40
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `Service (auPrixDe)`, `Service` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterProprietaire()`.
- **Geste** : `Livewire::test(ManageServices::class)`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ServiceResourceTest::connecterProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertSee('1 234,50 €')
3. ->assertDontSee("1\u{202F}234,50")
4. ->assertSee('Non fixé')
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_proprietaire_cree_un_service`

- **Ligne** : 52
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterProprietaire()`.
- **Geste** : `Livewire::test(ManageServices::class)` ; `->callAction('create', data: ['nom' => ' Remplacement écran ', 'actif' => true])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ServiceResourceTest::connecterProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasNoActionErrors()
3. $this->assertSame('Remplacement écran', $service->nom)
4. $this->assertSame($magasin->id, $service->magasin_id)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_prix_de_reference_maximum_s_enregistre_quel_que_soit_le_reglage_de_php`

- **Ligne** : 72
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterProprietaire()`.
- **Geste** : `Livewire::test(ManageServices::class)` ; `->callAction('create', data: ['nom' => 'Rénovation', 'actif' => true, 'prix_ttc' => '10000000000.00', 'taux_tva' => '20'])` ; `->callAction('create', data: ['nom' => 'Rénovation', 'actif' => true, 'prix_ttc' => '9999999999.99', 'taux_tva' => '20'])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ServiceResourceTest::connecterProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasActionErrors(['prix_ttc' => 'max'])
3. ->assertHasNoActionErrors()
4. $this->assertSame('9999999999.99', Service::query()->sole()->prix_ttc)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_renommer_un_service_corrige_son_nom`

- **Ligne** : 93
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `Service` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterProprietaire()`.
- **Geste** : `Livewire::test(ManageServices::class)` ; `->callTableAction('edit', $service, data: ['nom' => 'Remplacement écran'])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ServiceResourceTest::connecterProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasNoTableActionErrors()
3. $this->assertSame('Remplacement écran', $service->fresh()->nom)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_changer_seulement_la_casse_de_son_propre_nom_est_accepte`

- **Ligne** : 105
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `Service` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterProprietaire()`.
- **Geste** : `Livewire::test(ManageServices::class)` ; `->callTableAction('edit', $service, data: ['nom' => 'Diagnostic'])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ServiceResourceTest::connecterProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasNoTableActionErrors()
3. $this->assertSame('Diagnostic', $service->fresh()->nom)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_renommer_vers_un_service_existant_ecrit_autrement_est_refuse`

- **Ligne** : 117
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `Service` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterProprietaire()`.
- **Geste** : `Livewire::test(ManageServices::class)` ; `->callTableAction('edit', $service, data: ['nom' => ' main d’œuvre'])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ServiceResourceTest::connecterProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasTableActionErrors(['nom' => ['Le service « Main d\'œuvre » existe déjà.']])
3. $this->assertSame('Nettoyage', $service->fresh()->nom)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_creer_un_service_au_nom_d_un_service_archive_invite_a_le_reactiver`

- **Ligne** : 130
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `Service (archive)` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterProprietaire()`.
- **Geste** : `Livewire::test(ManageServices::class)` ; `->callAction('create', data: ['nom' => 'désoxydation', 'actif' => true])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ServiceResourceTest::connecterProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasActionErrors(['nom' => ['Le service « Désoxydation » existe déjà mais n\'est plus proposé à la caisse. Réactivez-le plutôt.']])
3. $this->assertSame(1, Service::query()->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_nom_fait_seulement_d_espaces_insecables_est_refuse`

- **Ligne** : 142
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterProprietaire()`.
- **Geste** : `Livewire::test(ManageServices::class)` ; `->callAction('create', data: ['nom' => "\u{00A0}", 'actif' => true])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ServiceResourceTest::connecterProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasActionErrors(['nom' => ['Le nom du service ne peut pas être fait seulement d\'espaces.']])
3. $this->assertSame(0, Service::query()->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_archiver_un_service_le_retire_de_la_caisse`

- **Ligne** : 153
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `Service` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterProprietaire()`.
- **Geste** : `Livewire::test(ManageServices::class)` ; `->callTableAction('edit', $service, data: ['actif' => false])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ServiceResourceTest::connecterProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasNoTableActionErrors()
3. $this->assertFalse($service->fresh()->actif)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_service_ne_se_supprime_jamais_depuis_la_liste`

- **Ligne** : 165
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `Service` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterProprietaire()`.
- **Geste** : `Livewire::test(ManageServices::class)`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ServiceResourceTest::connecterProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertTableActionDoesNotExist('delete')
3. ->assertTableBulkActionDoesNotExist('delete')
4. $this->assertModelExists($service)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_vendeur_voit_les_services_sans_pouvoir_les_creer_ni_les_modifier`

- **Ligne** : 177
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `User`, `Service` ; aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($vendeur)`.
- **Geste** : `Livewire::test(ManageServices::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertCanSeeTableRecords([$service])
3. ->assertActionHidden('create')
4. ->assertTableActionHidden('edit', $service)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_service_d_un_autre_magasin_ne_se_modifie_pas_depuis_la_liste`

- **Ligne** : 199
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `Service` ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterProprietaire()`.
- **Geste** : `Livewire::test(ManageServices::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ServiceResourceTest::connecterProprietaire() → TestCase::ouvrirUneSociete()
3. ->assertTableActionHidden('edit', $serviceAutreMagasin->getKey())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_proprietaire_marque_des_frais_accessoires_et_un_lieu_fixe_par_la_loi`

- **Ligne** : 213
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `Service` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterProprietaire()`.
- **Geste** : `Livewire::test(ManageServices::class)` ; `->callTableAction('edit', $port, data: ['nom' => 'Frais de port', 'frais_accessoires' => true])` ; `->callTableAction('edit', $salle, data: ['nom' => 'Location de salle', 'lieu_specifique' => true])`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ServiceResourceTest::connecterProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasNoTableActionErrors()
3. ->assertHasNoTableActionErrors()
4. $this->assertSame([true, false], [$port->fresh()->frais_accessoires, $port->fresh()->lieu_specifique])
5. $this->assertSame([false, true], [$salle->fresh()->frais_accessoires, $salle->fresh()->lieu_specifique])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_fenetre_ouverte_avant_la_correction_d_un_collegue_ne_l_efface_pas`

- **Ligne** : 244
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `Service` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterProprietaire()`.
- **Geste** : `Livewire::test(ManageServices::class)` ; `->mountTableAction('edit', $service)`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ServiceResourceTest::connecterProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasNoTableActionErrors()
3. $this->assertSame(['Diagnostic complet', '30.00', '20.00'], [$service->nom, $service->prix_ttc, $service->taux_tva])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_correction_sur_un_attribut_change_entre_temps_est_refusee`

- **Ligne** : 263
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `Service` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterProprietaire()`.
- **Geste** : `Livewire::test(ManageServices::class)` ; `->mountTableAction('edit', $service)`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ServiceResourceTest::connecterProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertNotified(ModifierUneFicheAction::REFUS_PERIMEE)
3. $this->assertSame(['35.00', true], [$service->prix_ttc, $service->actif])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
