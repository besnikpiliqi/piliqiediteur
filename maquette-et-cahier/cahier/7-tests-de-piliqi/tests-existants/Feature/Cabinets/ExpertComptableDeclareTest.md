# `tests/Feature/Cabinets/ExpertComptableDeclareTest.php`

- **Sort du fichier** : adapter
- **Module** : 14 (44)
- **Objet** : Expert-comptable déclaré de la société et ses lectures.
- **Tests** : 44 ; **assertions** (développées dans les aides) : 367 ; sorts : adapter 44

## `test_seul_le_proprietaire_declare_son_expert_comptable_en_redonnant_son_mot_de_passe`

- **Ligne** : 76
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `administrateur()`, `responsable()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `$this->declarer($compte->fresh(), $societe, motDePasse: self::MOT_DE_PASSE_CHOISI)` ; `$this->declarer($this->proprietaireDe($magasin), $societe, motDePasse: 'faux')` ; `$this->declarer($this->proprietaireDe($magasin), $societe)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $this->declarer($compte->fresh(), $societe, motDePasse: self::MOT_DE_PASSE_CHOISI), AuthorizationException::class, DeclarerSonExpertComptableAction::MESSAGE_PROPRIETAIRE_SEUL)
3. $this->assertThrows(fn () => $this->declarer($this->proprietaireDe($magasin), $societe, motDePasse: 'faux'), LogicException::class, MotDePasseRedemande::MESSAGE)
4. $this->assertSame(0, LienCabinet::query()->withoutGlobalScopes()->count())
5. $this->assertSame(RoleSociete::ExpertComptable, $compte->role_societe)
6. $this->assertSame($societe->id, $compte->societe_id)
7. $this->assertSame([EtatDuLien::Declare, OrigineDuLien::DeclarationDuClient, null, FauxRepertoireSirene::SIREN_CABINET], [$declaration->etat, $declaration->origine, $declaration->cabinet_id, $declaration->siren_cabinet])
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_siren_declare_doit_exister_etre_actif_et_avoir_le_code_69_20z`

- **Ligne** : 99
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->declarer($proprietaire, $magasin->societe, siren: $siren)` ; `$this->declarer($proprietaire, $magasin->societe)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail("Refus attendu : {$message}") ⟵ ExpertComptableDeclareTest::assertRefusSurLeSiren()
3. $this->assertSame([$message], $refus->errors()['siren'] ?? []) ⟵ ExpertComptableDeclareTest::assertRefusSurLeSiren()
4. $this->assertRefusSurLeSiren(fn () => $this->declarer($proprietaire, $magasin->societe, siren: $siren), $message)
5. $this->assertSame(0, LienCabinet::query()->withoutGlobalScopes()->count())
6. $this->assertSame(RoleSociete::ExpertComptable, $this->declarer($proprietaire, $magasin->societe)->role_societe)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_code_d_activite_absent_ou_d_une_autre_nomenclature_est_refuse_comme_un_autre_code`

- **Ligne** : 118
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(RepertoireSirene::class)` ; `$this->declarer($proprietaire, $magasin->societe, siren: '000000919')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail("Refus attendu : {$message}") ⟵ ExpertComptableDeclareTest::assertRefusSurLeSiren()
3. $this->assertSame([$message], $refus->errors()['siren'] ?? []) ⟵ ExpertComptableDeclareTest::assertRefusSurLeSiren()
4. $this->assertRefusSurLeSiren(fn () => $this->declarer($proprietaire, $magasin->societe, siren: '000000919'), DeclarerSonExpertComptableAction::MESSAGE_PAS_UN_CABINET_COMPTABLE)
5. $this->fail("Refus attendu : {$message}") ⟵ ExpertComptableDeclareTest::assertRefusSurLeSiren()
6. $this->assertSame([$message], $refus->errors()['siren'] ?? []) ⟵ ExpertComptableDeclareTest::assertRefusSurLeSiren()
7. $this->assertRefusSurLeSiren(fn () => $this->declarer($proprietaire, $magasin->societe, siren: '000000919'), DeclarerSonExpertComptableAction::MESSAGE_PAS_UN_CABINET_COMPTABLE)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_repertoire_injoignable_ne_cree_rien_et_fait_reessayer`

- **Ligne** : 130
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->declarer($this->proprietaireDe($magasin), $magasin->societe, siren: FauxRepertoireSirene::SIREN_INJOIGNABLE)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail("Refus attendu : {$message}") ⟵ ExpertComptableDeclareTest::assertRefusSurLeSiren()
3. $this->assertSame([$message], $refus->errors()['siren'] ?? []) ⟵ ExpertComptableDeclareTest::assertRefusSurLeSiren()
4. $this->assertRefusSurLeSiren(fn () => $this->declarer($this->proprietaireDe($magasin), $magasin->societe, siren: FauxRepertoireSirene::SIREN_INJOIGNABLE), DeclarerSonExpertComptableAction::MESSAGE_REPERTOIRE_INJOIGNABLE)
5. $this->assertSame(0, LienCabinet::query()->withoutGlobalScopes()->count())
6. $this->assertSame(0, User::query()->where('role_societe', RoleSociete::ExpertComptable->value)->count())
7. Mail::assertNothingSent()
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_controles_sirene_des_declarations_sont_limites_a_dix_par_heure_et_par_societe`

