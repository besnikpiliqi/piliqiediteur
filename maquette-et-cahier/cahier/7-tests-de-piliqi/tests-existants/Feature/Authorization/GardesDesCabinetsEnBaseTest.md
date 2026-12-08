# `tests/Feature/Authorization/GardesDesCabinetsEnBaseTest.php`

- **Sort du fichier** : adapter
- **Module** : 13 (29)
- **Objet** : Gardes de la base pour les comptes des cabinets.
- **Tests** : 29 ; **assertions** (développées dans les aides) : 212 ; sorts : adapter 11, garder 18

## `test_les_migrations_posent_chaque_garde_telle_que_poser_l_ecrit`

- **Ligne** : 66
- **Sort** : garder
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `GARDES`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertSame($reposees, $this->gardesDesMigrations)
2. $this->assertNotContains([], array_column($reposees, 'declencheurs'))
3. $this->assertNotContains(null, array_column($reposees, 'fonction'))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_une_ligne_de_cabinet_pour_une_societe_qui_n_est_pas_un_cabinet`

- **Ligne** : 84
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : préparation : setUp, DataProvider ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `GARDES`.
- **Geste** : `DB::table('cabinets')`.
- **Ce qui change** :
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('cabinets')->insert(['societe_id' => $societe->id, 'created_at' => now(), 'updated_at' => now()])), QueryException::class, self::refus(GardesDesCabinets::CABINETS, 'seul un cabinet d\'expertise comptable a une vérification de cabinet'))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_un_lien_dont_le_cabinet_n_est_pas_un_cabinet_ou_dont_le_client_est_un_cabinet_ou_vers_soi`

- **Ligne** : 91
- **Sort** : garder
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : préparation : setUp ; aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `GARDES`.
- **Geste** : `DB::table('liens_cabinet')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (9) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
5. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
6. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('liens_cabinet')->insert($this->lien($societeId, $cabinetId))), QueryException::class, self::refus(GardesDesCabinets::LIENS, $raison))
7. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('liens_cabinet')->insert([...$lien, 'cabinet_id' => null])), QueryException::class, self::refus(GardesDesCabinets::LIENS, 'seule une déclaration du client, en attente ou terminée sans rattachement, n\'a pas de cabinet'))
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_un_jeton_de_rattachement_sur_un_lien_qui_n_est_pas_une_demande_du_cabinet_en_cours`

- **Ligne** : 110
- **Sort** : garder
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : préparation : setUp ; aides : `cabinetEtClient()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `GARDES`.
- **Geste** : `DB::table('liens_cabinet')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (7) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ GardesDesCabinetsEnBaseTest::cabinetEtClient() → TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ GardesDesCabinetsEnBaseTest::cabinetEtClient() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ GardesDesCabinetsEnBaseTest::cabinetEtClient() → TestCase::ouvrirUneSociete()
4. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('liens_cabinet')->insert([...$this->lien($client->id, $cabinet->id), 'etat' => 'demande_par_le_client', 'jeton_hache' => str_repeat('a', 64)])), QueryException::class, $jeton)
5. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('liens_cabinet')->where('id', $id)->update(['etat' => 'refuse'])), QueryException::class, $jeton)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_une_transition_de_lien_non_permise_et_la_suppression_d_un_lien`

- **Ligne** : 121
- **Sort** : garder
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : préparation : setUp ; aides : `cabinetEtClient()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `GARDES`.
- **Geste** : `DB::table('liens_cabinet')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (13) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ GardesDesCabinetsEnBaseTest::cabinetEtClient() → TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ GardesDesCabinetsEnBaseTest::cabinetEtClient() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ GardesDesCabinetsEnBaseTest::cabinetEtClient() → TestCase::ouvrirUneSociete()
4. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('liens_cabinet')->where('id', $id)->update(['etat' => 'actif'])), QueryException::class, self::refus(GardesDesCabinets::LIENS, 'transition du lien non permise'))
5. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('liens_cabinet')->insert([...$this->lien($client->id, $cabinet->id), 'etat' => 'termine'])), QueryException::class, $naissance)
6. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('liens_cabinet')->insert([...$this->lien($client->id, $cabinet->id), 'etat' => 'actif', 'origine' => 'demande_du_cabinet'])), QueryException::class, $naissance)
7. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('liens_cabinet')->where('id', $id)->update(['origine' => 'invitation'])), QueryException::class, self::refus(GardesDesCabinets::LIENS, 'le client, l\'origine et le SIREN déclaré d\'un lien ne changent jamais'))
8. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('liens_cabinet')->where('id', $id)->delete()), QueryException::class, 'liens_cabinet : suppression définitive refusée')
9. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('liens_cabinet')->where('id', $declaration)->update(['etat' => $etat])), QueryException::class, GardesDesCabinets::LIENS)
10. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('liens_cabinet')->where('id', $actif)->update(['etat' => 'declare'])), QueryException::class, GardesDesCabinets::LIENS)
11. $this->assertSame(3, DB::table('liens_cabinet')->count())
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_qu_un_lien_naisse_ou_devienne_actif_avec_un_cabinet_non_verifie`

