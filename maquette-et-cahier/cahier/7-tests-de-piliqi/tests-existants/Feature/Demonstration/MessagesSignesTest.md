# `tests/Feature/Demonstration/MessagesSignesTest.php`

- **Sort du fichier** : retirer
- **Module** : 19 (9)
- **Objet** : Site de démonstration (copies, bases modèles, lien, messages signés) : supprimé par le premier lot.
- **Tests** : 9 ; **assertions** (développées dans les aides) : 71 ; sorts : retirer 9

## `test_un_message_creer_signe_par_la_bonne_cle_cree_la_copie_et_repete_n_en_cree_pas_une_seconde`

- **Ligne** : 31
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : aides : `creer()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->creer('0123456789abcdef0123456789abcdef')` ; `$this->postJson('/interne/messages', $this->messageSigne($creer))`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (8) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. ->assertOk()
3. ->assertExactJson(['etat' => 'prete', 'generation' => 1])
4. ->assertOk()
5. ->assertExactJson(['etat' => 'prete', 'generation' => 1])
6. $this->assertSame(EtatDUneCopie::Prete, $copie->etat)
7. $this->assertSame('K7M2QD', $copie->repere)
8. $this->assertSame(1, Lien::on('demo_admin')->count())
~~~~~

## `test_le_lien_et_le_billet_d_une_copie_tout_juste_demandee_menent_a_la_page_d_attente_avant_le_travail_de_creation`

- **Ligne** : 49
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : aides : `creer()` ; horloge : `$this->travelTo(self::aParis('2026-11-16 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->postJson('/interne/messages', $this->messageSigne([...$this->creer($reference), 'empreinte_du_lien' => hash('sha256', $secret)]))` ; `$this->creer($reference)` ; `$this->withHeaders(['Origin' => 'https://piliqi.test'])`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (13) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. ->assertStatus(202)
3. ->assertExactJson(['etat' => 'en_preparation', 'generation' => 1])
4. Bus::assertDispatched(CreerUneCopie::class, fn (CreerUneCopie $travail): bool => $travail->demande['reference'] === $reference)
5. $this->assertSame(EtatDUneCopie::EnPreparation, $copie->etat)
6. $this->assertNull($copie->nom_de_la_base, 'Le travail de création n\'est pas encore passé.')
7. $reponse->assertOk() ⟵ DemonstrationTestCase::entrerParLeLien()
8. $this->assertNotNull($temoin) ⟵ DemonstrationTestCase::entrerParLeLien()
9. ->assertStatus(503)
10. ->assertSee('Votre démonstration se prépare')
11. ->assertSee('http-equiv="refresh"', false)
12. ->assertRedirect('/choisir')
13. ->assertStatus(303)
~~~~~

## `test_le_role_des_pages_n_inscrit_une_copie_que_par_sa_fonction_et_ne_la_change_jamais`

- **Ligne** : 73
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : aides : `creer()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->postJson('/interne/messages', $this->messageSigne($this->creer('0123456789abcdef0123456789abcdef')))` ; `$this->creer('0123456789abcdef0123456789abcdef')`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (6) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. ->assertOk()
3. $this->fail('Le rôle des pages a pu écrire les copies ou les liens hors de la fonction d\'inscription.')
4. $this->assertSame('42501', $refus->errorInfo[0] ?? null, $refus->getMessage())
5. $this->assertSame(EtatDUneCopie::Prete, $copie->fresh()?->etat)
6. $this->assertSame(1, Lien::on('demo_admin')->count())
~~~~~

## `test_un_message_hors_de_ses_bornes_est_refuse_avec_sa_cause_sans_rien_creer`

- **Ligne** : 120
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : préparation : DataProvider ; aides : `creer()` ; horloge : `$this->travelTo(self::aParis('2026-11-16 11:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->postJson('/interne/messages', $this->messageSigne([...$this->creer('0123456789abcdef0123456789abcdef'), ...$change]))` ; `$this->creer('0123456789abcdef0123456789abcdef')`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (4) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. ->assertUnprocessable()
3. ->assertExactJson(['cause' => $cause])
4. $this->assertSame(0, Copie::on('demo_admin')->count())
~~~~~

## `test_une_signature_fausse_ou_d_une_autre_cle_est_refusee`

