# `tests/Feature/Tenancy/IsolationDesSocietesTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (27), tests généraux (1)
- **Objet** : Sociétés, établissements, panneaux et isolation.
- **Tests** : 28 ; **assertions** (développées dans les aides) : 201 ; sorts : adapter 23, garder 5

## `test_chaque_modele_de_societe_est_liste_ici`

- **Ligne** : 135
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/IsolationDeLaSocieteTest` · `test_donnees_de_la_societe_sous_societe_scope`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `MODELES_DE_SOCIETE`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A9 : la part du site de démonstration sort de l'assertion (`demonstration.md`).
- **Assertions** (3) :

~~~~~
1. $this->assertSame($modeles, $listes)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_societe_scope_echoue_ferme_sans_contexte`

- **Ligne** : 166
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/IsolationDeLaSocieteTest` · `test_donnees_de_la_societe_sous_societe_scope`
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `MODELES_DE_SOCIETE`.
- **Geste** : `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A9 : la part du site de démonstration sort de l'assertion (`demonstration.md`).
- **Assertions** (3) :

~~~~~
1. $this->assertThrows(fn () => $modele::query()->get(), fn (TenantContextMissingException $refus): bool => str_starts_with($refus->getMessage(), "Tentative d'accès au modèle [{$modele}] sans société active.") && str_ends_with($refus->getMessage(), 'passez explicitement par withoutGlobalScope(SocieteScope::class) et filtrez la requête par société.') && ! str_contains($refus->getMessage(), 'MagasinScope'),)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_societe_ne_lit_ni_le_journal_d_audit_ni_les_verifications_ni_les_demandes_d_une_autre`

- **Ligne** : 178
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/ClesDeLaSocieteTest` · `test_journal_audit_societe_id_etablissement_id_foreign`
- **Données de départ** : aides : `ouvrirUneSociete()`, `inscrireParUneRequete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->assertSame([[$magasinA->societe_id], [$magasinA->societe_id], 0, null], [$entrees, $verifications, $traces, $parIdentifiant])
4. $this->assertTrue(app(TenantContext::class)->runAsSociete($magasinB->societe, fn (): bool => TraceAudit::query()->whereKey($entreeDeB->id)->exists()))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_espace_d_une_autre_societe_repond_404`

- **Ligne** : 199
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/ClesDeLaSocieteTest` · `test_periodes_activite_societe_id_ouverte_par_foreign`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($this->proprietaireDe($magasinA))`.
- **Geste** : `$this->get(TableauDeBord::getUrl(panel: 'societe', tenant: $magasinA->societe))` ; `$this->get(TableauDeBord::getUrl(panel: 'societe', tenant: $magasinB->societe))` ; `$this->get(IdentiteSociete::getUrl(panel: 'societe', tenant: $magasinB->societe))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. ->assertOk()
4. ->assertNotFound()
5. ->assertNotFound()
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_proprietaire_d_une_societe_n_ouvre_aucun_magasin_d_une_autre`

- **Ligne** : 214
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/ClesDeLaSocieteTest` · `test_periodes_activite_societe_id_etablissement_id_foreign`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($proprietaireA)`.
- **Geste** : `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. ->assertNotFound()
4. $this->assertFalse($proprietaireA->canAccessTenant($magasinB))
5. $this->assertFalse(app(TenantContext::class)->runAs($magasinB, fn (): bool => $proprietaireA->can(PermissionRegistry::CLIENT_VIEW)))
6. $this->assertTrue(app(TenantContext::class)->runAs($magasinA, fn (): bool => $proprietaireA->can(PermissionRegistry::CLIENT_VIEW)))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_de_rattacher_une_ligne_de_societe_au_magasin_d_une_autre_societe`

