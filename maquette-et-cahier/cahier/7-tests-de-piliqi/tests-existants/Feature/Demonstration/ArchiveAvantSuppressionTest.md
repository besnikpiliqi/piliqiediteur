# `tests/Feature/Demonstration/ArchiveAvantSuppressionTest.php`

- **Sort du fichier** : retirer
- **Module** : 19 (9)
- **Objet** : Site de démonstration (copies, bases modèles, lien, messages signés) : supprimé par le premier lot.
- **Tests** : 9 ; **assertions** (développées dans les aides) : 99 ; sorts : retirer 9

## `test_le_message_supprimer_archive_la_caisse_relit_l_archive_puis_supprime_la_base`

- **Ligne** : 51
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : horloge : `$this->travelTo(self::aParis('2026-11-20 15:00:00'))` ; `$this->travelTo(self::aParis('2026-11-21 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreDansLaCopie($copie, 'Les Halles')` ; `$this->postJson('/interne/messages', $this->messageSigne(['quoi' => 'supprimer', 'reference' => $copie->reference]))` ; `app(BasesDeLaDemonstration::class)` ; `app(ArchiverUneCopie::class)` ; `app(SignataireFiscal::class)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (27) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $reponse->assertOk() ⟵ DemonstrationTestCase::entrerParLeLien()
3. $this->assertNotNull($temoin) ⟵ DemonstrationTestCase::entrerParLeLien()
4. ->assertOk()
5. ->assertExactJson(['etat' => 'supprimee'])
6. $this->assertSame(EtatDUneCopie::Supprimee, $copie->etat)
7. $this->assertFalse(app(BasesDeLaDemonstration::class)->existe((string) $copie->nom_de_la_base), 'La base de la copie est supprimée.')
8. $this->assertDirectoryDoesNotExist(DossiersDeLaDemonstration::dUneCopie($copie->reference))
9. $this->assertSame(0, Lien::on('demo_admin')->where('copie_id', $copie->id)->whereNull('retire_le')->count())
10. $this->assertSame(0, Temoin::on('demo_admin')->where('copie_id', $copie->id)->whereNull('retire_le')->count())
11. $this->assertSame('supprimer', $archive->motif)
12. $this->assertSame('2032-11-21T09:00:00Z', MessagesSignes::instant($archive->a_effacer_le), 'L\'archive se garde six ans.')
13. $this->assertStringStartsWith(DossiersDeLaDemonstration::desArchives($copie->reference).'/', $archive->chemin)
14. $this->assertSame(hash_file('sha256', $archive->chemin), $archive->empreinte)
15. $this->assertTrue($zip->open($chemin, ZipArchive::RDONLY)) ⟵ ArchiveAvantSuppressionTest::fichiersDuZip()
16. $this->assertSame(['archivee_le', 'cle_id', 'creee_le', 'fichiers', 'fin', 'format', 'magasins', 'motif', 'prete_le', 'reference', 'repere', 'type', 'version_du_code', 'version_du_module_fiscal'], array_keys($sommaire), 'Le sommaire ne porte que la référence, le repère, le type et des données fictives de la copie.')
17. $this->assertSame($copie->reference, $sommaire['reference'])
18. $this->assertSame('K7M2QD', $sommaire['repere'])
19. $this->assertTrue(app(SignataireFiscal::class)->verifier($fichiers['sommaire.json'], $fichiers['sommaire.sig'], $sommaire['cle_id']), 'Le sommaire est signé par la clé de caisse de démonstration.')
20. $this->assertCount(2, $codes)
21. $this->assertArrayHasKey($code.'/registre.csv', $fichiers)
22. $this->assertStringContainsString(';'.CodeEvenement::SortieDuModeDemonstration->value.';', $journal, 'Chaque magasin porte la sortie du mode d\'entraînement (JET 105).')
23. $this->assertStringContainsString(';'.CodeEvenement::OperationDeControle->value.';', $journal, 'La vérification du registre a eu lieu avant l\'export.')
24. $this->assertCount(1, $halles, 'Seul le magasin qui a vendu a un ticket Z, celui de la journée du 20 novembre.')
25. $this->assertSame(1200, $halles->first()['grands_totaux']['perpetuel_reel'])
26. $this->assertNotEmpty(array_filter(array_keys($fichiers), fn (string $nom): bool => str_contains($nom, '/tickets-z/') && str_ends_with($nom, '.pdf')))
27. $this->assertSame($empreinte, hash('sha256', $fichiers[$nom]))
~~~~~

## `test_la_tache_de_chaque_heure_archive_puis_supprime_la_seule_copie_arrivee_a_sa_fin`

- **Ligne** : 104
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : horloge : `$this->travelTo(self::aParis('2026-11-20 15:00:00'))` ; `$this->travelTo(self::aParis('2026-11-21 15:00:00'))` ; `$this->travelTo($echue->fin->addSecond())` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->artisan('demonstration:supprimer-les-copies-echues')` ; `app(BasesDeLaDemonstration::class)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (8) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. ->assertSuccessful()
3. $this->assertSame(EtatDUneCopie::Supprimee, $echue->fresh()?->etat, 'La copie arrivée à sa fin est supprimée par la tâche de chaque heure (C.14).')
4. $this->assertFalse(app(BasesDeLaDemonstration::class)->existe((string) $echue->nom_de_la_base))
5. $this->assertSame('trente_jours', Archive::on('demo_admin')->where('reference', $echue->reference)->sole()->motif, 'Son archive est faite et relue avant le DROP DATABASE.')
6. $this->assertSame(EtatDUneCopie::Prete, $vivante->fresh()?->etat, 'Une copie qui n\'est pas à sa fin reste.')
7. $this->assertTrue(app(BasesDeLaDemonstration::class)->existe((string) $vivante->nom_de_la_base))
8. $this->assertSame(0, Archive::on('demo_admin')->where('reference', $vivante->reference)->count())
~~~~~

## `test_recommencer_archive_puis_refait_la_copie_avec_la_meme_reference_le_meme_lien_et_la_meme_fin`

- **Ligne** : 122
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->postJson('/interne/messages', $this->messageSigne(['quoi' => 'recommencer', 'reference' => $copie->reference]))` ; `app(BasesDeLaDemonstration::class)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (18) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $reponse->assertOk() ⟵ DemonstrationTestCase::entrerParLeLien()
3. $this->assertNotNull($temoin) ⟵ DemonstrationTestCase::entrerParLeLien()
4. ->assertOk()
5. ->assertExactJson(['etat' => 'prete', 'generation' => 1])
6. $this->assertNotNull($refaite)
7. $this->assertSame(EtatDUneCopie::Prete, $refaite->etat)
8. $this->assertNotSame($ancienneBase, $refaite->nom_de_la_base, 'La copie refaite a une base neuve.')
9. $this->assertFalse(app(BasesDeLaDemonstration::class)->existe($ancienneBase))
10. $this->assertTrue(app(BasesDeLaDemonstration::class)->existe((string) $refaite->nom_de_la_base))
11. $this->assertSame($enUtc($attendu), $obtenu === null ? null : $enUtc($obtenu), $message) ⟵ TestCase::assertMemeInstant()
12. $this->assertMemeInstant($copie->fin, $refaite->fin, 'Recommencer ne change pas la date de fin (choix 11).')
13. $this->assertSame($lien->id, Lien::on('demo_admin')->where('copie_id', $copie->id)->whereNull('retire_le')->sole()->id, 'Le même lien sert toujours.')
14. $this->assertNull(Temoin::on('demo_admin')->where('copie_id', $copie->id)->sole()->compte_choisi, 'Le compte choisi en dernier est effacé : la visite suivante choisit de nouveau.')
15. $this->assertSame(FinDesCopies::MOTIF_REMISE_A_ZERO, $refaite->motif_du_message)
16. $this->assertStringStartsWith('Votre démonstration a été remise à zéro le ', (string) $refaite->message)
17. $this->assertSame('recommencer', Archive::on('demo_admin')->where('reference', $copie->reference)->sole()->motif)
18. ->assertRedirect()
~~~~~

## `test_recommencer_dit_en_preparation_tant_que_le_travail_attend_son_tour_et_n_en_lance_qu_un`

- **Ligne** : 150
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->postJson('/interne/messages', $this->messageSigne(['quoi' => 'recommencer', 'reference' => $copie->reference]))` ; `$this->postJson('/interne/messages', $this->messageSigne(['quoi' => 'recommencer', 'reference' => str_repeat('f', 32)]))`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (7) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. ->assertStatus(202)
3. ->assertExactJson(['etat' => 'en_preparation', 'generation' => 1])
4. Bus::assertDispatched(RefaireUneCopie::class, fn (RefaireUneCopie $travail): bool => $travail->reference === $copie->reference)
5. ->assertStatus(202)
6. Bus::assertDispatchedTimes(RefaireUneCopie::class, 1)
7. ->assertStatus(410)
~~~~~

