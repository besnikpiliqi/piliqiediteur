# `tests/Feature/Tenancy/AccesAuxPanneauxTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (13)
- **Objet** : Sociétés, établissements, panneaux et isolation.
- **Tests** : 13 ; **assertions** (développées dans les aides) : 96 ; sorts : adapter 10, garder 1, retirer 2

## `test_il_n_existe_que_les_panneaux_app_societe_et_cabinet`

- **Ligne** : 47
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Browser/Coquille/OuvrirUnEspaceTest` · `test_passer_de_l_espace_de_la_societe_au_panneau_d_un_etablissement`
- **Données de départ** : fabriques : `User` ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertEqualsCanonicalizing(['app', 'societe', 'cabinet'], array_keys(Filament::getPanels()))
3. $this->assertTrue($proprietaire->canAccessPanel(Filament::getPanel('app')))
4. $this->assertTrue($proprietaire->canAccessPanel(Filament::getPanel('societe')))
5. $this->assertFalse($proprietaire->canAccessPanel(Filament::getPanel('cabinet')))
6. $this->assertSame([], $proprietaire->getTenants(Filament::getPanel('cabinet'))->modelKeys())
7. $this->assertFalse($proprietaire->canAccessPanel(Panel::make()->id('editeur')))
8. $this->assertSame([$magasin->societe_id], $proprietaire->getTenants(Filament::getPanel('societe'))->modelKeys())
9. $this->assertSame([], $proprietaire->getTenants(Panel::make()->id('editeur'))->modelKeys())
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_proprietaire_d_un_magasin_suspendu_l_ouvre_toujours`

- **Ligne** : 66
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/OuvrirUnEspaceTest` · `test_ouvre_les_espaces_du_compte`
- **Données de départ** : fabriques : `User` ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($proprietaire)`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $reponse->assertOk()
3. $this->assertTrue($proprietaire->canAccessPanel(Filament::getPanel('app')))
4. $this->assertTrue($proprietaire->canAccessTenant($magasin))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_membre_suspendu_n_ouvre_pas_ce_magasin`

- **Ligne** : 83
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/OuvrirUnEspaceTest` · `test_ouvre_les_espaces_du_compte`
- **Données de départ** : aides : `ouvrirUneSociete()`, `membreSuspendu()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([], $magasins->modelKeys())
3. $this->assertFalse($membre->canAccessTenant($magasin))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_compte_suspendu_n_ouvre_aucun_magasin`

- **Ligne** : 99
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/OuvrirUnEspaceTest` · `test_ouvre_les_espaces_du_compte`
- **Données de départ** : fabriques : `User` ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($compte)`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([], $compte->getTenants(Filament::getPanel('app'))->modelKeys())
3. $this->assertSame([], $compte->getTenants(Filament::getPanel('societe'))->modelKeys())
4. $this->assertSame([false, false, false, false], [$compte->canAccessPanel(Filament::getPanel('app')), $compte->canAccessPanel(Filament::getPanel('societe')), $compte->canAccessTenant($magasin), $compte->canAccessTenant($magasin->societe),])
5. ->assertForbidden()
6. $this->assertFalse($proprietaire->canAccessTenant($autre))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_aucun_magasin_actif_le_panneau_est_refuse`

- **Ligne** : 122
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Browser/Coquille/OuvrirUnEspaceTest` · `test_passer_de_l_espace_de_la_societe_au_panneau_d_un_etablissement`
- **Données de départ** : aides : `ouvrirUneSociete()`, `membreSuspendu()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($membre)`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $reponse->assertForbidden()
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_apres_la_connexion_chacun_va_a_l_accueil_de_son_panneau`

- **Ligne** : 137
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Browser/Coquille/PanneauDUnAutreEtablissementTest` · `test_panneau_hors_de_la_portee_page_introuvable_sans_rien_de_lui`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($this->proprietaireDe($magasin))`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A7 : le cabinet a ses propres établissements (`CLAUDE.md`, « Produit »).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(Filament::getPanel('societe')->getUrl($societe), MenerUnCompteSansMagasin::accueil())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_proprietaire_sans_magasin_ouvre_app_et_va_a_l_espace_de_sa_societe`

