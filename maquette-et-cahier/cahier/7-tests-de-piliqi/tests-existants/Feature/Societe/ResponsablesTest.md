# `tests/Feature/Societe/ResponsablesTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (24)
- **Objet** : Société, établissements, équipe, comptes et journal d'audit.
- **Tests** : 24 ; **assertions** (développées dans les aides) : 173 ; sorts : adapter 24

## `test_le_proprietaire_nomme_plusieurs_responsables_dans_un_magasin_et_une_personne_responsable_de_deux_magasins_a_deux_comptes`

- **Ligne** : 56
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/NommerUnResponsableTest` · `test_proprietaire_nomme_un_vendeur_responsable`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerMembreAction::class)` ; `->handle($proprietaire, $magasin, ['name' => 'Premier'], RoleMagasin::Responsable)` ; `->handle($proprietaire, $autre, ['name' => 'Premier'], RoleMagasin::Responsable)` ; `app(ModifierMembreAction::class)` ; `->handle($proprietaire, $vendeur, RoleMagasin::Responsable)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertEqualsCanonicalizing([$premier->id, $vendeur->id], Affectation::query()->where('magasin_id', $magasin->id)->where('role', RoleMagasin::Responsable->value)->pluck('user_id')->map(fn ($id): int => (int) $id)->all())
3. $this->assertSame([[(int) $magasin->id], [(int) $autre->id]], [Affectation::query()->where('user_id', $premier->id)->pluck('magasin_id')->map(fn ($id): int => (int) $id)->all(), Affectation::query()->where('user_id', $premierLaBas->id)->pluck('magasin_id')->map(fn ($id): int => (int) $id)->all(),])
4. $this->assertNotSame($premier->identifiantDeConnexion(), $premierLaBas->identifiantDeConnexion())
5. $this->assertNull(Affectation::query()->where('user_id', $vendeur->id)->sole()->nomme_par)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_administrateur_sans_l_autorisation_ne_nomme_aucun_responsable`

- **Ligne** : 81
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/NommerUnResponsableTest` · `test_administrateur_autorise_nomme_et_previent_le_proprietaire`
- **Données de départ** : aides : `ouvrirUneSociete()`, `administrateur()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerMembreAction::class)` ; `->handle($administrateur, $magasin, ['name' => 'Chef'], RoleMagasin::Responsable)` ; `app(ModifierMembreAction::class)` ; `->handle($administrateur, $vendeur, RoleMagasin::Responsable)` ; `$this->get(MembreResource::getUrl('index', ['tenant' => $magasin->societe]))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($administrateur->can('nommerUnResponsable', $magasin))
3. $this->assertThrows(fn () => app(CreerMembreAction::class)->handle($administrateur, $magasin, ['name' => 'Chef'], RoleMagasin::Responsable), AuthorizationException::class)
4. $this->assertThrows(fn () => app(ModifierMembreAction::class)->handle($administrateur, $vendeur, RoleMagasin::Responsable), AuthorizationException::class)
5. ->assertForbidden()
6. $this->assertFalse(User::query()->where('name', 'Chef')->exists())
7. $this->assertSame(RoleMagasin::Vendeur, Affectation::query()->where('user_id', $vendeur->id)->sole()->role)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_administrateur_sans_l_autorisation_ne_voit_aucun_compte`

- **Ligne** : 97
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/NommerUnResponsableTest` · `test_administrateur_autorise_nomme_et_previent_le_proprietaire`
- **Données de départ** : aides : `ouvrirUneSociete()`, `administrateur()`, `responsable()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(PorteeDesDroits::class)` ; `$this->get(MembreResource::getUrl('index', ['tenant' => $magasin->societe]))` ; `$this->get(MembreResource::getUrl('view', ['record' => $responsable, 'tenant' => $magasin->societe]))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(0, app(PorteeDesDroits::class)->comptesVisibles($administrateur)->count())
3. $this->assertFalse($administrateur->can('viewAny', User::class))
4. ->assertForbidden()
5. ->assertNotFound()
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_administrateur_autorise_nomme_et_retire_les_responsables_de_ses_seuls_magasins`

