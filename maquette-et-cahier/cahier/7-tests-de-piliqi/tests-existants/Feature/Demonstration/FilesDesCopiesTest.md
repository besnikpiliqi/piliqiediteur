# `tests/Feature/Demonstration/FilesDesCopiesTest.php`

- **Sort du fichier** : retirer
- **Module** : 19 (8)
- **Objet** : Site de démonstration (copies, bases modèles, lien, messages signés) : supprimé par le premier lot.
- **Tests** : 8 ; **assertions** (développées dans les aides) : 58 ; sorts : retirer 8

## `test_un_travail_envoye_depuis_une_copie_s_execute_dans_cette_copie_et_celui_d_une_copie_supprimee_est_abandonne`

- **Ligne** : 59
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `FILE`.
- **Geste** : `$this->envoyerDepuis($copie)` ; `Artisan::call('queue:work', ['connection' => self::FILE, '--once' => true])` ; `$this->envoyerDepuis($seconde)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (7) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $this->assertSame([$premiere->reference, $seconde->reference, $premiere->reference], $charges, 'Chaque travail emporte la référence de sa copie.')
3. $this->assertSame([$premiere->nom_de_la_base, $seconde->nom_de_la_base, $premiere->nom_de_la_base], NoterLaBaseDuTravail::$bases)
4. $this->assertNull(OuvertureDUneCopie::courante(), 'Après son travail, le travailleur ne lit plus aucune copie.')
5. $this->assertCount(3, NoterLaBaseDuTravail::$bases, 'Le travail d\'une copie qui ne se sert pas est abandonné, sans rien exécuter.')
6. $this->assertSame(0, DB::connection('demo_admin')->table('jobs')->count())
7. $this->assertSame(0, DB::connection('demo_admin')->table('failed_jobs')->count(), 'Abandonné sans nouvelle tentative ni échec.')
~~~~~

## `test_un_travail_envoye_avant_une_refection_n_est_jamais_execute_dans_la_copie_refaite`

- **Ligne** : 87
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `FILE`.
- **Geste** : `$this->envoyerDepuis($copie)` ; `app(FinDesCopies::class)` ; `Artisan::call('queue:work', ['connection' => self::FILE, '--once' => true])` ; `$this->envoyerDepuis($refaite)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (9) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $this->assertSame($copie->nom_de_la_base, json_decode($charge, true)[TravauxDesCopies::CLE_DE_LA_BASE] ?? null, 'Le travail emporte la base de sa copie.')
3. $this->assertSame(EtatDUneCopie::Prete, $refaite->etat)
4. $this->assertSame(0, DB::connection('demo_admin')->table('jobs')->where('payload', 'like', TravauxDesCopies::motifDesTravaux($copie->reference))->count(), 'Les travaux de l\'ancienne base sont effacés des files à la réfection.')
5. $this->assertSame(0, DB::connection('demo_admin')->table('failed_jobs')->where('payload', 'like', TravauxDesCopies::motifDesTravaux($copie->reference))->count())
6. $this->assertSame([], NoterLaBaseDuTravail::$bases, 'Un identifiant de l\'ancienne base ne désigne jamais une fiche de la nouvelle : le travail est abandonné.')
7. $this->assertSame(0, DB::connection('demo_admin')->table('jobs')->count())
8. $this->assertSame(0, DB::connection('demo_admin')->table('failed_jobs')->count(), 'Abandonné sans échec.')
9. $this->assertSame([$refaite->nom_de_la_base], NoterLaBaseDuTravail::$bases, 'Un travail envoyé depuis la copie refaite s\'y exécute.')
~~~~~

## `test_un_travail_envoye_dans_une_transaction_annulee_ne_part_pas`

- **Ligne** : 118
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `FILE`.
- **Geste** : `DB::transaction(function (): void { NoterLaBaseDuTravail::dispatch()->onConnection(self::FILE); throw new RuntimeException('Geste annulé.'); })` ; `::dispatch()`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (4) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $this->assertSame($connexion, $connexions[$nom]['connection'], "La file {$nom} est au registre.")
3. $this->assertTrue($connexions[$nom]['after_commit'], "Sur le site de démonstration, un travail de la file {$nom} ne part qu'après la validation de sa transaction : le registre est une autre base que la copie.")
4. $this->assertSame(0, DB::connection('demo_admin')->table('jobs')->count())
~~~~~

## `test_une_copie_restee_sans_passe_rattrape_ses_journees_dans_l_ordre_puis_s_ouvre`