- **Ligne** : 233
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/ClesDeLaSocieteTest` · `test_affectations_societe_id_etablissement_id_foreign`
- **Données de départ** : aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('verifications_societe')` ; `DB::table('sirets_magasins')` ; `DB::table('journal_audit')` ; `app(TenantContext::class)` ; `DB::transaction(fn () => app(JournalAudit::class)->inscrire(ActionAuditee::MagasinModifie, null, $magasinB, null, ['nom' => 'B']))` ; `app(JournalAudit::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('verifications_societe')->insert(['societe_id' => $magasinA->societe_id, 'magasin_id' => $magasinB->id, 'type' => 'sirene_etablissement', 'resultat' => 'concluante', 'created_at' => $maintenant])), QueryException::class)
4. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('sirets_magasins')->insert(['societe_id' => $magasinA->societe_id, 'magasin_id' => $magasinB->id, 'siret' => IdentifiantsInsee::avecSaCle($magasinA->societe->siren.'0009'), 'reserve_le' => $maintenant, 'created_at' => $maintenant, 'updated_at' => $maintenant])), QueryException::class)
5. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('journal_audit')->insert(['societe_id' => $magasinA->societe_id, 'magasin_id' => $magasinB->id, 'categorie' => 'operations', 'sequence' => 99, 'origine' => 'systeme', 'action' => 'magasin_modifie', 'cle_id' => 'tests', 'empreinte' => str_repeat('0', 64), 'created_at' => $maintenant])), QueryException::class)
6. $this->assertThrows(fn () => app(TenantContext::class)->runAsSociete($magasinA->societe, fn () => DB::transaction(fn () => app(JournalAudit::class)->inscrire(ActionAuditee::MagasinModifie, null, $magasinB, null, ['nom' => 'B']))), LogicException::class, 'Une entrée du journal d\'audit ne s\'inscrit que dans la chaîne d\'un magasin de la société active.',)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_d_affecter_un_compte_au_magasin_d_une_autre_societe`

- **Ligne** : 256
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/ClesDeLaSocieteTest` · `test_periodes_activite_societe_id_etablissement_id_foreign`
- **Données de départ** : fabriques : `User (membreDe)` ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('affectations')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('affectations')->insert($ligne($magasinB, $magasinA->societe_id, $vendeurDeA))), QueryException::class)
4. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('affectations')->insert($ligne($magasinB, $magasinB->societe_id, $vendeurDeA))), QueryException::class)
5. $this->assertSame(0, DB::table('affectations')->where('magasin_id', $magasinB->id)->count())
6. $this->assertTrue(DB::table('affectations')->insert($ligne($autreMagasinA, $magasinA->societe_id, $compteDeABis)))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_identifiant_de_magasin_d_une_autre_societe_force_dans_un_formulaire_est_refuse`

- **Ligne** : 276
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/ClesDeLaSocieteTest` · `test_identifiants_societe_id_etablissement_id_foreign`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(ModifierEtablissementAction::class)` ; `->handle($proprietaireA, $magasinB, ['nom' => 'Pris'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->assertThrows(fn () => app(TenantContext::class)->runAsSociete($magasinA->societe, fn () => app(ModifierEtablissementAction::class)->handle($proprietaireA, $magasinB, ['nom' => 'Pris'])), LogicException::class,)
4. $this->assertSame(['B', $siretDeB], [$magasinB->fresh()->nom, $magasinB->fresh()->siret])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_autorisations_de_societe_ne_valent_jamais_hors_de_sa_societe`

