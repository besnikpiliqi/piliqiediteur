# `tests/Feature/Filament/EquipeDuMagasinTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (15)
- **Objet** : Écrans du socle : établissement, équipe, notifications, panneaux.
- **Tests** : 15 ; **assertions** (développées dans les aides) : 145 ; sorts : adapter 15

## `test_un_responsable_cree_un_vendeur_et_un_observateur_de_son_magasin_avec_leurs_autorisations`

- **Ligne** : 45
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CreerUnCompteTest` · `test_responsable_cree_un_vendeur_de_son_etablissement`
- **Données de départ** : aides : `ouvrirUneSociete()`, `responsable()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListEquipeDuMagasin::class)` ; `->mountAction('creerUnCompte')` ; `->set('mountedActionsData.0.autorisations', [])` ; `->callMountedAction()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasNoActionErrors()
3. ->assertActionMounted('compteCree')
4. $this->assertSame([(int) $magasin->id, $role, (int) $responsable->id, null], [(int) $affectation->magasin_id, $affectation->role, (int) $compte->cree_par, $compte->email])
5. $this->assertEqualsCanonicalizing($autorisations, $affectation->autorisations())
6. $this->assertSame([true, (int) $magasin->id], [$compte->mot_de_passe_est_l_identifiant, (int) $compte->magasinDeSonIdentifiant()?->id])
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_administrateur_ne_cree_jamais_un_vendeur_ou_un_observateur`

- **Ligne** : 74
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CreerUnCompteTest` · `test_proprietaire_cree_un_vendeur_et_un_observateur`
- **Données de départ** : aides : `ouvrirUneSociete()`, `administrateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->get(EquipeDuMagasinResource::getUrl('index', ['tenant' => $magasin]))` ; `Livewire::test(ListEquipeDuMagasin::class)` ; `app(CreerMembreAction::class)` ; `->handle($administrateur, $magasin, ['name' => 'Paul'], $role)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertForbidden()
3. ->assertForbidden()
4. $this->assertThrows(fn () => app(CreerMembreAction::class)->handle($administrateur, $magasin, ['name' => 'Paul'], $role), AuthorizationException::class)
5. $this->assertFalse(User::query()->where('name', 'Paul')->exists())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_responsable_ne_cree_ni_ne_touche_un_autre_responsable_ni_un_administrateur_ni_le_proprietaire`

- **Ligne** : 95
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CreerUnCompteTest` · `test_responsable_cree_par_un_administrateur_previent_le_proprietaire`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `responsable()`, `administrateur()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListEquipeDuMagasin::class)` ; `->mountAction('creerUnCompte')` ; `->callMountedAction()` ; `$this->get(EquipeDuMagasinResource::getUrl('edit', ['record' => $affectationDuCoResponsable, 'tenant' => $magasin]))` ; `app(ModifierMembreAction::class)` ; `->handle($responsable, $vendeur, RoleMagasin::Responsable)` ; `app(ChangerStatutCompteAction::class)` ; `app(RedonnerLAccesAction::class)` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (14) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertActionDataSet(['name' => null])
3. $liste->assertTableActionHidden($geste, $affectationDuCoResponsable)
4. ->assertForbidden()
5. $this->assertThrows(fn () => app(ModifierMembreAction::class)->handle($responsable, $vendeur, RoleMagasin::Responsable), AuthorizationException::class)
6. $this->assertThrows(fn () => app(ChangerStatutCompteAction::class)->suspendre($responsable, $cible), AuthorizationException::class)
7. $this->assertThrows(fn () => app(ChangerStatutCompteAction::class)->retirer($responsable, $cible), AuthorizationException::class)
8. $this->assertThrows(fn () => app(RedonnerLAccesAction::class)->handle($responsable, $cible, true, 'un-mot-de-passe-solide'), AuthorizationException::class)
9. $this->assertSame(StatutCompte::Actif, $cible->refresh()->statut, $cible->name)
10. $this->assertFalse(User::query()->where('name', 'Chef')->exists())
11. $this->assertSame(RoleMagasin::Responsable, $affectationDuCoResponsable->fresh()->role)
12. $this->assertSame(RoleMagasin::Vendeur, Affectation::query()->where('user_id', $vendeur->id)->sole()->role)
13. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
14. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_equipe_du_magasin_ne_montre_ni_ne_touche_jamais_les_comptes_du_cabinet_lie`