- **Ligne** : 141
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : préparation : setUp ; fabriques : `Produit`, `Client` ; horloge : `$this->travelTo(self::aParis('2026-11-20 10:00:00'))` ; `$this->travelTo(self::aParis('2026-11-23 15:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `FILE`.
- **Geste** : `app(TenantContext::class)` ; `->set($halles)` ; `app(EmettreFactureAction::class)` ; `->handle($vendeuse, app(CreerFactureAction::class)->handle($vendeuse, Client::factory()->create(), [['produit_id' => $produit->id, 'quantite' => 1]]))` ; `app(CreerFactureAction::class)` ; `->handle($vendeuse, Client::factory()->create(), [['produit_id' => $produit->id, 'quantite' => 1]])` ; `app(TachesDesCopies::class)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (13) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $reponse->assertOk() ⟵ DemonstrationTestCase::entrerParLeLien()
3. $this->assertNotNull($temoin) ⟵ DemonstrationTestCase::entrerParLeLien()
4. $this->assertSame([$copie->reference], app(TachesDesCopies::class)->aPasser(false), 'Une copie visitée depuis moins de 48 heures passe chaque heure.')
5. $this->assertSame([], app(TachesDesCopies::class)->aPasser(false), 'Une copie visitée il y a plus de 48 heures ne passe que la nuit.')
6. $this->assertSame([$copie->reference], app(TachesDesCopies::class)->aPasser(true))
7. ->assertOk()
8. ->assertSee('Choisissez qui vous êtes')
9. $this->assertSame(['2026-11-20', '2026-11-21', '2026-11-22'], array_slice($journees, -3), 'À l\'entrée, la copie rattrape ses journées dans l\'ordre, un ticket Z par jour, même à zéro, jusqu\'à la veille, puis s\'ouvre.')
10. $this->assertSame(array_values(array_unique($journees)), $journees)
11. $this->assertSame(Calendrier::ajouterJours($journees[$rang], 1), $jour, 'Aucune journée sautée.')
12. $this->assertNotNull($passe)
13. $this->assertTrue($passe->equalTo(CarbonImmutable::now()))
~~~~~

## `test_les_taches_des_copies_passent_chaque_heure_la_nuit_comprise`

- **Ligne** : 174
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : préparation : setUp ; horloge : `$this->travelTo(self::aParis(sprintf('2026-11-20 %02d:00:00', $heure)))` ; comptes : ceux des aides, ou aucun ; constantes lues : `FILE`.
- **Geste** : `$this->artisan('schedule:list')` ; `app(Schedule::class)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (4) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::setUp() → DemonstrationTestCase::preparerLeRegistre()
2. ->assertSuccessful()
3. $this->assertCount(1, $passes)
4. $this->assertTrue($passes[0]->isDue($this->app) && $passes[0]->filtersPass($this->app), "La passe de chaque heure part aussi à {$heure} h : une copie visitée la nuit n'attend jamais un rattrapage.")
~~~~~

## `test_une_copie_passee_depuis_la_passe_de_l_heure_precedente_reste_a_l_heure_et_livewire_n_attend_jamais`

- **Ligne** : 186
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : préparation : setUp ; horloge : `$this->travelTo(self::aParis('2026-11-20 10:00:00'))` ; `$this->travelTo(self::aParis('2026-11-20 09:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `FILE`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (10) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $reponse->assertOk() ⟵ DemonstrationTestCase::entrerParLeLien()
3. $this->assertNotNull($temoin) ⟵ DemonstrationTestCase::entrerParLeLien()
4. $this->assertTrue(TachesDesCopies::estALHeure($copie, self::aParis('2026-11-20 01:30:00')), 'Passée à la passe de minuit, la copie est à l\'heure jusqu\'à la passe de 2 h.')
5. $this->assertTrue(TachesDesCopies::estALHeure($copie, self::aParis('2026-11-20 01:59:59')))
6. $this->assertFalse(TachesDesCopies::estALHeure($copie, self::aParis('2026-11-20 02:00:00')), 'Sans la passe de 1 h, elle ne l\'est plus.')
7. ->assertStatus(503)
8. ->assertSee('Nous mettons votre démonstration à l\'heure')
9. ->assertOk()
10. Bus::assertDispatchedTimes(RattraperLesTachesDUneCopie::class, 1)
~~~~~

## `test_les_travaux_echoues_du_registre_se_purgent_a_trente_jours`

- **Ligne** : 208
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : préparation : setUp ; horloge : `$this->travelTo(self::aParis('2026-12-20 10:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `FILE`.
- **Geste** : `$this->artisan('demonstration:purger-les-travaux-echoues')`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (3) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::setUp() → DemonstrationTestCase::preparerLeRegistre()
2. ->assertSuccessful()
3. $this->assertSame(['{"nom":"recent"}'], DB::connection('demo_admin')->table('failed_jobs')->pluck('payload')->all())
~~~~~

## `test_un_travail_d_une_copie_qui_echoue_dans_le_travailleur_est_garde_au_registre_avec_sa_reference`

- **Ligne** : 221
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `FILE`.
- **Geste** : `::dispatch()` ; `Artisan::call('queue:work', ['connection' => self::FILE, '--once' => true])`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (8) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $this->assertSame('registre', config('queue.failed.database'))
3. $this->assertSame('registre', config('queue.batching.database'))
4. $this->assertCount(1, $echoues, 'Le travail échoué est gardé au registre, jamais dans la base sentinelle ni dans la copie.')
5. $this->assertSame($copie->reference, json_decode((string) $echoues[0]->payload, true)[TravauxDesCopies::CLE] ?? null, 'Avec la référence de sa copie : il s\'efface avec elle.')
6. $this->assertStringContainsString('Échec voulu dans la copie.', (string) $echoues[0]->exception)
7. $this->assertSame(0, DB::connection('demo_admin')->table('jobs')->count())
8. $this->assertNull(OuvertureDUneCopie::courante())
~~~~~
