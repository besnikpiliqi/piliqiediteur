# `tests/Feature/Societe/AdministrateursTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (28)
- **Objet** : Société, établissements, équipe, comptes et journal d'audit.
- **Tests** : 28 ; **assertions** (développées dans les aides) : 226 ; sorts : adapter 28

## `test_le_proprietaire_cree_un_administrateur_avec_sa_portee_et_ses_autorisations_en_une_fois`

- **Ligne** : 64
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CreerUnAdministrateurTest` · `test_proprietaire_cree_un_administrateur_de_tous_les_etablissements`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListMembres::class)` ; `->mountAction('creerUnAdministrateur')` ; `->set('mountedActionsData.0.autorisations_societe', [AutorisationsSociete::MAGASINS_GERER, AutorisationsSociete::RESPONSABLES_NOMMER])` ; `->set('mountedActionsData.0.autorisations_magasin', [PermissionRegistry::FACTURE_VIEW, PermissionRegistry::PRODUIT_VIEW])` ; `->set('mountedActionsData.0.magasins', [$autre->id])` ; `->callMountedAction()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasNoActionErrors()
3. ->assertActionMounted('compteCree')
4. $this->assertSame([RoleSociete::Administrateur, true, null], [$alix->role_societe, $alix->mot_de_passe_est_l_identifiant, $alix->email])
5. $this->assertSame([AutorisationsSociete::MAGASINS_GERER, AutorisationsSociete::RESPONSABLES_NOMMER], $alix->autorisationsDeSociete())
6. $this->assertSame([(int) $autre->id, null], [(int) $affectation->magasin_id, $affectation->role])
7. $this->assertSame([PermissionRegistry::FACTURE_VIEW, PermissionRegistry::PRODUIT_VIEW], $affectation->autorisations())
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fenetre_du_compte_cree_propose_a_un_administrateur_de_choisir_son_mot_de_passe_tout_de_suite`

- **Ligne** : 96
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CreerUnAdministrateurTest` · `test_proprietaire_cree_un_administrateur_de_tous_les_etablissements`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListMembres::class)` ; `->mountAction('creerUnAdministrateur')` ; `->callMountedAction()` ; `->mountAction('creerUnMembre')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (15) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasNoActionErrors()
3. ->assertActionMounted('compteCree')
4. ->assertActionDataSet(['mode' => 'present'])
5. ->assertSee('poste reconnu d\'un magasin de sa portée, où la personne choisira son propre mot de passe à sa première connexion')
6. ->assertSee('À distance, ou si aucun magasin de sa portée n\'a de poste reconnu, elle ne pourra pas se connecter avec son identifiant')
7. ->assertHasNoActionErrors()
8. $this->assertFalse($compte->mot_de_passe_est_l_identifiant)
9. $this->assertTrue(Hash::check(self::MOT_DE_PASSE_CHOISI, $compte->password))
10. ->assertHasNoActionErrors()
11. ->assertActionMounted('compteCree')
12. ->assertActionDataSet(['mode' => 'remettre'])
13. ->assertSee('Il n\'ouvre le compte que depuis un poste reconnu du magasin. Remettez-les en main propre')
14. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
15. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_aucune_portee_n_est_preselectionnee`

- **Ligne** : 132
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CreerUnAdministrateurTest` · `test_portee_sans_etablissement`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListMembres::class)` ; `->mountAction('creerUnAdministrateur')` ; `->callMountedAction()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertNull($page->get('mountedActionsData.0.portee'))
3. ->assertHasActionErrors(['portee'])
4. $this->assertFalse(User::query()->where('name', 'Alix')->exists())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_modele_d_un_nouvel_administrateur_precoche_gerer_les_magasins_et_pas_nommer_les_responsables`

