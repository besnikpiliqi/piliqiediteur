# `tests/Feature/Cabinets/CollaborateursTest.php`

- **Sort du fichier** : adapter
- **Module** : 13 (17)
- **Objet** : Cabinets, leur équipe et le lien avec le client.
- **Tests** : 17 ; **assertions** (développées dans les aides) : 183 ; sorts : adapter 16, garder 1

## `test_le_role_du_proprietaire_d_un_cabinet_nomme_le_cabinet_quand_sa_denomination_est_connue`

- **Ligne** : 66
- **Sort** : garder
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (7) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertNotEmpty($cabinet->raison_sociale)
4. $this->assertSame('Propriétaire du cabinet '.$cabinet->raison_sociale, $proprietaire->libelleDuRoleDeSociete())
5. $this->assertSame('Propriétaire du cabinet', $proprietaire->refresh()->libelleDuRoleDeSociete())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_seul_le_proprietaire_du_cabinet_cree_suspend_reactive_retire_et_reintegre_un_collaborateur`

- **Ligne** : 78
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `proprietaireDuCabinet()`, `collaborateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->get(CollaborateurResource::getUrl('index', panel: 'cabinet', tenant: $cabinet))` ; `$this->get(CollaborateurResource::getUrl('view', ['record' => $cible], panel: 'cabinet', tenant: $cabinet))` ; `app(CreerCollaborateurAction::class)` ; `->handle($autre, $cabinet, ['name' => 'Intrus'])` ; `Livewire::test(ListCollaborateurs::class)` ; `Livewire::test(FicheDuCollaborateur::class, ['record' => $cible->getRouteKey()])` ; `->callAction('suspendre')` ; `->callAction('reactiver')` ….
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (17) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. ->assertForbidden()
4. ->assertNotFound()
5. $this->assertThrows(fn () => app(CreerCollaborateurAction::class)->handle($autre, $cabinet, ['name' => 'Intrus']), AuthorizationException::class, CreerCollaborateurAction::MESSAGE_PROPRIETAIRE_DU_CABINET_SEUL)
6. $this->assertThrows(fn () => app(ChangerStatutCompteAction::class)->{$geste}($autre, $cible), AuthorizationException::class)
7. $this->assertSame([false, false, false, false], [$autre->can('suspendreOuReactiver', $cible), $autre->can('retirerDeLaSociete', $cible), $autre->can('redonnerLAcces', $cible), $autre->can('creerUnCollaborateur', User::class)])
8. $this->assertSame(StatutCompte::Actif, $cible->fresh()->statut)
9. ->assertCanSeeTableRecords([$autre, $cible])
10. ->assertActionVisible('creerUnCollaborateur')
11. $this->assertSame(StatutCompte::Suspendu, $cible->fresh()->statut)
12. $this->assertSame(StatutCompte::Actif, $cible->fresh()->statut)
13. $this->assertSame(StatutCompte::Retire, $cible->fresh()->statut)
14. $this->assertSame([StatutCompte::Actif, RoleSociete::Collaborateur], [$cible->fresh()->statut, $cible->fresh()->role_societe])
15. $this->assertSame(['actif', 'suspendu', 'actif', 'retire', 'actif'], $statuts)
16. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
17. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_collaborateur_recoit_un_identifiant_de_huit_chiffres_pour_premier_mot_de_passe_sans_adresse`

- **Ligne** : 117
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerCollaborateurAction::class)` ; `->handle($this->proprietaireDuCabinet($cabinet), $cabinet, ['name' => 'Paul Lefèvre', 'email' => 'paul@cabinet.test'])`.
- **Ce qui change** :
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (11) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertMatchesRegularExpression('/^\d{8}$/', (string) $compte->identifiantDeConnexion())
4. $this->assertSame([RoleSociete::Collaborateur, true, null, (int) $cabinet->id], [$compte->role_societe, $compte->mot_de_passe_est_l_identifiant, $compte->email, (int) $compte->societe_id])
5. $this->assertTrue(password_verify((string) $compte->identifiantDeConnexion(), $compte->password))
6. $this->assertSame([], $compte->autorisationsDeSociete())
7. $this->assertSame(0, DB::table('affectations')->where('user_id', $compte->id)->count())
8. $this->assertSame('Collaborateur du cabinet '.$cabinet->raison_sociale, $compte->libelleDuRoleDeSociete())
9. $this->assertFalse($compte->doitChoisirSonMotDePasse())
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fenetre_du_compte_cree_propose_d_office_au_collaborateur_de_choisir_son_mot_de_passe`