- **Ligne** : 174
- **Sort** : garder
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : préparation : setUp, DataProvider ; aides : `cabinetEtClient()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `GARDES`.
- **Geste** : `DB::table('liens_cabinet')` ; `DB::table($table)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (8) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ GardesDesCabinetsEnBaseTest::cabinetEtClient() → TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ GardesDesCabinetsEnBaseTest::cabinetEtClient() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ GardesDesCabinetsEnBaseTest::cabinetEtClient() → TestCase::ouvrirUneSociete()
4. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('liens_cabinet')->insert([...$this->lien($client->id, $cabinet->id), 'etat' => 'actif', 'origine' => 'invitation'])), QueryException::class, self::refus(GardesDesCabinets::LIENS, 'un lien ne naît actif qu\'avec un cabinet vérifié, actif et vérifié à l\'Ordre'))
5. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('liens_cabinet')->where('id', $demande)->update(['etat' => 'actif', 'jeton_hache' => null])), QueryException::class, self::refus(GardesDesCabinets::LIENS, 'un lien ne devient actif qu\'avec un cabinet vérifié, actif et vérifié à l\'Ordre'))
6. $this->assertSame(['demande_par_le_cabinet'], DB::table('liens_cabinet')->pluck('etat')->all())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_un_second_lien_en_cours_actif_ou_declare_pour_un_client`

- **Ligne** : 191
- **Sort** : garder
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : préparation : setUp ; aides : `cabinetEtClient()`, `ouvrirUnCabinet()`, `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `GARDES`.
- **Geste** : `DB::table('liens_cabinet')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (12) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ GardesDesCabinetsEnBaseTest::cabinetEtClient() → TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ GardesDesCabinetsEnBaseTest::cabinetEtClient() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ GardesDesCabinetsEnBaseTest::cabinetEtClient() → TestCase::ouvrirUneSociete()
4. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
5. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
6. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('liens_cabinet')->insert([...$this->lien($client->id, $autreCabinet->id), 'etat' => 'actif', 'origine' => 'invitation'])), QueryException::class, 'liens_cabinet_un_cabinet_par_client')
7. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('liens_cabinet')->insert($declaration)), QueryException::class, 'liens_cabinet_un_cabinet_par_client')
8. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
9. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('liens_cabinet')->insert([...$declaration, 'uuid' => (string) Str::uuid(), 'societe_id' => $autreClient->id, 'siren_cabinet' => '000000935'])), QueryException::class, 'liens_cabinet_un_cabinet_par_client')
10. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('liens_cabinet')->insert([...$this->lien($autreClient->id, $cabinet->id), 'etat' => 'actif', 'origine' => 'invitation'])), QueryException::class, 'liens_cabinet_un_cabinet_par_client')
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_une_autorisation_hors_du_cabinet_ou_sur_un_lien_ni_actif_ni_declare`