- **Ligne** : 151
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CreerUnAdministrateurTest` · `test_proprietaire_cree_un_administrateur_de_tous_les_etablissements`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListMembres::class)` ; `->mountAction('creerUnAdministrateur')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([AutorisationsSociete::MAGASINS_GERER], array_values($page->get('mountedActionsData.0.autorisations_societe')))
3. $this->assertEqualsCanonicalizing(PermissionRegistry::modeleDeLAdministrateur(TypeDActivite::Commerce), $page->get('mountedActionsData.0.autorisations_magasin'))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_administrateur_de_tous_les_magasins_a_ses_autorisations_dans_un_magasin_cree_apres_lui`

- **Ligne** : 162
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CreerUnAdministrateurTest` · `test_proprietaire_cree_un_administrateur_de_tous_les_etablissements`
- **Données de départ** : aides : `ouvrirUneSociete()`, `administrateur()`, `ouvrirUnAutreMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([PermissionRegistry::FACTURE_VIEW, PermissionRegistry::PRODUIT_CREATE], $administrateur->refresh()->autorisationsDans($nouveau))
3. $this->assertTrue($administrateur->canAccessTenant($nouveau))
4. $this->assertTrue($administrateur->administreTousLesMagasins())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_administrateur_d_une_selection_n_a_rien_hors_de_sa_selection`

- **Ligne** : 174
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CreerUnAdministrateurTest` · `test_administrateur_d_une_selection`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `administrateur()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($administrateur)`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([], $administrateur->autorisationsDans($horsSelection))
3. $this->assertFalse($administrateur->canAccessTenant($horsSelection))
4. $this->assertNotContains($horsSelection->id, $administrateur->getTenants(Filament::getPanel('app'))->modelKeys())
5. $this->assertFalse($administrateur->administreLeMagasin($horsSelection))
6. ->assertNotFound()
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_administrateur_d_une_selection_n_obtient_rien_dans_un_magasin_cree_apres_lui`

- **Ligne** : 187
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CreerUnAdministrateurTest` · `test_proprietaire_cree_un_administrateur_de_tous_les_etablissements`
- **Données de départ** : aides : `ouvrirUneSociete()`, `administrateur()`, `ouvrirUnAutreMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([], $administrateur->refresh()->autorisationsDans($nouveau))
3. $this->assertFalse($administrateur->canAccessTenant($nouveau))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_administrateur_d_une_selection_ne_cree_pas_de_magasin_et_ne_coche_pas_les_autorisations_de_toute_la_societe`

- **Ligne** : 203
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CreerUnAdministrateurTest` · `test_proprietaire_cree_un_administrateur_de_tous_les_etablissements`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `administrateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(CreerEtablissementAction::class)` ; `->handle($administrateur, $magasin->societe, ['nom' => 'Pris', 'nic' => MagasinFactory::nicLibre($magasin->societe)])` ; `app(CreerAdministrateurAction::class)` ; `->handle($proprietaire, $magasin->societe, ['name' => 'Alix'], [$magasin->id], [], [AutorisationsSociete::PARAMETRES_GERER])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(TenantContext::class)->runAsSociete($magasin->societe, fn () => app(CreerEtablissementAction::class)->handle($administrateur, $magasin->societe, ['nom' => 'Pris', 'nic' => MagasinFactory::nicLibre($magasin->societe)])), LogicException::class)
3. $this->assertThrows(fn () => app(CreerAdministrateurAction::class)->handle($proprietaire, $magasin->societe, ['name' => 'Alix'], [$magasin->id], [], [AutorisationsSociete::PARAMETRES_GERER]), LogicException::class, PorteeDesAdministrateurs::MESSAGE_TOUS_LES_MAGASINS_EXIGES)
4. $this->assertSame(1, $magasin->societe->magasins()->count())
5. $this->assertFalse(User::query()->where('name', 'Alix')->exists())
6. $this->assertNotContains(AutorisationsSociete::PARAMETRES_GERER, $administrateur->refresh()->autorisationsDeSociete())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_nommer_administrateur_supprime_l_affectation_de_membre_avec_un_jet_130_par_magasin_et_garde_l_identifiant`

- **Ligne** : 224
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CreerUnAdministrateurTest` · `test_proprietaire_cree_un_administrateur_de_tous_les_etablissements`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `membre()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ChangerLeRoleDeSocieteAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([[(int) $magasin->id, null]], Affectation::query()->where('user_id', $membre->id)->get()->map(fn (Affectation $affectation): array => [(int) $affectation->magasin_id, $affectation->role])->all())
3. $this->assertSame([RoleSociete::Administrateur, $identifiant], [$membre->refresh()->role_societe, $membre->identifiantDeConnexion()])
4. $this->assertSame(['role_societe' => 'administrateur', 'role_magasin' => null, 'statut' => 'actif', 'permissions' => [PermissionRegistry::FACTURE_VIEW]], $dansLeMagasin['apres'])
5. $this->assertSame([$membre->id, 'observateur', null], [$dansLAutre['membre']['id'], $dansLAutre['avant']['role_magasin'], $dansLAutre['apres']])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_proprietaire_etend_la_selection_d_un_administrateur_depuis_sa_fiche`

