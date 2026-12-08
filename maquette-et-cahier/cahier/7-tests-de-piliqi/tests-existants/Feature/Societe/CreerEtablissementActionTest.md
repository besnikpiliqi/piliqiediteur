# `tests/Feature/Societe/CreerEtablissementActionTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (22)
- **Objet** : Société, établissements, équipe, comptes et journal d'audit.
- **Tests** : 22 ; **assertions** (développées dans les aides) : 131 ; sorts : adapter 21, garder 1

## `test_le_proprietaire_cree_un_magasin_avec_le_siren_de_la_societe`

- **Ligne** : 56
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_proprietaire_cree_un_etablissement_lu_au_repertoire`
- **Données de départ** : aides : `ouvrirUneSociete()`, `creer()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->creer($premier, ['nom' => 'Lyon Part-Dieu', 'nic' => $nic])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([$societe->id, $societe->siren.$nic, 'Lyon Part-Dieu', StatutMagasin::Actif], [(int) $magasin->societe_id, $magasin->siret, $magasin->nom, $magasin->statut],)
3. $this->assertNotNull($magasin->etablissement_verifie_le)
4. $this->assertSame(['1 RUE DE LA REPUBLIQUE', '75001', 'PARIS'], [$magasin->adresse, $magasin->code_postal, $magasin->ville])
5. $this->assertTrue($magasin->peutVendre())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_autorisation_aucun_magasin_ne_se_cree`

- **Ligne** : 80
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_proprietaire_cree_un_etablissement_lu_au_repertoire`
- **Données de départ** : aides : `ouvrirUneSociete()`, `responsable()`, `administrateur()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(CreerEtablissementAction::class)` ; `->handle($auteur, $societe, ['nom' => 'Lyon 2', 'nic' => $this->nic($societe, '0002')])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->assertThrows(fn () => app(CreerEtablissementAction::class)->handle($auteur, $societe, ['nom' => 'Lyon 2', 'nic' => $this->nic($societe, '0002')]), LogicException::class, CreerEtablissementAction::MESSAGE_SANS_AUTORISATION,)
4. $this->assertSame(1, $societe->magasins()->count())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_societe_id_force_dans_la_requete_est_ignore`

- **Ligne** : 105
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_siret_reserve_par_une_autre_societe_refuse_sans_rien_dire`
- **Données de départ** : aides : `ouvrirUneSociete()`, `creer()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->creer($premier, ['nom' => 'Lyon 2', 'nic' => $this->nic($premier->societe, '0002'), 'societe_id' => $autreSociete->id])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->assertSame($premier->societe_id, $magasin->societe_id)
4. $this->assertSame(1, $autreSociete->magasins()->count())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_siret_reserve_ne_sert_jamais_a_un_autre_magasin`

- **Ligne** : 144
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_siret_reserve_par_une_autre_societe_refuse_sans_rien_dire`
- **Données de départ** : préparation : DataProvider ; aides : `ouvrirUneSociete()`, `creer()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->creer($premier, ['nom' => 'Lyon 2', 'nic' => substr($siret, 9)])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $this->creer($premier, ['nom' => 'Lyon 2', 'nic' => substr($siret, 9)]), fn (ValidationException $refus): bool => $refus->errors() === ['nic' => [SiretsDesMagasins::MESSAGE_SIRET_RESERVE]],)
3. $this->assertSame(1, Magasin::query()->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_valeur_prise_pendant_le_controle_sirene_est_refusee_comme_par_la_validation`

- **Ligne** : 175
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_champs_du_repertoire_refuses_de_l_ecran`
- **Données de départ** : préparation : DataProvider ; fabriques : `Magasin (for)` ; aides : `ouvrirUneSociete()`, `creer()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->creer($premier, ['nom' => 'Paris', 'code' => 'PARIS', 'nic' => $nic])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $this->creer($premier, ['nom' => 'Paris', 'code' => 'PARIS', 'nic' => $nic]), fn (ValidationException $refus): bool => $refus->errors() === [$champ => [$champ === 'code' ? CodeMagasinLibre::MESSAGE_DEJA_UTILISE : SiretsDesMagasins::MESSAGE_SIRET_RESERVE]],)
3. $this->assertSame(2, Magasin::query()->where('societe_id', $societe->id)->count())
4. $this->assertSame($entrees, $this->nombreDEntreesAudit($societe))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_etablissement_ferme_ou_inconnu_a_l_insee_est_refuse_sans_rien_creer`

- **Ligne** : 216
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_proprietaire_cree_un_etablissement_lu_au_repertoire`
- **Données de départ** : préparation : DataProvider ; aides : `ouvrirUneSociete()`, `creer()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->creer($premier, ['nom' => 'Lyon 2', 'nic' => $nicRefuse])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $this->creer($premier, ['nom' => 'Lyon 2', 'nic' => $nicRefuse]), fn (ValidationException $refus): bool => $refus->errors() === ['nic' => [$motif]],)
3. $this->assertSame(1, Magasin::query()->count())
4. $this->assertSame(1, Client::query()->withoutGlobalScopes()->count())
5. $this->assertSame($entrees, $this->nombreDEntreesAudit($premier->societe))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_siret_de_la_poste_se_controle_par_la_somme_de_ses_chiffres`

