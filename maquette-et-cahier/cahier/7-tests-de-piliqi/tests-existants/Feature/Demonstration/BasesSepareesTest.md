# `tests/Feature/Demonstration/BasesSepareesTest.php`

- **Sort du fichier** : retirer
- **Module** : 26 (2)
- **Objet** : Site de démonstration (copies, bases modèles, lien, messages signés) : supprimé par le premier lot.
- **Tests** : 2 ; **assertions** (développées dans les aides) : 11 ; sorts : retirer 2

## `test_une_visite_ne_lit_que_le_registre_et_la_base_de_sa_copie`

- **Ligne** : 22
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->postJson('/interne/messages', $this->messageSigne(['quoi' => 'etat', 'reference' => $copie->reference]))`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (7) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $reponse->assertOk() ⟵ DemonstrationTestCase::entrerParLeLien()
3. $this->assertNotNull($temoin) ⟵ DemonstrationTestCase::entrerParLeLien()
4. ->assertRedirect()
5. ->assertOk()
6. $this->assertSame([self::nomDuRegistreDeTest(), (string) $copie->nom_de_la_base], array_values(array_intersect([self::nomDuRegistreDeTest(), (string) $copie->nom_de_la_base], array_keys($bases))),)
7. $this->assertSame([], array_values(array_diff(array_keys($bases), [self::nomDuRegistreDeTest(), (string) $copie->nom_de_la_base])), 'Aucune requête ne part vers une autre base, celle du site réel moins que toute autre.')
~~~~~

## `test_la_base_sentinelle_ne_rend_aucune_ligne`

- **Ligne** : 41
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (4) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $this->assertSame(SiteDePiliqiServiceProvider::BASE_SENTINELLE, DB::connection()->getDatabaseName())
3. $this->assertSame(0, (int) DB::scalar("select count(*) from pg_tables where schemaname = 'public'"), 'La base sentinelle n\'a aucune table.')
4. $this->expectException(QueryException::class)
~~~~~
