# `tests/Feature/CaisseSecurisee/VerifierIntegriteFiscaleTest.php`

- **Sort du fichier** : adapter
- **Module** : 6 (10)
- **Objet** : Caisse sécurisée : registre, signature, JET, intégrité.
- **Tests** : 10 ; **assertions** (développées dans les aides) : 57 ; sorts : adapter 9, garder 1

## `test_un_registre_intact_fait_reussir_la_commande_qui_inscrit_son_controle`

- **Ligne** : 75
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinQuiAVendu()` ; horloge : `$this->travelTo(self::aParis('2026-10-02 03:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->artisan('caisse:verifier')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. ->expectsTable(['Magasin', 'Vérification', 'Enregistrements vérifiés', 'Anomalies'], [['Boutique Lefèvre', 'Complète', '3', 'Aucune']])
2. ->expectsOutputToContain('Intégrité de la caisse sécurisée vérifiée : aucune anomalie.')
3. ->assertSuccessful()
4. $this->assertCount(1, $controles)
5. $this->assertSame(['commande', 'conforme'], [$controles[0]['declenchement'], $controles[0]['resultat']])
6. $this->assertNull(EnregistrementFiscal::query()->withoutGlobalScopes()->where('magasin_id', $magasin->id)->where('type', '280')->sole()->operateur_id)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_moindre_anomalie_fait_echouer_la_commande_et_l_affiche`

- **Ligne** : 91
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinQuiAVendu()` ; horloge : `$this->travelTo(self::aParis('2026-10-02 03:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('sequences_documents')` ; `$this->artisan('caisse:verifier')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. ->expectsOutputToContain('Boutique Lefèvre [95] Série TK-LYON1-2026- : 1 numéro(s) attribué(s) sans document : TK-LYON1-2026-000002.')
2. ->expectsOutputToContain('Intégrité de la caisse sécurisée : 1 magasin(s) en défaut.')
3. ->assertFailed()
4. $this->assertSame('anomalies', $this->controlesDe($magasin)[0]['resultat'])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_ticket_z_ajoute_par_une_requete_directe_fait_echouer_la_verification`

- **Ligne** : 110
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinQuiAVendu()` ; horloge : `$this->travelTo(self::aParis('2026-10-02 03:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->artisan('caisse:verifier', ['--complet' => true])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. ->expectsOutputToContain("Boutique Lefèvre [90] {$message}")
2. ->assertFailed()
3. $this->assertSame([['controle' => 'cloture', 'message' => $message, 'cloture_id' => DB::table('clotures_caisse')->where('magasin_id', $magasin->id)->value('id'), 'numero' => 'Z-LYON1-2026-000001']], EnregistrementFiscal::query() ->withoutGlobalScopes() ->where('magasin_id', $magasin->id) ->where('chaine', ChaineFiscale::Evenement->value) ->where('type', '90') ->get() ->map(static fn (EnregistrementFiscal $anomalie): array => $anomalie->contenuSigne()['donnees']['details']) ->all())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_commande_ne_liste_que_les_cent_premieres_anomalies_d_un_magasin`

- **Ligne** : 137
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinQuiAVendu()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `DB::transaction(function (): void { foreach (range(1, 102) as $export) { app(RegistreFiscal::class)->journaliser(CodeEvenement::ExportDeDonnees, ['ex…` ; `app(RegistreFiscal::class)` ; `$this->artisan('caisse:verifier')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. ->expectsOutputToContain('Boutique Lefèvre [90] Enregistrement n° 98 du journal des événements')
2. ->expectsOutputToContain('Boutique Lefèvre : et 5 autre(s) anomalie(s).')
3. ->assertFailed()
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_commande_ne_verifie_que_le_magasin_designe`

- **Ligne** : 164
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinQuiAVendu()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('sequences_documents')` ; `$this->artisan('caisse:verifier', ['magasin' => $magasinA->uuid])` ; `$this->artisan('caisse:verifier', ['magasin' => (string) $magasinA->id])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. ->assertSuccessful()
2. ->assertSuccessful()
3. $this->assertCount(2, $this->controlesDe($magasinA))
4. $this->assertSame($registreDeB, DB::table('enregistrements_fiscaux')->where('magasin_id', $magasinB->id)->count())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_magasin_inconnu_fait_echouer_la_commande`

- **Ligne** : 178
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->artisan('caisse:verifier', ['magasin' => 'inconnu'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. ->expectsOutputToContain('Aucun magasin « inconnu ».')
2. ->assertFailed()
3. $this->assertDatabaseCount('enregistrements_fiscaux', 0)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_magasin_sans_donnees_fiscales_n_est_pas_verifie`

- **Ligne** : 191
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin` ; aides : `magasinQuiAVendu()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->artisan('caisse:verifier')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. ->assertSuccessful()
2. $this->assertSame(0, DB::table('enregistrements_fiscaux')->where('magasin_id', $magasinSansVente->id)->count())
3. $this->assertCount(1, $this->controlesDe($magasinQuiAVendu))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_verification_planifiee_est_complete_au_jour_du_magasin_et_incrementale_les_autres_jours`

- **Ligne** : 206
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinQuiAVendu()` ; horloge : `$this->travelTo(self::aParis('2026-10-02 03:00:00'))` ; `$this->travelTo(self::aParis('2026-10-03 03:00:00'))` ; `$this->travelTo(self::aParis('2026-10-04 03:00:00'))` ; `$this->travelTo(self::aParis('2026-11-03 03:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->artisan('caisse:verifier')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. ->assertSuccessful()
2. ->assertSuccessful()
3. ->assertSuccessful()
4. ->assertSuccessful()
5. $this->assertSame(['complete', 'complete', 'incrementale', 'complete'], array_column($this->controlesDe($magasin), 'verification'))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_complet_verifie_tout_le_registre_quel_que_soit_le_jour`

- **Ligne** : 222
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasinQuiAVendu()` ; horloge : `$this->travelTo(self::aParis('2026-10-02 03:00:00'))` ; `$this->travelTo(self::aParis('2026-10-04 03:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->artisan('caisse:verifier')` ; `$this->artisan('caisse:verifier', ['--complet' => true])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. ->assertSuccessful()
2. ->assertSuccessful()
3. $this->assertSame(['complete', 'complete'], array_column($this->controlesDe($magasin), 'verification'))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_verification_part_chaque_nuit_a_3_heures_heure_de_paris`

- **Ligne** : 237
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : `$this->travelTo(self::enUtc('2026-10-15 01:00:00'))` ; `$this->travelTo(self::enUtc('2026-10-15 03:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->artisan('schedule:list')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. ->assertSuccessful()
2. $this->assertTrue($this->verificationDue())
3. $this->assertFalse($this->verificationDue())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