- **Ligne** : 138
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListCollaborateurs::class)` ; `->callAction('creerUnCollaborateur', ['name' => 'Paul Lefèvre'])` ; `->callMountedAction()`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (12) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $page->assertActionMounted('compteCree')
4. ->assertActionDataSet(['mode' => 'present'])
5. ->assertSee((string) $compte->identifiantDeConnexion())
6. ->assertSeeText('Un cabinet n\'a pas de poste reconnu')
7. ->assertDontSeeText('Je remets l\'identifiant à la personne')
8. ->assertHasNoActionErrors()
9. $this->assertFalse($compte->fresh()->mot_de_passe_est_l_identifiant)
10. $this->assertTrue(password_verify(self::MOT_DE_PASSE_CHOISI, $compte->fresh()->password))
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_collaborateur_ne_peut_pas_se_connecter_avec_son_identifiant_faute_de_poste_reconnu`

- **Ligne** : 159
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->seConnecter($identifiant, $identifiant)` ; `$this->seConnecter($identifiant, self::MOT_DE_PASSE_CHOISI)`.
- **Geste** : `app(CreerCollaborateurAction::class)` ; `->handle($this->proprietaireDuCabinet($cabinet), $cabinet, ['name' => 'Paul Lefèvre'])` ; `app(TenantContext::class)` ; `app(PostesReconnus::class)` ; `app(RedonnerLAccesAction::class)` ; `->handle($this->proprietaireDuCabinet($cabinet), $compte, true, self::MOT_DE_PASSE_CHOISI, (string) Str::uuid())`.
- **Ce qui change** :
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (9) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertSame([Connexion::MESSAGE_ECHEC.' '.Connexion::MESSAGE_POSTE], $this->seConnecter($identifiant, $identifiant)->errors()->get('data.login'))
4. $this->assertGuest()
5. $this->assertFalse(app(PostesReconnus::class)->ouvreLeCompte($compte, request()))
6. ->assertHasNoErrors()
7. $this->assertAuthenticatedAs($compte)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_collaborateur_dont_le_mot_de_passe_est_l_identifiant_est_refuse_sur_le_poste_reconnu_d_un_client`

- **Ligne** : 182
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `lierLeCabinet()`, `proprietaireDuCabinet()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->seConnecter($identifiant, $identifiant, postes: $poste)`.
- **Geste** : `$this->lierLeCabinet($cabinet, $magasin)` ; `app(CreerCollaborateurAction::class)` ; `->handle($this->proprietaireDuCabinet($cabinet), $cabinet, ['name' => 'Paul Lefèvre'])` ; `app(PostesReconnus::class)` ; `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (10) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->assertTrue($compte->fresh()->mot_de_passe_est_l_identifiant)
5. $this->assertSame([(int) $magasin->id], array_map(intval(...), $compte->fresh()->magasinsAccessibles()->modelKeys()))
6. $this->assertSame([Connexion::MESSAGE_ECHEC.' '.Connexion::MESSAGE_POSTE], $this->seConnecter($identifiant, $identifiant, postes: $poste)->errors()->get('data.login'))
7. $this->assertGuest()
8. $this->assertFalse(app(PostesReconnus::class)->ouvreLeCompte($compte->fresh(), Request::create('/', cookies: $poste)))
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_seul_le_proprietaire_du_cabinet_redonne_l_acces_a_un_collaborateur_et_seulement_en_sa_presence`

