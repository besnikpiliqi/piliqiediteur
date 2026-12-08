# `tests/Feature/Societe/AutorisationsDesMembresTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (27)
- **Objet** : Société, établissements, équipe, comptes et journal d'audit.
- **Tests** : 27 ; **assertions** (développées dans les aides) : 184 ; sorts : adapter 27

## `test_le_proprietaire_coche_les_autorisations_de_chacun_des_deux_comptes_d_une_personne`

- **Ligne** : 56
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CocherLesAutorisationsTest` · `test_proprietaire_coche_et_decoche_les_cases_d_un_vendeur`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ModifierMembreAction::class)` ; `->handle($proprietaire, $compteIci, RoleMagasin::Vendeur, [PermissionRegistry::FACTURE_VIEW, PermissionRegistry::AVOIR_CREER])` ; `->handle($proprietaire, $compteLaBas, RoleMagasin::Vendeur, [PermissionRegistry::PRODUIT_VIEW])` ; `app(TenantContext::class)` ; `->set($autre)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([PermissionRegistry::AVOIR_CREER, PermissionRegistry::FACTURE_VIEW], $compteIci->refresh()->autorisationsDans($magasin))
3. $this->assertSame([PermissionRegistry::PRODUIT_VIEW], $compteLaBas->refresh()->autorisationsDans($autre))
4. $this->assertSame([[], []], [$compteIci->autorisationsDans($autre), $compteLaBas->autorisationsDans($magasin)])
5. $this->assertFalse($compteIci->can(PermissionRegistry::AVOIR_CREER))
6. $this->assertFalse($compteLaBas->can(PermissionRegistry::AVOIR_CREER))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_responsable_coche_les_autorisations_d_un_vendeur_dans_son_seul_magasin`

- **Ligne** : 79
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CocherLesAutorisationsTest` · `test_proprietaire_coche_et_decoche_les_cases_d_un_vendeur`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `responsable()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ModifierMembreAction::class)` ; `->handle($responsable, $vendeur, RoleMagasin::Vendeur, [PermissionRegistry::PARAMETRES_GERER, PermissionRegistry::FACTURE_VIEW])` ; `->handle($responsable, $vendeurDeLAutre, RoleMagasin::Vendeur, self::toutesCellesDUnVendeur())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([PermissionRegistry::FACTURE_VIEW, PermissionRegistry::PARAMETRES_GERER], $vendeur->refresh()->autorisationsDans($magasin))
3. $this->assertThrows(fn () => app(ModifierMembreAction::class)->handle($responsable, $vendeurDeLAutre, RoleMagasin::Vendeur, self::toutesCellesDUnVendeur()), AuthorizationException::class)
4. $this->assertEqualsCanonicalizing(RoleMagasin::Vendeur->permissionsParDefaut(TypeDActivite::Commerce), $vendeurDeLAutre->refresh()->autorisationsDans($autre))
5. $this->assertSame([$magasin->id], Affectation::query()->where('user_id', $vendeur->id)->pluck('magasin_id')->all())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_administrateur_ne_coche_jamais_les_autorisations_d_un_vendeur_ou_d_un_observateur`

- **Ligne** : 100
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CocherLesAutorisationsTest` · `test_proprietaire_coche_et_decoche_les_cases_d_un_vendeur`
- **Données de départ** : aides : `ouvrirUneSociete()`, `administrateur()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ModifierMembreAction::class)` ; `->handle($administrateur, $compte, RoleMagasin::Vendeur, [PermissionRegistry::AVOIR_CREER])` ; `app(CreerMembreAction::class)` ; `->handle($administrateur, $magasin, ['name' => 'Paul'], RoleMagasin::Vendeur)` ; `app(PorteeDesDroits::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(ModifierMembreAction::class)->handle($administrateur, $compte, RoleMagasin::Vendeur, [PermissionRegistry::AVOIR_CREER]), AuthorizationException::class)
3. $this->assertSame([PermissionRegistry::FACTURE_VIEW], $compte->refresh()->autorisationsDans($magasin))
4. $this->assertThrows(fn () => app(CreerMembreAction::class)->handle($administrateur, $magasin, ['name' => 'Paul'], RoleMagasin::Vendeur), AuthorizationException::class)
5. $this->assertFalse(User::query()->where('name', 'Paul')->exists())
6. $this->assertSame([], app(PorteeDesDroits::class)->autorisationsCochables($administrateur, $magasin))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_simple_membre_ne_coche_rien`