- **Ligne** : 213
- **Sort** : garder
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : préparation : setUp ; aides : `cabinetEtClient()`, `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `GARDES`.
- **Geste** : `DB::table('liens_cabinet')` ; `DB::table('autorisations_cabinet')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (11) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ GardesDesCabinetsEnBaseTest::cabinetEtClient() → TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ GardesDesCabinetsEnBaseTest::cabinetEtClient() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ GardesDesCabinetsEnBaseTest::cabinetEtClient() → TestCase::ouvrirUneSociete()
4. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
5. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('autorisations_cabinet')->insert(['societe_id' => $client->id, 'lien_id' => $actif, 'autorisation' => PermissionRegistry::FACTURE_CREATE])), QueryException::class, self::refus(GardesDesCabinets::AUTORISATIONS, 'une autorisation hors de celles d\'un cabinet lié ne s\'accorde jamais'))
6. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('autorisations_cabinet')->insert(['societe_id' => $autre->id, 'lien_id' => $demande, 'autorisation' => PermissionRegistry::FACTURE_VIEW])), QueryException::class, $refusHorsDuLien)
7. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('autorisations_cabinet')->insert(['societe_id' => $autre->id, 'lien_id' => $declaration, 'autorisation' => PermissionRegistry::FACTURE_CREATE])), QueryException::class, self::refus(GardesDesCabinets::AUTORISATIONS, 'une autorisation hors de celles d\'un cabinet lié ne s\'accorde jamais'))
8. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('autorisations_cabinet')->insert(['societe_id' => $autre->id, 'lien_id' => $declaration, 'autorisation' => PermissionRegistry::FOURNISSEUR_VIEW])), QueryException::class, $refusHorsDuLien)
9. $this->assertSame(2, DB::table('autorisations_cabinet')->count())
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_une_paire_incomplete_des_autorisations_d_un_cabinet`

- **Ligne** : 240
- **Sort** : garder
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : préparation : setUp ; aides : `cabinetEtClient()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `GARDES`.
- **Geste** : `DB::table('liens_cabinet')` ; `DB::statement('SET CONSTRAINTS '.GardesDesCabinets::PAIRES.' IMMEDIATE')` ; `DB::table('autorisations_cabinet')` ; `DB::statement('SET CONSTRAINTS '.GardesDesCabinets::PAIRES.' DEFERRED')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (9) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ GardesDesCabinetsEnBaseTest::cabinetEtClient() → TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ GardesDesCabinetsEnBaseTest::cabinetEtClient() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ GardesDesCabinetsEnBaseTest::cabinetEtClient() → TestCase::ouvrirUneSociete()
4. $this->assertSame(1, DB::table('pg_trigger')->where('tgname', GardesDesCabinets::PAIRES)->count())
5. $this->assertThrows($aLaValidation(fn () => DB::table('autorisations_cabinet')->insert($ligne($seule))), QueryException::class, $refus)
6. $this->assertThrows($aLaValidation(fn () => DB::table('autorisations_cabinet')->where('autorisation', PermissionRegistry::FACTURE_VIEW_TOUTES)->delete()), QueryException::class, $refus)
7. $this->assertSame([PermissionRegistry::FACTURE_VIEW, PermissionRegistry::FACTURE_VIEW_TOUTES], DB::table('autorisations_cabinet')->orderBy('autorisation')->pluck('autorisation')->all())
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_une_autorisation_d_articles_pour_un_client_sans_articles`

- **Ligne** : 263
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : préparation : setUp ; aides : `ouvrirUnCabinet()`, `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `GARDES`.
- **Geste** : `DB::table('liens_cabinet')` ; `DB::table('autorisations_cabinet')`.
- **Ce qui change** :
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
4. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('autorisations_cabinet')->insert(['societe_id' => $client->id, 'lien_id' => $lien, 'autorisation' => $autorisation])), QueryException::class, self::refus(GardesDesCabinets::AUTORISATIONS, 'une autorisation des articles ne s\'accorde pas chez un client sans articles'))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_de_confier_un_client_a_un_compte_qui_n_est_pas_collaborateur_ou_un_lien_inactif`

