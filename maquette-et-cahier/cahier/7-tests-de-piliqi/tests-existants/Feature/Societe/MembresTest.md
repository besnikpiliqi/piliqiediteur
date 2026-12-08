# `tests/Feature/Societe/MembresTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (14)
- **Objet** : Société, établissements, équipe, comptes et journal d'audit.
- **Tests** : 14 ; **assertions** (développées dans les aides) : 111 ; sorts : adapter 14

## `test_le_proprietaire_cree_un_vendeur_pour_un_magasin_avec_son_identifiant_pour_premier_mot_de_passe`

- **Ligne** : 49
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CreerUnCompteTest` · `test_proprietaire_cree_un_vendeur_et_un_observateur`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-11-08 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListMembres::class)` ; `->mountAction('creerUnMembre')` ; `->set('mountedActionsData.0.autorisations', [])` ; `->callMountedAction()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (14) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasNoActionErrors()
3. ->assertActionMounted('compteCree')
4. $this->assertSame([RoleSociete::Membre, StatutCompte::Actif, true, (int) $proprietaire->id, null], [$paul->role_societe, $paul->statut, $paul->mot_de_passe_est_l_identifiant, (int) $paul->cree_par, $paul->email])
5. $this->assertTrue(Hash::check($identifiant, $paul->password))
6. $this->assertNull($paul->email_verified_at)
7. $this->assertTrue($paul->peutAgir())
8. $this->assertSame([[(int) $autre->id, RoleMagasin::Vendeur]], Affectation::query()->where('user_id', $paul->id)->get()->map(fn (Affectation $affectation): array => [(int) $affectation->magasin_id, $affectation->role])->all())
9. $this->assertSame([PermissionRegistry::FACTURE_VIEW], $paul->autorisationsDans($autre))
10. $this->assertSame([(int) $autre->id, false], [(int) $paul->magasinDeSonIdentifiant()?->id, $paul->peutOuvrir($magasin)])
11. $this->assertTrue(Hash::check($identifiant, $paul->refresh()->password))
12. $this->assertTrue($paul->peutAgir())
13. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
14. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_premier_mot_de_passe_n_est_jamais_journalise_ni_envoye_par_e_mail`

- **Ligne** : 86
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CreerUnCompteTest` · `test_proprietaire_cree_un_vendeur_et_un_observateur`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerMembreAction::class)` ; `->handle($this->proprietaireDe($magasin), $magasin, ['name' => 'Paul'], RoleMagasin::Vendeur)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. Notification::assertNothingSentTo($compte)
3. $this->assertSame(0, DB::table('enregistrements_fiscaux')->where('contenu', 'like', "%{$identifiant}%")->count())
4. $this->assertSame(0, DB::table('journal_audit')->where('nouvelles_valeurs', 'like', "%{$identifiant}%")->orWhere('anciennes_valeurs', 'like', "%{$identifiant}%")->count())
5. $this->assertSame(0, DB::table('users')->where('password', $identifiant)->count())
6. $this->assertNotEmpty($this->entreesDAudit($magasin->societe, ActionAuditee::MembreCree))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_creation_inscrit_les_droits_dans_son_magasin_en_un_evenement`

- **Ligne** : 106
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CreerUnCompteTest` · `test_responsable_cree_un_vendeur_de_son_etablissement`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerMembreAction::class)` ; `->handle($this->proprietaireDe($magasin), $magasin, ['name' => 'Paul'], RoleMagasin::Vendeur, [PermissionRegistry::FACTURE_VIEW])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([['membre' => ['id' => $paul->id, 'nom' => 'Paul'], 'avant' => null, 'apres' => ['role_societe' => 'membre', 'role_magasin' => 'vendeur', 'statut' => 'actif', 'permissions' => [PermissionRegistry::FACTURE_VIEW]],]], $siens)
3. $this->assertCount($avantDansLAutre, $this->modificationsDesDroits($autre))
4. $this->assertCount(1, $this->entreesDAudit($magasin->societe, ActionAuditee::MembreCree))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_magasin_d_une_autre_societe_ne_s_affecte_jamais`