- **Ligne** : 119
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CocherLesAutorisationsTest` · `test_qui_coche_quoi`
- **Données de départ** : aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ModifierMembreAction::class)` ; `->handle($vendeurQuiATout, $collegue, RoleMagasin::Vendeur, [PermissionRegistry::AVOIR_CREER])` ; `app(CreerMembreAction::class)` ; `->handle($vendeurQuiATout, $magasin, ['name' => 'Paul'], RoleMagasin::Vendeur)` ; `app(PorteeDesDroits::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(ModifierMembreAction::class)->handle($vendeurQuiATout, $collegue, RoleMagasin::Vendeur, [PermissionRegistry::AVOIR_CREER]), AuthorizationException::class)
3. $this->assertThrows(fn () => app(CreerMembreAction::class)->handle($vendeurQuiATout, $magasin, ['name' => 'Paul'], RoleMagasin::Vendeur), AuthorizationException::class)
4. $this->assertSame([PermissionRegistry::FACTURE_VIEW], $collegue->refresh()->autorisationsDans($magasin))
5. $this->assertSame([], app(PorteeDesDroits::class)->autorisationsCochables($vendeurQuiATout, $magasin))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_autorisation_inconnue_est_refusee_sans_rien_changer`

- **Ligne** : 132
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CocherLesAutorisationsTest` · `test_autorisation_de_societe_jamais_en_double`
- **Données de départ** : aides : `ouvrirUneSociete()`, `membre()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ModifierMembreAction::class)` ; `->handle($this->proprietaireDe($magasin), $vendeur, RoleMagasin::Observateur, ['facture.tout_faire'])` ; `app(CreerMembreAction::class)` ; `->handle($this->proprietaireDe($magasin), $magasin, ['name' => 'Paul'], RoleMagasin::Vendeur, ['equipe.creer'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(ModifierMembreAction::class)->handle($this->proprietaireDe($magasin), $vendeur, RoleMagasin::Observateur, ['facture.tout_faire']), InvalidArgumentException::class)
3. $this->assertThrows(fn () => app(CreerMembreAction::class)->handle($this->proprietaireDe($magasin), $magasin, ['name' => 'Paul'], RoleMagasin::Vendeur, ['equipe.creer']), InvalidArgumentException::class)
4. $this->assertSame(RoleMagasin::Vendeur, Affectation::query()->where('user_id', $vendeur->id)->sole()->role)
5. $this->assertSame([PermissionRegistry::FACTURE_VIEW], $vendeur->refresh()->autorisationsDans($magasin))
6. $this->assertCount($evenements, $this->modificationsDesDroits($magasin))
7. $this->assertFalse(User::query()->where('name', 'Paul')->exists())
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_administrateur_ne_touche_ni_au_proprietaire_ni_a_un_administrateur_ni_a_lui_meme`

- **Ligne** : 151
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CocherLesAutorisationsTest` · `test_proprietaire_coche_et_decoche_les_cases_d_un_vendeur`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `administrateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ChangerStatutCompteAction::class)` ; `app(ModifierMembreAction::class)` ; `->handle($administrateur, $cible, RoleMagasin::Vendeur)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(ChangerStatutCompteAction::class)->suspendre($administrateur, $cible), AuthorizationException::class)
3. $this->assertThrows(fn () => app(ChangerStatutCompteAction::class)->retirer($administrateur, $cible), AuthorizationException::class)
4. $this->assertThrows(fn () => app(ModifierMembreAction::class)->handle($administrateur, $cible, RoleMagasin::Vendeur), AuthorizationException::class)
5. $this->assertSame(StatutCompte::Actif, $cible->refresh()->statut, $cible->name)
6. $this->assertSame([RoleSociete::Proprietaire, RoleSociete::Administrateur, RoleSociete::Administrateur], [$proprietaire->refresh()->role_societe, $autreAdministrateur->refresh()->role_societe, $administrateur->refresh()->role_societe])
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_administrateur_ne_modifie_ne_suspend_ni_ne_retire_aucun_vendeur_ou_observateur`

- **Ligne** : 172
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CocherLesAutorisationsTest` · `test_cases_jamais_au_vendeur_ni_a_l_observateur`
- **Données de départ** : aides : `ouvrirUneSociete()`, `administrateur()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ModifierMembreAction::class)` ; `->handle($administrateur, $compte, RoleMagasin::Observateur)` ; `app(ChangerStatutCompteAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(ModifierMembreAction::class)->handle($administrateur, $compte, RoleMagasin::Observateur), AuthorizationException::class)
3. $this->assertThrows(fn () => app(ChangerStatutCompteAction::class)->suspendre($administrateur, $compte), AuthorizationException::class)
4. $this->assertThrows(fn () => app(ChangerStatutCompteAction::class)->retirer($administrateur, $compte), AuthorizationException::class)
5. $this->assertSame(StatutCompte::Actif, $compte->refresh()->statut)
6. $this->assertSame([$magasin->id], Affectation::query()->where('user_id', $compte->id)->pluck('magasin_id')->all())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_retirer_un_compte_de_son_magasin_le_retire_de_la_societe`

- **Ligne** : 192
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Browser/Equipe/RoleEtAutorisationsTest` · `test_denominateur_compte_les_autorisations_de_l_etablissement`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListEquipeDuMagasin::class)` ; `->callTableAction('retirer_du_magasin', Affectation::query()->where('user_id', $vendeur->id)->sole())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([StatutCompte::Retire, $proprietaire->id], [$vendeur->statut, (int) $vendeur->statut_change_par])
3. $this->assertSame(0, Affectation::query()->where('user_id', $vendeur->id)->count())
4. $this->assertSame(ActionAuditee::CompteRetire, collect($this->entreesDAudit($magasin->societe, ActionAuditee::CompteRetire))->last()?->action)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_aucun_membre_actif_ou_suspendu_n_est_jamais_sans_magasin`

- **Ligne** : 212
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CocherLesAutorisationsTest` · `test_qui_coche_quoi`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ChangerStatutCompteAction::class)` ; `Livewire::test(ListEquipeDuMagasin::class)` ; `->callTableAction('retirer_du_magasin', Affectation::query()->where('user_id', $suspendu->id)->sole())` ; `->select('user_id')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A7 : le cabinet a ses propres établissements (`CLAUDE.md`, « Produit »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(StatutCompte::Retire, $suspendu->refresh()->statut)
3. $this->assertSame(0, $sansMagasin)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_responsable_ne_reactive_pas_un_compte_suspendu_par_le_proprietaire`

- **Ligne** : 230
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CocherLesAutorisationsTest` · `test_responsable_seulement_les_cases_du_proprietaire`
- **Données de départ** : aides : `ouvrirUneSociete()`, `responsable()`, `membre()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ChangerStatutCompteAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(ChangerStatutCompteAction::class)->reactiver($responsable, $suspenduParLeProprietaire), AuthorizationException::class)
3. $this->assertSame([StatutCompte::Suspendu, StatutCompte::Actif], [$suspenduParLeProprietaire->refresh()->statut, $suspenduParLeResponsable->refresh()->statut])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_nom_et_l_adresse_d_un_autre_compte_ne_se_modifient_jamais`

- **Ligne** : 250
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CocherLesAutorisationsTest` · `test_qui_coche_quoi`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(EditMembreDuMagasin::class, ['record' => $affectation->getRouteKey()])` ; `->set('data.name', 'Pirate')` ; `->set('data.email', 'pirate@example.test')` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertFormFieldDoesNotExist('name')
3. ->assertFormFieldDoesNotExist('email')
4. $this->assertSame(['Paul', 'paul@example.test'], [$vendeur->refresh()->name, $vendeur->email])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_role_societe_statut_et_autorisations_ne_se_remplissent_jamais_par_masse`

- **Ligne** : 273
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CocherLesAutorisationsTest` · `test_autorisation_de_societe_jamais_en_double`
- **Données de départ** : aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `->fill($attributs)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([], array_keys($modele->getDirty()), $modele::class)
3. $this->assertSame([], array_intersect(['role_societe', 'statut', 'societe_id', 'cree_par', 'mot_de_passe_est_l_identifiant', 'statut_change_par', 'acces_redonne_le', 'acces_redonne_par'], $vendeur->getFillable()))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_retirer_d_un_magasin_inscrit_les_droits_perdus_dans_ce_seul_magasin`

- **Ligne** : 299
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CocherLesAutorisationsTest` · `test_ni_ses_propres_droits_ni_ceux_du_proprietaire`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `membre()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ChangerStatutCompteAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(['membre' => ['id' => $vendeur->id, 'nom' => 'Paul'], 'avant' => ['role_societe' => 'membre', 'role_magasin' => 'vendeur', 'statut' => 'actif', 'permissions' => [PermissionRegistry::FACTURE_VIEW]], 'apres' => null,], collect($this->modificationsDesDroits($magasin))->last())
3. $this->assertCount($avantDansLAutre, $this->modificationsDesDroits($autre))
4. $this->assertSame([PermissionRegistry::PRODUIT_VIEW], $sonCompteLaBas->refresh()->autorisationsDans($autre))
5. $this->assertTrue($sonCompteLaBas->estActif())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_suspendre_un_compte_inscrit_le_jet_130_dans_son_seul_magasin`

- **Ligne** : 323
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Browser/Equipe/RoleEtAutorisationsTest` · `test_denominateur_compte_les_autorisations_de_l_etablissement`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `membre()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ChangerStatutCompteAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([$vendeur->id, 'actif', 'suspendu'], [$dernier['membre']['id'], $dernier['avant']['statut'], $dernier['apres']['statut']])
3. $this->assertCount($avantDansLAutre, $this->modificationsDesDroits($autre))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_retirer_de_la_societe_garde_le_compte_coupe_tout_acces_et_efface_ses_notifications`

- **Ligne** : 343
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CocherLesAutorisationsTest` · `test_autorisation_de_societe_jamais_en_double`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ModifierMembreAction::class)` ; `->handle($proprietaire, $suspendu, RoleMagasin::Vendeur, [PermissionRegistry::FACTURE_VIEW])` ; `app(ChangerStatutCompteAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(1, $suspendu->notifications()->count())
3. $this->assertNotNull(User::query()->find($retire->id))
4. $this->assertFalse($retire->refresh()->peutOuvrir($magasin))
5. $this->assertSame([], $retire->getTenants(Filament::getPanel('app'))->modelKeys())
6. $this->assertSame(0, Affectation::query()->where('user_id', $retire->id)->count())
7. $this->assertSame(0, DB::table('autorisations_affectations')->join('affectations', 'affectations.id', '=', 'autorisations_affectations.affectation_id')->where('affectations.user_id', $retire->id)->count())
8. $this->assertSame([0, 0], [$retire->notifications()->count(), $suspendu->notifications()->count()])
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_compte_retire_ne_libere_jamais_son_identifiant`

- **Ligne** : 369
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CocherLesAutorisationsTest` · `test_qui_coche_quoi`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ChangerStatutCompteAction::class)` ; `app(TenantContext::class)` ; `app(CreerMembreAction::class)` ; `->handle($this->proprietaireDe($autreSociete), $autreSociete, ['name' => 'Paul'], RoleMagasin::Vendeur)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->assertSame('48210937', $nouveau->identifiantDeConnexion())
4. $this->assertSame([$identifiant, (int) $magasin->societe_id], [$retire->refresh()->identifiantDeConnexion(), (int) $retire->societe_id])
5. $this->assertSame(1, Identifiant::withoutGlobalScopes()->where('identifiant', $identifiant)->count())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_role_ne_fait_que_precocher`

- **Ligne** : 401
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CocherLesAutorisationsTest` · `test_modele_du_role_precoche`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ModifierMembreAction::class)` ; `->handle($proprietaire, $vendeur, RoleMagasin::Observateur)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([PermissionRegistry::AVOIR_CREER], $vendeur->autorisationsDans($magasin))
3. $this->assertSame([PermissionRegistry::PAIEMENT_CREER], $observateur->autorisationsDans($magasin))
4. $this->assertEqualsCanonicalizing(RoleMagasin::Observateur->permissionsParDefaut(TypeDActivite::Commerce), $vendeur->refresh()->autorisationsDans($magasin))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_modification_s_inscrit_en_un_seul_evenement_avec_les_droits_avant_et_apres_relus_en_base`

- **Ligne** : 420
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CocherLesAutorisationsTest` · `test_ni_ses_propres_droits_ni_ceux_du_proprietaire`
- **Données de départ** : aides : `ouvrirUneSociete()`, `membre()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ModifierMembreAction::class)` ; `->handle($this->proprietaireDe($magasin), $vendeur, RoleMagasin::Observateur, [PermissionRegistry::PRODUIT_VIEW, PermissionRegistry::FACTURE_VIEW])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertCount($avant + 1, $evenements)
3. $this->assertSame(['membre' => ['id' => $vendeur->id, 'nom' => 'Paul'], 'avant' => ['role_societe' => 'membre', 'role_magasin' => 'vendeur', 'statut' => 'actif', 'permissions' => [PermissionRegistry::FACTURE_VIEW]], 'apres' => ['role_societe' => 'membre', 'role_magasin' => 'observateur', 'statut' => 'actif', 'permissions' => [PermissionRegistry::FACTURE_VIEW, PermissionRegistry::PRODUIT_VIEW]],], end($evenements))
4. $this->assertCount($auditAvant + 1, $this->entreesDAudit($magasin->societe, ActionAuditee::DroitsModifies))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_actions_des_membres_refusent_un_auteur_ou_un_compte_d_une_autre_societe`

- **Ligne** : 443
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CocherLesAutorisationsTest` · `test_autorisation_de_societe_jamais_en_double`
- **Données de départ** : aides : `ouvrirUneSociete()`, `membre()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ModifierMembreAction::class)` ; `->handle($proprietaireB, $vendeurDeA, RoleMagasin::Observateur)` ; `app(ChangerStatutCompteAction::class)` ; `app(CreerMembreAction::class)` ; `->handle($proprietaireB, $magasinA, ['name' => 'Paul'], RoleMagasin::Vendeur)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->assertThrows($appel, AuthorizationException::class)
4. $this->assertSame([StatutCompte::Actif, RoleMagasin::Vendeur], [$vendeurDeA->refresh()->statut, Affectation::withoutGlobalScopes()->where('user_id', $vendeurDeA->id)->sole()->role], $geste)
5. $this->assertFalse(User::query()->where('name', 'Paul')->exists())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_suspendre_ou_retirer_renouvelle_le_se_souvenir_de_moi`