- **Ligne** : 140
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(RepertoireSirene::class)` ; `$this->declarer($proprietaire, $magasin->societe, siren: '000000026')` ; `$this->declarer($proprietaire, $magasin->societe)` ; `$this->declarer($this->proprietaireDe($autre), $autre->societe)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail("Refus attendu : {$message}") ⟵ ExpertComptableDeclareTest::assertRefusSurLeSiren()
3. $this->assertSame([$message], $refus->errors()['siren'] ?? []) ⟵ ExpertComptableDeclareTest::assertRefusSurLeSiren()
4. $this->assertRefusSurLeSiren(fn () => $this->declarer($proprietaire, $magasin->societe, siren: '000000026'), DeclarerSonExpertComptableAction::MESSAGE_PAS_UN_CABINET_COMPTABLE)
5. $this->fail("Refus attendu : {$message}") ⟵ ExpertComptableDeclareTest::assertRefusSurLeSiren()
6. $this->assertSame([$message], $refus->errors()['siren'] ?? []) ⟵ ExpertComptableDeclareTest::assertRefusSurLeSiren()
7. $this->assertRefusSurLeSiren(fn () => $this->declarer($proprietaire, $magasin->societe), DeclarerSonExpertComptableAction::MESSAGE_TROP_DE_CONTROLES)
8. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
9. $this->assertSame(RoleSociete::ExpertComptable, $this->declarer($this->proprietaireDe($autre), $autre->societe)->role_societe)
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_societe_ne_se_declare_pas_elle_meme_comme_expert_comptable`

- **Ligne** : 157
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->declarer($this->proprietaireDe($magasin), $magasin->societe, siren: (string) $magasin->societe->siren)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail("Refus attendu : {$message}") ⟵ ExpertComptableDeclareTest::assertRefusSurLeSiren()
3. $this->assertSame([$message], $refus->errors()['siren'] ?? []) ⟵ ExpertComptableDeclareTest::assertRefusSurLeSiren()
4. $this->assertRefusSurLeSiren(fn () => $this->declarer($this->proprietaireDe($magasin), $magasin->societe, siren: (string) $magasin->societe->siren), DeclarerSonExpertComptableAction::MESSAGE_SON_PROPRE_SIREN)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_denomination_du_cabinet_est_lue_au_repertoire_et_jamais_saisie`

