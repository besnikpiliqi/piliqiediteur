# `tests/Feature/Societe/IdentifiantsTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (22)
- **Objet** : Société, établissements, équipe, comptes et journal d'audit.
- **Tests** : 22 ; **assertions** (développées dans les aides) : 166 ; sorts : adapter 18, garder 4

## `test_chaque_compte_recoit_un_identifiant_de_huit_chiffres_dont_le_premier_n_est_pas_zero`

- **Ligne** : 61
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/IdentifiantDeConnexionTest` · `test_huit_chiffres_tires_au_hasard_jamais_redonnes`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `administrateur()`, `collaborateurDuCabinetLie()`, `responsable()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertMatchesRegularExpression('/^[1-9][0-9]{7}$/D', (string) $compte->identifiantDeConnexion(), $compte->role_societe->value)
5. $this->assertSame(count($comptes), count(array_unique(array_map(fn (User $compte): string => (string) $compte->identifiantDeConnexion(), $comptes))))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_proprietaire_recoit_un_identifiant_a_son_inscription_different_de_son_mot_de_passe`

- **Ligne** : 83
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/AfficherLIdentifiantTest` · `test_le_proprietaire_est_prevenu_quand_le_mot_de_passe_est_encore_l_identifiant`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerSocieteAction::class)` ; `->handle(SocieteFactory::sirenFictif(), TypeDActivite::Commerce, 'jeanne@example.test', '48210937')`.
- **Ce qui change** :
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertSame('59321048', $proprietaire->identifiantDeConnexion())
2. $this->assertTrue(Hash::check('48210937', $proprietaire->password))
3. $this->assertFalse($proprietaire->mot_de_passe_est_l_identifiant)
4. $this->assertCount(2, $source->appels)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_conteneur_lie_la_source_de_hasard_a_random_int`

- **Ligne** : 96
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/IdentifiantDeConnexionTest` · `test_huit_chiffres_tires_au_hasard_jamais_redonnes`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertInstanceOf(SourceDeHasardCryptographique::class, $source)
2. $this->assertGreaterThanOrEqual(GenerateurDIdentifiants::PLUS_PETIT, $valeur)
3. $this->assertLessThanOrEqual(GenerateurDIdentifiants::PLUS_GRAND, $valeur)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_generateur_ne_tire_que_de_la_source_un_tirage_par_essai`

- **Ligne** : 113
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/IdentifiantDeConnexionTest` · `test_huit_chiffres_tires_au_hasard_jamais_redonnes`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnCabinet()`, `membre()`, `administrateur()`, `collaborateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
5. $this->assertSame(['73519046', '20864517', '95173208', '41620937'], array_map(fn (User $compte): string => (string) $compte->identifiantDeConnexion(), $comptes))
6. $this->assertSame(array_fill(0, 4, [GenerateurDIdentifiants::PLUS_PETIT, GenerateurDIdentifiants::PLUS_GRAND]), $source->appels)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_identifiants_tires_a_la_suite_ne_se_suivent_jamais`

- **Ligne** : 136
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/IdentifiantDeConnexionTest` · `test_huit_chiffres_tires_au_hasard_jamais_redonnes`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertNotSame($tirages[$rang - 1] + 1, $tirages[$rang])
2. $this->assertGreaterThan(900, count(array_unique($ecarts)))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_aucun_identifiant_trivial_n_est_jamais_tire`

- **Ligne** : 150
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/IdentifiantDeConnexionTest` · `test_recherche_nom_ou_identifiant_ne_trouve_que_ce_que_le_lecteur_lit`
- **Données de départ** : aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame('48210937', $compte->identifiantDeConnexion())
3. $this->assertCount(4, $source->appels)
4. $this->assertTrue(GenerateurDIdentifiants::estTrivial($trivial), $trivial)
5. $this->assertFalse(GenerateurDIdentifiants::estTrivial('48210937'))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_deux_comptes_n_ont_jamais_le_meme_identifiant_meme_dans_deux_societes`