- **Ligne** : 462
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CocherLesAutorisationsTest` · `test_qui_coche_quoi`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `membre()`, `ouvrirUneSessionAilleurs()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ChangerStatutCompteAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(0, DB::table('sessions')->where('user_id', $compte->getKey())->count(), 'Une session de ce compte reste ouverte.') ⟵ TestCase::assertSessionsFermees()
3. $this->assertNotSame('jeton-de-l-autre-appareil', $compte->refresh()->getRememberToken(), 'Le « se souvenir de moi » de ce compte vaut toujours.') ⟵ TestCase::assertSessionsFermees()
4. $this->assertSessionsFermees($suspendu)
5. $this->assertSame(0, DB::table('sessions')->where('user_id', $compte->getKey())->count(), 'Une session de ce compte reste ouverte.') ⟵ TestCase::assertSessionsFermees()
6. $this->assertNotSame('jeton-de-l-autre-appareil', $compte->refresh()->getRememberToken(), 'Le « se souvenir de moi » de ce compte vaut toujours.') ⟵ TestCase::assertSessionsFermees()
7. $this->assertSessionsFermees($retire)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_proprietaire_coche_et_decoche_les_autorisations_d_un_nouveau_vendeur`

- **Ligne** : 483
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CocherLesAutorisationsTest` · `test_proprietaire_coche_et_decoche_les_cases_d_un_vendeur`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListEquipeDuMagasin::class)` ; `->mountAction('creerUnCompte')` ; `->set('mountedActionsData.0.autorisations', [])` ; `->callMountedAction()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasNoActionErrors()
3. $this->assertNotContains(PermissionRegistry::FACTURE_ENVOYER, $cases)
4. $this->assertContains(PermissionRegistry::AVOIR_CREER, $cases)
5. $this->assertContains(PermissionRegistry::FACTURE_CREATE, $cases)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_changer_de_role_coche_le_modele_du_nouveau_role`

- **Ligne** : 503
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CocherLesAutorisationsTest` · `test_modele_du_role_precoche`
- **Données de départ** : aides : `ouvrirUneSociete()`, `membre()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(EditMembreDuMagasin::class, ['record' => Affectation::query()->where('user_id', $vendeur->id)->sole()->getRouteKey()])` ; `->set('data.role', RoleMagasin::Observateur->value)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertEqualsCanonicalizing(RoleMagasin::Observateur->permissionsParDefaut(TypeDActivite::Commerce), $composant->get('data.autorisations'))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_proprietaire_peut_cocher_chaque_autorisation_sous_son_libelle`