- **Ligne** : 164
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(RepertoireSirene::class)` ; `$this->declarer($this->proprietaireDe($magasin), $magasin->societe, donnees: ['denomination_cabinet' => 'FAUX NOM'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame('CABINET PETIT ET ASSOCIES', $declaration->denomination_cabinet)
3. $this->assertSame('Marc Petit (expert-comptable déclaré par la société, cabinet CABINET PETIT ET ASSOCIES)', $compte->fresh()->nomPourLHistorique())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_en_diffusion_partielle_l_ecran_et_le_nom_fige_portent_le_siren_du_cabinet`

- **Ligne** : 176
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(RepertoireSirene::class)` ; `$this->declarer($this->proprietaireDe($magasin), $magasin->societe, siren: FauxRepertoireSirene::SIREN_DIFFUSION_PARTIELLE)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertNull(LienCabinet::query()->withoutGlobalScopes()->firstOrFail()->denomination_cabinet)
3. $this->assertSame('Marc Petit (expert-comptable déclaré par la société, cabinet SIREN '.FauxRepertoireSirene::SIREN_DIFFUSION_PARTIELLE.')', User::nomFigeDe($compte->id))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_siren_d_un_cabinet_deja_verifie_ne_se_declare_pas_et_mene_a_la_designation`

- **Ligne** : 187
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->declarer($this->proprietaireDe($magasin), $magasin->societe)` ; `app(DesignerUnCabinetAction::class)` ; `->handle($this->proprietaireDe($magasin), $magasin->societe, $cabinet)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->fail("Refus attendu : {$message}") ⟵ ExpertComptableDeclareTest::assertRefusSurLeSiren()
5. $this->assertSame([$message], $refus->errors()['siren'] ?? []) ⟵ ExpertComptableDeclareTest::assertRefusSurLeSiren()
6. $this->assertRefusSurLeSiren(fn () => $this->declarer($this->proprietaireDe($magasin), $magasin->societe), DeclarerSonExpertComptableAction::MESSAGE_CABINET_SUR_PILIQI)
7. $this->assertSame(0, LienCabinet::query()->withoutGlobalScopes()->where('societe_id', $magasin->societe_id)->count())
8. $this->assertSame(EtatDuLien::DemandeParLeClient, $demande->etat)
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_cabinet_inscrit_mais_pas_encore_verifie_se_declare_comme_un_siren_inconnu_de_piliqi`

- **Ligne** : 199
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `inscrireUneSociete()`, `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->declarer($this->proprietaireDe($magasin), $magasin->societe)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(RoleSociete::ExpertComptable, $compte->role_societe)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_declaration_cree_un_compte_de_la_societe_dont_le_mot_de_passe_n_est_jamais_l_identifiant`

- **Ligne** : 209
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->declarer($this->proprietaireDe($magasin), $magasin->societe)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($compte->mot_de_passe_est_l_identifiant)
3. $this->assertFalse(Hash::check((string) $compte->identifiantDeConnexion(), $compte->password))
4. $this->assertNull($compte->magasinDeSonIdentifiant())
5. $this->assertSame(0, $compte->affectations()->count())
6. $this->assertSame([], $compte->autorisationsDeSociete())
7. $this->assertTrue(CompteExpertComptable::query()->withoutGlobalScopes()->where('user_id', $compte->id)->firstOrFail()->lienValable())
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_adresse_saisie_par_le_proprietaire_est_le_contact_du_compte_et_jamais_une_adresse_de_connexion`

- **Ligne** : 223
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->declarer($this->proprietaireDe($magasin), $magasin->societe, email: ' Marc.Petit@Petit-Associes.test ')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame('marc.petit@petit-associes.test', $compte->email)
3. $this->assertNull($compte->email_verified_at)
4. $this->assertFalse($compte->aUneAdresseDeConnexion())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_adresse_se_saisit_deux_fois_et_deux_adresses_differentes_sont_refusees`

- **Ligne** : 234
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->declarer($this->proprietaireDe($magasin), $magasin->societe, donnees: ['email_confirmation' => 'marc.petit@petit-associes.tes'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $this->declarer($this->proprietaireDe($magasin), $magasin->societe, donnees: ['email_confirmation' => 'marc.petit@petit-associes.tes']), ValidationException::class)
3. $this->assertSame(0, LienCabinet::query()->withoutGlobalScopes()->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_ni_l_adresse_ni_l_identifiant_n_entrent_au_journal_d_audit`

- **Ligne** : 242
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->declarer($this->proprietaireDe($magasin), $magasin->societe)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertCount(1, $entrees)
3. $this->assertStringNotContainsString('petit-associes.test', $texte)
4. $this->assertStringNotContainsString((string) $compte->identifiantDeConnexion(), $texte)
5. $this->assertEquals(['siren' => FauxRepertoireSirene::SIREN_CABINET, 'raison_sociale' => LienCabinet::query()->withoutGlobalScopes()->firstOrFail()->denomination_cabinet], $entrees[0]->nouvelles_valeurs['cabinet'])
6. $this->assertArrayHasKey((string) $compte->id, $entrees[0]->nouvelles_valeurs['droits'])
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_plusieurs_personnes_du_cabinet_declare_ont_chacune_leur_compte_et_leur_identifiant_avec_les_memes_autorisations`

- **Ligne** : 257
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `ajouterUnExpertComptable()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->declarerSonExpertComptable($magasin, autorisations: [PermissionRegistry::FACTURE_VIEW, 'client.view'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertNotSame($marc->identifiantDeConnexion(), $sophie->identifiantDeConnexion())
3. $this->assertSame([RoleSociete::ExpertComptable, RoleSociete::ExpertComptable], [$marc->role_societe, $sophie->role_societe])
4. $this->assertSame($marc->fresh()->autorisationsDans($magasin), $sophie->fresh()->autorisationsDans($magasin))
5. $this->assertSame(['client.view', PermissionRegistry::FACTURE_VIEW, PermissionRegistry::FACTURE_VIEW_TOUTES], $sophie->fresh()->autorisationsDans($magasin))
6. $this->assertSame(1, LienCabinet::query()->withoutGlobalScopes()->where('societe_id', $magasin->societe_id)->count())
7. $this->assertSame(2, CompteExpertComptable::query()->withoutGlobalScopes()->count())
8. $this->assertCount(1, $this->entreesDAudit($magasin->societe, ActionAuditee::ExpertComptableCree))
9. Mail::assertSent(LienDuMotDePasseDeLExpertComptableMail::class, 2)
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_ajouter_une_personne_exige_le_mot_de_passe_du_proprietaire_et_une_declaration_en_attente`

- **Ligne** : 273
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `responsable()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->declarerSonExpertComptable($magasin)` ; `app(AjouterUnExpertComptableAction::class)` ; `->handle($this->proprietaireDe($magasin), $declaration, $personne, 'faux')` ; `->handle($responsable, $declaration, $personne, self::MOT_DE_PASSE_CHOISI)` ; `app(TenantContext::class)` ; `app(MettreFinAuLienAction::class)` ; `->handle($this->proprietaireDe($magasin), $declaration)` ; `->handle($this->proprietaireDe($magasin), $declaration->fresh(), $personne, 'password')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(AjouterUnExpertComptableAction::class)->handle($this->proprietaireDe($magasin), $declaration, $personne, 'faux'), LogicException::class, MotDePasseRedemande::MESSAGE)
3. $this->assertThrows(fn () => app(AjouterUnExpertComptableAction::class)->handle($responsable, $declaration, $personne, self::MOT_DE_PASSE_CHOISI), AuthorizationException::class, DeclarerSonExpertComptableAction::MESSAGE_PROPRIETAIRE_SEUL)
4. $this->assertThrows(fn () => app(AjouterUnExpertComptableAction::class)->handle($this->proprietaireDe($magasin), $declaration->fresh(), $personne, 'password'), LogicException::class, AjouterUnExpertComptableAction::MESSAGE_PLUS_DECLARE)
5. $this->assertSame(1, User::query()->where('role_societe', RoleSociete::ExpertComptable->value)->count())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_ajouter_une_personne_est_refuse_quand_le_cabinet_du_siren_declare_est_verifie`

- **Ligne** : 291
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `ouvrirUnCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->declarerSonExpertComptable($magasin)` ; `app(ChangerStatutCompteAction::class)` ; `app(TenantContext::class)` ; `app(AjouterUnExpertComptableAction::class)` ; `->handle($this->proprietaireDe($magasin), $declaration->fresh(), ['name' => 'Sophie Lenoir', 'email' => 'sophie.lenoir@petit-associes.test', 'email_c…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertThrows(fn () => app(AjouterUnExpertComptableAction::class)->handle($this->proprietaireDe($magasin), $declaration->fresh(), ['name' => 'Sophie Lenoir', 'email' => 'sophie.lenoir@petit-associes.test', 'email_confirmation' => 'sophie.lenoir@petit-associes.test'], 'password'), LogicException::class, AjouterUnExpertComptableAction::MESSAGE_CABINET_SUR_PILIQI)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_declarer_de_nouveau_le_meme_siren_ou_le_cabinet_lie_est_refuse`

- **Ligne** : 303
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `ouvrirUnCabinet()`, `lierLeCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->declarer($this->proprietaireDe($magasin), $magasin->societe)` ; `$this->declarer($this->proprietaireDe($magasin), $magasin->societe, nom: 'Sophie Lenoir', email: 'sophie.lenoir@petit-associes.test', remplacer: true)` ; `$this->lierLeCabinet($cabinet, $autre)` ; `$this->declarer($this->proprietaireDe($autre), $autre->societe, siren: '000000935', remplacer: true)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->fail("Refus attendu : {$message}") ⟵ ExpertComptableDeclareTest::assertRefusSurLeSiren()
3. $this->assertSame([$message], $refus->errors()['siren'] ?? []) ⟵ ExpertComptableDeclareTest::assertRefusSurLeSiren()
4. $this->assertRefusSurLeSiren(fn () => $this->declarer($this->proprietaireDe($magasin), $magasin->societe, nom: 'Sophie Lenoir', email: 'sophie.lenoir@petit-associes.test', remplacer: true), DeclarerSonExpertComptableAction::MESSAGE_DEJA_DECLARE)
5. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
6. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
7. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
8. $this->fail("Refus attendu : {$message}") ⟵ ExpertComptableDeclareTest::assertRefusSurLeSiren()
9. $this->assertSame([$message], $refus->errors()['siren'] ?? []) ⟵ ExpertComptableDeclareTest::assertRefusSurLeSiren()
10. $this->assertRefusSurLeSiren(fn () => $this->declarer($this->proprietaireDe($autre), $autre->societe, siren: '000000935', remplacer: true), DeclarerSonExpertComptableAction::MESSAGE_DEJA_LIE)
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_creation_repetee_avec_le_meme_jeton_ne_cree_ni_un_second_compte_ni_un_second_lien`

- **Ligne** : 316
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->declarer($this->proprietaireDe($magasin), $magasin->societe, jeton: $jeton)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertTrue($premier->is($second))
3. $this->assertSame(1, User::query()->where('role_societe', RoleSociete::ExpertComptable->value)->count())
4. Mail::assertSent(LienDuMotDePasseDeLExpertComptableMail::class, 1)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_meme_jeton_avec_une_autre_adresse_est_refuse`

- **Ligne** : 329
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->declarer($this->proprietaireDe($magasin), $magasin->societe, jeton: $jeton)` ; `$this->declarer($this->proprietaireDe($magasin), $magasin->societe, email: 'autre@petit-associes.test', jeton: $jeton)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $this->declarer($this->proprietaireDe($magasin), $magasin->societe, email: 'autre@petit-associes.test', jeton: $jeton), LogicException::class)
3. $this->assertSame(1, User::query()->where('role_societe', RoleSociete::ExpertComptable->value)->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_declarer_alors_qu_un_cabinet_est_lie_le_remplace_apres_confirmation`

- **Ligne** : 339
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `lierLeCabinet()`, `proprietaireDe()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->lierLeCabinet($cabinet, $magasin)` ; `$this->declarer($this->proprietaireDe($magasin), $magasin->societe)` ; `$this->declarer($this->proprietaireDe($magasin), $magasin->societe, remplacer: true)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (12) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->assertThrows(fn () => $this->declarer($this->proprietaireDe($magasin), $magasin->societe), ValidationException::class, 'Cochez la case pour le remplacer.')
5. $this->assertSame(EtatDuLien::Actif, $lien->fresh()->etat)
6. $this->assertSame([EtatDuLien::Termine, MotifDeFinDuLien::Remplace], [$lien->etat, $lien->motif_fin])
7. $this->assertSame(1, LienCabinet::query()->withoutGlobalScopes()->where('societe_id', $magasin->societe_id)->where('etat', EtatDuLien::Declare->value)->count())
8. $this->assertFalse($this->proprietaireDuCabinet($cabinet)->fresh()->peutOuvrir($magasin))
9. $this->assertCount(1, $this->entreesDAudit($cabinet, ActionAuditee::LienTermine))
10. $this->assertCount(0, $this->entreesDAudit($cabinet, ActionAuditee::ExpertComptableDeclare))
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_lier_un_autre_cabinet_met_fin_a_la_declaration_et_retire_ses_comptes`

- **Ligne** : 358
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `lierLeCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->declarerSonExpertComptable($magasin)` ; `$this->lierLeCabinet($cabinet, $magasin)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (11) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->assertSame([EtatDuLien::Termine, MotifDeFinDuLien::Remplace, null], [$declaration->etat, $declaration->motif_fin, $declaration->cabinet_id])
5. $this->assertSame(EtatDuLien::Actif, $lien->etat)
6. $this->assertSame([StatutCompte::Retire, null], [$marc->statut, $marc->statut_change_par])
7. $this->assertFalse($marc->peutOuvrir($magasin))
8. $this->assertSame(FauxRepertoireSirene::SIREN_CABINET, $entree->nouvelles_valeurs['cabinet']['siren'])
9. $this->assertCount(0, $this->entreesDAudit($cabinet, ActionAuditee::LienTermine))
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_declarer_retire_la_demande_de_lien_envoyee_a_un_autre_cabinet_et_le_previent`

- **Ligne** : 377
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()`, `proprietaireDe()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(DesignerUnCabinetAction::class)` ; `->handle($this->proprietaireDe($magasin), $magasin->societe, $cabinet)` ; `app(TenantContext::class)` ; `$this->declarer($this->proprietaireDe($magasin), $magasin->societe)` ; `$this->declarer($this->proprietaireDe($magasin), $magasin->societe, remplacer: true)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (11) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->assertThrows(fn () => $this->declarer($this->proprietaireDe($magasin), $magasin->societe), ValidationException::class, 'Cochez la case pour retirer votre demande à '.$cabinet->raison_sociale.'.')
5. $this->assertSame(EtatDuLien::DemandeParLeClient, LienCabinet::query()->withoutGlobalScopes()->findOrFail($demande->id)->etat)
6. $this->assertSame(0, User::query()->where('role_societe', 'expert_comptable')->count())
7. $this->assertSame(EtatDuLien::Retire, LienCabinet::query()->withoutGlobalScopes()->findOrFail($demande->id)->etat)
8. $this->assertCount(1, $this->entreesDAudit($cabinet, ActionAuditee::DemandeDeLienRetiree))
9. $this->assertSame(1, $this->proprietaireDuCabinet($cabinet)->notifications()->where('data->title', 'Demande de lien retirée')->count())
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_declarer_un_autre_siren_remplace_la_declaration_et_retire_ses_comptes_apres_confirmation`

- **Ligne** : 395
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->declarer($this->proprietaireDe($magasin), $magasin->societe)` ; `app(RepertoireSirene::class)` ; `$this->declarer($this->proprietaireDe($magasin), $magasin->societe, siren: '000000927', nom: 'Luc Moreau', email: 'luc.moreau@audit-conseil.test')` ; `$this->declarer($this->proprietaireDe($magasin), $magasin->societe, siren: '000000927', nom: 'Luc Moreau', email: 'luc.moreau@audit-conseil.test', re…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $this->declarer($this->proprietaireDe($magasin), $magasin->societe, siren: '000000927', nom: 'Luc Moreau', email: 'luc.moreau@audit-conseil.test'), ValidationException::class, 'Cochez la case pour le remplacer.')
3. $this->assertSame(StatutCompte::Retire, $marc->fresh()->statut)
4. $this->assertSame(StatutCompte::Actif, $luc->fresh()->statut)
5. $this->assertNull(CompteExpertComptable::query()->withoutGlobalScopes()->where('user_id', $marc->id)->firstOrFail()->jeton_expire_le)
6. $this->assertSame(['000000927'], LienCabinet::query()->withoutGlobalScopes()->where('etat', EtatDuLien::Declare->value)->pluck('siren_cabinet')->all())
7. Mail::assertSent(LienDuMotDePasseDeLExpertComptableMail::class, 2)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_consultations_sont_precochees_et_le_proprietaire_en_decoche_et_ajoute_les_achats_et_le_stock`

- **Ligne** : 419
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(RepertoireSirene::class)` ; `Livewire::test(CabinetComptable::class)` ; `->mountAction('declarer')` ; `app(TenantContext::class)` ; `$this->declarer($this->proprietaireDe($magasin), $magasin->societe, autorisations: $voulues)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertActionDataSet(['consultations' => $consultations, 'achats' => [], 'telechargements' => []])
3. $this->assertSame($attendues, $marc->fresh()->autorisationsDans($magasin))
4. $this->assertNotContains(PermissionRegistry::DEVIS_VIEW, $marc->fresh()->autorisationsDans($magasin))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_societe_de_services_ne_propose_ni_n_accorde_aucune_autorisation_des_articles_a_son_expert_comptable`

- **Ligne** : 439
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->declarer($proprietaire, $magasin->societe, autorisations: [$autorisation])` ; `$this->declarer($proprietaire, $magasin->societe)` ; `app(TenantContext::class)` ; `app(ReglerLesAutorisationsDuCabinetAction::class)` ; `->handle($proprietaire, $declaration, [$autorisation])` ; `DB::table('autorisations_cabinet')` ; `Livewire::test(CabinetComptable::class)` ; `->mountAction('declarer')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertNotEmpty($articles)
3. $this->assertThrows(fn () => $this->declarer($proprietaire, $magasin->societe, autorisations: [$autorisation]), ValidationException::class)
4. $this->assertSame(0, LienCabinet::query()->withoutGlobalScopes()->count())
5. $this->assertSame([], array_values(array_intersect($marc->fresh()->autorisationsDans($magasin), PermissionRegistry::articles())))
6. $this->assertThrows(fn () => app(ReglerLesAutorisationsDuCabinetAction::class)->handle($proprietaire, $declaration, [$autorisation]), InvalidArgumentException::class)
7. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('autorisations_cabinet')->insert(['societe_id' => $magasin->societe_id, 'lien_id' => $declaration->id, 'autorisation' => $autorisation])), QueryException::class, GardesDesCabinets::AUTORISATIONS)
8. ->assertFormFieldIsHidden('achats')
9. ->assertDontSeeText('Achats et stock')
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_aucune_autorisation_de_vente_de_compte_de_reglage_ni_de_caisse_ne_s_accorde_a_l_expert_comptable`

- **Ligne** : 464
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->declarer($proprietaire, $magasin->societe, autorisations: [$autorisation])` ; `$this->declarer($proprietaire, $magasin->societe)` ; `app(TenantContext::class)` ; `app(ReglerLesAutorisationsDuCabinetAction::class)` ; `->handle($proprietaire, $declaration, [$autorisation])` ; `DB::table('autorisations_cabinet')` ; `Livewire::test(CabinetComptable::class)` ; `->mountAction('declarer')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertNotEmpty($interdites)
3. $this->assertThrows(fn () => $this->declarer($proprietaire, $magasin->societe, autorisations: [$autorisation]), ValidationException::class)
4. $this->assertSame(0, LienCabinet::query()->withoutGlobalScopes()->count())
5. $this->assertThrows(fn () => app(ReglerLesAutorisationsDuCabinetAction::class)->handle($proprietaire, $declaration, [$autorisation]), InvalidArgumentException::class)
6. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('autorisations_cabinet')->insert(['societe_id' => $magasin->societe_id, 'lien_id' => $declaration->id, 'autorisation' => $autorisation])), QueryException::class, GardesDesCabinets::AUTORISATIONS)
7. $this->assertSame([], array_values(array_intersect($marc->fresh()->autorisationsDans($magasin), $interdites)))
8. $page->assertDontSeeHtml('value="'.$absente.'"')
9. $page->assertSeeHtml('value="'.PermissionRegistry::FACTURE_ACHAT_CREER.'"')
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_regler_les_autorisations_change_celles_de_tous_les_comptes_ouverts_et_les_previent`

- **Ligne** : 493
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `ajouterUnExpertComptable()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->declarer($proprietaire, $magasin->societe)` ; `app(ChangerStatutCompteAction::class)` ; `app(TenantContext::class)` ; `app(ReglerLesAutorisationsDuCabinetAction::class)` ; `->handle($proprietaire, $declaration, [PermissionRegistry::FACTURE_VIEW, PermissionRegistry::FACTURE_ACHAT_CREER])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([PermissionRegistry::FACTURE_VIEW, PermissionRegistry::FACTURE_VIEW_TOUTES, PermissionRegistry::FACTURE_ACHAT_CREER], $compte->fresh()->autorisationsDans($magasin), $compte->name)
3. $this->assertContains('Autorisations changées', $compte->notifications()->get()->pluck('data.title')->all(), $compte->name)
4. $this->assertNotContains('Autorisations changées', $paul->notifications()->get()->pluck('data.title')->all())
5. $this->assertSame([], $paul->fresh()->autorisationsDans($magasin))
6. $this->assertSame([PermissionRegistry::FACTURE_VIEW, PermissionRegistry::FACTURE_VIEW_TOUTES, PermissionRegistry::FACTURE_ACHAT_CREER], $paul->fresh()->autorisationsDans($magasin))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_limite_du_jour_des_creations_vaut_pour_les_experts_comptables`

- **Ligne** : 519
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : fabriques : `User (membreDe)` ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `ajouterUnExpertComptable()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-10 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->declarer($proprietaire, $magasin->societe)` ; `app(RepertoireSirene::class)` ; `$this->declarer($proprietaire, $magasin->societe, siren: '000000927', nom: 'Léa Blanc', email: 'lea.blanc@blanc-expertise.test', remplacer: true)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $this->ajouterUnExpertComptable($magasin->societe, 'Inès Garnier', 'ines.garnier@petit-associes.test'), ValidationException::class, CreationDesComptes::messageDeLaLimite($limite))
3. $this->assertThrows(fn () => $this->declarer($proprietaire, $magasin->societe, siren: '000000927', nom: 'Léa Blanc', email: 'lea.blanc@blanc-expertise.test', remplacer: true), ValidationException::class, CreationDesComptes::messageDeLaLimite($limite))
4. $this->assertSame(0, User::query()->whereIn('name', ['Inès Garnier', 'Léa Blanc'])->count())
5. $this->assertSame(1, LienCabinet::query()->withoutGlobalScopes()->where('etat', EtatDuLien::Declare->value)->where('siren_cabinet', FauxRepertoireSirene::SIREN_CABINET)->count())
6. $this->assertSame(RoleSociete::ExpertComptable, $this->ajouterUnExpertComptable($magasin->societe, 'Inès Garnier', 'ines.garnier@petit-associes.test')->role_societe)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_societe_suspendue_regle_les_autorisations_et_gere_les_comptes_de_son_expert_comptable`

- **Ligne** : 539
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `ajouterUnExpertComptable()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->declarer($proprietaire, $magasin->societe)` ; `app(TenantContext::class)` ; `app(ReglerLesAutorisationsDuCabinetAction::class)` ; `->handle($proprietaire, $declaration, [PermissionRegistry::FACTURE_VIEW])` ; `app(RedonnerLAccesAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertTrue(app(RedonnerLAccesAction::class)->parUnNouveauLien($proprietaire, $marc->fresh(), (string) Str::uuid()))
3. $this->assertSame(StatutCompte::Actif, $ines->fresh()->statut)
4. $this->assertSame([PermissionRegistry::FACTURE_VIEW, PermissionRegistry::FACTURE_VIEW_TOUTES], app(TenantContext::class)->runAsSociete($magasin->societe, fn (): array => $declaration->fresh()->autorisations()))
5. $this->assertTrue($ines->fresh()->can('viewAny', Facture::class))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_revocation_de_la_societe_met_fin_a_la_declaration_et_retire_ses_comptes`

- **Ligne** : 564
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `ajouterUnExpertComptable()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::revoquerLaSociete() → TestCase::codeDuCourrier()
3. $this->assertSame([EtatDuLien::Termine, MotifDeFinDuLien::SocieteRevoquee], [$declaration->fresh()->etat, $declaration->fresh()->motif_fin])
4. $this->assertSame([StatutCompte::Retire, RoleSociete::ExpertComptable], [$compte->fresh()->statut, $compte->fresh()->role_societe], $compte->name)
5. $this->assertNull(CompteExpertComptable::query()->withoutGlobalScopes()->where('user_id', $compte->id)->sole()->jeton_expire_le, $compte->name)
6. $this->assertFalse($compte->fresh()->peutOuvrir($magasin), $compte->name)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_declarer_ajouter_regler_suspendre_retirer_et_reintegrer_s_inscrivent_au_jet_130_de_chaque_magasin_et_a_l_audit`

- **Ligne** : 581
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `ajouterUnExpertComptable()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->declarer($proprietaire, $societe)` ; `app(ReglerLesAutorisationsDuCabinetAction::class)` ; `->handle($proprietaire, $declaration, [PermissionRegistry::FACTURE_VIEW])` ; `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([1, 1], $entrees($marc))
3. $this->assertSame([1, 1], $entrees($ines))
4. $this->assertSame([[2, 2], [2, 2]], [$entrees($marc), $entrees($ines)])
5. $this->assertSame([3, 3], $entrees($ines))
6. $this->assertSame([3, 3], $entrees($marc))
7. $this->assertSame([4, 4], $entrees($marc))
8. $this->assertSame([PermissionRegistry::FACTURE_VIEW, PermissionRegistry::FACTURE_VIEW_TOUTES], $dernier['apres']['permissions'])
9. $this->assertSame(RoleSociete::ExpertComptable->value, $dernier['apres']['role_societe'])
10. $this->assertCount(1, $this->entreesDAudit($societe, $action), $action->value)
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_retirer_la_derniere_personne_met_fin_a_la_declaration`

- **Ligne** : 636
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `ajouterUnExpertComptable()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->declarerSonExpertComptable($magasin)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(EtatDuLien::Declare, $declaration->etat)
3. $this->assertSame([EtatDuLien::Termine, MotifDeFinDuLien::ParLeClient, $proprietaire->id], [$declaration->etat, $declaration->motif_fin, $declaration->termine_par])
4. $this->assertSame(0, DB::table('autorisations_cabinet')->where('lien_id', $declaration->id)->count())
5. $this->assertSame(StatutCompte::Retire, $sophie->fresh()->statut)
6. $this->assertSame([FauxRepertoireSirene::SIREN_CABINET, MotifDeFinDuLien::ParLeClient->value], [$entree->nouvelles_valeurs['cabinet']['siren'], $entree->nouvelles_valeurs['motif']])
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_seul_le_proprietaire_suspend_reactive_retire_reintegre_et_redonne_l_acces_a_un_expert_comptable`

- **Ligne** : 659
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `administrateur()`, `membre()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(RedonnerLAccesAction::class)` ; `->handle($autre, $marc, true, 'Nouveau-Mot-2026!', (string) Str::uuid())` ; `app(PorteeDesDroits::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $statuts->suspendre($autre, $marc), AuthorizationException::class)
3. $this->assertThrows(fn () => $statuts->retirer($autre, $marc), AuthorizationException::class)
4. $this->assertThrows(fn () => app(RedonnerLAccesAction::class)->parUnNouveauLien($autre, $marc, (string) Str::uuid()), AuthorizationException::class)
5. $this->assertThrows(fn () => app(RedonnerLAccesAction::class)->handle($autre, $marc, true, 'Nouveau-Mot-2026!', (string) Str::uuid()), AuthorizationException::class)
6. $this->assertFalse(app(PorteeDesDroits::class)->voit($administrateur, $marc))
7. $this->assertSame(StatutCompte::Actif, $marc->fresh()->statut)
8. $this->assertThrows(fn () => $statuts->reactiver($administrateur, $marc->fresh()), AuthorizationException::class)
9. $this->assertSame(StatutCompte::Retire, $marc->fresh()->statut)
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_suspendre_un_expert_comptable_efface_son_lien_et_la_reactivation_n_en_rouvre_aucun`

- **Ligne** : 685
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->declarerSonExpertComptable($magasin, nom: 'Sophie Lenoir', email: 'sophie.lenoir@petit-associes.test')` ; `$this->get(route('experts-comptables.lien.afficher', ['jeton' => $jeton]))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertNull($ligne->jeton_expire_le)
3. ->assertStatus(410)
4. $this->assertNull($ligne->refresh()->jeton_expire_le)
5. ->assertStatus(410)
6. $this->assertSame(StatutCompte::Actif, $sophie->fresh()->statut)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_compte_d_expert_comptable_retire_se_reintegre_tant_que_sa_declaration_est_en_attente_et_jamais_ensuite`

- **Ligne** : 704
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `ajouterUnExpertComptable()`, `proprietaireDe()`, `administrateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $statuts->reintegrerLExpertComptable($administrateur, $marc->fresh()), AuthorizationException::class)
3. $this->assertSame(StatutCompte::Actif, $marc->fresh()->statut)
4. $this->assertTrue(Hash::check(self::MOT_DE_PASSE_CHOISI, $marc->fresh()->password))
5. $this->assertTrue($marc->fresh()->peutOuvrir($magasin))
6. $this->assertSame(EtatDuLien::Termine, LienCabinet::query()->withoutGlobalScopes()->where('origine', OrigineDuLien::DeclarationDuClient->value)->firstOrFail()->etat)
7. $this->assertThrows(fn () => $statuts->reintegrerLExpertComptable($proprietaire, $marc->fresh()), AuthorizationException::class)
8. $this->assertSame(StatutCompte::Retire, $marc->fresh()->statut)
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_propriete_ne_se_transmet_jamais_a_un_expert_comptable_de_la_societe`

- **Ligne** : 728
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(DemanderLaTransmissionDeLaProprieteAction::class)` ; `->handle($proprietaire, $marc, 'password')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire->can('transmettreLaPropriete', $marc))
3. $this->assertThrows(fn () => app(DemanderLaTransmissionDeLaProprieteAction::class)->handle($proprietaire, $marc, 'password'), Throwable::class)
4. $this->assertSame(0, DB::table('transmissions_propriete')->count())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_requete_forgee_ne_rend_personne_expert_comptable_par_le_changement_de_role`

- **Ligne** : 739
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `membre()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(FicheDuMembre::class, ['record' => $vendeur->getRouteKey()])` ; `Livewire::test(FicheDuMembre::class, ['record' => $marc->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([RoleSociete::Membre, RoleSociete::ExpertComptable], [$vendeur->fresh()->role_societe, $marc->fresh()->role_societe])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_societe_close_revoquee_qui_attend_son_code_ou_un_cabinet_ne_declare_pas_mais_une_societe_suspendue_ou_resiliee_le_peut`

- **Ligne** : 758
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `inscrireUneSociete()`, `ouvrirUnCabinet()`, `proprietaireDuCabinet()`, `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(RepertoireSirene::class)` ; `$this->declarer($enAttente->proprietaire()->firstOrFail(), $enAttente, motDePasse: self::MOT_DE_PASSE_CHOISI)` ; `$this->declarer($this->proprietaireDuCabinet($cabinet), $cabinet, siren: '000000927', motDePasse: self::MOT_DE_PASSE_CHOISI)` ; `DB::table('societes')` ; `$this->declarer($this->proprietaireDe($revoquee), $revoquee->societe, siren: '000000927')` ; `$this->declarer($this->proprietaireDe($magasin), $magasin->societe, siren: '000000927', email: "{$statut}@petit-associes.test")`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (12) :

~~~~~
1. $this->assertThrows(fn () => $this->declarer($enAttente->proprietaire()->firstOrFail(), $enAttente, motDePasse: self::MOT_DE_PASSE_CHOISI), LogicException::class, DeclarerSonExpertComptableAction::MESSAGE_SOCIETE_NON_VALIDEE)
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertThrows(fn () => $this->declarer($this->proprietaireDuCabinet($cabinet), $cabinet, siren: '000000927', motDePasse: self::MOT_DE_PASSE_CHOISI), Throwable::class)
5. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
6. $this->assertThrows(fn () => $this->declarer($this->proprietaireDe($revoquee), $revoquee->societe, siren: '000000927'), Throwable::class)
7. $this->assertSame(0, LienCabinet::query()->withoutGlobalScopes()->count())
8. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
9. $this->assertSame(RoleSociete::ExpertComptable, $compte->role_societe, $statut)
10. $this->assertTrue($magasin->fresh()->estEnLectureSeule(), $statut)
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_retirer_la_declaration_retire_tous_ses_comptes_et_annule_leurs_liens`

- **Ligne** : 783
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `ajouterUnExpertComptable()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->declarerSonExpertComptable($magasin)` ; `app(MettreFinAuLienAction::class)` ; `->handle($this->proprietaireDe($magasin), $declaration)` ; `$this->get(route('experts-comptables.lien.afficher', ['jeton' => $jetonDeMarc]))` ; `$this->get(route('experts-comptables.lien.afficher', ['jeton' => $jetonDeSophie]))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(EtatDuLien::Termine, $declaration->fresh()->etat)
3. $this->assertSame([StatutCompte::Retire, StatutCompte::Retire], [$marc->fresh()->statut, $sophie->fresh()->statut])
4. $this->assertSame(0, CompteExpertComptable::query()->withoutGlobalScopes()->whereNotNull('jeton_hache')->count())
5. ->assertStatus(410)
6. ->assertStatus(410)
7. $this->assertFalse($marc->fresh()->peutOuvrir($magasin))
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_expert_comptable_ne_change_jamais_de_role_et_aucun_compte_ne_le_devient`

- **Ligne** : 807
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `membre()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(PorteeDesDroits::class)` ; `app(ChangerLeRoleDeSocieteAction::class)` ; `DB::table('users')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse(app(PorteeDesDroits::class)->peutChangerLeRoleDeSociete($proprietaire, $marc))
3. $this->assertThrows(fn () => app(ChangerLeRoleDeSocieteAction::class)->versAdministrateur($proprietaire, $marc->fresh(), null, [], []), Throwable::class)
4. $this->assertThrows(fn () => app(ChangerLeRoleDeSocieteAction::class)->versMembre($proprietaire, $marc->fresh(), RoleMagasin::Vendeur, null, $magasin->id), Throwable::class)
5. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('users')->where('id', $vendeur->id)->update(['role_societe' => RoleSociete::ExpertComptable->value, 'email' => 'x@exemple.test'])), Throwable::class)
6. $this->assertSame([RoleSociete::ExpertComptable, RoleSociete::Membre], [$marc->fresh()->role_societe, $vendeur->fresh()->role_societe])
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_administrateur_ne_voit_ni_ne_touche_aucun_compte_d_expert_comptable`

- **Ligne** : 822
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `administrateur()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($administrateur)`.
- **Geste** : `app(PorteeDesDroits::class)` ; `Livewire::test(ListMembres::class)` ; `app(RedonnerLAccesAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse(app(PorteeDesDroits::class)->voit($administrateur, $marc))
3. $this->assertFalse($administrateur->can('view', $marc))
4. ->assertCanNotSeeTableRecords([$marc])
5. $this->assertThrows(fn () => $statuts->suspendre($administrateur, $marc), AuthorizationException::class)
6. $this->assertThrows(fn () => $statuts->retirer($administrateur, $marc), AuthorizationException::class)
7. $this->assertThrows(fn () => app(RedonnerLAccesAction::class)->parUnNouveauLien($administrateur, $marc, (string) Str::uuid()), AuthorizationException::class)
8. ->assertNotFound()
9. $this->assertSame(StatutCompte::Actif, $marc->fresh()->statut)
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_requete_livewire_forgee_d_un_administrateur_ne_declare_ni_n_ajoute_rien`

- **Ligne** : 848
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `administrateur()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($administrateur)`.
- **Geste** : `$this->declarerSonExpertComptable($magasin)` ; `app(RepertoireSirene::class)` ; `$this->declarer($administrateur, $magasin->societe, siren: '000000927', nom: 'Intrus', email: 'intrus@exemple.test', remplacer: true, motDePasse: sel…` ; `app(AjouterUnExpertComptableAction::class)` ; `->handle($administrateur, $declaration, ['name' => 'Intrus', 'email' => 'intrus@exemple.test', 'email_confirmation' => 'intrus@exemple.test'], self::…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertForbidden()
3. $this->assertThrows(fn () => $this->declarer($administrateur, $magasin->societe, siren: '000000927', nom: 'Intrus', email: 'intrus@exemple.test', remplacer: true, motDePasse: self::MOT_DE_PASSE_CHOISI), AuthorizationException::class)
4. $this->assertThrows(fn () => app(AjouterUnExpertComptableAction::class)->handle($administrateur, $declaration, ['name' => 'Intrus', 'email' => 'intrus@exemple.test', 'email_confirmation' => 'intrus@exemple.test'], self::MOT_DE_PASSE_CHOISI), AuthorizationException::class)
5. $this->assertSame(1, User::query()->where('role_societe', RoleSociete::ExpertComptable->value)->count())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_transmission_de_la_propriete_garde_les_comptes_d_expert_comptable_au_nouveau_proprietaire`

- **Ligne** : 864
- **Sort** : adapter
- **Module** : 14
- **Clé** : à reprendre par le module 14
- **Données de départ** : aides : `ouvrirUneSociete()`, `administrateurPretAReprendre()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(AccepterLaTransmissionDeLaProprieteAction::class)` ; `->handle($repreneur, $this->demanderLaTransmission($proprietaire, $repreneur), self::MOT_DE_PASSE_CHOISI)` ; `$this->demanderLaTransmission($proprietaire, $repreneur)` ; `app(TenantContext::class)` ; `app(PorteeDesDroits::class)` ; `app(ChangerStatutCompteAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertTrue($nouveau->estProprietaire())
3. $this->assertSame([StatutCompte::Actif, RoleSociete::ExpertComptable], [$marc->fresh()->statut, $marc->fresh()->role_societe])
4. $this->assertTrue($marc->fresh()->peutOuvrir($magasin))
5. $this->assertFalse(app(PorteeDesDroits::class)->voit($proprietaire->fresh(), $marc))
6. $this->assertSame(StatutCompte::Suspendu, $marc->fresh()->statut)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
