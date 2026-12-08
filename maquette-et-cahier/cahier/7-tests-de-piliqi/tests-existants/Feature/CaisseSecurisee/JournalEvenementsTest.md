# `tests/Feature/CaisseSecurisee/JournalEvenementsTest.php`

- **Sort du fichier** : adapter
- **Module** : 6 (35)
- **Objet** : Caisse sécurisée : registre, signature, JET, intégrité.
- **Tests** : 35 ; **assertions** (développées dans les aides) : 221 ; sorts : adapter 35

## `test_l_ouverture_de_session_s_inscrit_une_seule_fois_par_session_dans_le_magasin`

- **Ligne** : 116
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `User` ; aides : `magasinDe()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($proprietaire)`.
- **Geste** : `$this->get("/app/{$magasin->uuid}")` ; `$this->get("/app/{$magasin->uuid}/clients")` ; `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ JournalEvenementsTest::magasinDe() → TestCase::ouvrirUneSociete()
2. ->assertSuccessful()
3. ->assertSuccessful()
4. $this->assertSame(['260', '80'], $this->codes($magasin))
5. $this->assertSame(['id' => $proprietaire->id, 'nom' => 'Alice Martin'], $contenu['operateur'])
6. $this->assertSame(['code' => 80, 'libelle' => 'Ouverture de session dans le magasin', 'details' => [],], $contenu['donnees'])
7. $this->assertSame(['203.0.113.7', 'Navigateur de test'], app(TenantContext::class)->runAs($magasin, fn (): array => [$ouverture->trace->ip, $ouverture->trace->agent_utilisateur]))
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_cle_de_signature_la_session_n_entre_pas_dans_le_magasin`

- **Ligne** : 145
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `User` ; aides : `magasinDe()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($proprietaire)`.
- **Geste** : `$this->retirerLaCleDeSignature()` ; `$this->get("/app/{$magasin->uuid}")`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ JournalEvenementsTest::magasinDe() → TestCase::ouvrirUneSociete()
2. $reponse->assertServiceUnavailable()
3. $this->assertSame([], $this->codes($magasin))
4. Exceptions::assertReported(ModuleFiscalNonConfigureException::class)
5. ->assertSuccessful()
6. $this->assertSame(['260', '80'], $this->codes($magasin))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_deconnexion_inscrit_la_fin_de_session_dans_le_magasin_ouvert`

- **Ligne** : 166
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `User` ; aides : `magasinDe()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($alice)`.
- **Geste** : `$this->get("/app/{$magasin->uuid}")` ; `$this->post(route('filament.app.auth.logout'))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ JournalEvenementsTest::magasinDe() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ JournalEvenementsTest::magasinDe() → TestCase::ouvrirUneSociete()
3. ->assertSuccessful()
4. $this->assertGuest()
5. $this->assertSame(['260', '80', '40'], $this->codes($magasin))
6. $this->assertSame([], $this->codes($autreMagasin))
7. $this->assertSame(['id' => $alice->id, 'nom' => 'Alice Martin'], $this->dernier($magasin, CodeEvenement::FinDeSession)->contenuSigne()['operateur'])
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_ouvrir_a_puis_b_puis_a_inscrit_une_ouverture_par_magasin`

- **Ligne** : 186
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `User` ; aides : `magasinDe()`, `ouvrirUnAutreMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($alice)`.
- **Geste** : `$this->get("/app/{$premier->uuid}")` ; `$this->get("/app/{$second->uuid}")` ; `$this->get("/app/{$premier->uuid}/clients")`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ JournalEvenementsTest::magasinDe() → TestCase::ouvrirUneSociete()
2. ->assertSuccessful()
3. ->assertSuccessful()
4. ->assertSuccessful()
5. $this->assertSame(1, collect($this->codes($magasin))->filter(fn (string $code): bool => $code === '80')->count(), $magasin->nom)
6. $this->assertSame(['id' => $alice->id, 'nom' => 'Alice Martin'], $this->dernier($magasin, CodeEvenement::OuvertureDeSession)->contenuSigne()['operateur'])
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_deconnexion_inscrit_la_fin_de_session_dans_chaque_magasin_ouvert`