- **Ligne** : 246
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CreerUnAdministrateurTest` · `test_proprietaire_cree_un_administrateur_de_tous_les_etablissements`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `administrateur()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(FicheDuMembre::class, ['record' => $administrateur->getRouteKey()])` ; `->mountAction('modifierLAdministrateur')` ; `->callMountedAction()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertActionDataSet(['portee' => 'selection', 'magasins' => [$lyon->id]])
3. ->assertHasNoActionErrors()
4. $this->assertSame([true, true], [$administrateur->fresh()->administreLeMagasin($lyon), $administrateur->fresh()->administreLeMagasin($villeurbanne)])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_proprietaire_reintegre_un_administrateur_retire_depuis_sa_fiche`

- **Ligne** : 267
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CreerUnAdministrateurTest` · `test_proprietaire_cree_un_administrateur_de_tous_les_etablissements`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `administrateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ChangerStatutCompteAction::class)` ; `Livewire::test(FicheDuMembre::class, ['record' => $administrateur->getRouteKey()])` ; `->callAction('reintegrer', ['portee' => 'tous'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasNoActionErrors()
3. $this->assertSame(StatutCompte::Actif, $administrateur->refresh()->statut)
4. $this->assertTrue($administrateur->administreTousLesMagasins())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_modifier_un_administrateur_global_inscrit_le_jet_130_dans_tous_les_magasins`

- **Ligne** : 283
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CreerUnAdministrateurTest` · `test_proprietaire_cree_un_administrateur_de_tous_les_etablissements`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `administrateur()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ModifierAdministrateurAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([$administrateur->id, [PermissionRegistry::FACTURE_VIEW], [PermissionRegistry::FACTURE_VIEW, PermissionRegistry::PRODUIT_VIEW]], [$dernier['membre']['id'], $dernier['avant']['permissions'], $dernier['apres']['permissions']], $chacun->nom)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_retrograder_un_administrateur_le_ramene_dans_le_magasin_de_son_identifiant`

- **Ligne** : 302
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CreerUnAdministrateurTest` · `test_proprietaire_cree_un_administrateur_de_tous_les_etablissements`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ChangerLeRoleDeSocieteAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertTrue($vendeur->refresh()->estMembre())
3. $this->assertSame([], $vendeur->autorisationsDeSociete())
4. $this->assertSame([[(int) $autre->id, RoleMagasin::Vendeur]], Affectation::query()->where('user_id', $vendeur->id)->get()->map(fn (Affectation $affectation): array => [(int) $affectation->magasin_id, $affectation->role])->all())
5. $this->assertSame((int) $autre->id, (int) $vendeur->magasinDeSonIdentifiant()?->id)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_retirer_un_administrateur_garde_son_role_sans_aucun_droit`

- **Ligne** : 322
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CreerUnAdministrateurTest` · `test_administrateur_d_une_selection`
- **Données de départ** : aides : `ouvrirUneSociete()`, `administrateur()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ChangerStatutCompteAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([RoleSociete::Administrateur, StatutCompte::Retire], [$administrateur->role_societe, $administrateur->statut])
3. $this->assertSame([[], []], [$administrateur->autorisationsDeSociete(), $administrateur->autorisationsDans($magasin)])
4. $this->assertSame(0, DB::table('autorisations_societe')->where('user_id', $administrateur->id)->count())
5. $this->assertSame(0, Affectation::query()->where('user_id', $administrateur->id)->count())
6. $this->assertFalse($administrateur->administreTousLesMagasins())
7. $this->assertSame([], $administrateur->magasinsDeSaPortee()->pluck('magasins.id')->all())
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_administrateur_suspendu_n_ouvre_plus_rien`