- **Ligne** : 237
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_siret_invalide`
- **Données de départ** : fabriques : `User (for)`, `Societe (state)` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(CreerEtablissementAction::class)` ; `->handle($proprietaire, $societe, ['nom' => 'Bureau de poste', 'nic' => '00002'])` ; `->handle($proprietaire, $societe, ['nom' => 'Bureau de poste', 'nic' => '00001'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertThrows(fn () => app(CreerEtablissementAction::class)->handle($proprietaire, $societe, ['nom' => 'Bureau de poste', 'nic' => '00002']), fn (ValidationException $refus): bool => $refus->errors() === ['nic' => [SiretValide::MESSAGE]],)
2. $this->assertSame('35600000000001', $magasin->siret)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_insee_injoignable_cree_un_etablissement_a_verifier`

- **Ligne** : 257
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_proprietaire_cree_un_etablissement_lu_au_repertoire`
- **Données de départ** : aides : `ouvrirUneSociete()`, `creer()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(RepertoireSirene::class)` ; `$this->creer($premier, ['nom' => 'Lyon 2', 'nic' => $this->nic($premier->societe, '0002')])` ; `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([null, null], [$magasin->etablissement_verifie_le, $magasin->adresse])
3. $this->assertFalse($magasin->peutVendre())
4. $this->assertSame(ResultatVerification::Indisponible, app(TenantContext::class)->runAsSociete($premier->societe, fn (): ResultatVerification => VerificationSociete::query()->where('magasin_id', $magasin->id)->sole()->resultat),)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_code_est_unique_dans_la_societe_mais_libre_dans_une_autre`

- **Ligne** : 278
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_code_deja_pris_dans_la_societe`
- **Données de départ** : aides : `ouvrirUneSociete()`, `creer()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->creer($premier, ['nom' => 'Lyon 2', 'code' => 'lyon1', 'nic' => $this->nic($premier->societe, '0002')])` ; `$this->creer($autreSociete, ['nom' => 'Lyon', 'code' => ' lyon1 ', 'nic' => $this->nic($autreSociete->societe, '0002')])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->assertThrows(fn () => $this->creer($premier, ['nom' => 'Lyon 2', 'code' => 'lyon1', 'nic' => $this->nic($premier->societe, '0002')]), fn (ValidationException $refus): bool => $refus->errors() === ['code' => [CodeMagasinLibre::MESSAGE_DEJA_UTILISE]],)
4. $this->assertSame('LYON1', $chezLAutre->code)
5. $this->assertSame(1, $premier->societe->magasins()->count())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_code_demo_se_choisit_comme_un_autre_et_la_base_refuse_un_magasin_sans_siret`

- **Ligne** : 298
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_siret_reserve_par_une_autre_societe_refuse_sans_rien_dire`
- **Données de départ** : aides : `ouvrirUneSociete()`, `creer()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->creer($premier, ['nom' => 'Lyon démo', 'code' => 'demo', 'nic' => $this->nic($premier->societe, '0002')])` ; `DB::table('magasins')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame('DEMO', $demo->code)
3. $this->assertThrows($this->dansUnPointDeSauvegarde(fn (): bool => DB::table('magasins')->insert($sansSiret)), QueryException::class, 'null value in column "siret"')
4. $this->assertSame(2, $premier->societe->magasins()->count())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_magasin_sans_code_choisi_recoit_le_code_propose_par_son_nom`

- **Ligne** : 327
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_proprietaire_cree_un_etablissement_lu_au_repertoire`
- **Données de départ** : préparation : DataProvider ; aides : `ouvrirUneSociete()`, `creer()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->creer($premier, ['nom' => $nom, 'nic' => $this->nic($premier->societe, '0002')])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame($codeAttendu, $magasin->fresh()->code)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_code_propose_deja_pris_recoit_le_premier_suffixe_libre`