- **Ligne** : 209
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `proprietaireDuCabinet()`, `collaborateur()`, `ouvrirUneSessionAilleurs()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(RedonnerLAccesAction::class)` ; `->handle($autre, $cible, true, 'un-autre-mot-de-passe', (string) Str::uuid())` ; `->handle($proprietaire, $cible, false)` ; `Livewire::test(FicheDuCollaborateur::class, ['record' => $cible->getRouteKey()])` ; `->mountAction('redonnerLAcces')` ; `->callMountedAction()`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (17) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertThrows(fn () => app(RedonnerLAccesAction::class)->handle($autre, $cible, true, 'un-autre-mot-de-passe', (string) Str::uuid()), AuthorizationException::class)
4. $this->assertThrows(fn () => app(RedonnerLAccesAction::class)->handle($proprietaire, $cible, false), LogicException::class, RedonnerLAccesAction::MESSAGE_COLLABORATEUR_PRESENT)
5. $this->assertFalse($cible->fresh()->mot_de_passe_est_l_identifiant)
6. $this->assertTrue(DB::table('sessions')->where('id', $session)->exists())
7. ->assertActionDataSet(['mode' => 'present'])
8. ->assertDontSeeText('Elle est absente')
9. ->assertHasNoActionErrors()
10. $this->assertTrue(password_verify('nouveau-mot-de-passe', $cible->fresh()->password))
11. $this->assertSame(0, DB::table('sessions')->where('user_id', $compte->getKey())->count(), 'Une session de ce compte reste ouverte.') ⟵ TestCase::assertSessionsFermees()
12. $this->assertNotSame('jeton-de-l-autre-appareil', $compte->refresh()->getRememberToken(), 'Le « se souvenir de moi » de ce compte vaut toujours.') ⟵ TestCase::assertSessionsFermees()
13. $this->assertSessionsFermees($cible)
14. $this->assertSame([['presence', (int) $proprietaire->id], ['presence', (int) $proprietaire->id]], array_map(fn ($entree): array => [$entree->nouvelles_valeurs['mode'], (int) $entree->auteur_id], $acces))
15. $this->assertNotNull($cible->fresh()->acces_redonne_le)
16. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
17. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_un_collaborateur_hors_d_un_cabinet_et_un_administrateur_ou_un_membre_dans_un_cabinet`

- **Ligne** : 255
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : préparation : DataProvider ; aides : `ouvrirUneSociete()`, `responsable()`, `ouvrirUnCabinet()`, `collaborateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('users')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('users')->insert($nouveau($magasin->societe, RoleSociete::Collaborateur))), QueryException::class, 'un collaborateur n\'existe que dans un cabinet d\'expertise comptable')
5. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('users')->where('id', $responsable->id)->update(['role_societe' => RoleSociete::Collaborateur->value])), QueryException::class)
6. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('users')->insert($nouveau($cabinet, $role))), QueryException::class, 'un cabinet d\'expertise comptable n\'a ni administrateur, ni membre, ni expert-comptable de société')
7. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('users')->where('id', $collaborateur->id)->update(['role_societe' => $role->value])), QueryException::class, 'un cabinet d\'expertise comptable n\'a ni administrateur, ni membre, ni expert-comptable de société')
8. $this->assertSame([RoleSociete::Collaborateur, $type], [$collaborateur->fresh()->role_societe, $magasin->societe->fresh()->type_activite])
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_une_affectation_ou_une_autorisation_de_societe_a_un_collaborateur`

- **Ligne** : 273
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `collaborateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('affectations')` ; `DB::table('autorisations_societe')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (7) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('affectations')->insert(['societe_id' => $cabinet->id, 'user_id' => $collaborateur->id, 'magasin_id' => null, 'role' => null, 'created_at' => now(), 'updated_at' => now()])), QueryException::class, 'un collaborateur d\'un cabinet et un expert-comptable de la société n\'ont aucune affectation')
4. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('autorisations_societe')->insert(['societe_id' => $cabinet->id, 'user_id' => $collaborateur->id, 'autorisation' => 'societe.parametres.gerer'])), QueryException::class, 'seul un administrateur a des autorisations de société')
5. $this->assertSame([[], 0], [$collaborateur->fresh()->autorisationsDeSociete(), DB::table('affectations')->where('user_id', $collaborateur->id)->count()])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_collaborateur_n_ouvre_jamais_l_espace_societe_et_ne_change_jamais_de_role`

- **Ligne** : 290
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `proprietaireDuCabinet()`, `collaborateur()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($collaborateur)`.
- **Geste** : `app(PorteeDesDroits::class)`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (10) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertSame([false, true], [$collaborateur->canAccessPanel(Filament::getPanel('societe')), $collaborateur->canAccessPanel(Filament::getPanel('cabinet'))])
4. ->assertRedirect(TableauDeBordDuCabinet::getUrl(panel: 'cabinet', tenant: $cabinet))
5. $this->assertFalse(app(PorteeDesDroits::class)->peutChangerLeRoleDeSociete($proprietaire, $collaborateur))
6. $this->assertFalse($proprietaire->can('changerLeRoleDeSociete', $collaborateur))
7. $this->assertSame([false, false, false], [$proprietaire->can('creerUnAdministrateur', User::class), $proprietaire->can('create', User::class), $collaborateur->can('creerUnCollaborateur', User::class)])
8. $this->assertSame([RoleSociete::Proprietaire->value, RoleSociete::Collaborateur->value], User::query()->where('societe_id', $cabinet->id)->orderBy('id')->pluck('role_societe')->map(fn (RoleSociete $role): string => $role->value)->all())
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_creation_repetee_d_un_collaborateur_ne_cree_jamais_un_second_compte`