- **Ligne** : 274
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : préparation : setUp ; aides : `cabinetEtClient()`, `ouvrirUneSociete()`, `proprietaireDuCabinet()`, `collaborateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `GARDES`.
- **Geste** : `DB::table('liens_cabinet')` ; `DB::table('clients_confies')`.
- **Ce qui change** :
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (9) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ GardesDesCabinetsEnBaseTest::cabinetEtClient() → TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ GardesDesCabinetsEnBaseTest::cabinetEtClient() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ GardesDesCabinetsEnBaseTest::cabinetEtClient() → TestCase::ouvrirUneSociete()
4. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
5. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('clients_confies')->insert($ligne($actif, $proprietaire->id))), QueryException::class, self::refus(GardesDesCabinets::CLIENTS_CONFIES, 'un client ne se confie qu\'à un collaborateur du cabinet'))
6. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('clients_confies')->insert($ligne($demande, $collaborateur->id))), QueryException::class, self::refus(GardesDesCabinets::CLIENTS_CONFIES, 'seul un client lié se confie'))
7. $this->assertSame(1, DB::table('clients_confies')->count())
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_une_invitation_d_une_societe_qui_n_est_pas_un_cabinet_ou_dont_la_date_de_fin_contredit_l_etat`

- **Ligne** : 290
- **Sort** : garder
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : préparation : setUp ; aides : `cabinetEtClient()`, `proprietaireDuCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `GARDES`.
- **Geste** : `DB::table('invitations_cabinet')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (9) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ GardesDesCabinetsEnBaseTest::cabinetEtClient() → TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ GardesDesCabinetsEnBaseTest::cabinetEtClient() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ GardesDesCabinetsEnBaseTest::cabinetEtClient() → TestCase::ouvrirUneSociete()
4. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('invitations_cabinet')->insert($invitation($client->id, $proprietaireClient->id))), QueryException::class, self::refus(GardesDesCabinets::INVITATIONS, 'seul un cabinet d\'expertise comptable invite une entreprise'))
5. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('invitations_cabinet')->where('id', $id)->update(['etat' => 'expiree'])), QueryException::class, $sansDateOuDateSansFin)
6. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('invitations_cabinet')->where('id', $id)->update(['close_le' => now()])), QueryException::class, $sansDateOuDateSansFin)
7. $this->assertSame('expiree', DB::table('invitations_cabinet')->value('etat'))
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_transitions_permises_passent`

- **Ligne** : 305
- **Sort** : garder
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : préparation : setUp ; aides : `cabinetEtClient()`, `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `GARDES`.
- **Geste** : `DB::table('liens_cabinet')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (8) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ GardesDesCabinetsEnBaseTest::cabinetEtClient() → TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ GardesDesCabinetsEnBaseTest::cabinetEtClient() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ GardesDesCabinetsEnBaseTest::cabinetEtClient() → TestCase::ouvrirUneSociete()
4. $this->assertSame(['termine', 'refuse', 'retire', 'expire'], DB::table('liens_cabinet')->orderBy('id')->pluck('etat')->all())
5. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
6. $this->assertSame([['termine', null], ['actif', $cabinet->id]], DB::table('liens_cabinet')->whereIn('id', [$terminee, $rattachee])->orderBy('id')->get(['etat', 'cabinet_id'])->map(fn (object $lien): array => [$lien->etat, $lien->cabinet_id])->all())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_une_declaration_avec_un_cabinet_sans_siren_ou_vers_son_propre_siren`

- **Ligne** : 333
- **Sort** : garder
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : préparation : setUp ; aides : `cabinetEtClient()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `GARDES`.
- **Geste** : `DB::table('liens_cabinet')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (11) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ GardesDesCabinetsEnBaseTest::cabinetEtClient() → TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ GardesDesCabinetsEnBaseTest::cabinetEtClient() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ GardesDesCabinetsEnBaseTest::cabinetEtClient() → TestCase::ouvrirUneSociete()
4. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('liens_cabinet')->insert([...$declaration, 'cabinet_id' => $cabinet->id])), QueryException::class, self::refus(GardesDesCabinets::LIENS, 'une déclaration en attente n\'a pas encore de cabinet'))
5. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('liens_cabinet')->insert([...$declaration, 'siren_cabinet' => null])), QueryException::class, self::refus(GardesDesCabinets::LIENS, 'seule une déclaration du client porte le SIREN de son cabinet'))
6. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('liens_cabinet')->insert([...$declaration, 'siren_cabinet' => $client->siren])), QueryException::class, self::refus(GardesDesCabinets::LIENS, 'une société ne déclare pas son propre SIREN'))
7. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('liens_cabinet')->insert([...$this->lien($client->id, $cabinet->id), 'cabinet_id' => null])), QueryException::class, self::refus(GardesDesCabinets::LIENS, 'seule une déclaration du client, en attente ou terminée sans rattachement, n\'a pas de cabinet'))
8. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('liens_cabinet')->insert([...$declaration, 'etat' => 'actif', 'cabinet_id' => $cabinet->id])), QueryException::class, GardesDesCabinets::LIENS)
9. $this->assertSame(1, DB::table('liens_cabinet')->where('etat', 'declare')->count())
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_une_declaration_dans_un_cabinet`

- **Ligne** : 348
- **Sort** : garder
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : préparation : setUp ; aides : `cabinetEtClient()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `GARDES`.
- **Geste** : `DB::table('liens_cabinet')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ GardesDesCabinetsEnBaseTest::cabinetEtClient() → TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ GardesDesCabinetsEnBaseTest::cabinetEtClient() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ GardesDesCabinetsEnBaseTest::cabinetEtClient() → TestCase::ouvrirUneSociete()
4. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('liens_cabinet')->insert($this->declaration($cabinet->id))), QueryException::class, self::refus(GardesDesCabinets::LIENS, 'un cabinet d\'expertise comptable n\'est jamais le client d\'un cabinet'))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_une_declaration_dans_une_societe_qui_attend_son_code`