- **Ligne** : 343
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CreerUnAdministrateurTest` · `test_proprietaire_cree_un_administrateur_de_tous_les_etablissements`
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirUneSociete()`, `administrateur()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($administrateur)` ; `$this->actingAs($administrateur->refresh())`.
- **Geste** : `app(TenantContext::class)` ; `->set($magasin)` ; `app(ChangerStatutCompteAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertOk()
3. $this->fail("Aucun composant {$nomDuComposant} dans la page.") ⟵ TestCase::instantaneLivewire()
4. ->assertForbidden()
5. $this->assertSame('Origine', Produit::query()->withoutGlobalScopes()->findOrFail($produit->id)->nom)
6. $this->assertFalse($administrateur->canAccessPanel(Filament::getPanel('app')))
7. $this->assertFalse($administrateur->canAccessPanel(Filament::getPanel('societe')))
8. $this->assertFalse($administrateur->canAccessTenant($magasin->societe))
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_administrateur_ne_nomme_ni_ne_cree_ni_ne_modifie_un_administrateur`

- **Ligne** : 366
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CreerUnAdministrateurTest` · `test_proprietaire_cree_un_administrateur_de_tous_les_etablissements`
- **Données de départ** : aides : `ouvrirUneSociete()`, `administrateur()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerAdministrateurAction::class)` ; `->handle($administrateur, $magasin->societe, ['name' => 'Alix'], null, [], [])` ; `app(ChangerLeRoleDeSocieteAction::class)` ; `app(ModifierAdministrateurAction::class)` ; `Livewire::test(ListMembres::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(CreerAdministrateurAction::class)->handle($administrateur, $magasin->societe, ['name' => 'Alix'], null, [], []), AuthorizationException::class, CreerAdministrateurAction::MESSAGE_PROPRIETAIRE_SEUL)
3. $this->assertThrows(fn () => app(ChangerLeRoleDeSocieteAction::class)->versAdministrateur($administrateur, $vendeur, null, [], []), AuthorizationException::class)
4. $this->assertThrows(fn () => app(ModifierAdministrateurAction::class)->modifier($administrateur, $autreAdministrateur, null, PermissionRegistry::toutes(), AutorisationsSociete::toutes()), AuthorizationException::class)
5. $this->assertThrows(fn () => app(ChangerLeRoleDeSocieteAction::class)->versMembre($administrateur, $autreAdministrateur, RoleMagasin::Vendeur, null, $magasin->id), AuthorizationException::class)
6. ->assertActionHidden('creerUnAdministrateur')
7. $this->assertFalse(User::query()->where('name', 'Alix')->exists())
8. $this->assertTrue($vendeur->refresh()->estMembre())
9. $this->assertFalse($autreAdministrateur->refresh()->administreTousLesMagasins())
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_proprietaire_n_a_jamais_d_affectation`

- **Ligne** : 386
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CreerUnAdministrateurTest` · `test_proprietaire_cree_un_administrateur_de_tous_les_etablissements`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `ouvrirUnAutreMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ModifierAdministrateurAction::class)` ; `app(ChangerLeRoleDeSocieteAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(ModifierAdministrateurAction::class)->modifier($proprietaire, $proprietaire, null, [], []), AuthorizationException::class)
3. $this->assertThrows(fn () => app(ChangerLeRoleDeSocieteAction::class)->versAdministrateur($proprietaire, $proprietaire, null, [], []), AuthorizationException::class)
4. $this->assertSame(0, Affectation::query()->where('user_id', $proprietaire->id)->count())
5. $this->assertTrue($proprietaire->refresh()->estProprietaire())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_seul_un_administrateur_est_affecte_a_tous_les_magasins`