- **Ligne** : 207
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `User` ; aides : `magasinDe()`, `ouvrirUnAutreMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($alice)`.
- **Geste** : `$this->get("/app/{$premier->uuid}")` ; `$this->get("/app/{$second->uuid}")` ; `$this->post(route('filament.app.auth.logout'))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ JournalEvenementsTest::magasinDe() → TestCase::ouvrirUneSociete()
2. ->assertSuccessful()
3. ->assertSuccessful()
4. $this->assertGuest()
5. $this->assertSame(['80', '40'], array_values(array_filter($this->codes($magasin), fn (string $code): bool => in_array($code, ['80', '40'], true))), $magasin->nom)
6. $this->assertSame([], array_values(array_filter($this->codes($jamaisOuvert), fn (string $code): bool => in_array($code, ['80', '40'], true))))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_membre_retire_entre_temps_n_inscrit_plus_rien_dans_ce_magasin`

- **Ligne** : 231
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `User` ; aides : `magasinDe()`, `membre()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($vendeur)`.
- **Geste** : `$this->get("/app/{$magasin->uuid}")` ; `app(ChangerStatutCompteAction::class)` ; `$this->post('/test/fermer-la-session')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ JournalEvenementsTest::magasinDe() → TestCase::ouvrirUneSociete()
2. ->assertSuccessful()
3. $this->assertGuest()
4. $this->assertSame(['260', '130', '80', '130'], $this->codes($magasin))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fermeture_de_la_session_de_cet_appareil_inscrit_aussi_la_fin_de_session`

- **Ligne** : 250
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `User` ; aides : `magasinDe()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($proprietaire)`.
- **Geste** : `$this->get("/app/{$magasin->uuid}")` ; `$this->post('/test/fermer-la-session-de-cet-appareil')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ JournalEvenementsTest::magasinDe() → TestCase::ouvrirUneSociete()
2. ->assertSuccessful()
3. $this->assertSame(['260', '80', '40'], $this->codes($magasin))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_cle_de_signature_la_deconnexion_aboutit_quand_meme`

- **Ligne** : 271
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `User` ; aides : `magasinDe()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($proprietaire)`.
- **Geste** : `$this->get("/app/{$magasin->uuid}")` ; `$this->retirerLaCleDeSignature()` ; `$this->post(route('filament.app.auth.logout'))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ JournalEvenementsTest::magasinDe() → TestCase::ouvrirUneSociete()
2. ->assertSuccessful()
3. $this->assertGuest()
4. $this->assertSame(['260', '80'], $this->codes($magasin))
5. Exceptions::assertReported(ModuleFiscalNonConfigureException::class)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_hors_d_un_magasin_sans_compte_ou_sans_session_aucune_ouverture_ne_s_inscrit`

- **Ligne** : 292
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `User` ; aides : `magasinDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new JournaliserOuvertureDeSession)` ; `->handle($requete, fn (): Response => response('suite'))` ; `->set($magasin)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ JournalEvenementsTest::magasinDe() → TestCase::ouvrirUneSociete()
2. $this->assertSame('suite', $passer($requete($proprietaire)))
3. $this->assertSame('suite', $passer($requete(null)))
4. $this->assertSame('suite', $passer($requete($proprietaire, avecSession: false)))
5. $this->assertSame([], $this->codes($magasin))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_deconnexion_sans_magasin_ouvert_n_inscrit_rien`

- **Ligne** : 318
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `User` ; aides : `magasinDe()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($proprietaire)`.
- **Geste** : `$this->post(route('filament.app.auth.logout'))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ JournalEvenementsTest::magasinDe() → TestCase::ouvrirUneSociete()
2. $this->assertGuest()
3. $this->assertSame([], $this->codes($magasin))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_creation_d_un_membre_inscrit_ses_droits`