- **Ligne** : 355
- **Sort** : garder
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : préparation : setUp ; aides : `inscrireUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `GARDES`.
- **Geste** : `DB::table('liens_cabinet')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('liens_cabinet')->insert($this->declaration($enAttente->id))), QueryException::class, self::refus(GardesDesCabinets::LIENS, 'seule une société validée déclare son expert-comptable'))
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_qu_une_declaration_prenne_fin_ou_se_rattache_avec_un_compte_d_expert_comptable_ouvert`

- **Ligne** : 362
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `GARDES`.
- **Geste** : `$this->declarerSonExpertComptable($magasin)` ; `DB::table('liens_cabinet')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('liens_cabinet')->where('id', $declaration)->update(['etat' => 'termine', 'termine_le' => now()])), QueryException::class, self::refus(GardesDesCabinets::DECLARATION_SANS_COMPTE_OUVERT, 'les comptes de l\'expert-comptable de la société se retirent avant que sa déclaration prenne fin ou se rattache'))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_un_compte_attache_qui_n_est_pas_expert_comptable_ou_a_une_declaration_terminee`

- **Ligne** : 371
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `GARDES`.
- **Geste** : `$this->declarerSonExpertComptable($magasin)` ; `DB::table('comptes_expert_comptable')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('comptes_expert_comptable')->insert([...$ligne, 'user_id' => $vendeur->id])), QueryException::class, self::refus(GardesDesCabinets::COMPTES_EXPERT_COMPTABLE, 'seul un compte d\'expert-comptable de la société s\'attache à une déclaration'))
3. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('comptes_expert_comptable')->where('user_id', $expert->id)->update(['lien_id' => $declaration + 1000])), QueryException::class)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_qu_un_compte_prenne_ou_quitte_le_role_d_expert_comptable`

- **Ligne** : 383
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `administrateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `GARDES`.
- **Geste** : `$this->declarerSonExpertComptable($magasin)` ; `DB::table('users')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('users')->where('id', $expert->id)->update(['role_societe' => 'administrateur'])), QueryException::class, self::refus(GardesDesCabinets::EXPERT_COMPTABLE_DE_SA_DECLARATION, 'le rôle d\'expert-comptable de la société ne se prend ni ne se quitte'))
3. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('users')->where('id', $administrateur->id)->update(['role_societe' => 'expert_comptable', 'email' => 'x@example.test'])), QueryException::class, self::refus(GardesDesCabinets::EXPERT_COMPTABLE_DE_SA_DECLARATION, 'le rôle d\'expert-comptable de la société ne se prend ni ne se quitte'))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_un_expert_comptable_ouvert_sans_adresse_mais_pas_un_compte_retire`

- **Ligne** : 393
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `GARDES`.
- **Geste** : `$this->declarerSonExpertComptable($magasin)` ; `DB::table('users')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('users')->where('id', $expert->id)->update(['email' => null])), QueryException::class, self::refus(GardesDesCabinets::EXPERT_COMPTABLE_DE_SA_DECLARATION, 'un expert-comptable de la société a une adresse tant que son compte n\'est pas retiré, où partent les liens de son mot de passe'))
3. $this->assertNull(DB::table('users')->where('id', $expert->id)->value('email'))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_un_lien_du_mot_de_passe_sans_echeance_ou_hors_d_une_declaration_en_attente`