- **Ligne** : 340
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_code_deja_pris_dans_la_societe`
- **Données de départ** : aides : `ouvrirUneSociete()`, `creer()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->creer($premier, ['nom' => 'Piliqi Store', 'nic' => $this->nic($premier->societe, '0002')])` ; `$this->creer($premier, ['nom' => 'Piliqi Store', 'nic' => $this->nic($premier->societe, '0003')])`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(['PILIQI', 'PILIQI2', 'PILIQI3'], [$premier->code, $second->code, $troisieme->code])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_client_comptoir_est_cree_avec_le_magasin`

- **Ligne** : 354
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_proprietaire_cree_un_etablissement_lu_au_repertoire`
- **Données de départ** : aides : `ouvrirUneSociete()`, `creer()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->creer($premier, ['nom' => 'Lyon 2', 'nic' => $this->nic($premier->societe, '0002')])` ; `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([Client::NOM_COMPTOIR, TypeClient::Particulier, true], [$comptoir->nom, $comptoir->type_client, $comptoir->est_comptoir])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_creation_s_inscrit_au_journal_d_audit`

- **Ligne** : 364
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_proprietaire_coche_je_vends_moi_meme_ici_a_la_creation`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `creer()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($this->proprietaireDe($premier))`.
- **Geste** : `$this->creer($premier, ['nom' => 'Lyon 2', 'code' => 'LYON2', 'nic' => $nic])` ; `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([CategorieAudit::Operations, 'membre', $this->proprietaireDe($premier)->id, 'magasin', $magasin->id, null], [$entree->categorie, $entree->origine, (int) $entree->auteur_id, $entree->cible_type, (int) $entree->cible_id, $entree->anciennes_valeurs],)
3. $this->assertSame(['adresse' => '1 RUE DE LA REPUBLIQUE', 'code_magasin' => 'LYON2', 'code_postal' => '75001', 'complement_adresse' => null, 'etablissement_verifie' => true, 'nom' => 'Lyon 2', 'pays' => 'FR', 'siret' => $premier->societe->siren.$nic, 'territoire' => 'metropole', 'ville' => 'PARIS',], $entree->nouvelles_valeurs)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_nouveau_magasin_journalise_les_droits_implicites`

- **Ligne** : 397
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_proprietaire_cree_un_etablissement_lu_au_repertoire`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `creer()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->creer($premier, ['nom' => 'Lyon 2', 'nic' => $this->nic($premier->societe, '0002')])` ; `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(['id' => $proprietaire->id, 'nom' => $proprietaire->name], $droits['details']['membre'])
3. $this->assertNull($droits['details']['avant'])
4. $this->assertSame(['role_societe' => 'proprietaire', 'role_magasin' => null, 'statut' => 'actif', 'permissions' => PermissionRegistry::duProprietaire(TypeDActivite::Commerce)], $droits['details']['apres'])
5. $this->assertSame($magasin->siret, SiretMagasin::query()->where('magasin_id', $magasin->id)->sole()->siret)
6. $this->assertSame(1, PeriodeActivite::query()->where('magasin_id', $magasin->id)->whereNull('fin')->count())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_dans_une_societe_a_verifier_rien_ne_se_reserve_ni_ne_s_ouvre`

- **Ligne** : 416
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_siret_reserve_par_une_autre_societe_refuse_sans_rien_dire`
- **Données de départ** : aides : `ouvrirUneSociete()`, `creer()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->creer($premier, ['nom' => 'Lyon 2', 'nic' => $this->nic($premier->societe, '0002')])` ; `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([0, 0], [SiretMagasin::query()->count(), PeriodeActivite::query()->where('magasin_id', $magasin->id)->count()])
3. $this->assertSame(0, app(TenantContext::class)->runAs($magasin, fn (): int => EnregistrementFiscal::query()->count()))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_societe_suspendue_ne_cree_plus_de_magasin`

