# `tests/Feature/CaisseSecurisee/TraceEvenementTest.php`

- **Sort du fichier** : adapter
- **Module** : 6 (5)
- **Objet** : Caisse sécurisée : registre, signature, JET, intégrité.
- **Tests** : 5 ; **assertions** (développées dans les aides) : 22 ; sorts : adapter 5

## `test_une_trace_ne_se_modifie_jamais`

- **Ligne** : 78
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('traces_evenements')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('traces_evenements')->where('enregistrement_fiscal_id', $trace->getKey())->update(['ip' => '198.51.100.1'])), QueryException::class, 'traces_evenements : modification refusée',)
2. $this->assertSame(['203.0.113.7', '203.0.113.7'], DB::table('traces_evenements')->orderBy('enregistrement_fiscal_id')->pluck('ip')->all())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_trace_ne_se_reecrit_pas_par_une_insertion_qui_la_remplace`

- **Ligne** : 100
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::statement($remplacement, [$trace->getKey(), $trace->magasin_id, '0.0.0.0', 'falsifié', Instant::enBase(self::enUtc('2000-01-01 00:00:00')), Insta…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::statement($remplacement, [$trace->getKey(), $trace->magasin_id, '0.0.0.0', 'falsifié', Instant::enBase(self::enUtc('2000-01-01 00:00:00')), Instant::enBase(self::enUtc('2000-01-01 00:00:00'))])), QueryException::class, 'traces_evenements : modification refusée',)
2. $this->assertSame('203.0.113.7', $avant['ip'])
3. $this->assertSame($avant, $ligne())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_trace_ne_s_efface_pas_avant_son_expiration`

- **Ligne** : 120
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('traces_evenements')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('traces_evenements')->where('enregistrement_fiscal_id', $trace->getKey())->delete()), QueryException::class, 'traces_evenements : suppression refusée avant expiration',)
2. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('traces_evenements')->truncate()), QueryException::class, 'traces_evenements : ',)
3. $this->assertDatabaseHas('traces_evenements', ['enregistrement_fiscal_id' => $trace->getKey()])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_trace_expiree_s_efface`

- **Ligne** : 139
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('traces_evenements')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame(1, $effacees)
2. $this->assertModelExists($evenement)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_trace_expire_apres_la_duree_de_conservation_reglee`

- **Ligne** : 155
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinActif()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame($enUtc($attendu), $obtenu === null ? null : $enUtc($obtenu), $message) ⟵ TestCase::assertMemeInstant()
2. $this->assertMemeInstant(self::enUtc('2027-04-09 08:00:00'), $evenement->trace->expire_le)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