- **Ligne** : 403
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CreerUnAdministrateurTest` · `test_proprietaire_cree_un_administrateur_de_tous_les_etablissements`
- **Données de départ** : aides : `ouvrirUneSociete()`, `administrateur()`, `membre()`, `responsable()`, `collaborateurDuCabinetLie()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertSame([RoleSociete::Administrateur], User::query()->whereIn('id', $globales)->pluck('role_societe')->unique()->values()->all())
5. $this->assertSame(0, Affectation::query()->whereNull('magasin_id')->whereNotNull('role')->count())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_affectation_globale_ou_une_autorisation_de_societe_restee_a_un_membre_ne_donne_rien`

- **Ligne** : 421
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/PorteeDUnAdministrateurTest` · `test_tous_les_etablissements_en_une_affectation`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->retirerLaGardeDesDroits(GardesDesDroits::AFFECTATIONS)` ; `$this->retirerLaGardeDesDroits(GardesDesDroits::AUTORISATIONS_SOCIETE)` ; `DB::table('affectations')` ; `DB::table('autorisations_affectations')` ; `DB::table('autorisations_societe')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([], $vendeur->autorisationsDans($autre))
3. $this->assertSame([PermissionRegistry::FACTURE_VIEW], $vendeur->autorisationsDans($magasin))
4. $this->assertSame([], $vendeur->autorisationsDeSociete())
5. $this->assertFalse($vendeur->canAccessTenant($autre))
6. $this->assertFalse($vendeur->can(AutorisationsSociete::MAGASINS_GERER))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_retrograder_un_administrateur_ne_lui_laisse_aucun_droit_dans_un_magasin_cree_ensuite`

- **Ligne** : 440
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CreerUnAdministrateurTest` · `test_proprietaire_cree_un_administrateur_de_tous_les_etablissements`
- **Données de départ** : aides : `ouvrirUneSociete()`, `administrateur()`, `proprietaireDe()`, `ouvrirUnAutreMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ChangerLeRoleDeSocieteAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([], $administrateur->refresh()->autorisationsDans($nouveau))
3. $this->assertFalse($administrateur->canAccessTenant($nouveau))
4. $this->assertSame(0, Affectation::query()->where('user_id', $administrateur->id)->whereNull('magasin_id')->count())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_notifications_d_un_magasin_qui_sort_de_ses_droits_s_effacent`