- **Ligne** : 169
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ReglesDeLaBase/IdentifiantTest` · `test_identifiants_societe_id_jeton_de_creation_unique`
- **Données de départ** : aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('users')` ; `DB::table('identifiants')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->assertSame(count($tous), count(array_unique($tous)))
4. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('identifiants')->insert(['identifiant' => $deA->identifiantDeConnexion(), 'societe_id' => $magasinB->societe_id, 'user_id' => $sansIdentifiant, 'created_at' => now()])), UniqueConstraintViolationException::class)
5. $this->assertSame(1, Identifiant::withoutGlobalScopes()->where('identifiant', $deA->identifiantDeConnexion())->count())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_doublon_d_identifiant_est_retire_sans_interrompre_la_creation`

- **Ligne** : 188
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ReglesDeLaBase/IdentifiantTest` · `test_identifiants_societe_id_jeton_de_creation_unique`
- **Données de départ** : aides : `ouvrirUneSociete()`, `membre()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(CreerMembreAction::class)` ; `->handle($this->proprietaireDe($magasinB), $magasinB, ['name' => 'Paul'], RoleMagasin::Vendeur)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->assertSame('48210937', $compte->identifiantDeConnexion())
4. $this->assertCount(2, $source->appels)
5. $this->assertSame(RoleMagasin::Vendeur, Affectation::query()->where('user_id', $compte->id)->sole()->role)
6. $this->assertSame($compte->id, collect($this->modificationsDesDroits($magasinB))->last()['membre']['id'])
7. $this->assertSame((int) $deA->id, (int) Identifiant::withoutGlobalScopes()->where('identifiant', $deA->identifiantDeConnexion())->value('user_id'))
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_identifiant_ne_se_modifie_ni_ne_s_efface_en_base`

- **Ligne** : 212
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ReglesDeLaBase/IdentifiantTest` · `test_identifiants_identifiant_unique`
- **Données de départ** : aides : `ouvrirUneSociete()`, `membre()`, `administrateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('identifiants')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('identifiants')->where('user_id', $compte->id)->update($modification)), QueryException::class, 'identifiants : seul le magasin de rattachement s\'écrit, une seule fois')
3. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('identifiants')->where('user_id', $compte->id)->delete()), QueryException::class, 'identifiants : un identifiant ne s\'efface jamais')
4. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('identifiants')->truncate()), QueryException::class, 'identifiants : un identifiant ne s\'efface jamais')
5. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('identifiants')->insert(['identifiant' => '01234567', 'societe_id' => $magasin->societe_id, 'user_id' => $administrateur->id, 'created_at' => now()])), QueryException::class, 'identifiants_forme')
6. $this->assertSame($identifiant, $compte->refresh()->identifiantDeConnexion())
7. $this->assertSame(4, DB::table('identifiants')->where('societe_id', $magasin->societe_id)->count())
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_identifiant_n_est_jamais_redonne_meme_apres_le_retrait_du_compte`

- **Ligne** : 231
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/IdentifiantDeConnexionTest` · `test_huit_chiffres_tires_au_hasard_jamais_redonnes`
- **Données de départ** : aides : `ouvrirUneSociete()`, `membre()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ChangerStatutCompteAction::class)` ; `DB::table('identifiants')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame('48210937', $nouveau->identifiantDeConnexion())
3. $this->assertSame($identifiant, $retire->refresh()->identifiantDeConnexion())
4. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('identifiants')->where('identifiant', $identifiant)->delete()), QueryException::class)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_magasin_d_un_identifiant_s_ecrit_une_seule_fois`

- **Ligne** : 251
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ReglesDeLaBase/IdentifiantTest` · `test_identifiants_societe_id_etablissement_id_foreign`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `administrateur()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('identifiants')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('identifiants')->where('user_id', $administrateur->id)->update(['magasin_id' => $autre->id])), QueryException::class)
3. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('identifiants')->where('user_id', $administrateur->id)->update(['magasin_id' => null])), QueryException::class)
4. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('identifiants')->where('user_id', $vendeur->id)->update(['magasin_id' => $autre->id])), QueryException::class)
5. $this->assertSame([(int) $magasin->id, (int) $magasin->id], [(int) $administrateur->refresh()->magasinDeSonIdentifiant()?->id, (int) $vendeur->refresh()->magasinDeSonIdentifiant()?->id])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_un_membre_affecte_a_deux_magasins_ou_hors_du_magasin_de_son_identifiant`

