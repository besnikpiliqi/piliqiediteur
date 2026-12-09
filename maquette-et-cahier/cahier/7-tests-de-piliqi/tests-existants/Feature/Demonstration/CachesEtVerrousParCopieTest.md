# `tests/Feature/Demonstration/CachesEtVerrousParCopieTest.php`

- **Sort du fichier** : retirer
- **Module** : 26 (4)
- **Objet** : Site de démonstration (copies, bases modèles, lien, messages signés) : supprimé par le premier lot.
- **Tests** : 4 ; **assertions** (développées dans les aides) : 26 ; sorts : retirer 4

## `test_la_meme_cle_de_limite_et_de_verrou_est_independante_dans_deux_copies`

- **Ligne** : 28
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (6) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $this->assertTrue(Cache::lock('laravel_unique_job:App\\Jobs\\EnvoyerDocumentJob:1', 600)->get(), 'Le verrou du travail unique se prend dans la copie A.')
3. $this->assertSame(0, RateLimiter::attempts('envois:magasin:1'), 'La limite de la copie A ne compte rien dans la copie B.')
4. $this->assertTrue(Cache::lock('laravel_unique_job:App\\Jobs\\EnvoyerDocumentJob:1', 600)->get(), 'Le même travail unique de la copie B n\'attend jamais celui de la copie A.')
5. $this->assertSame(2, RateLimiter::attempts('envois:magasin:1'))
6. $this->assertFalse(Cache::lock('laravel_unique_job:App\\Jobs\\EnvoyerDocumentJob:1', 600)->get())
~~~~~

## `test_chaque_disque_local_est_regle_sous_le_dossier_de_la_copie_et_disparait_avec_elle`

- **Ligne** : 51
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(OuvertureDUneCopie::class)` ; `$this->postJson('/interne/messages', $this->messageSigne(['quoi' => 'supprimer', 'reference' => $copie->reference]))`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (7) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $this->assertContains('telechargements', $locaux)
3. $this->assertSame($dossier.'/'.$nom, config("filesystems.disks.{$nom}.root"), "Le disque « {$nom} » écrit sous le dossier de la copie.")
4. $this->assertFileExists($dossier.'/telechargements/documents-du-mois.zip')
5. $this->assertNotSame($dossier.'/telechargements', config('filesystems.disks.telechargements.root'), 'Hors de la copie, les disques reviennent à leur dossier.')
6. ->assertOk()
7. $this->assertDirectoryDoesNotExist($dossier, 'Le ZIP préparé dans la copie disparaît avec elle.')
~~~~~

## `test_ce_qu_une_requete_a_resolu_pour_une_copie_ne_sert_pas_a_la_requete_suivante_d_une_autre`

- **Ligne** : 74
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (11) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $reponse->assertOk() ⟵ DemonstrationTestCase::entrerParLeLien()
3. $this->assertNotNull($temoin) ⟵ DemonstrationTestCase::entrerParLeLien()
4. $reponse->assertOk() ⟵ DemonstrationTestCase::entrerParLeLien()
5. $this->assertNotNull($temoin) ⟵ DemonstrationTestCase::entrerParLeLien()
6. ->assertRedirect()
7. $this->assertSame($this->baseDe($a), config('database.connections.pgsql.database'))
8. ->assertRedirect()
9. $this->assertSame($this->baseDe($b), config('database.connections.pgsql.database'))
10. $this->assertNull(Cache::get('derniere-visite'), 'Le cache résolu pour la copie A ne sert pas à la copie B.')
11. $this->assertSame(0, RateLimiter::attempts('essais-de-connexion'), 'Le limiteur résolu pour la copie A ne sert pas à la copie B.')
~~~~~

## `test_aucun_code_n_ecrit_par_le_dossier_storage_app_hors_d_un_disque`

- **Ligne** : 92
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new Finder)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (2) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $this->assertSame([], $fautes, 'Un fichier écrit par storage_path(\'app…\') échapperait au dossier de la copie : passez par un disque de config/filesystems.php.')
~~~~~