- **Ligne** : 139
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CreerUnCompteTest` · `test_responsable_cree_un_vendeur_de_son_etablissement`
- **Données de départ** : aides : `ouvrirUneSociete()`, `responsable()`, `collaborateurDuCabinetLie()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListEquipeDuMagasin::class)` ; `app(ChangerStatutCompteAction::class)` ; `app(ModifierMembreAction::class)` ; `->handle($responsable, $collaborateur, RoleMagasin::Vendeur)` ; `app(RedonnerLAccesAction::class)` ; `->handle($responsable, $collaborateur, false)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (13) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. ->assertDontSee(['Paul Lefèvre', $proprietaireDuCabinet->name])
5. $this->assertFalse($responsable->can('view', $collaborateur))
6. $this->assertThrows(fn () => app(ChangerStatutCompteAction::class)->suspendre($responsable, $collaborateur), AuthorizationException::class)
7. $this->assertThrows(fn () => app(ChangerStatutCompteAction::class)->retirer($responsable, $collaborateur), AuthorizationException::class)
8. $this->assertThrows(fn () => app(ModifierMembreAction::class)->handle($responsable, $collaborateur, RoleMagasin::Vendeur), AuthorizationException::class)
9. $this->assertThrows(fn () => app(RedonnerLAccesAction::class)->handle($responsable, $collaborateur, false), AuthorizationException::class)
10. $this->assertSame([StatutCompte::Actif, true], [$collaborateur->refresh()->statut, $collaborateur->estCollaborateur()])
11. $this->assertSame(0, Affectation::query()->where('user_id', $collaborateur->id)->count())
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_responsable_du_magasin_a_ne_gere_rien_dans_le_magasin_b`

- **Ligne** : 165
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CreerUnCompteTest` · `test_responsable_cree_un_vendeur_de_son_etablissement`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `responsable()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->get(EquipeDuMagasinResource::getUrl('edit', ['record' => $affectationDeB, 'tenant' => $magasinA]))` ; `$this->get(EquipeDuMagasinResource::getUrl('edit', ['record' => $affectationDeB, 'tenant' => $magasinB]))` ; `Livewire::test(ListEquipeDuMagasin::class)` ; `app(ChangerStatutCompteAction::class)` ; `app(RedonnerLAccesAction::class)` ; `->handle($responsable, $vendeurDeB, false)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertNotFound()
3. ->assertNotFound()
4. $this->assertThrows(fn () => app(ChangerStatutCompteAction::class)->retirer($responsable, $vendeurDeB), AuthorizationException::class)
5. $this->assertThrows(fn () => app(ChangerStatutCompteAction::class)->suspendre($responsable, $vendeurDeB), AuthorizationException::class)
6. $this->assertThrows(fn () => app(RedonnerLAccesAction::class)->handle($responsable, $vendeurDeB, false), AuthorizationException::class)
7. $this->assertSame([StatutCompte::Actif, RoleMagasin::Vendeur, false], [$vendeurDeB->refresh()->statut, $affectationDeB->fresh()->role, $vendeurDeB->mot_de_passe_est_l_identifiant])
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_deux_responsables_du_meme_magasin_ne_se_touchent_pas`

- **Ligne** : 187
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CreerUnCompteTest` · `test_responsable_cree_un_vendeur_de_son_etablissement`
- **Données de départ** : aides : `ouvrirUneSociete()`, `responsable()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(PorteeDesDroits::class)` ; `app(ChangerStatutCompteAction::class)` ; `app(RedonnerLAccesAction::class)` ; `->handle($auteur, $cible, false)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse(app(PorteeDesDroits::class)->gereLeCompte($auteur, $cible))
3. $this->assertThrows(fn () => app(ChangerStatutCompteAction::class)->retirer($auteur, $cible), AuthorizationException::class)
4. $this->assertThrows(fn () => app(ChangerStatutCompteAction::class)->suspendre($auteur, $cible), AuthorizationException::class)
5. $this->assertThrows(fn () => app(RedonnerLAccesAction::class)->handle($auteur, $cible, false), AuthorizationException::class)
6. $this->assertSame(RoleMagasin::Responsable, Affectation::query()->where('user_id', $cible->id)->sole()->role)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_responsable_de_son_magasin_suspend_reactive_redonne_l_acces_et_retire_un_vendeur`

- **Ligne** : 208
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Browser/Equipe/EquipeDeLEtablissementTest` · `test_suspendre_reactiver_retirer_et_reintegrer_un_vendeur`
- **Données de départ** : aides : `ouvrirUneSociete()`, `responsable()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListEquipeDuMagasin::class)` ; `->callTableAction('suspendre', $saLigne->fresh())` ; `->callTableAction('reactiver', $saLigne->fresh())` ; `->callTableAction('redonner_l_acces', $saLigne->fresh(), ['mode' => 'present', 'mot_de_passe' => 'nouveau-mot-de-passe-de-paul', 'mot_de_passe_confir…` ; `->callTableAction('redonner_l_acces', $saLigne->fresh(), ['mode' => 'absent'])` ; `->callTableAction('retirer_du_magasin', $saLigne->fresh())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (13) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertTrue($vendeur->refresh()->estSuspendu())
3. $this->assertTrue($vendeur->refresh()->estActif())
4. ->assertHasNoTableActionErrors()
5. $this->assertTrue(Hash::check('nouveau-mot-de-passe-de-paul', $vendeur->refresh()->password))
6. $this->assertSame([false, ModeDAccesRedonne::Presence, (int) $responsable->id], [$vendeur->mot_de_passe_est_l_identifiant, $vendeur->acces_redonne_mode, (int) $vendeur->acces_redonne_par])
7. ->assertNotified("Accès redonné. Son identifiant, qui est de nouveau son mot de passe : {$vendeur->identifiantDeConnexion()}. Remettez-le-lui en main propre.")
8. $this->assertTrue(Hash::check((string) $vendeur->identifiantDeConnexion(), $vendeur->refresh()->password))
9. $this->assertSame([true, ModeDAccesRedonne::Absence], [$vendeur->mot_de_passe_est_l_identifiant, $vendeur->acces_redonne_mode])
10. $this->assertSame(StatutCompte::Retire, $vendeur->refresh()->statut)
11. $this->assertSame(0, Affectation::query()->where('user_id', $vendeur->id)->count())
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_proprietaire_nomme_responsable_un_vendeur_present_qui_choisit_son_mot_de_passe`