- **Ligne** : 116
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/NommerUnResponsableTest` · `test_administrateur_autorise_nomme_et_previent_le_proprietaire`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `administrateur()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerMembreAction::class)` ; `->handle($administrateur, $magasin, ['name' => 'Chef'], RoleMagasin::Responsable)` ; `->handle($administrateur, $autre, ['name' => 'Chef'], RoleMagasin::Responsable)` ; `app(ModifierMembreAction::class)` ; `->handle($administrateur, $vendeur, RoleMagasin::Responsable)` ; `app(ChangerStatutCompteAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([[(int) $magasin->id, RoleMagasin::Responsable]], Affectation::query()->where('user_id', $nouveau->id)->get()->map(fn (Affectation $affectation): array => [(int) $affectation->magasin_id, $affectation->role])->all())
3. $this->assertSame([[(int) $autre->id, RoleMagasin::Responsable]], Affectation::query()->where('user_id', $nouveauLaBas->id)->get()->map(fn (Affectation $affectation): array => [(int) $affectation->magasin_id, $affectation->role])->all())
4. $this->assertSame(RoleMagasin::Responsable, Affectation::query()->where('user_id', $vendeur->id)->sole()->role)
5. $this->assertSame(StatutCompte::Retire, $vendeur->refresh()->statut)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_administrateur_autorise_d_une_selection_ne_nomme_aucun_responsable_hors_de_sa_selection`

- **Ligne** : 136
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/NommerUnResponsableTest` · `test_administrateur_autorise_nomme_et_previent_le_proprietaire`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `administrateur()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerMembreAction::class)` ; `->handle($administrateur, $horsSelection, ['name' => 'Chef'], RoleMagasin::Responsable)` ; `app(ModifierMembreAction::class)` ; `->handle($administrateur, $vendeurAilleurs, RoleMagasin::Responsable)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($administrateur->can('nommerUnResponsable', $horsSelection))
3. $this->assertThrows(fn () => app(CreerMembreAction::class)->handle($administrateur, $horsSelection, ['name' => 'Chef'], RoleMagasin::Responsable), AuthorizationException::class)
4. $this->assertThrows(fn () => app(ModifierMembreAction::class)->handle($administrateur, $vendeurAilleurs, RoleMagasin::Responsable), AuthorizationException::class)
5. $this->assertFalse(User::query()->where('name', 'Chef')->exists())
6. $this->assertSame(RoleMagasin::Vendeur, Affectation::query()->where('user_id', $vendeurAilleurs->id)->sole()->role)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_magasin_hors_de_la_portee_force_dans_la_nomination_d_un_responsable_est_refuse`

- **Ligne** : 156
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/NommerUnResponsableTest` · `test_proprietaire_nomme_un_vendeur_responsable`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `administrateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListMembres::class)` ; `->callAction('nommerUnResponsable', ['magasin_id' => $horsPortee->id, 'compte' => 'nouveau', 'name' => 'Chef'])` ; `app(CreerMembreAction::class)` ; `->handle($administrateur, $horsPortee, ['name' => 'Chef'], RoleMagasin::Responsable)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertNotified(PorteeDesDroits::REFUS)
3. $this->assertThrows(fn () => app(CreerMembreAction::class)->handle($administrateur, $horsPortee, ['name' => 'Chef'], RoleMagasin::Responsable), AuthorizationException::class)
4. $this->assertFalse(User::query()->where('name', 'Chef')->exists())
5. $this->assertSame(0, Affectation::query()->where('magasin_id', $horsPortee->id)->count())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_administrateur_autorise_ne_voit_et_ne_nomme_que_les_responsables_de_ses_magasins`

- **Ligne** : 172
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/NommerUnResponsableTest` · `test_administrateur_autorise_nomme_et_previent_le_proprietaire`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `administrateur()`, `responsable()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListMembres::class)` ; `$this->get(MembreResource::getUrl('view', ['record' => $responsableAilleurs, 'tenant' => $magasin->societe]))` ; `app(PorteeDesDroits::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertCanSeeTableRecords([$responsable])
3. ->assertCanNotSeeTableRecords([$responsableAilleurs, $vendeur, $administrateur])
4. ->assertNotFound()
5. $this->assertSame([$vendeur->id], app(PorteeDesDroits::class)->candidatsResponsables($administrateur, $magasin)->pluck('users.id')->map(fn ($id): int => (int) $id)->all())
6. $this->assertSame(0, app(PorteeDesDroits::class)->candidatsResponsables($administrateur, $horsPortee)->count())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_administrateur_autorise_ne_nomme_jamais_le_proprietaire_ni_un_administrateur`