- **Ligne** : 128
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CreerUnCompteTest` · `test_personne_qui_rejoint_une_autre_societe_recoit_un_nouveau_compte`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerMembreAction::class)` ; `->handle($proprietaireA, $magasinB, ['name' => 'Paul'], RoleMagasin::Vendeur)` ; `->handle($proprietaireA, $magasinB, ['name' => 'Paul'], RoleMagasin::Responsable)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->assertThrows(fn () => app(CreerMembreAction::class)->handle($proprietaireA, $magasinB, ['name' => 'Paul'], RoleMagasin::Vendeur), AuthorizationException::class)
4. $this->assertThrows(fn () => app(CreerMembreAction::class)->handle($proprietaireA, $magasinB, ['name' => 'Paul'], RoleMagasin::Responsable), AuthorizationException::class)
5. $this->assertFalse(User::query()->where('name', 'Paul')->exists())
6. $this->assertSame(0, Affectation::withoutGlobalScopes()->where('magasin_id', $magasinB->id)->count())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_aucune_creation_ni_modification_ne_donne_la_propriete`

- **Ligne** : 145
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CreerUnCompteTest` · `test_proprietaire_cree_un_vendeur_et_un_observateur`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerMembreAction::class)` ; `->handle($proprietaire, $magasin, ['name' => 'Paul', 'role_societe' => 'proprietaire'], 'proprietaire')` ; `app(ModifierMembreAction::class)` ; `->handle($proprietaire, $vendeur, 'proprietaire')` ; `->handle($proprietaire, $magasin, ['name' => 'Paul', 'role_societe' => 'proprietaire'], RoleMagasin::Vendeur)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(CreerMembreAction::class)->handle($proprietaire, $magasin, ['name' => 'Paul', 'role_societe' => 'proprietaire'], 'proprietaire'), LogicException::class, 'Rôle de magasin inconnu.')
3. $this->assertThrows(fn () => app(ModifierMembreAction::class)->handle($proprietaire, $vendeur, 'proprietaire'), LogicException::class, 'Rôle de magasin inconnu.')
4. $this->assertSame(RoleSociete::Membre, $paul->refresh()->role_societe)
5. $this->assertSame(RoleSociete::Membre, $vendeur->refresh()->role_societe)
6. $this->assertSame([$proprietaire->id], User::query()->where('societe_id', $magasin->societe_id)->where('role_societe', RoleSociete::Proprietaire->value)->pluck('id')->all())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_creer_un_compte_du_nom_d_un_compte_suspendu_ou_retire_du_magasin_propose_de_le_reactiver_ou_de_le_reintegrer`

- **Ligne** : 166
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CreerUnCompteTest` · `test_responsable_cree_un_vendeur_de_son_etablissement`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ChangerStatutCompteAction::class)` ; `Livewire::test(ListEquipeDuMagasin::class)` ; `->mountAction('creerUnCompte')` ; `->callMountedAction()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertSee('Un compte suspendu porte déjà ce nom dans ce magasin')
3. ->assertFormFieldIsHidden('reprendre', 'mountedActionForm')
4. ->assertFormFieldIsVisible('reprendre', 'mountedActionForm')
5. ->assertHasNoActionErrors()
6. $this->assertSame([StatutCompte::Suspendu, StatutCompte::Actif], [$suspendu->refresh()->statut, $retire->refresh()->statut])
7. $this->assertSame([RoleMagasin::Observateur, $identifiantDuRetire], [Affectation::query()->where('user_id', $retire->id)->sole()->role, $retire->identifiantDeConnexion()])
8. $this->assertSame($comptes, User::query()->where('societe_id', $magasin->societe_id)->count())
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_ecran_de_creation_montre_le_refus_du_compte_de_trop_du_jour`