- **Ligne** : 242
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/RedonnerLAccesTest` · `test_present_choisit_son_mot_de_passe`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `compteAuMotDePasseIdentifiant()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListEquipeDuMagasin::class)` ; `->callTableAction('nommer_responsable', $saLigne, ['mode' => 'present', 'mot_de_passe' => 'mot-de-passe-de-paul', 'mot_de_passe_confirmation' => 'mot…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasNoTableActionErrors()
3. $this->assertSame(RoleMagasin::Responsable, $saLigne->refresh()->role)
4. $this->assertTrue(Hash::check('mot-de-passe-de-paul', $vendeur->refresh()->password))
5. $this->assertFalse($vendeur->mot_de_passe_est_l_identifiant)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_responsable_ne_modifie_ni_son_affectation_ni_son_statut`

- **Ligne** : 265
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ChangerLeStatutDUnCompteTest` · `test_qui_change_le_statut_de_qui`
- **Données de départ** : aides : `ouvrirUneSociete()`, `responsable()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListEquipeDuMagasin::class)` ; `$this->get(EquipeDuMagasinResource::getUrl('edit', ['record' => $saLigne, 'tenant' => $magasin]))` ; `app(ChangerStatutCompteAction::class)` ; `app(RedonnerLAccesAction::class)` ; `->handle($responsable, $responsable, false)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertCanSeeTableRecords([$saLigne])
3. $liste->assertTableActionHidden($geste, $saLigne)
4. ->assertForbidden()
5. $this->assertThrows(fn () => app(ChangerStatutCompteAction::class)->retirer($responsable, $responsable), AuthorizationException::class)
6. $this->assertThrows(fn () => app(ChangerStatutCompteAction::class)->suspendre($responsable, $responsable), AuthorizationException::class)
7. $this->assertThrows(fn () => app(RedonnerLAccesAction::class)->handle($responsable, $responsable, false), AuthorizationException::class)
8. $this->assertSame([StatutCompte::Actif, RoleMagasin::Responsable], [$responsable->refresh()->statut, $saLigne->fresh()->role])
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_vendeur_qui_a_toutes_les_cases_ne_gere_aucun_compte`

- **Ligne** : 288
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CreerUnCompteTest` · `test_responsable_cree_un_vendeur_de_son_etablissement`
- **Données de départ** : aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->get(EquipeDuMagasinResource::getUrl('index', ['tenant' => $magasin]))` ; `Livewire::test(ListEquipeDuMagasin::class)` ; `app(ChangerStatutCompteAction::class)` ; `app(RedonnerLAccesAction::class)` ; `->handle($vendeur, $collegue, false)` ; `app(CreerMembreAction::class)` ; `->handle($vendeur, $magasin, ['name' => 'Paul'], RoleMagasin::Observateur)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertForbidden()
3. ->assertForbidden()
4. $this->assertThrows(fn () => app(ChangerStatutCompteAction::class)->suspendre($vendeur, $collegue), AuthorizationException::class)
5. $this->assertThrows(fn () => app(ChangerStatutCompteAction::class)->retirer($vendeur, $collegue), AuthorizationException::class)
6. $this->assertThrows(fn () => app(RedonnerLAccesAction::class)->handle($vendeur, $collegue, false), AuthorizationException::class)
7. $this->assertThrows(fn () => app(CreerMembreAction::class)->handle($vendeur, $magasin, ['name' => 'Paul'], RoleMagasin::Observateur), AuthorizationException::class)
8. $this->assertSame(StatutCompte::Actif, $collegue->refresh()->statut)
9. $this->assertFalse(User::query()->where('name', 'Paul')->exists())
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_retirer_un_vendeur_de_son_magasin_le_retire_de_la_societe_apres_confirmation`

- **Ligne** : 310
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Browser/Equipe/EquipeDeLEtablissementTest` · `test_suspendre_reactiver_retirer_et_reintegrer_un_vendeur`
- **Données de départ** : aides : `ouvrirUneSociete()`, `responsable()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListEquipeDuMagasin::class)` ; `->mountTableAction('retirer_du_magasin', $saLigne)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertSee('Un compte ne vaut que pour son magasin : Paul sera retiré de la société.')
3. $this->assertSame([StatutCompte::Retire, (int) $responsable->id], [$vendeur->refresh()->statut, (int) $vendeur->statut_change_par])
4. $this->assertModelMissing($saLigne)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_liste_de_l_equipe_signale_au_responsable_un_mot_de_passe_encore_egal_a_l_identifiant_et_un_compte_jamais_connecte`

- **Ligne** : 333
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/RedonnerLAccesTest` · `test_absent_le_mot_de_passe_redevient_l_identifiant`
- **Données de départ** : aides : `ouvrirUneSociete()`, `responsable()`, `compteAuMotDePasseIdentifiant()`, `membre()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListEquipeDuMagasin::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertTableColumnStateSet('identifiant', $identifiant, $ligneDuNouveau)
3. ->assertTableColumnStateSet('signaux', ['Mot de passe : l\'identifiant', 'Jamais connecté'], $ligneDuNouveau)
4. ->assertTableColumnStateSet('signaux', null, $ligneDeLAncien)
5. ->assertCanSeeTableRecords([$ligneDuNouveau])
6. ->assertCanNotSeeTableRecords([$ligneDeLAncien])
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_responsable_ne_voit_jamais_l_identifiant_d_un_compte_auquel_il_ne_peut_pas_redonner_l_acces`

- **Ligne** : 359
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Browser/Equipe/EquipeDeLEtablissementTest` · `test_redonner_l_acces_present_puis_absent`
- **Données de départ** : aides : `ouvrirUneSociete()`, `responsable()`, `compteAuMotDePasseIdentifiant()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListEquipeDuMagasin::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertTableColumnStateNotSet('identifiant', (string) $coResponsable->identifiantDeConnexion(), $ligne)
3. ->assertTableColumnStateSet('signaux', null, $ligne)
4. ->assertDontSee((string) $coResponsable->identifiantDeConnexion())
5. ->assertCanNotSeeTableRecords([$ligne])
6. ->assertTableColumnStateSet('identifiant', (string) $coResponsable->identifiantDeConnexion(), $ligne)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_equipe_reste_geree_dans_un_magasin_ferme_ou_une_societe_suspendue_mais_pas_dans_une_societe_revoquee`

- **Ligne** : 404
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ModifierUnCompteTest` · `test_equipe_d_un_etablissement_ferme_ne_change_plus`
- **Données de départ** : préparation : DataProvider ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `responsable()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($gestionnaire)`.
- **Geste** : `$this->passerEn($magasin, $situation)` ; `Livewire::test(ListEquipeDuMagasin::class)` ; `->callTableAction('retirer_du_magasin', $saLigne)` ; `Livewire::test(FicheDuMembre::class, ['record' => $dansLaSociete->getRouteKey()])` ; `->callAction('suspendre')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (14) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertOk()
3. ->assertSee($vendeur->name)
4. $liste->assertActionVisible('creerUnCompte')
5. $this->assertModelMissing($saLigne)
6. $this->assertFalse($vendeur->refresh()->peutOuvrir($magasin))
7. $liste->assertActionHidden('creerUnCompte')
8. $liste->assertTableActionHidden('retirer_du_magasin', $saLigne)
9. $this->assertModelExists($saLigne)
10. $this->assertTrue($dansLaSociete->refresh()->estSuspendu())
11. $fiche->assertActionHidden('suspendre')
12. $this->assertTrue($dansLaSociete->refresh()->estActif())
13. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
14. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_ecran_de_l_equipe_ne_liste_que_les_affectations_de_membre_du_magasin_actif`

- **Ligne** : 451
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ModifierUnCompteTest` · `test_membre_reste_dans_l_etablissement_de_son_identifiant`
- **Données de départ** : fabriques : `User` ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `membre()`, `responsable()`, `administrateur()`, `collaborateurDuCabinetLie()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListEquipeDuMagasin::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. ->assertCanSeeTableRecords(Affectation::query()->whereIn('user_id', [$vendeur->id, $responsable->id])->get())
5. ->assertCanNotSeeTableRecords(Affectation::query()->whereIn('user_id', [$vendeurDeLAutre->id, $administrateurDeLaSelection->id])->orWhereNull('magasin_id')->get())
6. ->assertCountTableRecords(2)
7. ->assertDontSee($proprietaire->email)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