- **Ligne** : 190
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/NommerUnResponsableTest` · `test_administrateur_autorise_nomme_et_previent_le_proprietaire`
- **Données de départ** : aides : `ouvrirUneSociete()`, `administrateur()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ModifierMembreAction::class)` ; `->handle($administrateur, $cible, RoleMagasin::Responsable)` ; `app(PorteeDesDroits::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(ModifierMembreAction::class)->handle($administrateur, $cible, RoleMagasin::Responsable), AuthorizationException::class)
3. $this->assertSame(0, Affectation::query()->where('user_id', $cible->id)->whereNotNull('role')->count(), $cible->name)
4. $this->assertSame([], array_values(array_intersect(array_map(fn (User $cible): int => $cible->id, $cibles), app(PorteeDesDroits::class)->candidatsResponsables($administrateur, $magasin)->pluck('users.id')->map(fn ($id): int => (int) $id)->all())))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_administrateur_autorise_nomme_un_compte_dont_le_mot_de_passe_est_l_identifiant_avec_un_avertissement`

- **Ligne** : 209
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/NommerUnResponsableTest` · `test_administrateur_autorise_nomme_et_previent_le_proprietaire`
- **Données de départ** : aides : `ouvrirUneSociete()`, `administrateur()`, `compteAuMotDePasseIdentifiant()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(PorteeDesDroits::class)` ; `Livewire::test(ListMembres::class)` ; `->mountAction('nommerUnResponsable')` ; `->callMountedAction()` ; `app(ModifierMembreAction::class)` ; `->handle($administrateur, $definitif, RoleMagasin::Responsable)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertContains((int) $auMotDePasseIdentifiant->id, app(PorteeDesDroits::class)->candidatsResponsables($administrateur, $magasin)->pluck('users.id')->map(fn ($id): int => (int) $id)->all())
3. ->assertSee(ListMembres::AVERTISSEMENT_IDENTIFIANT)
4. ->assertHasNoActionErrors()
5. $this->assertSame(RoleMagasin::Responsable, Affectation::query()->where('user_id', $auMotDePasseIdentifiant->id)->sole()->role)
6. $this->assertTrue($auMotDePasseIdentifiant->refresh()->mot_de_passe_est_l_identifiant)
7. $this->assertSame(RoleMagasin::Responsable, Affectation::query()->where('user_id', $definitif->id)->sole()->role)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_personne_presente_nommee_responsable_choisit_son_mot_de_passe_dans_la_meme_fenetre`