- **Ligne** : 297
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/ClesDeLaSocieteTest` · `test_autorisations_societe_societe_id_user_id_foreign`
- **Données de départ** : aides : `proprietaireDe()`, `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->assertFalse(Gate::forUser($proprietaireA)->allows($geste, $societeB), $geste)
4. $this->assertFalse(app(TenantContext::class)->runAsSociete($societeB, fn (): bool => Gate::forUser($proprietaireA)->allows($geste, $societeB)), $geste)
5. $this->assertFalse($proprietaireA->canAccessTenant($societeB))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_run_as_d_un_magasin_d_une_autre_societe_est_refuse_dans_un_contexte_de_societe`

- **Ligne** : 314
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/ClesDeLaSocieteTest` · `test_affectations_societe_id_etablissement_id_foreign`
- **Données de départ** : fabriques : `Client` ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `->set($magasinB)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->assertThrows(fn () => $contexte->runAsSociete($magasinA->societe, fn () => $contexte->runAs($magasinB, fn () => Client::factory()->create())), LogicException::class, 'Le magasin d\'une autre société ne s\'ouvre pas dans le contexte de cette société.',)
4. $this->assertThrows(fn () => $contexte->set($magasinB), LogicException::class)
5. $this->assertSame(1, Client::query()->withoutGlobalScopes()->where('magasin_id', $magasinB->id)->count())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_run_as_restaure_le_magasin_et_la_societe_poses_avant`