- **Ligne** : 404
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `GARDES`.
- **Geste** : `$this->declarerSonExpertComptable($magasin)` ; `DB::table('comptes_expert_comptable')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('comptes_expert_comptable')->where('user_id', $expert->id)->update(['jeton_expire_le' => null])), QueryException::class, self::refus(GardesDesCabinets::COMPTES_EXPERT_COMPTABLE, 'un lien du mot de passe a toujours son échéance'))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_d_effacer_ou_de_changer_la_date_du_premier_mot_de_passe_choisi`

- **Ligne** : 412
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-05 10:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `GARDES`.
- **Geste** : `DB::table('comptes_expert_comptable')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('comptes_expert_comptable')->where('user_id', $expert->id)->update(['mot_de_passe_choisi_le' => $date])), QueryException::class, self::refus(GardesDesCabinets::COMPTES_EXPERT_COMPTABLE, 'la date du premier mot de passe choisi ne change plus'))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_la_suppression_d_un_compte_attache_a_une_declaration`

- **Ligne** : 423
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `GARDES`.
- **Geste** : `$this->declarerSonExpertComptable($magasin)` ; `DB::table('comptes_expert_comptable')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('comptes_expert_comptable')->where('user_id', $expert->id)->delete()), QueryException::class)
3. $this->assertSame(1, DB::table('comptes_expert_comptable')->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_une_declaration_a_cote_d_un_lien_actif_ou_d_une_autre_declaration`

- **Ligne** : 432
- **Sort** : garder
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : préparation : setUp ; aides : `cabinetEtClient()`, `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `GARDES`.
- **Geste** : `DB::table('liens_cabinet')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (9) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ GardesDesCabinetsEnBaseTest::cabinetEtClient() → TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ GardesDesCabinetsEnBaseTest::cabinetEtClient() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ GardesDesCabinetsEnBaseTest::cabinetEtClient() → TestCase::ouvrirUneSociete()
4. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('liens_cabinet')->insert($this->declaration($client->id))), QueryException::class, 'liens_cabinet_un_cabinet_par_client')
5. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
6. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('liens_cabinet')->insert([...$this->declaration($autreClient->id), 'siren_cabinet' => '000000935'])), QueryException::class, 'liens_cabinet_un_cabinet_par_client')
7. $this->assertSame(['declare', 'demande_par_le_cabinet'], DB::table('liens_cabinet')->where('societe_id', $autreClient->id)->orderBy('id')->pluck('etat')->all())
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_de_rattacher_une_declaration_a_un_cabinet_d_un_autre_siren`

- **Ligne** : 449
- **Sort** : garder
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : préparation : setUp ; aides : `cabinetEtClient()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `GARDES`.
- **Geste** : `DB::table('liens_cabinet')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (8) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ GardesDesCabinetsEnBaseTest::cabinetEtClient() → TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ GardesDesCabinetsEnBaseTest::cabinetEtClient() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ GardesDesCabinetsEnBaseTest::cabinetEtClient() → TestCase::ouvrirUneSociete()
4. $this->assertNotSame('000000927', $cabinet->siren)
5. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('liens_cabinet')->where('id', $declaration)->update(['etat' => 'actif', 'cabinet_id' => $cabinet->id, 'actif_depuis' => now()])), QueryException::class, self::refus(GardesDesCabinets::LIENS, 'une déclaration ne se rattache qu\'au cabinet de son SIREN'))
6. $this->assertSame(['declare', null], [DB::table('liens_cabinet')->where('id', $declaration)->value('etat'), DB::table('liens_cabinet')->where('id', $declaration)->value('cabinet_id')])
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_de_rattacher_une_declaration_a_un_cabinet_non_verifie`