- **Ligne** : 439
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_proprietaire_cree_un_etablissement_lu_au_repertoire`
- **Données de départ** : préparation : DataProvider ; aides : `ouvrirUneSociete()`, `creer()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->creer($premier, ['nom' => 'Lyon 2', 'nic' => $this->nic($premier->societe, '0002')])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $this->creer($premier, ['nom' => 'Lyon 2', 'nic' => $this->nic($premier->societe, '0002')]), LogicException::class, CreerEtablissementAction::MESSAGE_SANS_AUTORISATION,)
3. $this->assertSame(1, Magasin::query()->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_hors_des_territoires_geres_le_magasin_est_refuse`

- **Ligne** : 458
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_territoire_hors_de_piliqi`
- **Données de départ** : aides : `ouvrirUneSociete()`, `creer()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(RepertoireSirene::class)` ; `$this->creer($premier, ['nom' => 'Cayenne', 'nic' => $nic])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $this->creer($premier, ['nom' => 'Cayenne', 'nic' => $nic]), fn (ValidationException $refus): bool => $refus->errors() === ['nic' => [ControleSirene::MOTIF_TERRITOIRE_NON_GERE]],)
3. $this->assertSame(1, Magasin::query()->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_magasin_ne_se_supprime_jamais_et_la_base_refuse_de_l_effacer`

- **Ligne** : 478
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_siret_reserve_par_une_autre_societe_refuse_sans_rien_dire`
- **Données de départ** : aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('magasins')` ; `DB::table('societes')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $magasin->delete(), LogicException::class, 'Un magasin ne se supprime jamais')
3. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('magasins')->where('id', $magasin->id)->delete()), QueryException::class, 'magasins : suppression définitive refusée')
4. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('societes')->where('id', $magasin->societe_id)->delete()), QueryException::class, 'societes : suppression définitive refusée')
5. $this->assertModelExists($magasin)
6. $this->assertModelExists($magasin->societe)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_chaque_magasin_actif_d_une_societe_validee_a_son_siret_actuel_au_registre_et_un_seul`

- **Ligne** : 497
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_premier_etablissement_principal_et_periode_si_la_societe_est_validee`
- **Données de départ** : fabriques : `Magasin`, `Magasin (for)` ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->assertCount(4, $magasinsValides)
4. $this->assertSame([$magasin->siret], $actuels->pluck('siret')->all())
5. $this->assertSame($magasin->societe_id, $actuels->sole()->societe_id)
6. $this->assertSame(0, SiretMagasin::query()->where('societe_id', $aVerifier->societe_id)->count())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_ligne_du_registre_des_siret_ne_se_modifie_ni_ne_s_efface`

- **Ligne** : 524
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_siret_inconnu_au_repertoire`
- **Données de départ** : fabriques : `Magasin` ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('sirets_magasins')` ; `app(SiretsDesMagasins::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $ligne->forceFill(['siret' => $autre->siret])->save(), LogicException::class, 'Une ligne du registre des SIRET ne se corrige jamais')
3. $this->assertThrows(fn () => $ligne->fresh()->delete(), LogicException::class, 'Une ligne du registre des SIRET ne s\'efface jamais.')
4. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('sirets_magasins')->where('id', $ligne->id)->delete()), QueryException::class)
5. $this->assertThrows(fn () => app(SiretsDesMagasins::class)->reserver($autre->forceFill(['siret' => $magasin->siret])), LogicException::class, SiretsDesMagasins::MESSAGE_SIRET_RESERVE,)
6. $this->assertThrows(fn () => $ligne->fresh()->forceFill(['retire_le' => now()->addHours(24)])->save(), LogicException::class, 'Une ligne du registre des SIRET ne se corrige jamais')
7. $this->assertSame($magasin->siret, $ligne->fresh()->siret)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_magasin_cree_avec_la_societe_chargee_avant_sa_validation_se_met_en_activite`

- **Ligne** : 551
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_proprietaire_cree_un_etablissement_lu_au_repertoire`
- **Données de départ** : aides : `inscrireUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->saisirLeCodeDuCourrier($societe)` ; `app(TenantContext::class)` ; `app(CreerEtablissementAction::class)` ; `->handle($chargeeAvant->proprietaire, $chargeeAvant, ['nom' => 'Nouveau magasin', 'nic' => MagasinFactory::nicLibre($chargeeAvant)])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
2. $this->assertTrue($societe->fresh()->estValidee())
3. $this->assertSame([1, 1], [SiretMagasin::query()->where('magasin_id', $nouveau->id)->whereNull('libere_le')->count(), PeriodeActivite::query()->where('magasin_id', $nouveau->id)->whereNull('fin')->count()],)
4. $this->assertTrue($nouveau->fresh()->peutVendre())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