- **Ligne** : 336
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/ClesDeLaSocieteTest` · `test_periodes_activite_societe_id_etablissement_id_foreign`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `->set($magasinA)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->assertSame([$magasinA->id, $magasinA->societe_id], [$contexte->id(), $contexte->societe()->id])
4. $this->assertFalse($contexte->has())
5. $this->assertSame([$magasinA->id, $magasinA->societe_id], [$contexte->id(), $contexte->societe()->id])
6. $this->assertThrows(fn () => $contexte->runAs($magasinB, fn () => throw new LogicException('panne')), LogicException::class, 'panne')
7. $this->assertSame([$magasinA->id, $magasinA->societe_id], [$contexte->id(), $contexte->societe()->id])
8. $this->assertSame([false, false], [$contexte->has(), $contexte->aUneSociete()])
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_lecture_de_la_premiere_vente_ne_compte_que_les_magasins_de_la_societe`

- **Ligne** : 361
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/ClesDeLaSocieteTest` · `test_periodes_activite_societe_id_etablissement_id_foreign`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendre($magasinB)` ; `$this->vendre($autreDeA)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->assertSame([false, true], [$magasinA->societe->aVenduUneFois(), $magasinB->societe->aVenduUneFois()])
4. $this->assertTrue($magasinA->societe->aVenduUneFois())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_aucune_somme_d_une_autre_societe_n_entre_dans_les_factures_a_encaisser`

- **Ligne** : 379
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/ClesDeLaSocieteTest` · `test_periodes_activite_societe_id_ouverte_par_foreign`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettreSansLaRegler($magasinA, 12)` ; `$this->emettreSansLaRegler($magasinB, 99)` ; `app(TenantContext::class)` ; `app(FacturesAEncaisserDeLaSociete::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->assertSame([$magasinA->id => ['nombre' => 1, 'restant_du' => 1200, 'nombre_en_retard' => 0, 'restant_du_en_retard' => 0]], $vuParA)
4. $this->assertSame([$magasinB->id => ['nombre' => 1, 'restant_du' => 9900, 'nombre_en_retard' => 0, 'restant_du_en_retard' => 0]], $vuParB)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_aucune_caisse_d_une_autre_societe_n_entre_dans_les_caisses_de_la_societe`

- **Ligne** : 400
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/ClesDeLaSocieteTest` · `test_periodes_activite_societe_id_ouverte_par_foreign`
- **Données de départ** : aides : `ouvrirUneSociete()`, `responsableDeTest()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendre($magasinA)` ; `$this->vendre($magasinB)` ; `app(TenantContext::class)` ; `app(FermerSaCaisseAction::class)` ; `->handle(self::responsableDeTest($magasinB), self::responsableDeTest($magasinB))` ; `app(CaissesDeLaSociete::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->assertSame([[$magasinA->id, ['Responsable de test'], 0]], array_map(fn (array $caisses): array => [$caisses['magasin']->id, $caisses['caisses_ouvertes'], $caisses['releves']->count()], $vuParA))
4. $this->assertSame([[$magasinB->id, [], 1]], array_map(fn (array $caisses): array => [$caisses['magasin']->id, $caisses['caisses_ouvertes'], $caisses['releves']->count()], $vuParB))
5. $this->assertSame($venteDeB->total_ttc, $vuParB[0]['releves']->sole()->total_ttc)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_tableau_de_bord_de_la_societe_ne_rend_l_adresse_d_aucun_magasin_designe_par_le_navigateur`

- **Ligne** : 425
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/ClesDeLaSocieteTest` · `test_periodes_activite_societe_id_etablissement_id_foreign`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(TableauDeBord::class)` ; `->call('urlDesFacturesAEncaisser', $magasinB->id)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. ->assertSee(htmlspecialchars(FactureResource::urlDesFacturesAEncaisser($magasinA)), escape: false)
4. ->assertDontSee($magasinB->uuid)
5. $this->expectException(MethodNotFoundException::class)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_garde_du_siren_ne_lit_d_une_autre_societe_qu_un_booleen`

- **Ligne** : 446
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/ClesDeLaSocieteTest` · `test_regimes_tva_societe_societe_id_saisi_par_foreign`
- **Données de départ** : aides : `inscrireUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->saisirLeCodeDuCourrier($gardien)` ; `app(TenantContext::class)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
2. $this->assertThrows(fn () => $this->inscrireUneSociete($gardien->siren), ValidationException::class)
3. $this->assertNotSame([], $surLeSiren)
4. $this->assertStringStartsWith('select exists', $requete->sql)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_code_ne_valide_que_la_societe_de_son_courrier`

- **Ligne** : 471
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/IsolationDeLaSocieteTest` · `test_donnees_de_la_societe_sous_societe_scope`
- **Données de départ** : aides : `inscrireUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(SaisirCodeDeConfirmationAction::class)` ; `->handle((string) $seconde->siren, $codeDeLaPremiere, 'tiers@ailleurs.fr', 'un-mot-de-passe-sur', 'un-mot-de-passe-sur', '127.0.0.1')` ; `$this->saisirLeCodeDuCourrier($premiere)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (8) :

~~~~~
1. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::codeDuCourrier()
2. $this->assertThrows(fn () => app(SaisirCodeDeConfirmationAction::class)->handle((string) $seconde->siren, $codeDeLaPremiere, 'tiers@ailleurs.fr', 'un-mot-de-passe-sur', 'un-mot-de-passe-sur', '127.0.0.1'), fn (ValidationException $refus): bool => $refus->errors() === ['code' => [SaisirCodeDeConfirmationAction::MESSAGE_CODE_FAUX]],)
3. $this->assertSame([false, false], [$premiere->fresh()->estValidee(), $seconde->fresh()->estValidee()])
4. $this->assertSame([[0, 0], [1, 1]], [$etat($premiere), $etat($seconde)])
5. $this->assertSame((int) $premiere->proprietaire()->sole()->id, (int) $this->saisirLeCodeDuCourrier($premiere)->id)
6. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_code_de_procedure_ne_vaut_que_pour_la_societe_de_son_courrier`

- **Ligne** : 499
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/IsolationDeLaSocieteTest` · `test_donnees_de_la_societe_sous_societe_scope`
- **Données de départ** : aides : `inscrireUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->saisirLeCodeDuCourrier($premiere)` ; `$this->saisirLeCodeDuCourrier($seconde)` ; `app(TenantContext::class)` ; `app(EnvoyerCodeDeConfirmationAction::class)` ; `app(SaisirCodeDeConfirmationAction::class)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (9) :

~~~~~
1. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::codeDuCourrier()
4. $this->assertThrows(fn () => app(SaisirCodeDeConfirmationAction::class)->saisirUnCodeDeProcedure((string) $seconde->siren, MotifCode::Recuperation, $codeDeLaPremiere, '127.0.0.1'), fn (ValidationException $refus): bool => $refus->errors() === ['code' => [SaisirCodeDeConfirmationAction::MESSAGE_CODE_FAUX]],)
5. $this->assertSame([[['tentatives' => 0, 'utilise_le' => null], 1], [['tentatives' => 1, 'utilise_le' => null], 1]], [$etat($premiere), $etat($seconde)])
6. $this->assertSame([2, 1], [$etat($premiere)[1], $etat($seconde)[1]])
7. $this->assertNotNull($etat($premiere)[0]['utilise_le'])
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_aucun_reglage_d_une_inscription_close_du_meme_siren_n_est_lu_ni_revele`

- **Ligne** : 535
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/IsolationDeLaSocieteTest` · `test_donnees_de_la_societe_sous_societe_scope`
- **Entrée à créer** : `tests/Feature/Tenancy/IsolationDesSocietesTest` · `test_aucun_reglage_d_une_inscription_close_du_meme_siren_n_est_lu_ni_revele` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : aides : `inscrireUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(CloreLInscriptionAction::class)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertSame(['SOCIETE FICTIVE '.$close->siren, null, null], [$nouvelle->raison_sociale, $nouvelle->regime_tva, $nouvelle->immatriculation])
2. $this->assertSame('Raison choisie par l\'autre', $close->fresh()->raison_sociale)
3. $this->assertNotSame($close->id, $nouvelle->id)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_inscription_close_et_la_nouvelle_du_meme_siren_ne_voient_rien_l_une_de_l_autre`

- **Ligne** : 554
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/ClesDeLaSocieteTest` · `test_journal_audit_auteur_id_foreign`
- **Entrée à créer** : `tests/Feature/Tenancy/IsolationDesSocietesTest` · `test_une_inscription_close_et_la_nouvelle_du_meme_siren_ne_voient_rien_l_une_de_l_autre` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : aides : `inscrireUneSociete()`, `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($this->proprietaireDe($seconde))`.
- **Geste** : `app(CloreLInscriptionAction::class)` ; `app(TenantContext::class)` ; `$this->get(TableauDeBord::getUrl(panel: 'societe', tenant: $premiere->societe))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->assertSame([[$premiere->id], [$seconde->id]], [$premiere->societe->magasins()->pluck('id')->all(), $seconde->societe->magasins()->pluck('id')->all()])
4. $this->assertSame([[$premiere->societe_id], [$premiere->societe_id]], app(TenantContext::class)->runAsSociete($premiere->societe, fn (): array => [EntreeAudit::query()->pluck('societe_id')->unique()->values()->all(), VerificationSociete::query()->pluck('societe_id')->unique()->values()->all(),]),)
5. ->assertSee('Seconde')
6. ->assertDontSee('Première')
7. ->assertNotFound()
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_cloture_d_une_inscription_ne_retire_que_l_adresse_de_son_proprietaire`

- **Ligne** : 585
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/IsolationDeLaSocieteTest` · `test_donnees_de_la_societe_sous_societe_scope`
- **Entrée à créer** : `tests/Feature/Tenancy/IsolationDesSocietesTest` · `test_la_cloture_d_une_inscription_ne_retire_que_l_adresse_de_son_proprietaire` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : aides : `inscrireUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-10-01 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-25 10:00:00'))` ; `$this->travelTo(self::aParis('2026-11-01 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->saisirLeCodeDuCourrier($validee)` ; `app(TenantContext::class)` ; `$this->artisan('app:clore-inscriptions-sans-code')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (7) :

~~~~~
1. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
2. ->expectsOutput('1 inscription(s) close(s).')
3. ->assertSuccessful()
4. $this->assertSame([null, 'validee@exemple.fr', 'recente@exemple.fr'], [$echue->proprietaire()->sole()->email, $validee->proprietaire()->sole()->email, $recente->proprietaire()->sole()->email],)
5. $this->assertSame([1, 0, 0], [count($this->entreesDAudit($echue, ActionAuditee::AdresseDeConnexionRetiree)), count($this->entreesDAudit($validee, ActionAuditee::AdresseDeConnexionRetiree)), count($this->entreesDAudit($recente, ActionAuditee::AdresseDeConnexionRetiree))],)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_cloture_d_une_inscription_n_annule_que_les_transmissions_de_sa_societe`

- **Ligne** : 614
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/IsolationDeLaSocieteTest` · `test_donnees_de_la_societe_sous_societe_scope`
- **Données de départ** : aides : `inscrireUneSociete()`, `administrateurPretAReprendre()`, `creerLeMagasinDuSiege()` ; horloge : `$this->travelTo(self::aParis('2026-10-01 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-25 10:00:00'))` ; `$this->travelTo(self::aParis('2026-11-01 09:00:00'))` ; `$this->travelTo(self::aParis('2026-11-01 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->creerLeMagasinDuSiege($echue)` ; `$this->creerLeMagasinDuSiege($recente)` ; `$this->demanderLaTransmission($echue->proprietaire()->sole(), $administrateurDeLEchue, self::MOT_DE_PASSE_CHOISI)` ; `$this->demanderLaTransmission($recente->proprietaire()->sole(), $administrateurDeLaRecente, self::MOT_DE_PASSE_CHOISI)` ; `app(TenantContext::class)` ; `$this->artisan('app:clore-inscriptions-sans-code')` ; `app(AccepterLaTransmissionDeLaProprieteAction::class)` ; `->handle($administrateurDeLaRecente->refresh(), $jetonDeLaRecente, self::MOT_DE_PASSE_CHOISI)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. ->expectsOutput('1 inscription(s) close(s).')
2. ->assertSuccessful()
3. $this->assertSame([1, 0], [count($this->entreesDAudit($echue, ActionAuditee::TransmissionAnnulee)), count($this->entreesDAudit($recente, ActionAuditee::TransmissionAnnulee))],)
4. $this->assertTrue($recente->proprietaire()->sole()->is($administrateurDeLaRecente))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_clients_produits_documents_et_stock_d_un_magasin_restent_invisibles_dans_l_autre`

- **Ligne** : 643
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/ClesDeLaSocieteTest` · `test_periodes_activite_societe_id_etablissement_id_foreign`
- **Données de départ** : fabriques : `Client`, `Produit` ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `->set($lyon)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([false, null, null, false], $vuDeVilleurbanne)
3. $this->assertTrue($contexte->runAs($lyon, fn (): bool => MouvementStock::query()->where('produit_id', $produit->id)->exists()))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_url_d_un_enregistrement_d_un_autre_magasin_de_la_societe_repond_404_meme_pour_un_compte_autorise_dans_les_deux`

- **Ligne** : 670
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/ClesDeLaSocieteTest` · `test_periodes_activite_societe_id_etablissement_id_foreign`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `administrateur()`, `collaborateurDuCabinetLie()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($compte)`.
- **Geste** : `$this->vendre($lyon)` ; `$this->get(FactureResource::getUrl('view', ['record' => $venteDeLyon], tenant: $lyon))` ; `$this->get(FactureResource::getUrl('view', ['record' => $venteDeLyon], tenant: $villeurbanne))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. ->assertOk()
5. ->assertNotFound()
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_connexion_ne_lit_d_un_identifiant_que_le_compte_qu_il_designe`

- **Ligne** : 690
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/ClesDeLaSocieteTest` · `test_identifiants_societe_id_user_id_foreign`
- **Données de départ** : aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->assertTrue($vendeurDeB->is($compte))
4. $this->assertCount(1, $surLesComptes)
5. $this->assertSame([$identifiant], $surLesComptes[0]->bindings)
6. $this->assertMatchesRegularExpression('/^select \* from "users" where "id" in \(select "user_id" from "identifiants" where "identifiant" = \?\) limit 1$/', $surLesComptes[0]->sql)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_page_du_lien_de_transmission_ne_lit_que_la_demande_qu_il_designe`

- **Ligne** : 717
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Feature/Tenancy/ModelesEtScopesTest` · `test_sans_contexte_actif_aucune_ligne_ne_se_lit`
- **Données de départ** : aides : `ouvrirUneSociete()`, `administrateurPretAReprendre()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($administrateurDeB)`.
- **Geste** : `$this->demanderLaTransmission($this->proprietaireDe($magasinA), $administrateurDeA)` ; `$this->demanderLaTransmission($this->proprietaireDe($magasinB), $administrateurDeB)` ; `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->assertSame((int) $magasinA->societe_id, (int) $demande?->societe_id)
4. $this->assertCount(1, $requetes)
5. $this->assertSame([TransmissionPropriete::empreinte($jetonDeA)], $requetes[0]->bindings)
6. $this->assertNull(AccepterLaTransmissionDeLaProprieteAction::demandeDestineeA($administrateurDeB, $jetonDeA))
7. ->assertOk()
8. ->assertSee(AccepterLaTransmissionDeLaProprieteAction::MESSAGE_LIEN)
9. ->assertDontSee('repreneur-a@example.test')
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_personne_de_deux_magasins_a_deux_comptes_et_ne_voit_dans_chacun_que_ce_qu_il_y_a_fait`

- **Ligne** : 747
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/ClesDeLaSocieteTest` · `test_periodes_activite_societe_id_etablissement_id_foreign`
- **Données de départ** : fabriques : `Client`, `Produit` ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($compte)`.
- **Geste** : `app(TenantContext::class)` ; `$this->get(FactureResource::getUrl('view', ['record' => $saVente], tenant: $sien))` ; `$this->get(FactureResource::getUrl('index', tenant: $autre))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([[(int) $sien->id], false], [$compte->magasinsAccessibles()->modelKeys(), $compte->peutOuvrir($autre)])
3. ->assertOk()
4. ->assertNotFound()
5. $this->assertSame([(int) $saVente->id], app(TenantContext::class)->runAs($sien, fn (): array => Facture::query()->visiblesPar($compte)->pluck('id')->map(fn ($id): int => (int) $id)->all()))
6. $this->assertNotSame((int) $saVente->id, (int) $autreVente->id)
7. $this->assertNotSame($aLyon->identifiantDeConnexion(), $aVilleurbanne->identifiantDeConnexion())
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_type_d_une_societe_ne_change_rien_dans_une_autre`

- **Ligne** : 775
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/ClesDeLaSocieteTest` · `test_users_societe_id_statut_change_par_foreign`
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirUneSociete()`, `membre()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `$this->get(Dashboard::getUrl(panel: 'app', tenant: $commerce))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->assertContains(PermissionRegistry::PRODUIT_VIEW, $this->proprietaireDe($commerce)->autorisationsDans($commerce))
4. $this->assertSame(array_values(array_intersect(PermissionRegistry::articles(), [...RoleMagasin::Vendeur->permissionsParDefaut(TypeDActivite::Commerce), PermissionRegistry::STOCK_VENDRE_SANS_STOCK])), array_values(array_intersect(PermissionRegistry::articles(), $vendeurDuCommerce->autorisationsDans($commerce))))
5. $this->assertSame([], array_values(array_intersect(PermissionRegistry::articles(), $vendeurDesServices->autorisationsDans($services))))
6. $this->assertSame([], $vendeurDuCommerce->autorisationsDans($services))
7. $this->assertSame((int) $commerce->id, (int) $produit->magasin_id)
8. ->assertOk()
9. ->assertSee(ProduitResource::getUrl('index', panel: 'app', tenant: $commerce), false)
10. ->assertSee(FactureAchatResource::getUrl('index', panel: 'app', tenant: $commerce), false)
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
