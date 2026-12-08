# `tests/Feature/CaisseSecurisee/ProtectionDesTablesTest.php`

- **Sort du fichier** : adapter
- **Module** : 6 (2)
- **Objet** : Caisse sécurisée : registre, signature, JET, intégrité.
- **Tests** : 2 ; **assertions** (développées dans les aides) : 10 ; sorts : adapter 2

## `test_chaque_table_protegee_refuse_d_etre_videe`

- **Ligne** : 68
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `SANS_SUPPRESSION`, `EFFACEES_APRES_EXPIRATION`, `EFFACEES_APRES_CONSERVATION`, `EN_AJOUT_SEUL`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table($table)->truncate()), QueryException::class, $refus)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_chaque_table_protegee_refuse_selon_sa_protection_de_modifier_ou_d_effacer_une_ligne`

- **Ligne** : 85
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `uneLigneDeChaqueTableProtegee()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `EN_AJOUT_SEUL`, `SANS_SUPPRESSION`, `EFFACEES_APRES_EXPIRATION`, `EFFACEES_APRES_CONSERVATION`.
- **Geste** : `DB::table($table)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ProtectionDesTablesTest::uneLigneDeChaqueTableProtegee() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ ProtectionDesTablesTest::uneLigneDeChaqueTableProtegee() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ ProtectionDesTablesTest::uneLigneDeChaqueTableProtegee() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertSame([...array_combine(self::EN_AJOUT_SEUL, array_map(static fn (string $table): array => ['modification' => "{$table} : table en ajout seul, modification refusée", 'suppression' => "{$table} : table en ajout seul, suppression refusée"], self::EN_AJOUT_SEUL)), ...array_combine(self::SANS_SUPPRESSION, array_map(static fn (string $table): array => ['modification' => null, 'suppression' => "{$table} : suppression définitive refusée"], self::SANS_SUPPRESSION)), ...array_combine(self::EFFACEES_APRES_EXPIRATION, array_map(static fn (string $table): array => ['modification' => "{$table} : modification refusée", 'suppression' => "{$table} : suppression refusée avant expiration"], self::EFFACEES_APRES_EXPIRATION)), ...array_combine(self::EFFACEES_APRES_CONSERVATION, array_map(static fn (string $table): array => ['modification' => null, 'suppression' => "{$table} : suppression refusée avant la fin de la conservation"], self::EFFACEES_APRES_CONSERVATION)),], $refus)
5. $this->assertSame($avant, array_map(static fn (array $ligne): array => (array) DB::table($ligne[0])->where($ligne[1], $ligne[2])->sole(), $lignes))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