- **Ligne** : 200
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CreerUnCompteTest` · `test_personne_qui_rejoint_une_autre_societe_recoit_un_nouveau_compte`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerMembreAction::class)` ; `->handle($proprietaire, $magasin, ['name' => "Vendeur {$numero}"], RoleMagasin::Vendeur)` ; `Livewire::test(ListMembres::class)` ; `->callAction('creerUnMembre', ['magasin_id' => $magasin->id, 'name' => 'De trop', 'role' => RoleMagasin::Vendeur->value])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertNotified(CreationDesComptes::messageDeLaLimite($limite))
3. $this->assertSame($limite, User::query()->where('cree_par', $proprietaire->id)->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_modifier_son_role_s_ouvre_sur_la_fiche_d_un_membre_et_jamais_sur_celle_d_un_administrateur`

- **Ligne** : 226
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CreerUnCompteTest` · `test_qui_cree_quel_role`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `membre()`, `administrateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(FicheDuMembre::class, ['record' => $vendeur->getRouteKey()])` ; `->mountAction('modifierSonRole')` ; `Livewire::test(FicheDuMembre::class, ['record' => $administrateur->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertActionVisible('modifierSonRole')
3. ->assertActionMounted('modifierSonRole')
4. ->assertActionHidden('modifierSonRole')
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_proprietaire_change_le_role_d_un_membre_et_le_reintegre_depuis_sa_fiche`

- **Ligne** : 246
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CreerUnCompteTest` · `test_qui_cree_quel_role`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(FicheDuMembre::class, ['record' => $vendeur->getRouteKey()])` ; `->callAction('modifierSonRole', ['role' => RoleMagasin::Observateur->value])` ; `app(ChangerStatutCompteAction::class)` ; `->callAction('reintegrer', ['role' => RoleMagasin::Vendeur->value])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasNoActionErrors()
3. ->assertNotified('Son rôle est enregistré.')
4. $this->assertSame(RoleMagasin::Observateur, Affectation::query()->where('user_id', $vendeur->id)->sole()->role)
5. ->assertHasNoActionErrors()
6. $this->assertSame(StatutCompte::Actif, $vendeur->refresh()->statut)
7. $this->assertSame(RoleMagasin::Vendeur, Affectation::query()->where('user_id', $vendeur->id)->sole()->role)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_compte_de_trop_du_jour_est_refuse_a_son_auteur`

- **Ligne** : 274
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CreerUnCompteTest` · `test_personne_qui_rejoint_une_autre_societe_recoit_un_nouveau_compte`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `responsable()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-10 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerMembreAction::class)` ; `->handle($proprietaire, $magasin, ['name' => "Vendeur {$numero}"], RoleMagasin::Vendeur)` ; `->handle($proprietaire, $magasin, ['name' => 'De trop'], RoleMagasin::Vendeur)` ; `->handle($responsable, $magasin, ['name' => 'Par le responsable'], RoleMagasin::Vendeur)` ; `->handle($proprietaire, $magasin, ['name' => 'Le lendemain'], RoleMagasin::Vendeur)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(CreerMembreAction::class)->handle($proprietaire, $magasin, ['name' => 'De trop'], RoleMagasin::Vendeur), ValidationException::class, CreationDesComptes::messageDeLaLimite($limite),)
3. $this->assertSame($limite, User::query()->where('cree_par', $proprietaire->id)->count())
4. $this->assertTrue(app(CreerMembreAction::class)->handle($responsable, $magasin, ['name' => 'Par le responsable'], RoleMagasin::Vendeur)->exists)
5. $this->assertTrue(app(CreerMembreAction::class)->handle($proprietaire, $magasin, ['name' => 'Le lendemain'], RoleMagasin::Vendeur)->exists)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_compte_tout_juste_cree_repond_sans_erreur_et_comme_relu`

- **Ligne** : 303
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CreerUnCompteTest` · `test_proprietaire_cree_un_vendeur_et_un_observateur`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerMembreAction::class)` ; `->handle($this->proprietaireDe($magasin), $magasin, ['name' => 'Paul'], RoleMagasin::Vendeur)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([$relu->mot_de_passe_est_l_identifiant, $relu->estActif(), $relu->estMembre(), $relu->peutAgir(), $relu->email_verified_at, $relu->identifiantDeConnexion()], [$compte->mot_de_passe_est_l_identifiant, $compte->estActif(), $compte->estMembre(), $compte->peutAgir(), $compte->email_verified_at, $compte->identifiantDeConnexion()],)
3. $this->assertSame([true, true, true, true, null], [$compte->mot_de_passe_est_l_identifiant, $compte->estActif(), $compte->estMembre(), $compte->peutAgir(), $compte->email_verified_at])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_compte_cree_par_la_societe_n_a_pas_d_adresse_confirmee`

- **Ligne** : 322
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CreerUnCompteTest` · `test_personne_qui_rejoint_une_autre_societe_recoit_un_nouveau_compte`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `ouvrirUnCabinet()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerMembreAction::class)` ; `->handle($proprietaire, $magasin, ['name' => 'Membre'], RoleMagasin::Vendeur)` ; `->handle($proprietaire, $magasin, ['name' => 'Responsable'], RoleMagasin::Responsable)` ; `app(CreerAdministrateurAction::class)` ; `->handle($proprietaire, $magasin->societe, ['name' => 'Administrateur'], null, [], [])` ; `app(CreerCollaborateurAction::class)` ; `->handle($this->proprietaireDuCabinet($cabinet), $cabinet, ['name' => 'Collaborateur'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertSame([null, null], [$compte->email, $compte->email_verified_at], $compte->name)
5. $this->assertTrue($compte->mot_de_passe_est_l_identifiant, $compte->name)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_membre_cree_par_l_aide_de_test_agit_et_n_a_pas_d_adresse_confirmee`

- **Ligne** : 345
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CreerUnCompteTest` · `test_proprietaire_cree_un_vendeur_et_un_observateur`
- **Données de départ** : aides : `ouvrirUneSociete()`, `membre()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([true, false, null], [$vendeur->peutAgir(), $vendeur->mot_de_passe_est_l_identifiant, $vendeur->email_verified_at])
3. $this->assertTrue($vendeur->peutOuvrir($magasin))
4. $this->assertTrue(Hash::check(self::MOT_DE_PASSE_CHOISI, $vendeur->password))
5. $this->assertSame($this->proprietaireDe($magasin)->id, (int) $vendeur->cree_par)
6. $this->assertInstanceOf(Magasin::class, $magasin)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fiche_d_un_expert_comptable_redonne_l_acces_en_sa_presence_ou_par_un_lien_seulement`

- **Ligne** : 365
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CreerUnCompteTest` · `test_qui_cree_quel_role`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(FicheDuMembre::class, ['record' => $expert->getRouteKey()])` ; `->mountAction('redonnerLAcces')` ; `->callAction('redonnerLAcces', ['mode' => 'present', 'mot_de_passe' => 'Nouveau-Mot-2026!', 'mot_de_passe_confirmation' => 'Nouveau-Mot-2026!'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertSee('En sa présence : elle tape elle-même son nouveau mot de passe')
3. ->assertSee('Lui envoyer un nouveau lien, valable 7 jours, à marc.petit@petit-associes.test')
4. ->assertDontSee('son mot de passe redevient son identifiant')
5. $this->assertTrue(Hash::check(self::MOT_DE_PASSE_CHOISI, $expert->fresh()->password))
6. $this->assertFalse((bool) $expert->fresh()->mot_de_passe_est_l_identifiant)
7. ->assertHasNoActionErrors()
8. $this->assertTrue(Hash::check('Nouveau-Mot-2026!', $expert->fresh()->password))
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
