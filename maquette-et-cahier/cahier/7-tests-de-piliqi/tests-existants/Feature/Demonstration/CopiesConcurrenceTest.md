# `tests/Feature/Demonstration/CopiesConcurrenceTest.php`

- **Sort du fichier** : retirer
- **Module** : 26 (6)
- **Objet** : Site de démonstration (copies, bases modèles, lien, messages signés) : supprimé par le premier lot.
- **Tests** : 6 ; **assertions** (développées dans les aides) : 58 ; sorts : retirer 6

## `test_une_remise_a_zero_pendant_une_visite_montre_se_prepare_puis_la_copie_refaite`

- **Ligne** : 39
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : horloge : `$this->travelTo(self::aParis('2026-11-20 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `->select('select pg_advisory_lock(hashtext(?))', ['demonstration-modele-'.TypeDActivite::Services->value])` ; `app(FinDesCopies::class)` ; `->select('select pg_advisory_unlock_all()')`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (14) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $reponse->assertOk() ⟵ DemonstrationTestCase::entrerParLeLien()
3. $this->assertNotNull($temoin) ⟵ DemonstrationTestCase::entrerParLeLien()
4. $this->fail("Au bout de {$limite} s, l'autre processus n'attend aucun verrou dans {$base}.\n".$processus->output().$processus->errorOutput()) ⟵ CopiesConcurrenceTest::attendreUnVerrou()
5. $this->fail("L'autre processus a fini sans attendre le verrou du test dans {$base} :\n".$processus->output().$processus->errorOutput()) ⟵ CopiesConcurrenceTest::attendreUnVerrou()
6. $this->assertSame(EtatDUneCopie::ARefaire, Copie::on('demo_admin')->whereKey($copie->id)->sole()->etat, 'L\'archive faite et l\'ancienne base supprimée, la nouvelle copie attend le modèle.')
7. ->assertStatus(503)
8. ->assertSee('Votre démonstration se prépare')
9. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
10. $this->assertTrue($resultat->successful(), 'La remise à zéro finit : '.self::erreurDuProcessus($resultat))
11. $this->assertSame(EtatDUneCopie::Prete, $refaite->etat)
12. $this->assertNotSame($copie->nom_de_la_base, $refaite->nom_de_la_base)
13. ->assertOk()
14. ->assertSee('Votre démonstration a été remise à zéro le', false)
~~~~~

## `test_la_suppression_a_trente_jours_pendant_une_requete_ne_montre_jamais_une_erreur`

- **Ligne** : 71
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : horloge : `$this->travelTo(self::aParis('2026-11-20 10:00:00'))` ; `$this->travelTo($copie->fin->addMinute())` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(FinDesCopies::class)` ; `app(BasesDeLaDemonstration::class)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (13) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $reponse->assertOk() ⟵ DemonstrationTestCase::entrerParLeLien()
3. $this->assertNotNull($temoin) ⟵ DemonstrationTestCase::entrerParLeLien()
4. $this->fail("Au bout de {$limite} s, l'autre processus n'attend aucun verrou dans {$base}.\n".$processus->output().$processus->errorOutput()) ⟵ CopiesConcurrenceTest::attendreUnVerrou()
5. $this->fail("L'autre processus a fini sans attendre le verrou du test dans {$base} :\n".$processus->output().$processus->errorOutput()) ⟵ CopiesConcurrenceTest::attendreUnVerrou()
6. $this->assertFalse(app(BasesDeLaDemonstration::class)->existe((string) $copie->nom_de_la_base), 'L\'archive faite, la base est supprimée.')
7. ->assertStatus(410)
8. ->assertSee('Cette démonstration est terminée')
9. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
10. $this->assertTrue($resultat->successful(), 'La suppression finit : '.self::erreurDuProcessus($resultat))
11. $this->assertSame(EtatDUneCopie::Supprimee, Copie::on('demo_admin')->whereKey($copie->id)->sole()->etat)
12. ->assertStatus(410)
13. ->assertSee('Cette démonstration est terminée')
~~~~~

## `test_la_migration_d_une_copie_pendant_une_visite_montre_la_mise_a_jour_puis_la_copie_migree`

- **Ligne** : 104
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : horloge : `$this->travelTo(self::aParis('2026-11-20 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(BasesDeLaDemonstration::class)` ; `app(MigrationDesCopies::class)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (14) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $reponse->assertOk() ⟵ DemonstrationTestCase::entrerParLeLien()
3. $this->assertNotNull($temoin) ⟵ DemonstrationTestCase::entrerParLeLien()
4. $this->fail("Au bout de {$limite} s, l'autre processus n'attend aucun verrou dans {$base}.\n".$processus->output().$processus->errorOutput()) ⟵ CopiesConcurrenceTest::attendreUnVerrou()
5. $this->fail("L'autre processus a fini sans attendre le verrou du test dans {$base} :\n".$processus->output().$processus->errorOutput()) ⟵ CopiesConcurrenceTest::attendreUnVerrou()
6. $this->assertSame(EtatDUneCopie::EnMigration, Copie::on('demo_admin')->whereKey($copie->id)->sole()->etat)
7. ->assertStatus(503)
8. ->assertSee('Mise à jour en cours, une minute')
9. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
10. $this->assertTrue($resultat->successful(), 'La migration finit : '.self::erreurDuProcessus($resultat))
11. $this->assertSame(EtatDUneCopie::Prete, $migree->etat)
12. $this->assertSame($copie->nom_de_la_base, $migree->nom_de_la_base, 'La copie garde sa base et ses données.')
13. ->assertOk()
14. ->assertSee('vos essais sont gardés', false)
~~~~~

## `test_deux_visites_de_deux_copies_en_parallele_ne_voient_jamais_les_lignes_l_une_de_l_autre`

- **Ligne** : 163
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(OuvertureDUneCopie::class)` ; `DB::transaction(function () use ($referenceB): void { User::query()->orderBy('id')->firstOrFail()->forceFill(['name' => 'Seulement dans la copie A'])…`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (6) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
3. $this->assertTrue($resultat->successful(), 'La visite de la copie B, en même temps : '.self::erreurDuProcessus($resultat))
4. $this->assertFalse(User::query()->where('name', 'Seulement dans la copie B')->exists(), 'La visite de la copie A ne voit jamais une ligne de la copie B.')
5. $this->assertTrue(app(OuvertureDUneCopie::class)->pendant($b, fn (): bool => User::query()->where('name', 'Seulement dans la copie B')->exists()))
6. $this->assertFalse(app(OuvertureDUneCopie::class)->pendant($b, fn (): bool => User::query()->where('name', 'Seulement dans la copie A')->exists()))
~~~~~

## `test_le_meme_travail_unique_dans_deux_copies_en_meme_temps_passe_dans_chacune`

- **Ligne** : 194
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(OuvertureDUneCopie::class)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (4) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $this->assertTrue(Cache::lock($cle, 600)->get(), 'Le travail unique de la copie A tient son verrou.')
3. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
4. $this->assertTrue($resultat->successful(), 'Dans la copie B, le même travail passe en même temps : '.self::erreurDuProcessus($resultat))
~~~~~

## `test_la_mesure_de_la_place_ne_remet_jamais_prete_une_copie_qu_une_refection_change_en_meme_temps`

- **Ligne** : 222
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(PlaceDesCopies::class)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (7) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $this->fail("Au bout de {$limite} s, l'autre processus n'attend aucun verrou dans {$base}.\n".$processus->output().$processus->errorOutput()) ⟵ CopiesConcurrenceTest::attendreUnVerrou()
3. $this->fail("L'autre processus a fini sans attendre le verrou du test dans {$base} :\n".$processus->output().$processus->errorOutput()) ⟵ CopiesConcurrenceTest::attendreUnVerrou()
4. $this->assertInstanceOf(InvokedProcess::class, $concurrente, 'La réfection est partie pendant la mesure, qui tenait la ligne de la copie.')
5. $this->fail("L'autre processus n'a pas fini en {$limite} s.\n{$etat}\nSortie de l'autre processus :\n".$processus->output().$processus->errorOutput()) ⟵ TestCase::attendreLeProcessusConcurrent()
6. $this->assertTrue($resultat->successful(), self::erreurDuProcessus($resultat))
7. $this->assertSame(EtatDUneCopie::ARefaire, Copie::on('demo_admin')->whereKey($copie->id)->sole()->etat, 'La réfection passe après la mesure, qui ne la remet jamais « prête ».')
~~~~~