- **Ligne** : 236
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ModifierUnCompteTest` · `test_seul_le_proprietaire_change_un_responsable_ou_un_administrateur`
- **Données de départ** : aides : `ouvrirUneSociete()`, `administrateur()`, `compteAuMotDePasseIdentifiant()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListMembres::class)` ; `->mountAction('nommerUnResponsable')` ; `->callMountedAction()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasNoActionErrors()
3. $this->assertSame(RoleMagasin::Responsable, Affectation::query()->where('user_id', $auMotDePasseIdentifiant->id)->sole()->role)
4. $this->assertTrue(Hash::check('mot-de-passe-de-paul', $auMotDePasseIdentifiant->refresh()->password))
5. $this->assertFalse($auMotDePasseIdentifiant->mot_de_passe_est_l_identifiant)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_proprietaire_est_prevenu_de_chaque_responsable_nomme_par_un_administrateur`

- **Ligne** : 259
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/NommerUnResponsableTest` · `test_administrateur_autorise_nomme_et_previent_le_proprietaire`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `administrateur()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerMembreAction::class)` ; `->handle($administrateur, $magasin, ['name' => 'Chef'], RoleMagasin::Responsable)` ; `app(ModifierMembreAction::class)` ; `->handle($administrateur, $vendeur, RoleMagasin::Responsable)` ; `->handle($proprietaire, $magasin, ['name' => 'Par le propriétaire'], RoleMagasin::Responsable)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. Notification::assertSentToTimes($proprietaire, ResponsableNommeParUnAdministrateur::class, 2)
3. Notification::assertSentTo($proprietaire, ResponsableNommeParUnAdministrateur::class, fn (ResponsableNommeParUnAdministrateur $avis): bool => $avis->responsable->is($nouveau) && $avis->administrateur->is($administrateur) && $avis->magasin->is($magasin))
4. Notification::assertNotSentTo($administrateur, ResponsableNommeParUnAdministrateur::class)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_nomination_par_un_administrateur_prend_effet_immediatement`

- **Ligne** : 276
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/NommerUnResponsableTest` · `test_administrateur_autorise_nomme_et_previent_le_proprietaire`
- **Données de départ** : aides : `ouvrirUneSociete()`, `administrateur()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ModifierMembreAction::class)` ; `->handle($administrateur, $vendeur, RoleMagasin::Responsable)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertTrue($vendeur->estResponsableDe($magasin))
3. $this->assertEqualsCanonicalizing(array_values(array_diff(self::toutesCellesDUnCompteDeLaSociete(), PermissionRegistry::cocheesParLeProprietaire($magasin->societe->type_activite))), $vendeur->autorisationsDans($magasin))
4. $this->assertSame([(int) $administrateur->id, ['role' => 'vendeur', 'autorisations' => [PermissionRegistry::FACTURE_VIEW]]], [(int) $affectation->nomme_par, $affectation->avant_la_nomination])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_proprietaire_annule_une_nomination_en_un_clic`

- **Ligne** : 297
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/AnnulerUneNominationTest` · `test_proprietaire_annule_et_le_compte_retrouve_son_etat`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `administrateur()`, `membre()`, `venteDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerMembreAction::class)` ; `->handle($administrateur, $magasin, ['name' => 'Chef'], RoleMagasin::Responsable)` ; `app(ModifierMembreAction::class)` ; `->handle($administrateur, $vendeur, RoleMagasin::Responsable)` ; `Livewire::test(FicheDuMembre::class, ['record' => $vendeur->getRouteKey()])` ; `->callAction('annulerLaNomination', ['affectation' => Affectation::query()->where('user_id', $vendeur->id)->sole()->id])` ; `app(AnnulerUneNominationAction::class)` ; `->handle($proprietaire, Affectation::query()->where('user_id', $nouveau->id)->sole())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasNoActionErrors()
3. $this->assertSame([RoleMagasin::Vendeur, null, null], [$affectation->role, $affectation->nomme_par, $affectation->avant_la_nomination])
4. $this->assertSame([PermissionRegistry::CLIENT_VIEW, PermissionRegistry::FACTURE_CREATE, PermissionRegistry::FACTURE_EMETTRE, PermissionRegistry::FACTURE_VIEW, PermissionRegistry::PRODUIT_VIEW], $affectation->autorisations())
5. $this->assertSame(StatutCompte::Retire, $nouveau->refresh()->statut)
6. $this->assertSame(0, Affectation::query()->where('user_id', $nouveau->id)->count())
7. $this->assertSame([StatutFacture::Emise, $vente->numero, (int) $vendeur->id], [$vente->fresh()->statut, $vente->fresh()->numero, (int) $vente->fresh()->cree_par])
8. $this->assertSame([$nouveau->id, 'responsable', null], [$dernier['membre']['id'], $dernier['avant']['role_magasin'], $dernier['apres']])
9. $this->assertCount(2, $this->entreesDAudit($magasin->societe, ActionAuditee::NominationAnnulee))
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_administrateur_auteur_annule_sa_propre_nomination`

