# `tests/Feature/Demonstration/TachesDesSitesDeLaDemonstrationTest.php`

- **Sort du fichier** : retirer
- **Module** : 26 (1)
- **Objet** : Site de démonstration (copies, bases modèles, lien, messages signés) : supprimé par le premier lot.
- **Tests** : 1 ; **assertions** (développées dans les aides) : 8 ; sorts : retirer 1

## `test_le_site_de_demonstration_ne_planifie_que_ses_propres_taches`

- **Ligne** : 19
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->artisan('schedule:list')` ; `app(Schedule::class)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (8) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. ->assertSuccessful()
3. self::assertInstanceOf(Command::class, $commande) ⟵ TachesDesSitesTest::nomsDes()
4. $this->assertSame($attendues, $uniques)
5. self::assertInstanceOf(Command::class, $commande) ⟵ TachesDesSitesTest::nomsDes()
6. $this->assertNotContains($tache, $planifiees, "{$tache} passe dans chaque copie, jamais par le planificateur du site de démonstration.")
7. $this->assertInstanceOf(Event::class, $tache)
8. $this->assertFalse(str_starts_with($tache->expression, '0 2 ') || preg_match('/^\d+ 2 \* \* \*$/', $tache->expression) === 1, "Aucune tâche quotidienne entre 2 h et 3 h : {$tache->command}.")
~~~~~