- **Ligne** : 459
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/DroitsDesRolesTest` · `test_responsable_a_tous_les_droits_de_son_etablissement_jamais_de_la_societe`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `administrateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new FacturesPasseesEnRetard($concerne, ['FAC-'.$concerne->id]))` ; `app(ModifierAdministrateurAction::class)` ; `app(ChangerLeRoleDeSocieteAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([$magasin->id, $autre->id], $avis())
3. $this->assertSame([$autre->id], $avis())
4. $this->assertSame([$autre->id], $administrateur->refresh()->magasinsDeSesDroits())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_administrateur_a_tous_les_magasins_ou_une_selection_jamais_les_deux`

- **Ligne** : 485
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CreerUnAdministrateurTest` · `test_administrateur_d_une_selection`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `administrateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerAdministrateurAction::class)` ; `->handle($proprietaire, $magasin->societe, ['name' => 'Alix'], [], [], [])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(CreerAdministrateurAction::class)->handle($proprietaire, $magasin->societe, ['name' => 'Alix'], [], [], []), LogicException::class, PorteeDesAdministrateurs::MESSAGE_SANS_PORTEE)
3. $this->assertSame([null], Affectation::query()->where('user_id', $deTous->id)->pluck('magasin_id')->all())
4. $this->assertSame([$magasin->id], Affectation::query()->where('user_id', $deLaSelection->id)->pluck('magasin_id')->map(fn ($id): int => (int) $id)->all())
5. $this->assertFalse(User::query()->where('name', 'Alix')->exists())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_ligne_globale_restee_a_un_administrateur_d_une_selection_ne_donne_rien`

- **Ligne** : 505
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CreerUnAdministrateurTest` · `test_administrateur_d_une_selection`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `administrateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->retirerLaGardeDesDroits(GardesDesDroits::AFFECTATIONS)` ; `DB::table('affectations')` ; `DB::table('autorisations_affectations')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([], $administrateur->autorisationsDans($horsSelection))
3. $this->assertSame([], $administrateur->autorisationsDans($magasin))
4. $this->assertFalse($administrateur->administreTousLesMagasins())
5. $this->assertSame([], $administrateur->magasinsDeSaPortee()->pluck('magasins.id')->all())
6. $this->assertFalse($administrateur->canAccessTenant($horsSelection))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_modele_de_l_administrateur_ne_precoche_aucune_autorisation_de_vente`

- **Ligne** : 533
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/DroitsDesRolesTest` · `test_administrateur_ne_vend_que_si_on_lui_coche_la_vente`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListMembres::class)` ; `->mountAction('creerUnAdministrateur')` ; `->callMountedAction()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertSee('Vente (seulement si cet administrateur vend)')
3. $this->assertSame([], array_values(array_intersect(PermissionRegistry::deVente(), PermissionRegistry::modeleDeLAdministrateur(TypeDActivite::Commerce))))
4. $this->assertEqualsCanonicalizing(array_values(array_diff(PermissionRegistry::horsVente(), [PermissionRegistry::PARAMETRES_GERER, PermissionRegistry::DOCUMENTS_TELECHARGER, PermissionRegistry::GRAPHIQUES_VOIR, PermissionRegistry::CHARGES_AJOUTER, PermissionRegistry::CHARGES_VALIDER])), PermissionRegistry::modeleDeLAdministrateur(TypeDActivite::Commerce))
5. $this->assertEmpty($page->get('mountedActionsData.0.autorisations_magasin_vente'))
6. $this->assertEmpty($page->get('mountedActionsData.0.autorisations_magasin_proprietaire'))
7. ->assertHasNoActionErrors()
8. $this->assertSame([], array_values(array_intersect(PermissionRegistry::deVente(), $alix->autorisationsDans($magasin))))
9. $this->assertFalse($alix->tientUneCaisseDans($magasin))
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_administrateur_sans_autorisation_de_vente_ne_vend_ni_par_l_ecran_ni_par_livewire_ni_par_l_action_ni_par_une_demande_fabriquee`

- **Ligne** : 559
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/DroitsDesRolesTest` · `test_administrateur_ne_vend_que_si_on_lui_coche_la_vente`
- **Données de départ** : fabriques : `Client`, `PanierCaisse (avecLeProduit)`, `Produit` ; aides : `ouvrirUneSociete()`, `administrateur()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle($responsable, Client::factory()->create(), $this->lignes())` ; `$this->get(Caisse::getUrl(tenant: $magasin))` ; `Livewire::test(ListFactures::class)` ; `Livewire::test(CreateFacture::class)` ; `->handle($administrateur, Client::factory()->create(), $this->lignes())` ; `app(EmettreFactureAction::class)` ; `->handle($administrateur, $brouillon)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (14) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail("Aucun composant {$nomDuComposant} dans la page.") ⟵ TestCase::instantaneLivewire()
3. ->assertOk()
4. ->assertForbidden()
5. ->assertActionHidden('create')
6. ->assertTableActionHidden('emettre', $brouillon)
7. ->assertForbidden()
8. $this->assertThrows(fn () => app(CreerFactureAction::class)->handle($administrateur, Client::factory()->create(), $this->lignes()), AuthorizationException::class, LecteurDesDroits::REFUS)
9. $this->assertThrows(fn () => app(EmettreFactureAction::class)->handle($administrateur, $brouillon), AuthorizationException::class, LecteurDesDroits::REFUS)
10. ->assertForbidden()
11. $this->assertSame([1, StatutFacture::Brouillon], [Facture::query()->count(), $brouillon->fresh()->statut])
12. $this->assertFalse($administrateur->tientUneCaisseDans($magasin))
13. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
14. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_administrateur_a_qui_le_proprietaire_coche_la_vente_vend_avec_une_caisse_a_la_fois`