- **Ligne** : 324
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/AnnulerUneNominationTest` · `test_seul_le_proprietaire_ou_l_auteur_annule`
- **Données de départ** : aides : `ouvrirUneSociete()`, `administrateur()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ModifierMembreAction::class)` ; `->handle($administrateur, $vendeur, RoleMagasin::Responsable)` ; `Livewire::test(FicheDuMembre::class, ['record' => $vendeur->getRouteKey()])` ; `->callAction('annulerLaNomination', ['affectation' => Affectation::query()->where('user_id', $vendeur->id)->sole()->id])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasNoActionErrors()
3. $this->assertSame(RoleMagasin::Vendeur, Affectation::query()->where('user_id', $vendeur->id)->sole()->role)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_nomination_d_un_responsable_coche_aux_graphiques_s_annule_sans_la_case_des_graphiques`

- **Ligne** : 347
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/NommerUnResponsableTest` · `test_proprietaire_nomme_un_vendeur_responsable`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `administrateur()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ModifierMembreAction::class)` ; `->handle($administrateur, $vendeur, RoleMagasin::Responsable)` ; `->handle($proprietaire, $vendeur->refresh(), RoleMagasin::Responsable, [PermissionRegistry::GRAPHIQUES_VOIR])` ; `Livewire::test(FicheDuMembre::class, ['record' => $vendeur->getRouteKey()])` ; `->callAction('annulerLaNomination', ['affectation' => $nomination->id])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([(int) $administrateur->id, [PermissionRegistry::GRAPHIQUES_VOIR]], [(int) $nomination->nomme_par, $nomination->autorisations()], $qui)
3. ->assertHasNoActionErrors()
4. $this->assertSame([RoleMagasin::Vendeur, null, null], [$affectation->role, $affectation->nomme_par, $affectation->avant_la_nomination], $qui)
5. $this->assertSame([PermissionRegistry::FACTURE_VIEW, PermissionRegistry::PRODUIT_VIEW], $affectation->autorisations(), $qui)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_autre_administrateur_n_annule_pas_la_nomination`

- **Ligne** : 376
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/NommerUnResponsableTest` · `test_administrateur_autorise_nomme_et_previent_le_proprietaire`
- **Données de départ** : aides : `ouvrirUneSociete()`, `administrateur()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ModifierMembreAction::class)` ; `->handle($auteur, $vendeur, RoleMagasin::Responsable)` ; `Livewire::test(FicheDuMembre::class, ['record' => $vendeur->getRouteKey()])` ; `app(AnnulerUneNominationAction::class)` ; `->handle($collegue, $nomination)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertActionHidden('annulerLaNomination')
3. $this->assertThrows(fn () => app(AnnulerUneNominationAction::class)->handle($collegue, $nomination), AuthorizationException::class)
4. $this->assertSame([RoleMagasin::Responsable, (int) $auteur->id], [$nomination->fresh()->role, (int) $nomination->fresh()->nomme_par])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_annulation_par_un_appel_direct_sans_droit_est_refusee`

- **Ligne** : 399
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/NommerUnResponsableTest` · `test_administrateur_autorise_nomme_et_previent_le_proprietaire`
- **Entrée à créer** : `tests/Feature/Societe/ResponsablesTest` · `test_une_annulation_par_un_appel_direct_sans_droit_est_refusee` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `administrateur()`, `membre()`, `responsable()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ModifierMembreAction::class)` ; `->handle($administrateur, $vendeur, RoleMagasin::Responsable)` ; `app(AnnulerUneNominationAction::class)` ; `->handle($auteur, $nomination)` ; `->handle($proprietaire, Affectation::query()->where('user_id', $responsable->id)->sole())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->assertThrows(fn () => app(AnnulerUneNominationAction::class)->handle($auteur, $nomination), AuthorizationException::class)
4. $this->assertSame(RoleMagasin::Responsable, $nomination->fresh()->role, $auteur->name)
5. $this->assertThrows(fn () => app(AnnulerUneNominationAction::class)->handle($proprietaire, Affectation::query()->where('user_id', $responsable->id)->sole()), AuthorizationException::class)
6. $this->assertSame(RoleMagasin::Responsable, Affectation::query()->where('user_id', $responsable->id)->sole()->role)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_administrateur_autorise_ne_retire_que_les_responsables_des_magasins_de_sa_portee`

