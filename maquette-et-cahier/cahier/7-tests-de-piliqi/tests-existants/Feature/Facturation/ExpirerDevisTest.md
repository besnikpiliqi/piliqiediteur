# `tests/Feature/Facturation/ExpirerDevisTest.php`

- **Sort du fichier** : adapter
- **Module** : 7 (7)
- **Objet** : Devis, envois, relances, preuves d'opération et ventes hors de France.
- **Tests** : 7 ; **assertions** (développées dans les aides) : 40 ; sorts : adapter 6, garder 1

## `test_un_devis_envoye_expire_le_lendemain_du_dernier_jour_de_sa_validite`

- **Ligne** : 29
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Magasin` ; horloge : `$this->travelTo(self::aParis('2026-10-01 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 00:30:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->artisan('app:expirer-devis')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. ->expectsOutputToContain('1 devis expiré(s).')
2. ->assertSuccessful()
3. $this->assertDatabaseHas('devis', ['id' => $echuHier->id, 'statut' => 'expire'])
4. $this->assertDatabaseHas('devis', ['id' => $valableAujourdHui->id, 'statut' => 'envoye'])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_seuls_les_devis_envoyes_expirent`

- **Ligne** : 49
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Magasin` ; horloge : `$this->travelTo(self::aParis('2026-10-01 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 00:30:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(AccepterDevisAction::class)` ; `->handle(self::auteur(), $this->devisEnvoye($magasin, '2026-10-08'))` ; `$this->artisan('app:expirer-devis')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. ->assertSuccessful()
2. $this->assertDatabaseHas('devis', ['id' => $brouillon->id, 'statut' => 'brouillon'])
3. $this->assertDatabaseHas('devis', ['id' => $accepte->id, 'statut' => 'accepte'])
4. $this->assertDatabaseHas('devis', ['id' => $sansValidite->id, 'statut' => 'envoye'])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_passage_d_un_magasin_ne_touche_pas_aux_devis_d_un_autre`

- **Ligne** : 69
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Magasin` ; horloge : `$this->travelTo(self::aParis('2026-10-01 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 00:30:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(ExpirerLesDevisAction::class)` ; `->handle($magasinA)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame(1, $expires)
2. $this->assertDatabaseHas('devis', ['id' => $devisDeA->id, 'statut' => 'expire'])
3. $this->assertDatabaseHas('devis', ['id' => $devisDeB->id, 'statut' => 'envoye'])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_passage_pour_un_autre_magasin_que_celui_du_contexte_ne_touche_a_rien`

- **Ligne** : 90
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Magasin` ; horloge : `$this->travelTo(self::aParis('2026-10-01 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 00:30:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(ExpirerLesDevisAction::class)` ; `->handle($magasinB)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame(0, $expires)
2. $this->assertDatabaseHas('devis', ['id' => $devisDeA->id, 'statut' => 'envoye'])
3. $this->assertDatabaseHas('devis', ['id' => $devisDeB->id, 'statut' => 'envoye'])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_magasin_suspendu_est_traite`

- **Ligne** : 110
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Magasin` ; horloge : `$this->travelTo(self::aParis('2026-10-01 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 00:30:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->artisan('app:expirer-devis')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. ->assertSuccessful()
2. $this->assertDatabaseHas('devis', ['id' => $devis->id, 'statut' => 'expire'])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_panne_d_un_magasin_n_empeche_pas_d_expirer_les_devis_des_autres`

- **Ligne** : 127
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `Magasin` ; horloge : `$this->travelTo(self::aParis('2026-10-01 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 00:30:00'))` ; `$this->travelTo(self::aParis('2026-10-10 00:30:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->artisan('app:expirer-devis')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. ->expectsOutputToContain('1 devis expiré(s).')
2. ->expectsOutputToContain('1 magasin(s) en échec, repris au prochain passage.')
3. ->assertFailed()
4. Exceptions::assertReported(RuntimeException::class)
5. $this->assertDatabaseHas('devis', ['id' => $autreDevis->id, 'statut' => 'expire'])
6. $this->assertDatabaseHas('devis', ['id' => $devisEnPanne->id, 'statut' => 'envoye'])
7. ->assertSuccessful()
8. $this->assertDatabaseHas('devis', ['id' => $devisEnPanne->id, 'statut' => 'expire'])
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_expiration_des_devis_part_a_00_h_30_heure_de_paris`

- **Ligne** : 166
- **Sort** : garder
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : horloge : `$this->travelTo(self::enUtc('2026-10-08 22:30:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->artisan('schedule:list')` ; `app(Schedule::class)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. ->assertSuccessful()
2. $this->assertTrue($evenementsDus->contains(fn (Event $evenement): bool => str_contains((string) $evenement->command, 'app:expirer-devis')))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
