# `tests/Feature/Demonstration/SemisSurLeSiteDeDemonstrationTest.php`

- **Sort du fichier** : retirer
- **Module** : 26 (2)
- **Objet** : Site de démonstration (copies, bases modèles, lien, messages signés) : supprimé par le premier lot.
- **Tests** : 2 ; **assertions** (développées dans les aides) : 21 ; sorts : retirer 2

## `test_le_semis_lance_a_la_main_est_refuse_sur_le_site_de_demonstration`

- **Ligne** : 26
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->artisan('db:seed', ['--force' => true])` ; `->run()`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (2) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $this->assertThrows(fn () => $this->artisan('db:seed', ['--force' => true])->run(), RuntimeException::class, DatabaseSeeder::MESSAGE_HORS_D_UNE_CONSTRUCTION)
~~~~~

## `test_semer_les_etats_pose_chaque_etat_du_registre_avec_son_lien_et_une_archive`

- **Ligne** : 31
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : aides : `semerLesEtats()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (19) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. ->assertSuccessful() ⟵ SemisSurLeSiteDeDemonstrationTest::semerLesEtats()
3. $this->assertCount(count(SemerLesEtatsDeLaDemonstration::ETATS), $etats) ⟵ SemisSurLeSiteDeDemonstrationTest::semerLesEtats()
4. $this->assertSame(1, $etats->where('etat', EtatDUneCopie::Perdue)->count()) ⟵ SemisSurLeSiteDeDemonstrationTest::semerLesEtats()
5. $this->assertSame(1, $etats->where('etat', EtatDUneCopie::ARefaire)->count()) ⟵ SemisSurLeSiteDeDemonstrationTest::semerLesEtats()
6. $this->assertSame(1, $etats->where('etat', EtatDUneCopie::EnMigration)->count()) ⟵ SemisSurLeSiteDeDemonstrationTest::semerLesEtats()
7. $this->assertSame(1, $etats->where('etat', EtatDUneCopie::EnLectureSeule)->count()) ⟵ SemisSurLeSiteDeDemonstrationTest::semerLesEtats()
8. $this->assertSame(1, $etats->where('etat', EtatDUneCopie::EnAttenteDUnePlace)->count()) ⟵ SemisSurLeSiteDeDemonstrationTest::semerLesEtats()
9. $this->assertSame(1, $etats->whereNotNull('message')->where('motif_du_message', 'mise_a_jour')->count()) ⟵ SemisSurLeSiteDeDemonstrationTest::semerLesEtats()
10. $this->assertSame(1, $etats->whereNotNull('message')->where('motif_du_message', 'migration_ratee')->count()) ⟵ SemisSurLeSiteDeDemonstrationTest::semerLesEtats()
11. $this->assertSame(1, $etats->filter(fn (Copie $copie): bool => $copie->derniere_passe_des_taches_le !== null && $copie->derniere_passe_des_taches_le->lessThan(now()->subHour()))->count()) ⟵ SemisSurLeSiteDeDemonstrationTest::semerLesEtats()
12. $this->assertSame(EtatDUneCopie::Supprimee, Copie::on('demo_admin')->where('reference', $archive->reference)->sole()->etat, 'L\'archive de caisse est celle d\'une copie supprimée ensuite : aucune copie servie ne garde la sortie du mode d\'entraînement (JET 105).') ⟵ SemisSurLeSiteDeDemonstrationTest::semerLesEtats()
13. $this->assertStringStartsWith('Liste des comptes du semis', $fichier, 'La liste des comptes du semis est gardée.') ⟵ SemisSurLeSiteDeDemonstrationTest::semerLesEtats()
14. $this->assertSame(count(SemerLesEtatsDeLaDemonstration::ETATS), substr_count($fichier, '/d#'), 'Chaque état a son lien.') ⟵ SemisSurLeSiteDeDemonstrationTest::semerLesEtats()
15. ->assertSuccessful() ⟵ SemisSurLeSiteDeDemonstrationTest::semerLesEtats()
16. $this->assertSame(count(SemerLesEtatsDeLaDemonstration::ETATS), substr_count((string) File::get($dossier.'/'.DatabaseSeeder::FICHIER_DES_COMPTES), '/d#'), 'Un second passage remplace les liens du premier.') ⟵ SemisSurLeSiteDeDemonstrationTest::semerLesEtats()
17. $this->assertSame(1, substr_count((string) File::get($dossier.'/'.DatabaseSeeder::FICHIER_DES_COMPTES), SemerLesEtatsDeLaDemonstration::TITRE_DANS_LE_FICHIER)) ⟵ SemisSurLeSiteDeDemonstrationTest::semerLesEtats()
18. ->assertFailed() ⟵ SemisSurLeSiteDeDemonstrationTest::semerLesEtats()
19. ->expectsOutputToContain('Rien n\'a été écrit') ⟵ SemisSurLeSiteDeDemonstrationTest::semerLesEtats()
~~~~~
