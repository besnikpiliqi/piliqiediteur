# `tests/Feature/Charges/GardesDesChargesEnBaseTest.php`

- **Sort du fichier** : adapter
- **Module** : 10 (5)
- **Objet** : Charges et TVA de la société.
- **Tests** : 5 ; **assertions** (développées dans les aides) : 46 ; sorts : adapter 5

## `test_une_charge_validee_ne_s_efface_ni_ne_s_ecrit_hors_d_une_correction`

- **Ligne** : 46
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->deposer($this->proprietaire, $this->societe)` ; `app(ValiderUneChargeAction::class)` ; `->handle($this->proprietaire, $this->societe, $charge->uuid)` ; `DB::table('charges')` ; `DB::table('lignes_de_charge')` ; `DB::table('pieces_de_charge')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (14) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('charges')->where('id', $charge->id)->delete()), QueryException::class, 'charges_validee_jamais_effacee')
3. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('charges')->where('id', $charge->id)->update(['total_ht' => 1])), QueryException::class, 'charges_validee_figee')
4. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('charges')->where('id', $charge->id)->update(['etat' => 'a_valider', 'validee_par' => null, 'validee_le' => null, 'validee_par_compte' => null, 'validee_par_nom' => null])), QueryException::class, 'charges_validee_figee')
5. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('charges')->where('id', $charge->id)->update(['corrections' => 1, 'validee_par' => 'cabinet'])), QueryException::class, 'charges_validee_figee')
6. $this->assertTrue(DB::table('charges')->where('id', $charge->id)->update(['corrections' => 1, 'total_ht' => 1]) === 1)
7. $this->assertNotNull($ligne)
8. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('lignes_de_charge')->where('id', $ligne->id)->update(['ht' => 2])), QueryException::class, 'lignes_de_charge_d_une_charge_validee')
9. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('lignes_de_charge')->insert([...(array) $ligne, 'id' => null, 'taux' => 1000, 'version' => 0])), QueryException::class, 'lignes_de_charge_d_une_charge_validee')
10. $this->assertNotNull($piece)
11. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('pieces_de_charge')->where('id', $piece->id)->delete()), QueryException::class, 'pieces_de_charge_effacees_avant_la_validation')
12. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('pieces_de_charge')->where('id', $piece->id)->update(['nom' => 'autre.pdf'])), QueryException::class, 'pieces_de_charge_jamais_modifiees')
13. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
14. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_lignes_d_une_charge_validee_ne_s_ecrivent_que_dans_sa_correction`

- **Ligne** : 73
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->deposer($this->proprietaire, $this->societe)` ; `app(ValiderUneChargeAction::class)` ; `->handle($this->proprietaire, $this->societe, $charge->uuid)` ; `DB::table('lignes_de_charge')` ; `DB::table('charges')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertNotNull($ligne)
3. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('lignes_de_charge')->insert([...(array) $ligne, 'id' => null, 'taux' => 1000, 'version' => 0])), QueryException::class, 'lignes_de_charge_d_une_charge_validee')
4. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('lignes_de_charge')->where('id', $ligne->id)->delete()), QueryException::class, 'lignes_de_charge_d_une_charge_validee')
5. $this->assertSame(1, DB::table('lignes_de_charge')->where('charge_id', $charge->id)->count())
6. $this->assertSame(1, DB::table('lignes_de_charge')->where('id', $ligne->id)->delete())
7. $this->assertTrue(DB::table('lignes_de_charge')->insert(array_diff_key([...(array) $ligne, 'version' => 1], ['id' => true])))
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_avant_sa_validation_une_charge_n_a_aucune_correction`

- **Ligne** : 89
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->deposer($this->proprietaire, $this->societe)` ; `DB::table('charges')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('charges')->where('id', $charge->id)->update(['corrections' => 1])), QueryException::class, 'charges_validee_figee')
3. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('charges')->where('id', $charge->id)->update(['etat' => 'validee'])), QueryException::class, 'charges_validee_avec_sa_validation')
4. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('charges')->where('id', $charge->id)->update(['etat' => 'renvoyee'])), QueryException::class, 'charges_renvoyee_avec_son_mot')
5. $this->assertSame(1, DB::table('charges')->where('id', $charge->id)->update(['total_ht' => 5]))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_charge_validee_a_sa_piece_et_une_charge_a_valider_ses_chiffres`

- **Ligne** : 99
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->deposer($this->proprietaire, $this->societe, $this->saisie(champs: ['numero_piece' => 'S-1']), avecLaPiece: false)` ; `$this->deposer($this->proprietaire, $this->societe, $this->saisie('piliqi:gaz', champs: ['numero_piece' => 'G-1']))` ; `DB::statement('SET CONSTRAINTS '.GardesDesCharges::COHERENTE.', '.GardesDesCharges::COHERENTE.'_lignes IMMEDIATE')` ; `DB::table('charges')` ; `DB::table('lignes_de_charge')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('charges')->where('id', $sansPiece->id)->update($validation)), QueryException::class, GardesDesCharges::COHERENTE)
3. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('lignes_de_charge')->where('charge_id', $avecPiece->id)->delete()), QueryException::class, GardesDesCharges::COHERENTE)
4. $this->assertSame(1, DB::table('charges')->where('id', $avecPiece->id)->update($validation))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_charge_n_existe_ni_dans_un_cabinet_ni_dans_un_magasin_inconnu_ou_d_une_autre_societe`

- **Ligne** : 117
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `ouvrirUnCabinet()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->deposer($this->proprietaire, $this->societe)` ; `app(TenantContext::class)` ; `DB::table('charges')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
5. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('charges')->insert($copie(['societe_id' => $cabinet->id, 'magasin_id' => null]))), QueryException::class, 'jamais dans un cabinet')
6. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('charges')->insert($copie(['magasin_id' => $inconnu]))), QueryException::class, 'charges_societe_id_magasin_id_foreign')
7. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('charges')->insert($copie(['magasin_id' => $autreMagasin->id]))), QueryException::class, 'charges_societe_id_magasin_id_foreign')
8. $this->assertSame($avant, DB::table('charges')->count())
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