- **Ligne** : 527
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CocherLesAutorisationsTest` · `test_proprietaire_coche_et_decoche_les_cases_d_un_vendeur`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListEquipeDuMagasin::class)` ; `->mountAction('creerUnCompte')` ; `->keys()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertFormFieldExists('autorisations', 'mountedActionForm', function (CheckboxList $autorisations) use (&$proposees): bool { $proposees = array_merge($proposees, array_keys($autorisations->getOptions())); return $autorisations->getOptions()[PermissionRegistry::PARAMETRES_GERER] === PermissionRegistry::libelles()[PermissionRegistry::PARAMETRES_GERER]; })
3. ->assertFormFieldExists('autorisations_vente', 'mountedActionForm', function (CheckboxList $vente) use (&$proposees): bool { $proposees = array_merge($proposees, array_keys($vente->getOptions())); return collect($vente->getOptions())->keys()->sort()->values()->all() === collect(PermissionRegistry::deVente())->sort()->values()->all() && $vente->getOptions()[PermissionRegistry::FACTURE_EMETTRE] === PermissionRegistry::libelles()[PermissionRegistry::FACTURE_EMETTRE]; })
4. ->assertFormFieldExists('autorisations_proprietaire', 'mountedActionForm', function (CheckboxList $reservees) use (&$proposees): bool { $proposees = array_merge($proposees, array_keys($reservees->getOptions())); return $reservees->getOptions() === [PermissionRegistry::DOCUMENTS_TELECHARGER => PermissionRegistry::libelles()[PermissionRegistry::DOCUMENTS_TELECHARGER]]; })
5. ->assertFormFieldIsEnabled('autorisations', 'mountedActionForm')
6. ->assertFormFieldIsEnabled('autorisations_vente', 'mountedActionForm')
7. ->assertFormFieldIsVisible('autorisations_proprietaire', 'mountedActionForm')
8. ->assertFormFieldExists('autorisations_proprietaire', 'mountedActionForm', function (CheckboxList $reservees) use (&$proposees): bool { $proposees = array_merge($proposees, array_keys($reservees->getOptions())); return $reservees->getOptions() === [PermissionRegistry::DOCUMENTS_TELECHARGER => PermissionRegistry::libelles()[PermissionRegistry::DOCUMENTS_TELECHARGER], PermissionRegistry::GRAPHIQUES_VOIR => PermissionRegistry::libelles()[PermissionRegistry::GRAPHIQUES_VOIR], PermissionRegistry::CHARGES_AJOUTER => PermissionRegistry::libelles()[PermissionRegistry::CHARGES_AJOUTER],]; })
9. $this->assertEqualsCanonicalizing(array_values(array_diff(PermissionRegistry::toutes(), [PermissionRegistry::CHARGES_VALIDER])), array_values(array_unique($proposees)))
10. $this->assertCount(count(PermissionRegistry::toutes()) - 1 + 1, $proposees)
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_responsable_qui_renvoie_la_case_que_le_proprietaire_a_cochee_la_garde_sans_pouvoir_la_cocher`

