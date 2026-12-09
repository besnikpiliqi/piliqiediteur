# `tests/Feature/Demonstration/EtatPublieTest.php`

- **Sort du fichier** : retirer
- **Module** : 26 (2)
- **Objet** : Site de démonstration (copies, bases modèles, lien, messages signés) : supprimé par le premier lot.
- **Tests** : 2 ; **assertions** (développées dans les aides) : 18 ; sorts : retirer 2

## `test_l_etat_publie_est_signe_et_ne_porte_aucune_reference_ni_donnee_d_une_copie`

- **Ligne** : 21
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : horloge : `$this->travelTo(self::aParis('2026-11-16 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->getJson('/interne/etat')`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (12) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $reponse->assertOk()
3. ->assertHeader('Cache-Control', 'no-store, private')
4. $this->assertTrue(sodium_crypto_sign_verify_detached((string) MessagesSignes::depuisLaBase64Url((string) $reponse->json('signature')), $etat, (string) base64_decode($paire['cle_publique'], true)))
5. $this->assertSame(['prete' => 1], $champs['copies'])
6. $this->assertNotNull($champs['modeles']['services']['construit_le'])
7. $this->assertNull($champs['modeles']['commerce']['construit_le'])
8. $this->assertContains('La construction du modèle « cabinet » a échoué : La vérification de l\'isolation a trouvé 2 problèmes.', $champs['problemes'])
9. $this->assertContains('Le modèle « commerce » n\'a pas été construit depuis plus de '.EtatDuSite::JOURS_SANS_CONSTRUCTION.' jours.', $champs['problemes'])
10. $this->assertStringNotContainsString($copie->reference, $etat)
11. $this->assertStringNotContainsString((string) $copie->nom_de_la_base, $etat)
12. $this->assertStringNotContainsString($copie->repere, $etat)
~~~~~

## `test_une_file_du_registre_qui_ne_part_plus_parait_dans_l_etat_publie_sans_aucun_e_mail`

- **Ligne** : 54
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : horloge : `$this->travelTo(self::aParis('2026-11-16 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->artisan('app:surveiller-la-file-d-attente')` ; `app(EtatDuSite::class)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (6) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. ->assertFailed()
3. $this->assertSame(['La file d\'attente du site de démonstration ne part plus. File « demonstration-admin » : 1 tâche(s) disponible(s) depuis plus de 2 minutes, que personne ne prend, et 0 tâche(s) réservée(s) depuis plus de 1900 secondes, laissée(s) par un travailleur arrêté.'], $file)
4. $this->assertSame(0, DB::connection('demo_admin')->table('jobs')->where('queue', '!=', 'demonstration-admin')->count(), 'Aucun e-mail ni aucun travail de plus.')
5. ->assertSuccessful()
6. $this->assertSame([], array_filter(app(EtatDuSite::class)->construire()['problemes'], static fn (string $ligne): bool => str_starts_with($ligne, 'La file d\'attente')))
~~~~~
