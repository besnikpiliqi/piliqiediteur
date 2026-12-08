# `tests/Feature/Demonstration/EntreeParLeLienTest.php`

- **Sort du fichier** : retirer
- **Module** : 19 (12)
- **Objet** : Site de démonstration (copies, bases modèles, lien, messages signés) : supprimé par le premier lot.
- **Tests** : 12 ; **assertions** (développées dans les aides) : 96 ; sorts : retirer 12

## `test_la_page_du_lien_porte_sa_politique_de_contenu_stricte_et_charge_un_fichier_du_site`

- **Ligne** : 37
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->get('/d')`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (11) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $page->assertOk()
3. $page->assertHeader('Content-Security-Policy', EntrerDansLaDemonstrationController::POLITIQUE_DE_CONTENU)
4. $this->assertStringNotContainsString('unsafe-inline', EntrerDansLaDemonstrationController::POLITIQUE_DE_CONTENU)
5. $this->assertStringNotContainsString('unsafe-eval', EntrerDansLaDemonstrationController::POLITIQUE_DE_CONTENU)
6. $page->assertSee('/js/demonstration/entrer-dans-la-demonstration.js', false)
7. $this->assertDoesNotMatchRegularExpression('/<script(?![^>]*\bsrc=)[^>]*>/i', $page->getContent(), 'Aucun script écrit dans la page.')
8. $this->assertDoesNotMatchRegularExpression('/<style\b|\sstyle\s*=/i', view('demonstration.entrer')->render(), 'Aucun style écrit dans la page, pied compris : style-src \'self\' le bloquerait.')
9. $page->assertSee('/css/app/pied-du-site.css', false)
10. $this->assertFileExists(public_path('css/app/pied-du-site.css'))
11. $page->assertHeader('Referrer-Policy', 'no-referrer')
~~~~~

## `test_le_lien_pose_un_temoin_de_la_copie_puis_mene_au_choix_du_compte`

- **Ligne** : 53
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->withHeaders(['Origin' => rtrim((string) config('app.url'), '/')])`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (11) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $reponse->assertOk()
3. ->assertExactJson(['aller' => '/choisir'])
4. $this->assertNotNull($temoin)
5. $this->assertTrue($temoin->isHttpOnly())
6. $this->assertSame('lax', $temoin->getSameSite())
7. $this->assertSame('/', $temoin->getPath())
8. $this->assertNull($temoin->getDomain())
9. $this->assertSame($copie->fin->getTimestamp(), $temoin->getExpiresTime(), 'Le témoin ne dure pas plus que la copie.')
10. $this->assertMatchesRegularExpression('/^[A-Za-z0-9_-]{43}$/', (string) $temoin->getValue())
11. $this->assertSame(hash('sha256', (string) $temoin->getValue()), Temoin::on('demo_admin')->sole()->empreinte, 'Le registre ne garde que l\'empreinte du témoin.')
~~~~~

## `test_un_lien_faux_ancien_ou_d_une_copie_supprimee_repond_la_meme_chose`