- **Ligne** : 266
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ReglesDeLaBase/IdentifiantTest` · `test_identifiants_societe_id_etablissement_id_foreign`
- **Données de départ** : fabriques : `User (membreDe)` ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('affectations')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('affectations')->insert($ligne($vendeur, $autre))), QueryException::class)
3. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('affectations')->insert($ligne($sansAffectation, $autre))), QueryException::class)
4. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('affectations')->where('user_id', $vendeur->id)->update(['magasin_id' => $autre->id])), QueryException::class)
5. $this->assertSame([[(int) $magasin->id], [(int) $magasin->id]], [Affectation::withoutGlobalScopes()->where('user_id', $vendeur->id)->pluck('magasin_id')->map(fn ($id): int => (int) $id)->all(), Affectation::withoutGlobalScopes()->where('user_id', $sansAffectation->id)->pluck('magasin_id')->map(fn ($id): int => (int) $id)->all(),])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_un_proprietaire_a_l_adresse_non_confirmee_et_deux_proprietaires_de_la_meme_adresse`

- **Ligne** : 294
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ReglesDeLaBase/IdentifiantTest` · `test_identifiants_identifiant_unique`
- **Données de départ** : fabriques : `Societe` ; aides : `proprietaireDe()`, `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('users')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('users')->insert($this->ligneDeCompte(Societe::factory()->create(), RoleSociete::Proprietaire->value, 'non-confirmee@example.test'))), QueryException::class)
4. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('users')->where('id', $membreAdresseNonConfirmee)->update(['role_societe' => RoleSociete::Proprietaire->value])), QueryException::class)
5. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('users')->where('id', $proprietaire->id)->update(['email_verified_at' => null])), QueryException::class)
6. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('users')->where('id', $autreProprietaire->id)->update(['email' => $proprietaire->email])), UniqueConstraintViolationException::class)
7. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('users')->insert([...$this->ligneDeCompte(Societe::factory()->create(), RoleSociete::Proprietaire->value, $proprietaire->email), 'email_verified_at' => now()])), UniqueConstraintViolationException::class)
8. $this->assertSame([$proprietaire->email, null], [$proprietaire->refresh()->email, $autreProprietaire->refresh()->email])
9. $this->assertSame([true, false], [$proprietaire->aUneAdresseDeConnexion(), $autreProprietaire->aUneAdresseDeConnexion()])
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_un_proprietaire_dont_le_mot_de_passe_est_l_identifiant`

- **Ligne** : 319
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/AfficherLIdentifiantTest` · `test_le_proprietaire_est_prevenu_quand_le_mot_de_passe_est_encore_l_identifiant`
- **Données de départ** : fabriques : `Societe` ; aides : `proprietaireDe()`, `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('users')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('users')->where('id', $compte)->update(['role_societe' => RoleSociete::Proprietaire->value])), QueryException::class)
3. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('users')->where('id', $proprietaire->id)->update(['mot_de_passe_est_l_identifiant' => true])), QueryException::class)
4. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('users')->insert([...$this->ligneDeCompte(Societe::factory()->create(), RoleSociete::Proprietaire->value, 'autre@example.test'), 'email_verified_at' => now(), 'mot_de_passe_est_l_identifiant' => true])), QueryException::class)
5. $this->assertFalse($proprietaire->refresh()->mot_de_passe_est_l_identifiant)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_aucun_compte_cree_par_la_societe_ne_recoit_d_adresse_de_son_createur`

