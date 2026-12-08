# `tests/Feature/Demonstration/ClesDeLaDemonstrationTest.php`

- **Sort du fichier** : retirer
- **Module** : 19 (4)
- **Objet** : Site de démonstration (copies, bases modèles, lien, messages signés) : supprimé par le premier lot.
- **Tests** : 4 ; **assertions** (développées dans les aides) : 19 ; sorts : retirer 4

## `test_une_copie_marque_son_registre_et_son_emetteur_et_entre_en_mode_d_entrainement`

- **Ligne** : 34
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : horloge : `$this->travelTo(self::aParis('2026-11-16 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `DB::transaction(fn (): EnregistrementFiscal => app(RegistreFiscal::class)->journaliser(CodeEvenement::ExportDeDonnees, ['export' => 'essai']))` ; `app(RegistreFiscal::class)` ; `app(VerifierIntegriteAction::class)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (7) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $this->assertSame(['260', '100'], array_slice($lu['types'], 0, 2), 'Le registre d\'un magasin de la copie s\'ouvre en mode d\'entraînement (JET 100).')
3. $this->assertSame('110', $lu['types'][array_key_last($lu['types'])], 'L\'export écrit dans la copie est son dernier enregistrement.')
4. $this->assertSame(array_fill(0, count($lu['marques']), true), $lu['marques'], 'Chaque en-tête signé d\'une copie porte « demonstration », ceux du modèle comme celui de la copie.')
5. $this->assertTrue($lu['emetteur'])
6. $this->assertSame('DÉMONSTRATION — SANS VALEUR', $lu['filigrane'])
7. $this->assertTrue($lu['verification'], 'caisse:verifier d\'une copie passe avec la clé publique de démonstration.')
~~~~~

## `test_le_registre_d_une_copie_ne_se_verifie_pas_avec_une_autre_cle_que_celle_de_la_demonstration`

- **Ligne** : 64
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : horloge : `$this->travelTo(self::aParis('2026-11-16 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `DB::transaction(fn (): EnregistrementFiscal => app(RegistreFiscal::class)->journaliser(CodeEvenement::ExportDeDonnees, ['export' => 'essai']))` ; `app(RegistreFiscal::class)` ; `app(VerificateurIntegrite::class)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (2) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $this->assertContains('cle', $anomalies, 'Signé par la clé de démonstration, le registre d\'une copie ne se vérifie avec aucune autre clé.')
~~~~~

## `test_le_module_fiscal_est_en_version_3_0`

- **Ligne** : 86
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (2) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $this->assertSame('3.0', ModuleFiscal::VERSION)
~~~~~

## `test_journal_audit_epingler_la_cle_epingle_l_empreinte_des_cles_une_seule_fois_et_jamais_la_cle`

- **Ligne** : 91
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->artisan('journal-audit:epingler-la-cle')`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (8) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. ->expectsOutput(EpinglerLaCleDuJournalDAudit::MESSAGE_SANS_CLE)
3. ->assertFailed()
4. $this->assertFileDoesNotExist($fichier)
5. ->assertSuccessful()
6. ->assertSuccessful()
7. $this->assertSame(hash('sha256', 'cle-du-journal-de-demonstration')."\n".hash('sha256', 'ancienne-cle-de-demonstration')."\n", File::get($fichier), 'Chaque clé est épinglée une seule fois, par son empreinte.',)
8. $this->assertStringNotContainsString('cle-du-journal', File::get($fichier), 'Le fichier ne porte jamais la clé.')
~~~~~