- **Ligne** : 576
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CocherLesAutorisationsTest` · `test_responsable_seulement_les_cases_du_proprietaire`
- **Données de départ** : aides : `ouvrirUneSociete()`, `responsable()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ModifierMembreAction::class)` ; `->handle($responsable, $vendeur, RoleMagasin::Vendeur, [PermissionRegistry::AVOIR_VIEW, PermissionRegistry::DOCUMENTS_TELECHARGER])` ; `->handle($responsable, $collegue, RoleMagasin::Vendeur, [PermissionRegistry::FACTURE_VIEW, PermissionRegistry::DOCUMENTS_TELECHARGER])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([PermissionRegistry::AVOIR_VIEW, PermissionRegistry::DOCUMENTS_TELECHARGER], $vendeur->refresh()->affectationDeMembre()->autorisations())
3. $this->assertThrows(fn () => app(ModifierMembreAction::class)->handle($responsable, $collegue, RoleMagasin::Vendeur, [PermissionRegistry::FACTURE_VIEW, PermissionRegistry::DOCUMENTS_TELECHARGER]), LogicException::class, PorteeDesDroits::REFUS_AU_DELA,)
4. $this->assertSame([PermissionRegistry::FACTURE_VIEW], $collegue->refresh()->affectationDeMembre()->autorisations())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_responsable_cree_avec_une_case_est_refuse_parce_qu_un_responsable_n_en_a_pas`

- **Ligne** : 600
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CocherLesAutorisationsTest` · `test_responsable_seulement_les_cases_du_proprietaire`
- **Données de départ** : aides : `ouvrirUneSociete()`, `administrateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerMembreAction::class)` ; `->handle($administrateur, $magasin, ['name' => 'Chef'], RoleMagasin::Responsable, [PermissionRegistry::PARAMETRES_GERER])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(CreerMembreAction::class)->handle($administrateur, $magasin, ['name' => 'Chef'], RoleMagasin::Responsable, [PermissionRegistry::PARAMETRES_GERER]), LogicException::class, AffectationsDesMembres::MESSAGE_RESPONSABLE_SANS_CASE,)
3. $this->assertFalse(User::query()->where('name', 'Chef')->exists())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_changer_le_statut_sans_changer_le_role_garde_les_autorisations_cochees`

- **Ligne** : 616
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CocherLesAutorisationsTest` · `test_cases_du_proprietaire_cochees_par_lui_seul`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ChangerStatutCompteAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([PermissionRegistry::AVOIR_CREER, PermissionRegistry::FACTURE_VIEW], $vendeur->refresh()->autorisationsDans($magasin))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_impossible_de_retirer_le_proprietaire`

- **Ligne** : 632
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/CocherLesAutorisationsTest` · `test_proprietaire_coche_et_decoche_les_cases_d_un_vendeur`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `responsable()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ChangerStatutCompteAction::class)` ; `app(ModifierMembreAction::class)` ; `->handle($auteur, $proprietaire, RoleMagasin::Vendeur)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(ChangerStatutCompteAction::class)->retirer($auteur, $proprietaire), AuthorizationException::class)
3. $this->assertThrows(fn () => app(ModifierMembreAction::class)->handle($auteur, $proprietaire, RoleMagasin::Vendeur), AuthorizationException::class)
4. $this->assertSame([StatutCompte::Actif, RoleSociete::Proprietaire], [$proprietaire->refresh()->statut, $proprietaire->role_societe])
5. $this->assertInstanceOf(Magasin::class, $magasin)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