- **Ligne** : 71
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->withHeaders($origine)` ; `$this->postJson('/interne/messages', $this->messageSigne(['quoi' => 'renouveler_le_lien', 'reference' => $copie->reference, 'empreinte_du_lien' => ha…`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (5) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::setUp() → DemonstrationTestCase::preparerLeRegistre()
2. ->assertOk()
3. $reponse->assertNotFound()
4. ->assertExactJson(['message' => 'Introuvable.'])
5. $this->assertNull($reponse->getCookie(TemoinsDesVisites::nom(), false))
~~~~~

## `test_un_lien_faux_attend_la_duree_reglee_et_seul_un_lien_valable_repond_sans_attendre`

- **Ligne** : 88
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->withHeaders($origine)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (7) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::setUp() → DemonstrationTestCase::preparerLeRegistre()
2. ->assertNotFound()
3. ->assertNotFound()
4. Sleep::assertSleptTimes(2)
5. Sleep::assertSlept(fn (CarbonInterval $duree): bool => $duree->totalMicroseconds > 1_000_000 && $duree->totalMicroseconds <= 1_500_000, 2)
6. ->assertOk()
7. Sleep::assertSleptTimes(2)
~~~~~

## `test_l_entree_exige_l_origine_du_site_et_se_limite_a_dix_essais_par_minute`

- **Ligne** : 106
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->postJson('/entrer', ['secret' => $secret])` ; `$this->withHeaders(['Origin' => 'https://piliqi.test'])` ; `$this->withHeaders($origine)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (7) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::setUp() → DemonstrationTestCase::preparerLeRegistre()
2. ->assertNotFound()
3. ->assertNotFound()
4. ->assertNotFound()
5. ->assertTooManyRequests()
6. ->assertExactJson(['message' => EntrerDansLaDemonstrationController::TROP_D_ESSAIS])
7. $this->assertSame(0, Temoin::on('demo_admin')->count(), 'Aucune copie ouverte au-delà de la limite.')
~~~~~

## `test_un_temoin_valable_d_une_autre_copie_fait_d_abord_demander_laquelle_ouvrir`

- **Ligne** : 124
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : préparation : setUp ; horloge : `$this->travelTo(self::aParis('2026-11-16 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (6) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $reponse->assertOk() ⟵ DemonstrationTestCase::entrerParLeLien()
3. $this->assertNotNull($temoin) ⟵ DemonstrationTestCase::entrerParLeLien()
4. ->assertConflict()
5. ->assertExactJson(['question' => 'Vous êtes déjà dans une autre démonstration (repère K7M2QD, créée le 16/11/2026). Ouvrir celle de ce lien à la place ?'])
6. ->assertOk()
~~~~~

## `test_sans_temoin_rien_ne_repond_hors_des_adresses_d_entree`

- **Ligne** : 139
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->get($adresse)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (3) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::setUp() → DemonstrationTestCase::preparerLeRegistre()
2. ->assertNotFound()
3. ->assertNotFound()
~~~~~

## `test_deux_temoins_de_deux_copies_ne_voient_chacun_que_les_donnees_de_la_leur`

- **Ligne** : 148
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (8) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $reponse->assertOk() ⟵ DemonstrationTestCase::entrerParLeLien()
3. $this->assertNotNull($temoin) ⟵ DemonstrationTestCase::entrerParLeLien()
4. $reponse->assertOk() ⟵ DemonstrationTestCase::entrerParLeLien()
5. $this->assertNotNull($temoin) ⟵ DemonstrationTestCase::entrerParLeLien()
6. ->assertExactJson(['La République', 'Les Halles'])
7. ->assertExactJson(['Conseil Vasseur'])
8. ->assertExactJson(['La République', 'Les Halles'])
~~~~~

## `test_une_copie_qui_ne_se_sert_pas_montre_sa_page_d_attente_et_une_copie_finie_dit_qu_elle_est_terminee`

- **Ligne** : 160
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : préparation : setUp ; horloge : `$this->travelTo(self::aParis('2026-11-16 10:00:00'))` ; `$this->travelTo($copie->fin)` ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (11) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $reponse->assertOk() ⟵ DemonstrationTestCase::entrerParLeLien()
3. $this->assertNotNull($temoin) ⟵ DemonstrationTestCase::entrerParLeLien()
4. ->assertStatus(503)
5. ->assertSee('Mise à jour en cours, une minute')
6. ->assertSee('http-equiv="refresh"', false)
7. ->assertStatus(503)
8. ->assertSee('Mise à jour en cours, une minute')
9. ->assertStatus(410)
10. ->assertSee('Cette démonstration est terminée')
11. ->assertDontSee('http-equiv="refresh"', false)
~~~~~

## `test_un_nom_de_base_hors_du_motif_arrete_la_requete_en_francais_et_parait_dans_l_etat_publie`

- **Ligne** : 177
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EtatDuSite::class)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (8) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $reponse->assertOk() ⟵ DemonstrationTestCase::entrerParLeLien()
3. $this->assertNotNull($temoin) ⟵ DemonstrationTestCase::entrerParLeLien()
4. ->assertStatus(503)
5. ->assertSee('Votre démonstration est indisponible pour le moment')
6. ->assertDontSee('http-equiv="refresh"', false)
7. $this->assertContains('1 requête(s) arrêtée(s) depuis un jour : le nom de base d\'une copie au registre n\'est pas du motif d\'une copie.', app(EtatDuSite::class)->construire()['problemes'],)
8. ->assertOk()
~~~~~

## `test_le_billet_du_bouton_ouvre_la_copie_une_seule_fois_et_depuis_la_seule_page_du_site_reel`

- **Ligne** : 204
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : préparation : setUp ; horloge : `$this->travelTo(self::aParis('2026-11-16 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->withHeaders(['Origin' => 'https://autre-site.test'])` ; `$this->withHeaders($duSiteReel)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (10) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::setUp() → DemonstrationTestCase::preparerLeRegistre()
2. ->assertNotFound()
3. $entree->assertRedirect('/choisir')
4. ->assertStatus(303)
5. $this->assertNotNull($entree->getCookie(TemoinsDesVisites::nom(), false))
6. $this->assertSame('bouton', Temoin::on('demo_admin')->sole()->entree)
7. ->assertNotFound()
8. ->assertNotFound()
9. ->assertNotFound()
10. $this->assertSame(1, Temoin::on('demo_admin')->count())
~~~~~

## `test_les_pages_fermees_menent_au_choix_du_compte_avec_le_temoin_et_aucun_temoin_xsrf_n_est_pose`

- **Ligne** : 225
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->get($adresse)` ; `$this->get('/robots.txt')`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (9) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $reponse->assertOk() ⟵ DemonstrationTestCase::entrerParLeLien()
3. $this->assertNotNull($temoin) ⟵ DemonstrationTestCase::entrerParLeLien()
4. ->assertNotFound()
5. ->assertRedirect('/choisir')
6. $page->assertOk()
7. $this->assertNull($page->getCookie('XSRF-TOKEN', false), 'Aucun témoin XSRF-TOKEN sur le site de démonstration.')
8. ->assertOk()
9. ->assertSee('Disallow: /', false)
~~~~~