- **Ligne** : 339
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ReglesDeLaBase/IdentifiantTest` · `test_identifiants_societe_id_jeton_de_creation_unique`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `ouvrirUnCabinet()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerMembreAction::class)` ; `->handle($proprietaire, $magasin, ['name' => 'Membre', 'email' => 'membre@example.test'], RoleMagasin::Vendeur)` ; `app(CreerAdministrateurAction::class)` ; `->handle($proprietaire, $magasin->societe, ['name' => 'Administrateur', 'email' => 'admin@example.test'], null, [], [])` ; `app(CreerCollaborateurAction::class)` ; `->handle($this->proprietaireDuCabinet($cabinet), $cabinet, ['name' => 'Collaborateur', 'email' => 'collaborateur@example.test'])` ; `Livewire::test(ListEquipeDuMagasin::class)` ; `Livewire::test(ListMembres::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertNull($compte->refresh()->email, $compte->name)
5. $this->assertSame(0, User::query()->where('email', 'like', '%@example.test')->where('role_societe', '<>', RoleSociete::Proprietaire->value)->count())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_creation_de_compte_repetee_ne_cree_qu_un_compte`

- **Ligne** : 369
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ReglesDeLaBase/IdentifiantTest` · `test_identifiants_societe_id_jeton_de_creation_unique`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerMembreAction::class)` ; `->handle($proprietaire, $magasin, ['name' => 'Paul'], RoleMagasin::Vendeur, null, $jeton)` ; `Livewire::test(ListEquipeDuMagasin::class)` ; `->mountAction('creerUnCompte')` ; `->callMountedAction()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertTrue($premier->is($repete))
3. $this->assertSame(1, User::query()->where('name', 'Paul')->count())
4. $this->assertSame(1, Identifiant::withoutGlobalScopes()->where('jeton_de_creation', $jeton)->count())
5. $this->assertSame(1, User::query()->where('cree_par', $proprietaire->id)->count())
6. ->assertActionMounted('compteCree')
7. ->assertSee("Identifiant : {$lea->identifiantDeConnexion()}")
8. $this->assertSame(1, User::query()->where('name', 'Léa')->count())
9. $this->assertSame(2, User::query()->where('cree_par', $proprietaire->id)->count())
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_meme_jeton_de_creation_avec_une_autre_demande_est_refuse`

- **Ligne** : 399
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ReglesDeLaBase/IdentifiantTest` · `test_identifiants_societe_id_jeton_de_creation_unique`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerMembreAction::class)` ; `->handle($proprietaire, $magasin, ['name' => 'Paul'], RoleMagasin::Vendeur, null, $jeton)` ; `->handle($proprietaire, $magasin, $identite, $role, null, $jeton)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(CreerMembreAction::class)->handle($proprietaire, $magasin, $identite, $role, null, $jeton), LogicException::class, CreationDesComptes::MESSAGE_DEMANDE_DEJA_SERVIE)
3. $this->assertSame(['Paul'], User::query()->whereIn('name', ['Paul', 'Léa'])->pluck('name')->all())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_jeton_de_creation_rejoue_par_un_autre_auteur_ne_revele_rien`

- **Ligne** : 419
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ReglesDeLaBase/IdentifiantTest` · `test_identifiants_societe_id_jeton_de_creation_unique`
- **Données de départ** : aides : `ouvrirUneSociete()`, `responsable()`, `membre()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerMembreAction::class)` ; `->handle($responsable, $magasin, ['name' => 'Paul Secret'], RoleMagasin::Vendeur, null, $jeton)` ; `->handle($vendeur, $magasin, ['name' => 'Paul Secret'], RoleMagasin::Vendeur, null, $jeton)` ; `->handle($this->proprietaireDe($magasin), $magasin, ['name' => 'Paul Secret'], RoleMagasin::Vendeur, null, $jeton)` ; `Livewire::test(ListEquipeDuMagasin::class)` ; `->mountAction('creerUnCompte')` ; `->set('mountedActionsData.0.autorisations', [])` ; `->callMountedAction()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(CreerMembreAction::class)->handle($vendeur, $magasin, ['name' => 'Paul Secret'], RoleMagasin::Vendeur, null, $jeton), AuthorizationException::class)
3. $this->fail('Le jeton rejoué par un autre auteur aurait dû être refusé.')
4. $this->assertSame(CreationDesComptes::MESSAGE_DEMANDE_DEJA_SERVIE, $refus->getMessage())
5. ->assertNotified(CreationDesComptes::MESSAGE_DEMANDE_DEJA_SERVIE)
6. ->assertActionNotMounted('compteCree')
7. $this->assertStringNotContainsString((string) $cree->identifiantDeConnexion(), CreationDesComptes::MESSAGE_DEMANDE_DEJA_SERVIE)
8. $this->assertSame(1, User::query()->where('name', 'Paul Secret')->count())
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_limite_du_jour_compte_par_auteur_et_suit_le_nombre_de_magasins`