- **Ligne** : 330
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `User` ; aides : `magasinDe()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($proprietaire)`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ JournalEvenementsTest::magasinDe() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ JournalEvenementsTest::magasinDe() → TestCase::ouvrirUneSociete()
3. $this->assertSame(['260', '130'], $this->codes($magasin))
4. $this->assertSame([], $this->codes($autreMagasin))
5. $this->assertSame(['membre' => ['id' => $vendeur->id, 'nom' => 'Paul Vendeur'], 'avant' => null, 'apres' => ['role_societe' => 'membre', 'role_magasin' => 'vendeur', 'statut' => 'actif', 'permissions' => ['facture.create', 'facture.view']],], $this->details($magasin, CodeEvenement::ModificationDesDroits))
6. $this->assertSame(['id' => $proprietaire->id, 'nom' => 'Alice Martin'], $this->dernier($magasin, CodeEvenement::ModificationDesDroits)->contenuSigne()['operateur'])
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_changement_de_role_ou_de_statut_inscrit_les_droits_avant_et_apres`

- **Ligne** : 354
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `User` ; aides : `magasinDe()`, `membre()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ModifierMembreAction::class)` ; `->handle($this->proprietaireDe($magasin), $vendeur, RoleMagasin::Observateur)` ; `app(ChangerStatutCompteAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ JournalEvenementsTest::magasinDe() → TestCase::ouvrirUneSociete()
2. $this->assertSame(['260', '130', '130'], $this->codes($magasin))
3. $this->assertSame(['membre' => ['id' => $vendeur->id, 'nom' => 'Paul'], 'avant' => ['role_societe' => 'membre', 'role_magasin' => 'vendeur', 'statut' => 'actif', 'permissions' => ['facture.view']], 'apres' => ['role_societe' => 'membre', 'role_magasin' => 'observateur', 'statut' => 'actif', 'permissions' => $observateur],], $this->details($magasin, CodeEvenement::ModificationDesDroits))
4. $this->assertSame(['260', '130', '130', '130'], $this->codes($magasin))
5. $this->assertSame(['membre' => ['id' => $vendeur->id, 'nom' => 'Paul'], 'avant' => ['role_societe' => 'membre', 'role_magasin' => 'observateur', 'statut' => 'actif', 'permissions' => $observateur], 'apres' => ['role_societe' => 'membre', 'role_magasin' => 'observateur', 'statut' => 'suspendu', 'permissions' => $observateur],], $this->details($magasin, CodeEvenement::ModificationDesDroits))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_mise_a_jour_qui_ne_change_rien_n_inscrit_rien`

- **Ligne** : 379
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `User` ; aides : `magasinDe()`, `membre()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ModifierMembreAction::class)` ; `->handle($this->proprietaireDe($magasin), $vendeur, RoleMagasin::Vendeur, [PermissionRegistry::FACTURE_VIEW])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ JournalEvenementsTest::magasinDe() → TestCase::ouvrirUneSociete()
2. $this->assertSame(['260', '130'], $this->codes($magasin))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_autorisations_cochees_s_inscrivent_avant_et_apres`

- **Ligne** : 389
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `User` ; aides : `magasinDe()`, `membre()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ModifierMembreAction::class)` ; `->handle($this->proprietaireDe($magasin), $vendeur, RoleMagasin::Vendeur, [PermissionRegistry::PRODUIT_VOIR_VALEUR_STOCK, PermissionRegistry::AVOIR_V…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ JournalEvenementsTest::magasinDe() → TestCase::ouvrirUneSociete()
2. $this->assertSame(['260', '130', '130'], $this->codes($magasin))
3. $this->assertSame(['membre' => ['id' => $vendeur->id, 'nom' => 'Paul'], 'avant' => ['role_societe' => 'membre', 'role_magasin' => 'vendeur', 'statut' => 'actif', 'permissions' => ['produit.voir_valeur_stock']], 'apres' => ['role_societe' => 'membre', 'role_magasin' => 'vendeur', 'statut' => 'actif', 'permissions' => ['avoir.view', 'produit.voir_valeur_stock']],], $this->details($magasin, CodeEvenement::ModificationDesDroits))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_retrait_d_un_membre_inscrit_les_droits_qu_il_perd`

- **Ligne** : 404
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `User` ; aides : `magasinDe()`, `membre()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ChangerStatutCompteAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ JournalEvenementsTest::magasinDe() → TestCase::ouvrirUneSociete()
2. $this->assertSame(['membre' => ['id' => $vendeur->id, 'nom' => 'Paul'], 'avant' => ['role_societe' => 'membre', 'role_magasin' => 'vendeur', 'statut' => 'actif', 'permissions' => ['avoir.view']], 'apres' => null,], $this->details($magasin, CodeEvenement::ModificationDesDroits))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_cle_de_signature_aucun_droit_n_est_modifie`

- **Ligne** : 418
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `User` ; aides : `magasinDe()`, `membre()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->retirerLaCleDeSignature()` ; `app(ModifierMembreAction::class)` ; `->handle($this->proprietaireDe($magasin), $vendeur, RoleMagasin::Observateur)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ JournalEvenementsTest::magasinDe() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(ModifierMembreAction::class)->handle($this->proprietaireDe($magasin), $vendeur, RoleMagasin::Observateur), ModuleFiscalNonConfigureException::class,)
3. $this->assertSame(RoleMagasin::Vendeur, $vendeur->affectationQuiVautDans($magasin)->role)
4. $this->assertSame(['260', '130'], $this->codes($magasin))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_changement_de_taux_de_tva_d_un_produit_inscrit_l_ancienne_et_la_nouvelle_valeur`

- **Ligne** : 433
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `User`, `Produit` ; aides : `magasinDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ JournalEvenementsTest::magasinDe() → TestCase::ouvrirUneSociete()
2. $this->assertSame(['260', '270'], $this->codes($magasin))
3. $this->assertSame(['parametre' => 'taux_tva', 'produit' => ['id' => $produit->id, 'reference' => 'TSH-01', 'nom' => 'T-shirt'], 'ancienne_valeur' => '5.50', 'nouvelle_valeur' => '20.00',], $evenement->contenuSigne()['donnees']['details'])
4. $this->assertSame(['type' => 'produit', 'id' => $produit->id], $evenement->contenuSigne()['document'])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_modifier_un_produit_sans_changer_son_taux_n_inscrit_rien`

- **Ligne** : 451
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `User`, `Produit` ; aides : `magasinDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ JournalEvenementsTest::magasinDe() → TestCase::ouvrirUneSociete()
2. $this->assertSame([], $this->codes($magasin))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_cle_de_signature_le_taux_de_tva_d_un_produit_ne_change_pas`

- **Ligne** : 461
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `User`, `Produit` ; aides : `magasinDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->retirerLaCleDeSignature()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ JournalEvenementsTest::magasinDe() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $produit->update(['taux_tva' => 20]), ModuleFiscalNonConfigureException::class)
3. $this->assertSame('5.50', $produit->fresh()->taux_tva)
4. $this->assertSame([], $this->codes($magasin))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_ancienne_valeur_inscrite_est_celle_que_la_modification_remplace_en_base`

- **Ligne** : 478
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `User`, `Produit` ; aides : `magasinDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ JournalEvenementsTest::magasinDe() → TestCase::ouvrirUneSociete()
2. $this->assertSame([['20.00', '5.50'], ['5.50', '10.00']], $this->changementsDeParametre($magasin))
3. $this->assertSame('10.00', $produit->fresh()->taux_tva)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_remettre_la_valeur_deja_en_base_n_inscrit_rien`

- **Ligne** : 491
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `User`, `Produit` ; aides : `magasinDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ JournalEvenementsTest::magasinDe() → TestCase::ouvrirUneSociete()
2. $this->assertSame([['20.00', '5.50']], $this->changementsDeParametre($magasin))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_taux_modifie_dans_une_transaction_qui_n_a_pas_d_abord_verrouille_le_registre_est_refuse`

- **Ligne** : 508
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `User`, `Produit` ; aides : `magasinDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::transaction(fn () => $produit->update(['taux_tva' => 20]))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ JournalEvenementsTest::magasinDe() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => DB::transaction(fn () => $produit->update(['taux_tva' => 20])), LogicException::class, 'Le registre fiscal se verrouille en tête de transaction, avant tout autre verrou',)
3. $this->assertSame('5.50', $produit->fresh()->taux_tva)
4. $this->assertSame([], $this->codes($magasin))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_reglage_d_une_societe_ne_se_modifie_pas_depuis_le_magasin_d_une_autre_societe`

- **Ligne** : 529
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `User` ; aides : `magasinDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ JournalEvenementsTest::magasinDe() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ JournalEvenementsTest::magasinDe() → TestCase::ouvrirUneSociete()
3. $this->assertThrows(fn () => $magasin->societe->update(['regime_tva' => RegimeTva::ReelNormalTrimestriel]), LogicException::class, 'Les réglages d\'une société ne se modifient que dans son propre contexte.',)
4. $this->assertSame(RegimeTva::ReelNormalMensuel, $magasin->societe->fresh()->regime_tva)
5. $this->assertSame([], $this->codes($magasin))
6. $this->assertSame([], $this->codes($autreMagasin))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_supprimer_un_brouillon_inscrit_la_vente_abandonnee`

- **Ligne** : 550
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `User`, `Produit`, `Client` ; aides : `magasinDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [['produit_id' => $produit->id, 'quantite' => 2]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ JournalEvenementsTest::magasinDe() → TestCase::ouvrirUneSociete()
2. $this->assertModelMissing($brouillon)
3. $this->assertSame(['260', '320'], $this->codes($magasin))
4. $this->assertSame(['origine' => 'brouillon', 'facture_id' => $brouillon->id, 'nombre_lignes' => 1, 'nombre_articles' => 2, 'total_ttc' => 2500], $this->details($magasin, CodeEvenement::TransactionAbandonnee))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_supprimer_un_brouillon_par_son_action_inscrit_l_abandon_au_nom_de_son_auteur`

- **Ligne** : 567
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `User`, `Client`, `Produit` ; aides : `magasinDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [['produit_id' => Produit::factory()->create(['prix_vente_ttc' => 12.5, 'taux_tva' => 20])->id,…` ; `app(SupprimerFactureAction::class)` ; `->handle(self::auteur(), $brouillon)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ JournalEvenementsTest::magasinDe() → TestCase::ouvrirUneSociete()
2. $this->assertModelMissing($brouillon)
3. $this->assertSame(['260', '320'], $this->codes($magasin))
4. $this->assertSame(['id' => self::auteur()->id, 'nom' => 'Responsable de test'], $this->dernier($magasin, CodeEvenement::TransactionAbandonnee)->contenuSigne()['operateur'])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_brouillon_deja_supprime_ne_s_inscrit_pas_une_seconde_fois`

- **Ligne** : 584
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `User`, `Produit`, `Client` ; aides : `magasinDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [['produit_id' => $produit->id, 'quantite' => 2]])` ; `app(SupprimerFactureAction::class)` ; `->handle(self::auteur(), $copie)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ JournalEvenementsTest::magasinDe() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $copie->delete(), LogicException::class, Facture::REFUS_INTROUVABLE)
3. $this->assertThrows(fn () => app(SupprimerFactureAction::class)->handle(self::auteur(), $copie), LogicException::class, Facture::REFUS_INTROUVABLE)
4. $this->assertSame(['260', '320'], $this->codes($magasin))
5. $this->assertSame(['origine' => 'brouillon', 'facture_id' => $brouillon->id, 'nombre_lignes' => 1, 'nombre_articles' => 2, 'total_ttc' => 2500], $this->details($magasin, CodeEvenement::TransactionAbandonnee))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_brouillon_modifie_depuis_sa_lecture_s_inscrit_avec_ses_montants_en_base`

- **Ligne** : 603
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `User`, `Produit`, `Client` ; aides : `magasinDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [['produit_id' => $produit->id, 'quantite' => 2]])` ; `app(ModifierFactureAction::class)` ; `->handle(self::auteur(), $brouillon, $brouillon->client, [['produit_id' => $produit->id, 'quantite' => 3]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ JournalEvenementsTest::magasinDe() → TestCase::ouvrirUneSociete()
2. $this->assertSame(['260', '320'], $this->codes($magasin))
3. $this->assertSame(['origine' => 'brouillon', 'facture_id' => $brouillon->id, 'nombre_lignes' => 1, 'nombre_articles' => 3, 'total_ttc' => 3750], $this->details($magasin, CodeEvenement::TransactionAbandonnee))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_brouillon_emis_depuis_sa_lecture_ne_se_supprime_plus`

- **Ligne** : 622
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `User`, `Client`, `Produit` ; aides : `magasinDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [['produit_id' => Produit::factory()->create(['prix_vente_ttc' => 12.5, 'taux_tva' => 20, 'suiv…` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), $brouillon)` ; `app(SupprimerFactureAction::class)` ; `->handle(self::auteur(), $copie)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ JournalEvenementsTest::magasinDe() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(SupprimerFactureAction::class)->handle(self::auteur(), $copie), LogicException::class, Facture::REFUS_SUPPRESSION)
3. $this->assertThrows(fn () => $copie->delete(), DonneeFiscaleInalterableException::class)
4. $this->assertNotContains('320', $this->codes($magasin))
5. $this->assertNotNull(Facture::query()->findOrFail($brouillon->id)->numero)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_cle_de_signature_un_brouillon_ne_se_supprime_pas`

- **Ligne** : 636
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `User`, `Client`, `Produit` ; aides : `magasinDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [['produit_id' => Produit::factory()->create()->id, 'quantite' => 1]])` ; `$this->retirerLaCleDeSignature()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ JournalEvenementsTest::magasinDe() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $brouillon->delete(), ModuleFiscalNonConfigureException::class)
3. $this->assertModelExists($brouillon)
4. $this->assertSame([], $this->codes($magasin))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_brouillon_ne_se_supprime_pas_depuis_un_autre_magasin_actif`

- **Ligne** : 652
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `User`, `Client`, `Produit` ; aides : `magasinDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), Client::factory()->create(), [['produit_id' => Produit::factory()->create()->id, 'quantite' => 1]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ JournalEvenementsTest::magasinDe() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ JournalEvenementsTest::magasinDe() → TestCase::ouvrirUneSociete()
3. $this->assertThrows(fn () => $brouillon->delete(), LogicException::class, 'Le registre fiscal ne se verrouille que pour le magasin actif.')
4. $this->assertSame(1, Facture::withoutGlobalScopes()->whereKey($brouillon->id)->count())
5. $this->assertSame([[], []], [$this->codes($magasin), $this->codes($autreMagasin)])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_retirer_ou_reduire_une_ligne_d_un_brouillon_l_inscrit_au_journal`

- **Ligne** : 669
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `User`, `Client`, `Produit` ; aides : `magasinDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client, [ ['produit_id' => $ecran->id, 'quantite' => 1], ['produit_id' => $cable->id, 'quantite' => 3], ])` ; `app(ModifierFactureAction::class)` ; `->handle(self::auteur(), $brouillon, $client, [['produit_id' => $cable->id, 'quantite' => 1]])` ; `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ JournalEvenementsTest::magasinDe() → TestCase::ouvrirUneSociete()
2. $this->assertSame('5.00', $modifie->total_ttc)
3. $this->assertSame(['260', '323', '323'], $this->codes($magasin))
4. $this->assertSame([['origine' => 'brouillon', 'facture_id' => $brouillon->id, 'produit_id' => $ecran->id, 'service_id' => null, 'description' => 'Écran iPhone 11', 'quantite' => 1, 'prix_unitaire_ttc' => 12000], ['origine' => 'brouillon', 'facture_id' => $brouillon->id, 'produit_id' => $cable->id, 'service_id' => null, 'description' => 'Câble USB-C', 'quantite' => 2, 'prix_unitaire_ttc' => 500],], app(TenantContext::class)->runAs($magasin, fn (): array => EnregistrementFiscal::query() ->where('chaine', ChaineFiscale::Evenement->value) ->where('type', (string) CodeEvenement::LigneRetiree->value) ->orderBy('sequence') ->get() ->map(fn (EnregistrementFiscal $evenement): array => $evenement->contenuSigne()['donnees']['details']) ->all()))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_monter_le_prix_d_un_service_d_un_brouillon_ou_en_ajouter_ne_retire_rien`

- **Ligne** : 700
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `User`, `Client`, `Service` ; aides : `magasinDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client, [ ['service_id' => $reparation->id, 'quantite' => 1, 'prix_unitaire_ttc' => 50, 'taux_tva' => 20], ])` ; `app(ModifierFactureAction::class)` ; `->handle(self::auteur(), $brouillon, $client, [ ['service_id' => $reparation->id, 'quantite' => 2, 'prix_unitaire_ttc' => 60, 'taux_tva' => 20], ])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ JournalEvenementsTest::magasinDe() → TestCase::ouvrirUneSociete()
2. $this->assertSame('120.00', $modifie->total_ttc)
3. $this->assertSame([], $this->codes($magasin))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_baisser_le_prix_d_une_ligne_avant_validation_s_inscrit_au_journal`

- **Ligne** : 723
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `User`, `Client`, `Service` ; aides : `magasinDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client, [ ['service_id' => $reparation->id, 'quantite' => 1, 'prix_unitaire_ttc' => 50, 'taux_tva' => 20], ])` ; `app(ModifierFactureAction::class)` ; `->handle(self::auteur(), $brouillon, $client, [ ['service_id' => $reparation->id, 'quantite' => 2, 'prix_unitaire_ttc' => 40, 'taux_tva' => 20], ])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ JournalEvenementsTest::magasinDe() → TestCase::ouvrirUneSociete()
2. $this->assertSame('80.00', $modifie->total_ttc)
3. $this->assertSame(['260', '323'], $this->codes($magasin))
4. $this->assertSame(['origine' => 'brouillon', 'facture_id' => $brouillon->id, 'produit_id' => null, 'service_id' => $reparation->id, 'description' => 'Remplacement écran', 'quantite' => 1, 'prix_unitaire_ttc' => 5000, 'prix_unitaire_ttc_apres' => 4000], $this->details($magasin, CodeEvenement::LigneRetiree),)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_cle_de_signature_un_brouillon_ne_se_modifie_pas`

- **Ligne** : 744
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `User`, `Client`, `Produit` ; aides : `magasinDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $client, [['produit_id' => $produit->id, 'quantite' => 2]])` ; `$this->retirerLaCleDeSignature()` ; `app(ModifierFactureAction::class)` ; `->handle(self::auteur(), $brouillon, $client, [['produit_id' => $produit->id, 'quantite' => 1]])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ JournalEvenementsTest::magasinDe() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(ModifierFactureAction::class)->handle(self::auteur(), $brouillon, $client, [['produit_id' => $produit->id, 'quantite' => 1]]), ModuleFiscalNonConfigureException::class)
3. $this->assertSame([2, '24.00'], [$brouillon->fresh()->lignes->sole()->quantite, $brouillon->fresh()->total_ttc])
4. $this->assertSame([], $this->codes($magasin))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_evenements_se_signent_et_se_chainent_les_uns_aux_autres`

- **Ligne** : 758
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `User`, `Produit` ; aides : `magasinDe()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($proprietaire)`.
- **Geste** : `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ JournalEvenementsTest::magasinDe() → TestCase::ouvrirUneSociete()
2. ->assertSuccessful()
3. $this->assertSame([1, 2, 3, 4], $evenements->pluck('sequence')->all())
4. $this->assertSame(['260', '80', '130', '270'], $evenements->pluck('type')->all())
5. $this->assertNull($evenements[0]->signature_precedente)
6. $this->assertSame(1, openssl_verify($evenement->contenu, base64_decode(strtr($evenement->signature, '-_', '+/')), $clePublique, OPENSSL_ALGO_SHA256))
7. $this->assertSame($evenements[$rang - 1]->signature, $evenement->signature_precedente)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