## `test_une_archive_qui_echoue_arrete_la_suppression_et_l_etat_publie_le_dit`

- **Ligne** : 166
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(FinDesCopies::class)` ; `app(BasesDeLaDemonstration::class)` ; `app(EtatDuSite::class)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (8) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $this->fail('L\'archive aurait dû échouer.')
3. $this->assertSame(EtatDUneCopie::EnArchivage, $copie->etat)
4. $this->assertNotNull($copie->cause_de_l_echec)
5. $this->assertTrue(app(BasesDeLaDemonstration::class)->existe((string) $copie->nom_de_la_base), 'Jamais de DROP DATABASE sans archive relue.')
6. $this->assertSame(0, Archive::on('demo_admin')->count())
7. $this->assertSame([], glob(DossiersDeLaDemonstration::desArchives($copie->reference).'/*') ?: [], 'Aucun ZIP à moitié écrit ne reste.')
8. $this->assertContains('1 copie(s) arrêtée(s) par une erreur pendant l\'archive de leur caisse ou leur remise à zéro : leur base n\'est pas supprimée sans archive relue.', app(EtatDuSite::class)->construire()['problemes'],)
~~~~~

## `test_une_remise_a_zero_dont_l_archive_echoue_garde_sa_base_jusqu_a_ce_que_sa_reprise_l_archive`

