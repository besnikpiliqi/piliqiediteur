# `tests/Feature/Demonstration/RolesPostgresDeLaDemonstrationTest.php`

- **Sort du fichier** : retirer
- **Module** : 26 (3)
- **Objet** : Site de démonstration (copies, bases modèles, lien, messages signés) : supprimé par le premier lot.
- **Tests** : 3 ; **assertions** (développées dans les aides) : 15 ; sorts : retirer 3

## `test_le_role_des_pages_ne_cree_ni_ne_supprime_aucune_base`

- **Ligne** : 28
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(BasesDeLaDemonstration::class)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (4) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $this->fail('Le rôle des pages a pu exécuter : '.$ordre)
3. $this->assertContains($refus->getCode(), ['42501', '55006'], $ordre.' : '.$refus->getMessage())
4. $this->assertTrue(app(BasesDeLaDemonstration::class)->existe((string) $copie->nom_de_la_base))
~~~~~

## `test_l_administration_supprime_une_copie_meme_pendant_qu_une_visite_la_tient_ouverte`

- **Ligne** : 45
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(BasesDeLaDemonstration::class)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (4) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $this->assertSame(1, (int) $visite->query('select 1')->fetchColumn())
3. $this->assertFalse(app(BasesDeLaDemonstration::class)->existe((string) $copie->nom_de_la_base), 'WITH (FORCE) coupe la connexion de la visite.')
4. $this->expectException(PDOException::class)
~~~~~

## `test_les_travaux_de_l_administration_ont_leur_file_a_eux`

- **Ligne** : 58
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (7) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $this->assertSame('demonstration', $travail->connection, $travail::class.' passe par la file du registre.')
3. $this->assertSame(CreerUneCopie::FILE, $travail->queue, $travail::class.' passe par la file demonstration-admin, que seul le travailleur de demo_admin traite.')
4. $this->assertNotSame(CreerUneCopie::FILE, config('queue.connections.'.config('queue.default').'.queue'), 'Les travaux des copies ont une autre file : un travail de 30 minutes d\'une copie ne retarde jamais une création.')
5. $this->assertSame([RattraperLesTachesDUneCopie::FILE, RattraperLesTachesDUneCopie::FILE], [$rattrapage->connection, $rattrapage->queue], 'Le rattrapage des tâches d\'une copie, long de dix minutes au plus, a sa propre file : il ne retarde jamais une création.')
6. $this->assertNotSame(CreerUneCopie::FILE, $rattrapage->queue)
7. $this->assertSame(['registre', RattraperLesTachesDUneCopie::FILE, true], [$configuration['connections'][RattraperLesTachesDUneCopie::FILE]['connection'], $configuration['connections'][RattraperLesTachesDUneCopie::FILE]['queue'], $configuration['connections'][RattraperLesTachesDUneCopie::FILE]['after_commit'],])
~~~~~