- **Ligne** : 453
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ReglesDeLaBase/IdentifiantTest` · `test_identifiants_societe_id_etablissement_id_foreign`
- **Données de départ** : fabriques : `User (membreDe)` ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `responsable()`, `ouvrirUnAutreMagasin()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-10 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(FermerMagasinAction::class)` ; `->handle($proprietaire, $autre->fresh(), MotifFermeture::Temporaire, 'password')` ; `app(CreerMembreAction::class)` ; `->handle($proprietaire, $magasin, ['name' => 'De trop'], RoleMagasin::Vendeur)` ; `->handle($responsable, $magasin, ['name' => 'Par le responsable'], RoleMagasin::Vendeur)` ; `->handle($proprietaire, $magasin, ['name' => 'Le lendemain'], RoleMagasin::Vendeur)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(30, CreationDesComptes::limiteDuJour($societe))
3. $this->assertSame(40, CreationDesComptes::limiteDuJour($societe))
4. $this->assertSame(30, CreationDesComptes::limiteDuJour($societe))
5. $this->assertThrows(fn () => app(CreerMembreAction::class)->handle($proprietaire, $magasin, ['name' => 'De trop'], RoleMagasin::Vendeur), ValidationException::class, CreationDesComptes::messageDeLaLimite(30))
6. $this->assertTrue(app(CreerMembreAction::class)->handle($responsable, $magasin, ['name' => 'Par le responsable'], RoleMagasin::Vendeur)->exists)
7. $this->assertTrue(app(CreerMembreAction::class)->handle($proprietaire, $magasin, ['name' => 'Le lendemain'], RoleMagasin::Vendeur)->exists)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_compte_retire_du_meme_nom_dans_le_meme_magasin_est_propose_avant_la_creation`

- **Ligne** : 481
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ReglesDeLaBase/IdentifiantTest` · `test_identifiants_societe_id_jeton_de_creation_unique`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ChangerStatutCompteAction::class)` ; `Livewire::test(ListEquipeDuMagasin::class)` ; `->mountAction('creerUnCompte')` ; `->callMountedAction()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertFormFieldExists('reprendre', 'mountedActionForm', fn (Radio $champ): bool => array_keys($champ->getOptions()) === [(int) $ici->id, 'nouveau'])
3. ->assertHasNoActionErrors()
4. ->assertActionMounted('compteCree')
5. $this->assertSame(3, User::query()->where('name', 'like', 'Jean Durand%')->orWhere('name', 'JEAN DURAND')->count())
6. $this->assertTrue($ici->refresh()->estRetire())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_identifiant_n_entre_ni_au_journal_d_audit_ni_dans_un_e_mail_ni_dans_les_journaux_techniques`

- **Ligne** : 512
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/IdentifiantDeConnexionTest` · `test_identifiant_montre_seulement_a_qui_le_lit`
- **Données de départ** : aides : `ouvrirUneSociete()`, `administrateur()`, `compteAuMotDePasseIdentifiant()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(AfficherLIdentifiantAction::class)` ; `->handle($administrateur, $compte)` ; `app(RedonnerLAccesAction::class)` ; `->handle($this->proprietaireDe($magasin), $compte->refresh(), false)` ; `Livewire::test(Connexion::class)` ; `->fillForm(['login' => $identifiant, 'password' => 'pas-le-bon'])` ; `->call('authenticate')` ; `->fillForm(['login' => $identifiant, 'password' => self::MOT_DE_PASSE_CHOISI])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasNoErrors()
3. $this->assertSame(0, DB::table($table)->where($colonne, 'like', "%{$identifiant}%")->count(), "{$table}.{$colonne}")
4. $this->assertNotEmpty(DB::table('journal_audit')->count())
5. $this->assertStringNotContainsString($identifiant, $courriel->render())
6. $this->assertStringNotContainsString($identifiant, $journal)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_modele_identifiant_reste_dans_sa_societe`

- **Ligne** : 556
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/ReglesDeLaBase/IdentifiantTest` · `test_identifiants_societe_id_jeton_de_creation_unique`
- **Données de départ** : aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->assertContains((int) $deA->id, $vusDeA)
4. $this->assertNotContains((int) $deB->id, $vusDeA)
5. $this->assertSame([(int) $magasinA->societe_id], $contexte->runAsSociete($magasinA->societe, fn (): array => Identifiant::query()->pluck('societe_id')->unique()->map(fn ($id): int => (int) $id)->values()->all()))
6. $this->assertThrows(fn () => Identifiant::query()->count())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