- **Ligne** : 424
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/NommerUnResponsableTest` · `test_administrateur_autorise_nomme_et_previent_le_proprietaire`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `administrateur()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ChangerStatutCompteAction::class)` ; `app(ModifierMembreAction::class)` ; `->handle($administrateur, $responsableHorsPortee, RoleMagasin::Vendeur)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(ChangerStatutCompteAction::class)->retirer($administrateur, $responsableHorsPortee), AuthorizationException::class)
3. $this->assertThrows(fn () => app(ModifierMembreAction::class)->handle($administrateur, $responsableHorsPortee, RoleMagasin::Vendeur), AuthorizationException::class)
4. $this->assertSame([StatutCompte::Retire, StatutCompte::Actif], [$responsable->refresh()->statut, $responsableHorsPortee->refresh()->statut])
5. $this->assertSame([$horsPortee->id], Affectation::query()->where('user_id', $responsableHorsPortee->id)->pluck('magasin_id')->map(fn ($id): int => (int) $id)->all())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_administrateur_ne_suspend_ni_ne_reactive_ni_ne_retrograde_un_responsable`

- **Ligne** : 440
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ModifierUnCompteTest` · `test_seul_le_proprietaire_change_un_responsable_ou_un_administrateur`
- **Données de départ** : aides : `ouvrirUneSociete()`, `administrateur()`, `responsable()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ChangerStatutCompteAction::class)` ; `app(ModifierMembreAction::class)` ; `->handle($administrateur, $responsable, RoleMagasin::Vendeur)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(ChangerStatutCompteAction::class)->suspendre($administrateur, $responsable), AuthorizationException::class)
3. $this->assertThrows(fn () => app(ChangerStatutCompteAction::class)->reactiver($administrateur, $suspendu), AuthorizationException::class)
4. $this->assertThrows(fn () => app(ModifierMembreAction::class)->handle($administrateur, $responsable, RoleMagasin::Vendeur), AuthorizationException::class)
5. $this->assertSame([StatutCompte::Actif, StatutCompte::Suspendu], [$responsable->refresh()->statut, $suspendu->refresh()->statut])
6. $this->assertSame(RoleMagasin::Responsable, Affectation::query()->where('user_id', $responsable->id)->sole()->role)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_retirer_un_responsable_de_son_magasin_le_retire_de_la_societe`

