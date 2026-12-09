# `tests/Feature/Demonstration/MisesAJourDesCopiesTest.php`

- **Sort du fichier** : retirer
- **Module** : 26 (6)
- **Objet** : Site de démonstration (copies, bases modèles, lien, messages signés) : supprimé par le premier lot.
- **Tests** : 6 ; **assertions** (développées dans les aides) : 76 ; sorts : retirer 6

## `test_refaire_les_copies_garde_la_reference_le_lien_et_la_fin_et_montre_le_message_une_fois`

- **Ligne** : 47
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : horloge : `$this->travelTo(self::aParis('2026-11-20 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->artisan('demonstration:refaire-les-copies')` ; `app(BasesDeLaDemonstration::class)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (17) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $reponse->assertOk() ⟵ DemonstrationTestCase::entrerParLeLien()
3. $this->assertNotNull($temoin) ⟵ DemonstrationTestCase::entrerParLeLien()
4. ->assertSuccessful()
5. $this->assertSame(EtatDUneCopie::Prete, $refaite->etat)
6. $this->assertSame($copie->reference, $refaite->reference)
7. $this->assertNotSame($ancienneBase, $refaite->nom_de_la_base, 'La copie repart du nouveau modèle, dans une base neuve.')
8. $this->assertFalse(app(BasesDeLaDemonstration::class)->existe($ancienneBase))
9. $this->assertSame($copie->fin->getTimestamp(), $refaite->fin->getTimestamp(), 'Même fin.')
10. $this->assertSame($lien->id, Lien::on('demo_admin')->where('copie_id', $copie->id)->whereNull('retire_le')->sole()->id, 'Même lien.')
11. $this->assertNull(Temoin::on('demo_admin')->where('copie_id', $copie->id)->sole()->compte_choisi, 'Le compte choisi en dernier est effacé.')
12. $this->assertSame('mise_a_jour', Archive::on('demo_admin')->where('reference', $copie->reference)->sole()->motif, 'La caisse est archivée avant la suppression de l\'ancienne base.')
13. $this->assertSame($message, $refaite->message)
14. ->assertOk()
15. ->assertSee($message, false)
16. ->assertOk()
17. ->assertDontSee($message, false)
~~~~~

## `test_tout_effacer_vide_le_registre_et_les_archives_garde_les_modeles_et_refuse_en_production`

- **Ligne** : 74
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->artisan('demonstration:refaire-les-copies')` ; `$this->artisan('demonstration:tout-effacer')` ; `app(BasesDeLaDemonstration::class)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (12) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $reponse->assertOk() ⟵ DemonstrationTestCase::entrerParLeLien()
3. $this->assertNotNull($temoin) ⟵ DemonstrationTestCase::entrerParLeLien()
4. ->assertSuccessful()
5. ->assertFailed()
6. ->expectsOutputToContain('Rien n\'a été effacé')
7. $this->assertSame(1, Copie::on('demo_admin')->count())
8. ->assertSuccessful()
9. $this->assertFalse(app(BasesDeLaDemonstration::class)->existe((string) $copie->nom_de_la_base), 'La base de la copie est supprimée.')
10. $this->assertSame(0, DB::connection('demo_admin')->table($table)->count(), "La table {$table} du registre est vide.")
11. $this->assertDirectoryDoesNotExist(DossiersDeLaDemonstration::racine().'/archives')
12. $this->assertSame($modeles, Modele::on('demo_admin')->count(), 'Les bases modèles restent.')
~~~~~

## `test_migrer_les_copies_migre_chacune_apres_son_archive_et_refait_celle_qui_echoue_sans_toucher_les_autres`

- **Ligne** : 99
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : horloge : `$this->travelTo(self::aParis('2026-11-20 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->artisan('demonstration:migrer-les-copies', ['--dossier' => [$dossier]])` ; `app(OuvertureDUneCopie::class)` ; `app(EtatDuSite::class)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (18) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. ->assertSuccessful()
3. $this->assertSame(EtatDUneCopie::Prete, $migree->etat)
4. $this->assertTrue(app(OuvertureDUneCopie::class)->pendant($migree, fn (): bool => Schema::hasTable('essai_de_mise_a_jour')), 'La copie a reçu la migration, en gardant ses données.')
5. $this->assertSame(EmpreinteDuSchema::duCode(), $migree->empreinte_du_schema)
6. $this->assertSame(FinDesCopies::MOTIF_MIGRATION_REUSSIE, $migree->motif_du_message)
7. $this->assertStringContainsString('vos essais sont gardés', (string) $migree->message)
8. $this->assertSame(0, Archive::on('demo_admin')->where('reference', $migree->reference)->count(), 'L\'archive d\'avant une migration réussie est effacée.')
9. $this->assertNotSame([], $evenements)
10. $this->assertSame(['100', '105', '100'], $suite, 'La copie migrée et resservie rentre dans le mode d\'entraînement : aucune vente ne suit la sortie (JET 105) de l\'archive d\'avant la migration sans nouvelle entrée (JET 100).')
11. $this->assertSame(EtatDUneCopie::Prete, $refaite->etat, 'La copie dont la migration échoue est refaite depuis le nouveau modèle.')
12. $this->assertNotSame($ratee->nom_de_la_base, $refaite->nom_de_la_base)
13. $this->assertSame($ratee->fin->getTimestamp(), $refaite->fin->getTimestamp())
14. $this->assertSame(FinDesCopies::MOTIF_MIGRATION_RATEE, $refaite->motif_du_message)
15. $this->assertSame('PILIQI a été mis à jour le 20/11/2026. Votre démonstration a dû être refaite : vos essais n\'ont pas pu être gardés. Votre lien reste le même.', $refaite->message)
16. $this->assertSame([MigrationDesCopies::MOTIF_DE_L_ARCHIVE], Archive::on('demo_admin')->where('reference', $ratee->reference)->pluck('motif')->all(), 'L\'archive faite avant la migration couvre la suppression : une seule archive.')
17. $this->assertSame(['migrees' => 1, 'refaites' => 1, 'laissees' => 0], array_intersect_key((array) MigrationDesCopies::dernierTableau(), array_flip(['migrees', 'refaites', 'laissees'])))
18. $this->assertNotEmpty(array_filter(app(EtatDuSite::class)->construire()['problemes'], static fn (string $ligne): bool => str_starts_with($ligne, 'Dernière mise à jour des copies : 1 migrée(s), 1 refaite(s)')), 'Le tableau final paraît dans l\'état publié, sans aucune référence.')
~~~~~

## `test_une_copie_pas_encore_a_jour_n_est_jamais_servie`

- **Ligne** : 146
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
2. $reponse->assertOk() ⟵ DemonstrationTestCase::entrerParLeLien()
3. $this->assertNotNull($temoin) ⟵ DemonstrationTestCase::entrerParLeLien()
4. ->assertStatus(503)
5. ->assertSee('Mise à jour en cours, une minute')
6. ->assertStatus(503)
7. ->assertSee('Mise à jour en cours, une minute')
~~~~~

## `test_une_copie_dont_la_base_a_disparu_est_refaite_a_la_visite_suivante_sans_erreur_technique`

- **Ligne** : 162
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : horloge : `$this->travelTo(self::aParis('2026-11-20 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(BasesDeLaDemonstration::class)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (15) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $reponse->assertOk() ⟵ DemonstrationTestCase::entrerParLeLien()
3. $this->assertNotNull($temoin) ⟵ DemonstrationTestCase::entrerParLeLien()
4. ->assertStatus(503)
5. ->assertSee('Votre démonstration se prépare')
6. $this->assertSame(EtatDUneCopie::Prete, $refaite->etat, 'La copie perdue est refaite depuis le modèle (E.7), par le travail que la visite a demandé.')
7. $this->assertSame($copie->reference, $refaite->reference)
8. $this->assertNotSame($copie->nom_de_la_base, $refaite->nom_de_la_base)
9. $this->assertTrue(app(BasesDeLaDemonstration::class)->existe((string) $refaite->nom_de_la_base))
10. $this->assertSame($lien->id, Lien::on('demo_admin')->where('copie_id', $copie->id)->whereNull('retire_le')->sole()->id, 'Même lien.')
11. $this->assertSame($copie->fin->getTimestamp(), $refaite->fin->getTimestamp(), 'Même fin.')
12. $this->assertSame(FinDesCopies::MOTIF_PERDUE, $refaite->motif_du_message)
13. $this->assertSame(0, Archive::on('demo_admin')->where('reference', $copie->reference)->count(), 'Sans base, il n\'y a rien à archiver.')
14. ->assertOk()
15. ->assertSee($message, false)
~~~~~

## `test_une_copie_perdue_ne_demande_sa_refection_qu_une_fois_tant_qu_elle_n_est_pas_finie`

- **Ligne** : 188
- **Sort** : retirer
- **Module** : 26
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(BasesDeLaDemonstration::class)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (7) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $reponse->assertOk() ⟵ DemonstrationTestCase::entrerParLeLien()
3. $this->assertNotNull($temoin) ⟵ DemonstrationTestCase::entrerParLeLien()
4. ->assertStatus(503)
5. ->assertSee('Votre démonstration se prépare')
6. Bus::assertDispatchedTimes(RefaireUneCopie::class, 1)
7. Bus::assertDispatched(RefaireUneCopie::class, fn (RefaireUneCopie $travail): bool => $travail->reference === $copie->reference && $travail->motif === FinDesCopies::MOTIF_PERDUE)
~~~~~