- **Ligne** : 304
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerCollaborateurAction::class)` ; `->handle($proprietaire, $cabinet, ['name' => 'Paul Lefèvre'], $jeton)` ; `->handle($proprietaire, $cabinet, ['name' => 'Autre Personne'], $jeton)`.
- **Ce qui change** :
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (8) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertTrue($premier->is($repete))
4. $this->assertThrows(fn () => app(CreerCollaborateurAction::class)->handle($proprietaire, $cabinet, ['name' => 'Autre Personne'], $jeton), LogicException::class, CreationDesComptes::MESSAGE_DEMANDE_DEJA_SERVIE)
5. $this->assertSame(1, User::query()->where('role_societe', RoleSociete::Collaborateur->value)->count())
6. $this->assertCount(1, $this->entreesDAudit($cabinet, ActionAuditee::CollaborateurCree))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_retirer_un_collaborateur_garde_son_role_sans_aucun_acces_et_le_reintegre_sans_client_confie`

- **Ligne** : 324
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `proprietaireDuCabinet()`, `collaborateur()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->seConnecter((string) $identifiant, self::MOT_DE_PASSE_CHOISI)`.
- **Geste** : `app(ChangerStatutCompteAction::class)`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (10) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertSame([StatutCompte::Retire, RoleSociete::Collaborateur, $identifiant], [$retire->statut, $retire->role_societe, $retire->identifiantDeConnexion()])
4. $this->assertSame([false, false], [$retire->canAccessPanel(Filament::getPanel('cabinet')), $retire->canAccessTenant($cabinet)])
5. $this->assertSame([Connexion::MESSAGE_ECHEC], $this->seConnecter((string) $identifiant, self::MOT_DE_PASSE_CHOISI)->errors()->get('data.login'))
6. $this->assertThrows(fn () => app(ChangerStatutCompteAction::class)->reintegrerLeCollaborateur($this->collaborateur($cabinet, 'Anne Morel'), $retire), AuthorizationException::class)
7. $this->assertSame([StatutCompte::Actif, RoleSociete::Collaborateur, $identifiant], [$retire->fresh()->statut, $retire->fresh()->role_societe, $retire->fresh()->identifiantDeConnexion()])
8. $this->assertCount(1, $this->entreesDAudit($cabinet, ActionAuditee::CompteReintegre))
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_proprietaire_du_cabinet_est_prevenu_de_la_premiere_connexion_d_un_collaborateur`

- **Ligne** : 345
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `proprietaireDuCabinet()`, `collaborateur()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->seConnecter((string) $collaborateur->identifiantDeConnexion(), self::MOT_DE_PASSE_CHOISI, 'c…`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (9) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. ->assertHasNoErrors()
4. ->assertHasNoErrors()
5. $this->assertCount(1, $avis)
6. $this->assertSame('Paul Lefèvre s\'est connecté à son compte pour la première fois.', $avis->first()->texte)
7. $this->assertCount(1, $this->entreesDAudit($cabinet, ActionAuditee::PremiereConnexion))
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_propriete_d_un_cabinet_se_transmet_a_un_collaborateur_qui_suit_le_lien`

- **Ligne** : 368
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `proprietaireDuCabinet()`, `collaborateur()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($collaborateur->fresh())`.
- **Geste** : `$this->demanderLaTransmission($proprietaire, $collaborateur, self::MOT_DE_PASSE_CHOISI)` ; `Livewire::test(AccepterLaTransmission::class, ['jeton' => $jeton])` ; `->fillForm(['mot_de_passe' => self::MOT_DE_PASSE_CHOISI])` ; `->call('accepter')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (11) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertStringStartsWith(rtrim((string) config('app.url'), '/').'/cabinet/transmission/', (string) Mail::sent(TransmissionDeLaProprieteMail::class)->last()->lien)
4. $this->assertSame(RoleSociete::Collaborateur, $collaborateur->fresh()->role_societe)
5. ->assertSeeText('En confirmant, vous devenez le propriétaire du cabinet')
6. ->assertRedirect()
7. $this->assertSame([RoleSociete::Proprietaire, 'paul@cabinet.test'], [$collaborateur->fresh()->role_societe, $collaborateur->fresh()->email])
8. $this->assertNotNull($collaborateur->fresh()->email_verified_at)
9. $this->assertCount(1, $this->entreesDAudit($cabinet, ActionAuditee::ProprieteTransferee))
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fiche_du_collaborateur_transmet_la_propriete_renvoie_le_lien_et_annule_la_transmission`

- **Ligne** : 398
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `collaborateur()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(FicheDuCollaborateur::class, ['record' => $collaborateur->getRouteKey()])` ; `->callAction('transmettreLaPropriete', ['mot_de_passe' => self::MOT_DE_PASSE_CHOISI])` ; `->callAction('renvoyerLeLienDeTransmission')` ; `->callAction('annulerLaTransmission')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (12) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. ->assertHasNoActionErrors()
4. ->assertNotified('Un lien a été envoyé à l\'adresse de ce collaborateur : la propriété ne passera que quand il l\'aura suivi.')
5. ->assertNotified('Un nouveau lien a été envoyé à l\'adresse de ce collaborateur.')
6. Mail::assertSent(TransmissionDeLaProprieteMail::class, 2)
7. $this->assertNotSame($premier, $this->jetonDuDernierLienDeTransmission())
8. ->assertNotified('La transmission de la propriété est annulée.')
9. $this->assertNotNull(TransmissionPropriete::query()->where('destinataire_id', $collaborateur->id)->sole()->annulee_le)
10. $this->assertSame([RoleSociete::Collaborateur, RoleSociete::Proprietaire], [$collaborateur->fresh()->role_societe, $this->proprietaireDuCabinet($cabinet)->role_societe])
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_ancien_proprietaire_du_cabinet_devient_collaborateur_avec_tous_les_clients_confies`

- **Ligne** : 420
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `ouvrirUnCabinet()`, `proprietaireDuCabinet()`, `ouvrirUneSociete()`, `lierLeCabinet()`, `collaborateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lierLeCabinet($cabinet, $premiere)` ; `$this->lierLeCabinet($cabinet, $seconde)` ; `$this->demanderLaTransmission($proprietaire, $collaborateur, self::MOT_DE_PASSE_CHOISI)` ; `app(TenantContext::class)` ; `app(AccepterLaTransmissionDeLaProprieteAction::class)` ; `->handle($collaborateur, $jeton, self::MOT_DE_PASSE_CHOISI)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (18) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
5. $this->assertTrue($ancien->peutOuvrir($premiere))
6. $this->assertTrue($ancien->peutOuvrir($seconde))
7. $this->assertSame(2, DB::table('clients_confies')->where('user_id', $ancien->id)->count())
8. $this->assertSame(0, DB::table('clients_confies')->where('user_id', $collaborateur->id)->count())
9. $this->assertTrue($collaborateur->fresh()->peutOuvrir($seconde))
10. $this->assertSame(['proprietaire', 'collaborateur'], [$dernier['avant']['role_societe'], $dernier['apres']['role_societe']], $magasin->nom)
11. $this->assertSame([RoleSociete::Collaborateur, null, []], [$ancien->role_societe, $ancien->email_verified_at, $ancien->autorisationsDeSociete()])
12. $this->assertSame(0, DB::table('affectations')->where('user_id', $ancien->id)->count())
13. $this->assertTrue($ancien->canAccessPanel(Filament::getPanel('cabinet')))
14. $this->assertFalse($ancien->canAccessPanel(Filament::getPanel('societe')))
15. $this->assertContains('Propriété transmise', $ancien->notifications()->get()->pluck('data.title')->all())
16. $this->assertSame(1, User::query()->where('societe_id', $cabinet->id)->where('role_societe', RoleSociete::Proprietaire->value)->count())
17. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
18. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_saisie_du_code_par_une_autre_personne_retire_les_comptes_d_un_cabinet_sans_administrateur`

- **Ligne** : 458
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : aides : `inscrireUneSociete()`, `proprietaireDuCabinet()`, `collaborateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->saisirLeCodeCommeUneAutrePersonne($cabinet, 'reprise@cabinet.test')`.
- **Ce qui change** :
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::saisirLeCodeCommeUneAutrePersonne() → TestCase::codeDuCourrier()
2. $this->assertSame([RoleSociete::Proprietaire, true], [$nouveau->role_societe, $cabinet->fresh()->estValidee()])
3. $this->assertSame([[RoleSociete::Collaborateur, StatutCompte::Retire], [RoleSociete::Collaborateur, StatutCompte::Retire]], [[$inscrit->fresh()->role_societe, $inscrit->fresh()->statut], [$collaborateur->fresh()->role_societe, $collaborateur->fresh()->statut],])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