- **Ligne** : 189
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : horloge : `$this->travelTo(self::aParis('2026-11-20 15:00:00'))` ; `$this->travelTo(self::aParis('2026-11-20 16:30:00'))` ; `$this->travelTo(self::aParis('2026-11-20 18:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendreDansLaCopie($copie, 'Les Halles')` ; `::dispatchSync(new RefaireUneCopie($copie->reference))` ; `(new RefaireUneCopie($copie->reference))` ; `app(EtatDuSite::class)` ; `Artisan::call('demonstration:reprendre-les-copies')` ; `app(BasesDeLaDemonstration::class)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (16) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $this->fail('L\'archive aurait dû échouer.')
3. $this->assertSame(EtatDUneCopie::ARefaire, $copie->etat, 'Jamais « en échec » : une copie en échec se refait depuis le modèle.')
4. $this->assertSame($base, $copie->nom_de_la_base)
5. $this->assertNotNull($copie->cause_de_l_echec)
6. $this->assertEquals(self::aParis('2026-11-20 16:00:00'), $copie->prochain_essai_le)
7. $this->assertContains('1 copie(s) arrêtée(s) par une erreur pendant l\'archive de leur caisse ou leur remise à zéro : leur base n\'est pas supprimée sans archive relue.', app(EtatDuSite::class)->construire()['problemes'],)
8. $this->fail('L\'archive aurait dû échouer de nouveau.')
9. $this->assertTrue(app(BasesDeLaDemonstration::class)->existe($base), 'La reprise ne supprime jamais une base sans son archive.')
10. $this->assertSame(1, BrancherUneBase::pendant(BrancherUneBase::parLAdministration($base), fn (): int => DB::table('factures')->where('id', $vente->id)->count()))
11. $this->assertSame(0, Archive::on('demo_admin')->count())
12. $this->assertSame(0, Artisan::call('demonstration:reprendre-les-copies'))
13. $this->assertSame(EtatDUneCopie::Prete, $refaite?->etat)
14. $this->assertNotSame($base, $refaite->nom_de_la_base)
15. $this->assertFalse(app(BasesDeLaDemonstration::class)->existe($base), 'L\'ancienne base n\'est supprimée qu\'après son archive relue.')
16. $this->assertSame('recommencer', Archive::on('demo_admin')->where('reference', $copie->reference)->sole()->motif)
~~~~~

## `test_la_preparation_ne_supprime_jamais_une_base_qui_existait_avant_elle`

- **Ligne** : 239
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CopiesDeLaDemonstration::class)` ; `app(BasesDeLaDemonstration::class)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (5) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $this->fail('La préparation devait refuser de remplacer une base qui existe encore.')
3. $this->assertSame(CopiesDeLaDemonstration::CAUSE_BASE_A_ARCHIVER, $refus->getMessage())
4. $this->assertTrue(app(BasesDeLaDemonstration::class)->existe($base))
5. $this->assertSame($base, $copie->fresh()?->nom_de_la_base)
~~~~~

## `test_une_archive_modifiee_ne_se_relit_plus`

- **Ligne** : 256
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ArchiverUneCopie::class)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (4) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $this->assertTrue($zip->open($archive->chemin))
3. $this->expectException(ArchiveImpossible::class)
4. $this->expectExceptionMessage('le fichier « '.$nom.' » manque ou a changé')
~~~~~

## `test_les_archives_de_six_ans_s_effacent_et_pas_celles_d_avant`

- **Ligne** : 273
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : horloge : `$this->travelTo(self::aParis('2026-11-20 10:00:00'))` ; `$this->travelTo(self::aParis('2026-11-20 11:00:00'))` ; `$this->travelTo(self::aParis('2032-11-20 10:30:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ArchiverUneCopie::class)` ; `Artisan::call('demonstration:purger-les-archives')`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (6) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $this->assertSame(0, Artisan::call('demonstration:purger-les-archives'))
3. $this->assertFileDoesNotExist($ancienne->chemin)
4. $this->assertNull(Archive::on('demo_admin')->find($ancienne->id))
5. $this->assertFileExists($recente->chemin)
6. $this->assertNotNull(Archive::on('demo_admin')->find($recente->id))
~~~~~