- **Ligne** : 461
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/NommerUnResponsableTest` · `test_qui_nomme_un_responsable`
- **Données de départ** : aides : `ouvrirUneSociete()`, `administrateur()`, `responsable()`, `ouvrirUneSessionAilleurs()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(FicheDuMembre::class, ['record' => $responsable->getRouteKey()])` ; `->callAction('retirerDeLaSociete')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasNoActionErrors()
3. $this->assertSame([StatutCompte::Retire, (int) $administrateur->id], [$responsable->refresh()->statut, (int) $responsable->statut_change_par])
4. $this->assertSame(0, DB::table('sessions')->where('user_id', $compte->getKey())->count(), 'Une session de ce compte reste ouverte.') ⟵ TestCase::assertSessionsFermees()
5. $this->assertNotSame('jeton-de-l-autre-appareil', $compte->refresh()->getRememberToken(), 'Le « se souvenir de moi » de ce compte vaut toujours.') ⟵ TestCase::assertSessionsFermees()
6. $this->assertSessionsFermees($responsable)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_seul_le_proprietaire_retrograde_un_responsable_en_vendeur`

- **Ligne** : 477
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ModifierUnCompteTest` · `test_seul_le_proprietaire_change_un_responsable_ou_un_administrateur`
- **Données de départ** : aides : `ouvrirUneSociete()`, `responsable()`, `administrateur()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ModifierMembreAction::class)` ; `->handle($auteur, $responsable, RoleMagasin::Vendeur)` ; `->handle($this->proprietaireDe($magasin), $responsable, RoleMagasin::Vendeur)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(ModifierMembreAction::class)->handle($auteur, $responsable, RoleMagasin::Vendeur), AuthorizationException::class)
3. $this->assertSame(RoleMagasin::Vendeur, $affectation->role)
4. $this->assertEqualsCanonicalizing(RoleMagasin::Vendeur->permissionsParDefaut(TypeDActivite::Commerce), $affectation->autorisations())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_promouvoir_un_vendeur_responsable_efface_ses_cases_dans_ce_magasin`

- **Ligne** : 498
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/NommerUnResponsableTest` · `test_proprietaire_nomme_un_vendeur_responsable`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `membre()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ModifierMembreAction::class)` ; `->handle($this->proprietaireDe($magasin), $vendeur, RoleMagasin::Responsable)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([], Affectation::query()->where('user_id', $vendeur->id)->sole()->autorisations())
3. $this->assertSame([PermissionRegistry::PRODUIT_VIEW], Affectation::query()->where('user_id', $sonCompteLaBas->id)->sole()->autorisations())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_nommer_un_responsable_s_inscrit_au_jet_130_et_au_journal_d_audit`

- **Ligne** : 511
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ModifierUnCompteTest` · `test_changement_de_role_garde_le_compte_et_s_inscrit_au_journal`
- **Données de départ** : aides : `ouvrirUneSociete()`, `administrateur()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ModifierMembreAction::class)` ; `->handle($administrateur, $vendeur, RoleMagasin::Responsable)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(['id' => $vendeur->id, 'nom' => 'Paul'], $dernier['membre'])
3. $this->assertSame(['vendeur', 'responsable'], [$dernier['avant']['role_magasin'], $dernier['apres']['role_magasin']])
4. $this->assertEqualsCanonicalizing(array_values(array_diff(self::toutesCellesDUnCompteDeLaSociete(), PermissionRegistry::cocheesParLeProprietaire($magasin->societe->type_activite))), $dernier['apres']['permissions'])
5. $this->assertCount(1, $this->entreesDAudit($magasin->societe, ActionAuditee::ResponsableNomme))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_autorisation_de_nommer_reste_permise_dans_une_societe_suspendue_mais_pas_revoquee`

- **Ligne** : 531
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/NommerUnResponsableTest` · `test_administrateur_autorise_nomme_et_previent_le_proprietaire`
- **Données de départ** : aides : `ouvrirUneSociete()`, `administrateur()`, `membre()`, `responsable()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ModifierMembreAction::class)` ; `->handle($administrateur, $vendeur, RoleMagasin::Responsable)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertTrue($administrateur->can(AutorisationsSociete::RESPONSABLES_NOMMER))
3. $this->assertFalse($administrateur->can(AutorisationsSociete::MAGASINS_GERER))
4. $this->assertSame(RoleMagasin::Responsable, Affectation::query()->where('user_id', $vendeur->id)->sole()->role)
5. $this->assertFalse($administrateur->can(AutorisationsSociete::RESPONSABLES_NOMMER))
6. $this->assertFalse($administrateur->can('retirerDeLaSociete', $responsable))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