- **Ligne** : 130
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : aides : `creer()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->creer('0123456789abcdef0123456789abcdef')` ; `$this->postJson('/interne/messages', ['message' => $signe['message'], 'signature' => $this->messageSigne(['quoi' => 'etat', 'reference' => str_repeat…` ; `$this->postJson('/interne/messages', $this->messageSigne($this->creer('0123456789abcdef0123456789abcdef'), $autre))` ; `$this->postJson('/interne/messages', $this->messageSigne([...$this->creer('0123456789abcdef0123456789abcdef'), 'kid' => 'inconnue']))`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (8) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. ->assertUnprocessable()
3. ->assertExactJson(['cause' => 'La signature du message est fausse.'])
4. ->assertUnprocessable()
5. ->assertExactJson(['cause' => 'La signature du message est fausse.'])
6. ->assertUnprocessable()
7. ->assertExactJson(['cause' => 'La clé du message est inconnue.'])
8. $this->assertSame(0, Copie::on('demo_admin')->count())
~~~~~

## `test_un_message_rejoue_trop_ancien_ou_venu_du_futur_est_refuse`

- **Ligne** : 144
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : horloge : `$this->travelTo(self::aParis('2026-11-16 11:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->postJson('/interne/messages', $signe)` ; `$this->postJson('/interne/messages', $this->messageSigne([...$etat, 'emis_le' => '2026-11-16T09:54:59Z']))` ; `$this->postJson('/interne/messages', $this->messageSigne([...$etat, 'emis_le' => '2026-11-16T10:00:31Z']))` ; `$this->postJson('/interne/messages', $this->messageSigne([...$etat, 'emis_le' => '2026-11-16T09:55:01Z']))`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (9) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. ->assertStatus(410)
3. ->assertUnprocessable()
4. ->assertExactJson(['cause' => 'Ce message a déjà été reçu.'])
5. ->assertUnprocessable()
6. ->assertExactJson(['cause' => 'Le message est trop ancien.'])
7. ->assertUnprocessable()
8. ->assertExactJson(['cause' => 'Le message est émis dans le futur.'])
9. ->assertStatus(410)
~~~~~

## `test_au_dela_de_trente_refus_dans_la_minute_l_adresse_recoit_429_sans_que_rien_ne_soit_lu`

- **Ligne** : 159
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : horloge : `$this->travelTo(self::aParis('2026-11-16 11:00:00'))` ; `$this->travel(61)` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->postJson('/interne/messages', $this->messageSigne(['quoi' => 'etat', 'reference' => str_repeat('c', 32)]))` ; `$this->postJson('/interne/messages', ['message' => '{}', 'signature' => 'fausse'])` ; `$this->postJson('/interne/messages', $signe)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (6) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. ->assertStatus(410)
3. ->assertUnprocessable()
4. ->assertTooManyRequests()
5. ->assertExactJson(['cause' => MessagesDuSiteReelController::TROP_DE_REFUS])
6. ->assertStatus(410)
~~~~~

## `test_etat_ne_change_rien_et_rend_l_etat_de_la_copie`

- **Ligne** : 179
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->postJson('/interne/messages', $this->messageSigne(['quoi' => 'etat', 'reference' => $copie->reference]))`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (4) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. ->assertOk()
3. ->assertExactJson(['etat' => 'prete', 'generation' => 1])
4. $this->assertEquals($copie->getAttributes(), $copie->fresh()?->getAttributes())
~~~~~

## `test_renouveler_le_lien_retire_l_ancien_lien_et_toutes_les_visites_et_repond_la_generation`

- **Ligne** : 188
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->postJson('/interne/messages', $this->messageSigne(['quoi' => 'renouveler_le_lien', 'reference' => $copie->reference, 'empreinte_du_lien' => $n…` ; `$this->postJson('/interne/messages', $this->messageSigne(['quoi' => 'renouveler_le_lien', 'reference' => $copie->reference, 'empreinte_du_lien' => ha…`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (13) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $reponse->assertOk() ⟵ DemonstrationTestCase::entrerParLeLien()
3. $this->assertNotNull($temoin) ⟵ DemonstrationTestCase::entrerParLeLien()
4. ->assertOk()
5. ->assertExactJson(['etat' => 'prete', 'generation' => 2])
6. $this->assertSame(2, $copie->fresh()?->generation_du_lien)
7. $this->assertSame([$nouveau], Lien::on('demo_admin')->whereNull('retire_le')->pluck('empreinte')->all())
8. $this->assertSame(0, Temoin::on('demo_admin')->whereNull('retire_le')->count(), 'Un renouvellement coupe toutes les visites.')
9. ->assertOk()
10. ->assertExactJson(['etat' => 'prete', 'generation' => 2])
11. ->assertUnprocessable()
12. ->assertUnprocessable()
13. ->assertExactJson(['cause' => 'Cette génération du lien est plus ancienne que celle que la démonstration connaît.'])
~~~~~