- **Ligne** : 153
- **Sort** : retirer
- **Module** : 1
- **Clé** : —
- **Données de départ** : aides : `inscrireUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(Connexion::class)` ; `->fillForm(['login' => $proprietaire->email, 'password' => 'mot-de-passe-sur'])` ; `->call('authenticate')` ; `$this->get('/app')`.
- **Raison du retrait** : le test part d'une société inscrite sans aucun établissement : cet état n'existe plus (`societe-et-etablissements.md`, « Société et établissements » : « naît avec au moins un établissement (décision du 08/12/2026) » ; module 1, `tests/Feature/Inscription/PremierEtablissementTest` · `test_etablissements_choisis_a_l_inscription` (« au moins un »)).
- **Ce que les assertions deviennent** : l'inscription crée le ou les établissements cochés (module 1, `PremierEtablissementTest`) ; aucun écran ni aucune redirection « aucun établissement » ne sert à une société ; le cas réel qui reste, un compte sans établissement actif (tous fermés, ou aucun dans sa portée), est celui des tests « sans établissement actif ».
- **Assertions** (6) :

~~~~~
1. ->assertHasNoFormErrors()
2. ->assertRedirect(route('filament.app.tenant'))
3. $this->assertAuthenticatedAs($proprietaire)
4. ->assertRedirect(TableauDeBord::getUrl(panel: 'societe', tenant: $societe))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_administrateur_sans_magasin_ouvre_app_et_va_a_l_espace_de_sa_societe`

- **Ligne** : 176
- **Sort** : retirer
- **Module** : 1
- **Clé** : —
- **Données de départ** : aides : `inscrireUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerAdministrateurAction::class)` ; `->handle($proprietaire, $societe, ['name' => 'Alice Martin'], null, PermissionRegistry::modeleDeLAdministrateur(TypeDActivite::Commerce), [Autorisati…` ; `app(TenantContext::class)` ; `Livewire::test(Connexion::class)` ; `->fillForm(['login' => $identifiant, 'password' => $identifiant])` ; `->call('authenticate')` ; `app(RedonnerLAccesAction::class)` ; `->handle($proprietaire, $administrateur, true, self::MOT_DE_PASSE_CHOISI, (string) Str::uuid())` ….
- **Raison du retrait** : le test part d'une société inscrite sans aucun établissement : cet état n'existe plus (`societe-et-etablissements.md`, « Société et établissements » : « naît avec au moins un établissement (décision du 08/12/2026) » ; module 1, `tests/Feature/Inscription/PremierEtablissementTest` · `test_etablissements_choisis_a_l_inscription` (« au moins un »)).
- **Ce que les assertions deviennent** : l'inscription crée le ou les établissements cochés (module 1, `PremierEtablissementTest`) ; aucun écran ni aucune redirection « aucun établissement » ne sert à une société ; le cas réel qui reste, un compte sans établissement actif (tous fermés, ou aucun dans sa portée), est celui des tests « sans établissement actif ».
- **Assertions** (8) :

~~~~~
1. ->assertHasFormErrors(['login'])
2. $this->assertGuest()
3. ->assertHasNoFormErrors()
4. ->assertRedirect(route('filament.app.tenant'))
5. $this->assertAuthenticatedAs($administrateur)
6. ->assertRedirect(TableauDeBord::getUrl(panel: 'societe', tenant: $societe))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_adresse_qui_ne_porte_pas_un_uuid_de_magasin_est_introuvable`

- **Ligne** : 206
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/OuvrirUnEspaceTest` · `test_etablissement_non_ouvrable_introuvable`
- **Données de départ** : fabriques : `User` ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($proprietaire)`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $reponse->assertNotFound()
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_adresse_qui_ne_porte_pas_un_uuid_de_societe_est_introuvable`

- **Ligne** : 220
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Browser/Coquille/OuvrirUnEspaceTest` · `test_passer_de_l_espace_de_la_societe_au_panneau_d_un_etablissement`
- **Données de départ** : fabriques : `User` ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($proprietaire)`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertNotFound()
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_responsable_ouvre_ses_magasins_et_pas_l_espace_societe`

- **Ligne** : 228
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Browser/Coquille/OuvrirUnEspaceTest` · `test_passer_de_l_espace_de_la_societe_au_panneau_d_un_etablissement`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `responsable()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($responsable)`.
- **Geste** : `$this->get('/app')` ; `$this->get(TableauDeBord::getUrl(panel: 'societe', tenant: $lyon->societe))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertTrue($responsable->canAccessPanel(Filament::getPanel('app')))
3. $this->assertSame([true, false], [$responsable->canAccessTenant($lyon), $responsable->canAccessTenant($villeurbanne)])
4. ->assertOk()
5. ->assertRedirect("/app/{$lyon->uuid}")
6. $this->assertFalse($responsable->canAccessPanel(Filament::getPanel('societe')))
7. $this->assertSame([], $responsable->getTenants(Filament::getPanel('societe'))->modelKeys())
8. ->assertForbidden()
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_collaborateur_ouvre_les_magasins_des_clients_confies_et_jamais_l_espace_societe`

- **Ligne** : 248
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Browser/Coquille/OuvrirUnEspaceTest` · `test_passer_de_l_espace_de_la_societe_au_panneau_d_un_etablissement`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `collaborateurDuCabinetLie()`, `lierLeCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($collaborateur)`.
- **Geste** : `$this->lierLeCabinet($collaborateur->societe, $nonConfie)` ; `$this->get("/app/{$nonConfie->uuid}")` ; `$this->get(TableauDeBord::getUrl(panel: 'societe', tenant: $lyon->societe))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
  - A8 : aucun compte d'un cabinet n'ouvre un établissement du client ; il lit dans le dossier du client (`cabinets.md`, 07/12/2026).
- **Assertions** (13) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
5. $this->assertTrue($collaborateur->canAccessPanel(Filament::getPanel('app')))
6. $this->assertSame([true, true, false], [$collaborateur->canAccessTenant($lyon), $collaborateur->canAccessTenant($villeurbanne), $collaborateur->canAccessTenant($nonConfie)])
7. ->assertOk()
8. ->assertNotFound()
9. $this->assertFalse($collaborateur->canAccessPanel(Filament::getPanel('societe')))
10. $this->assertSame([], $collaborateur->getTenants(Filament::getPanel('societe'))->modelKeys())
11. ->assertForbidden()
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_expert_comptable_de_la_societe_ouvre_ses_magasins_et_jamais_l_espace_societe_ni_le_cabinet`

- **Ligne** : 280
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Browser/Coquille/OuvrirUnEspaceTest` · `test_passer_de_l_espace_de_la_societe_au_panneau_d_un_etablissement`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($expert)`.
- **Geste** : `$this->get("/app/{$ailleurs->uuid}")` ; `$this->get(TableauDeBord::getUrl(panel: 'societe', tenant: $lyon->societe))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A8 : aucun compte d'un cabinet n'ouvre un établissement du client ; il lit dans le dossier du client (`cabinets.md`, 07/12/2026).
- **Assertions** (13) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->assertTrue($expert->canAccessPanel(Filament::getPanel('app')))
4. $this->assertSame([true, true, false], [$expert->canAccessTenant($lyon), $expert->canAccessTenant($villeurbanne), $expert->canAccessTenant($ailleurs)])
5. ->assertOk()
6. ->assertNotFound()
7. $this->assertFalse($expert->canAccessPanel(Filament::getPanel('societe')))
8. $this->assertSame([], $expert->getTenants(Filament::getPanel('societe'))->modelKeys())
9. ->assertForbidden()
10. $this->assertFalse($expert->canAccessPanel(Filament::getPanel('cabinet')))
11. $this->assertSame([], $expert->getTenants(Filament::getPanel('cabinet'))->modelKeys())
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
