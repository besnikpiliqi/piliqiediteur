# `tests/Feature/CaisseSecurisee/PurgerTracesTest.php`

- **Sort du fichier** : adapter
- **Module** : 6 (2)
- **Objet** : Caisse sécurisée : registre, signature, JET, intégrité.
- **Tests** : 2 ; **assertions** (développées dans les aides) : 13 ; sorts : adapter 2

## `test_les_traces_de_plus_d_un_an_sont_effacees`

- **Ligne** : 64
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin` ; horloge : `$this->travelTo(self::aParis('2025-03-02 04:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->artisan('app:purger-traces')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. ->expectsOutput('4 trace(s) technique(s) effacée(s).')
2. ->assertSuccessful()
3. $this->assertSame([$recente->id], $this->evenementsTraces())
4. $this->assertSame([$ancienneDeLyon->id, $ancienneDeNantes->id, $recente->id], EnregistrementFiscal::query()->withoutGlobalScope(MagasinScope::class)->whereKey([$ancienneDeLyon->id, $ancienneDeNantes->id, $recente->id])->orderBy('id')->pluck('id')->all(),)
5. Log::shouldHaveReceived('info')->with('Traces techniques expirées effacées.', ['nombre' => 4])->once()
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_trace_qui_n_a_expire_qu_a_l_heure_de_l_application_attend_sans_faire_echouer_la_purge`

- **Ligne** : 94
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin` ; horloge : `$this->travelTo($this->maintenantSelonLaBase()->addHour())` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set($magasin)` ; `$this->artisan('app:purger-traces')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. ->expectsOutput('1 trace(s) technique(s) effacée(s).')
2. ->assertSuccessful()
3. $this->assertSame([$presqueExpiree->getKey()], $this->evenementsTraces())
4. $this->assertModelMissing($ancienne)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