- **Ligne** : 587
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/DroitsDesRolesTest` · `test_administrateur_ne_vend_que_si_on_lui_coche_la_vente`
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `administrateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(FermerSaCaisseAction::class)` ; `->handle($administrateur, $administrateur)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame($lyon->id, $vendre($lyon)->magasin_id)
3. $this->assertThrows(fn () => $vendre($villeurbanne), LogicException::class, 'Fermez d\'abord votre caisse de Lyon : vous n\'encaissez que dans un magasin à la fois.')
4. $this->assertSame(0, Facture::withoutGlobalScope(MagasinScope::class)->where('magasin_id', $villeurbanne->id)->count())
5. $this->assertSame($villeurbanne->id, $vendre($villeurbanne)->magasin_id)
6. $this->assertTrue($administrateur->tientUneCaisseDans($lyon) && $administrateur->tientUneCaisseDans($villeurbanne))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_vendeur_nomme_administrateur_ne_garde_aucune_autorisation_de_vente`

- **Ligne** : 610
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/DroitsDesRolesTest` · `test_administrateur_ne_vend_que_si_on_lui_coche_la_vente`
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirUneSociete()`, `membre()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(FicheDuMembre::class, ['record' => $vendeur->getRouteKey()])` ; `->mountAction('changerLeRoleDeSociete')` ; `->callMountedAction()` ; `app(TenantContext::class)` ; `->set($magasin)` ; `app(CreerFactureAction::class)` ; `->handle($administrateur, Client::factory()->create(), $this->lignes())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertTrue($vendeur->tientUneCaisseDans($magasin))
3. $this->assertEmpty($page->get('mountedActionsData.0.autorisations_magasin_vente'))
4. $this->assertEqualsCanonicalizing(PermissionRegistry::modeleDeLAdministrateur(TypeDActivite::Commerce), $page->get('mountedActionsData.0.autorisations_magasin'))
5. ->assertHasNoActionErrors()
6. $this->assertSame(RoleSociete::Administrateur, $administrateur->role_societe)
7. $this->assertSame([], array_values(array_intersect(PermissionRegistry::deVente(), $administrateur->autorisationsDans($magasin))))
8. $this->assertFalse($administrateur->tientUneCaisseDans($magasin))
9. $this->assertThrows(fn () => app(CreerFactureAction::class)->handle($administrateur, Client::factory()->create(), $this->lignes()), AuthorizationException::class, LecteurDesDroits::REFUS)
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_autorisation_redonner_l_acces_n_est_jamais_precochee_et_reste_permise_en_lecture_seule`

- **Ligne** : 636
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CreerUnAdministrateurTest` · `test_parametres_de_la_societe_seulement_avec_l_acces_a_tous`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `administrateur()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListMembres::class)` ; `->mountAction('creerUnAdministrateur')` ; `app(RedonnerLAccesAction::class)` ; `->handle($administrateur, $vendeur, false)` ; `->handle($administrateur, $vendeur->refresh(), false)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertNotContains(AutorisationsSociete::ACCES_REDONNER, $page->get('mountedActionsData.0.autorisations_societe'))
3. $this->assertNotContains(AutorisationsSociete::ACCES_REDONNER, AutorisationsSociete::modeleDeLAdministrateur())
4. $this->assertTrue($administrateur->can(AutorisationsSociete::ACCES_REDONNER))
5. $this->assertFalse($administrateur->can(AutorisationsSociete::MAGASINS_GERER))
6. $this->assertTrue(app(RedonnerLAccesAction::class)->handle($administrateur, $vendeur, false))
7. $this->assertTrue($vendeur->refresh()->mot_de_passe_est_l_identifiant)
8. $this->assertFalse($administrateur->can(AutorisationsSociete::ACCES_REDONNER))
9. $this->assertThrows(fn () => app(RedonnerLAccesAction::class)->handle($administrateur, $vendeur->refresh(), false), AuthorizationException::class)
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