- **Ligne** : 465
- **Sort** : garder
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : préparation : setUp, DataProvider ; aides : `cabinetEtClient()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `GARDES`.
- **Geste** : `DB::table('liens_cabinet')` ; `DB::table($table)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (7) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ GardesDesCabinetsEnBaseTest::cabinetEtClient() → TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ GardesDesCabinetsEnBaseTest::cabinetEtClient() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ GardesDesCabinetsEnBaseTest::cabinetEtClient() → TestCase::ouvrirUneSociete()
4. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('liens_cabinet')->where('id', $declaration)->update(['etat' => 'actif', 'cabinet_id' => $cabinet->id, 'actif_depuis' => now()])), QueryException::class, self::refus(GardesDesCabinets::LIENS, 'un lien ne devient actif qu\'avec un cabinet vérifié, actif et vérifié à l\'Ordre'))
5. $this->assertSame('declare', DB::table('liens_cabinet')->where('id', $declaration)->value('etat'))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_correction_du_siren_du_client_ne_bloque_pas_la_fin_de_sa_declaration`

- **Ligne** : 494
- **Sort** : garder
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : préparation : setUp ; aides : `inscrireUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `GARDES`.
- **Geste** : `$this->saisirLeCodeDuCourrier($client)` ; `DB::table('liens_cabinet')` ; `app(RepertoireSirene::class)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::corrigerLeSirenParLEditeur() → TestCase::codeDuCourrier()
3. $this->assertSame('000000927', $corrigee->siren)
4. $this->assertSame('termine', DB::table('liens_cabinet')->where('id', $declaration)->value('etat'))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_de_changer_le_siren_declare_l_origine_ou_le_cabinet_d_un_lien`

- **Ligne** : 508
- **Sort** : garder
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : préparation : setUp ; aides : `cabinetEtClient()`, `ouvrirUnCabinet()`, `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `GARDES`.
- **Geste** : `DB::table('liens_cabinet')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (15) :

~~~~~
1. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ GardesDesCabinetsEnBaseTest::cabinetEtClient() → TestCase::ouvrirUnCabinet()
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ GardesDesCabinetsEnBaseTest::cabinetEtClient() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ GardesDesCabinetsEnBaseTest::cabinetEtClient() → TestCase::ouvrirUneSociete()
4. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
5. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
6. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('liens_cabinet')->where('id', $declaration)->update(['siren_cabinet' => '000000935'])), QueryException::class, $fixe)
7. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('liens_cabinet')->where('id', $declaration)->update(['origine' => 'invitation', 'siren_cabinet' => null])), QueryException::class, GardesDesCabinets::LIENS)
8. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('liens_cabinet')->where('id', $declaration)->update(['etat' => 'termine', 'termine_le' => now(), 'cabinet_id' => $cabinet->id])), QueryException::class, $cabinetFixe)
9. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
10. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('liens_cabinet')->where('id', $actif)->update(['cabinet_id' => $autreCabinet->id])), QueryException::class, $cabinetFixe)
11. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('liens_cabinet')->where('id', $actif)->update(['origine' => 'demande_du_cabinet'])), QueryException::class, $fixe)
12. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('liens_cabinet')->where('id', $actif)->update(['siren_cabinet' => $cabinet->siren])), QueryException::class, GardesDesCabinets::LIENS)
13. $this->assertSame([['000000927', null], [null, $cabinet->id]], DB::table('liens_cabinet')->orderBy('id')->get(['siren_cabinet', 'cabinet_id'])->map(fn (object $lien): array => [$lien->siren_cabinet, $lien->cabinet_id])->all())
14. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
15. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_de_rouvrir_un_compte_d_expert_comptable_dont_la_declaration_n_est_plus_en_attente`

- **Ligne** : 529
- **Sort** : adapter
- **Module** : 13
- **Clé** : à reprendre par le module 13
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `GARDES`.
- **Geste** : `$this->declarerSonExpertComptable($magasin)` ; `DB::table('comptes_expert_comptable')` ; `DB::table('users')` ; `DB::table('liens_cabinet')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('users')->where('id', $expert->id)->update(['statut' => $statut])), QueryException::class, self::refus(GardesDesCabinets::EXPERT_COMPTABLE_DE_SA_DECLARATION, 'un compte d\'expert-comptable de la société n\'est ouvert que tant que sa déclaration est en attente'))
3. $this->assertSame('retire', DB::table('users')->where('id', $expert->id)->value('statut'))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
