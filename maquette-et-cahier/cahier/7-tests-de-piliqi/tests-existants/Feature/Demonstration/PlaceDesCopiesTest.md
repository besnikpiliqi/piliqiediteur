# `tests/Feature/Demonstration/PlaceDesCopiesTest.php`

- **Sort du fichier** : retirer
- **Module** : 19 (6)
- **Objet** : Site de démonstration (copies, bases modèles, lien, messages signés) : supprimé par le premier lot.
- **Tests** : 6 ; **assertions** (développées dans les aides) : 39 ; sorts : retirer 6

## `test_au_dela_de_sa_place_la_copie_passe_en_lecture_seule_juste_sous_la_limite_non`

- **Ligne** : 42
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->artisan('demonstration:mesurer-les-copies')`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (6) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. ->assertSuccessful()
3. $this->assertSame(EtatDUneCopie::Prete, $mesuree->etat, 'Une copie à sa limite, pas au-delà, se sert toujours.')
4. $this->assertLessThanOrEqual(PlaceDesCopies::limiteDe(Modele::on('demo_admin')->whereKey($modele->id)->sole()), $mesuree->taille_mesuree)
5. ->assertSuccessful()
6. $this->assertSame(EtatDUneCopie::EnLectureSeule, Copie::on('demo_admin')->whereKey($copie->id)->sole()->etat, 'Un ZIP préparé compte dans sa place : la copie passe en lecture seule.')
~~~~~

## `test_en_lecture_seule_la_consultation_reste_et_chaque_geste_qui_ecrit_est_refuse_en_francais`

- **Ligne** : 63
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (10) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $reponse->assertOk() ⟵ DemonstrationTestCase::entrerParLeLien()
3. $this->assertNotNull($temoin) ⟵ DemonstrationTestCase::entrerParLeLien()
4. $choix->assertRedirect()
5. $this->assertAuthenticatedAs($proprietaire)
6. ->assertOk()
7. ->assertSee(PlaceDesCopies::MESSAGE, false)
8. $refus->assertRedirect($accueil)
9. $this->assertSame(PlaceDesCopies::MESSAGE, data_get($session?->get('filament.notifications'), '0.title'), 'Le refus se dit en français, sur la page d\'où le geste part.')
10. $this->assertNotSame('Nom changé', $this->dansLaCopie($copie, fn (): string => User::query()->orderBy('id')->firstOrFail()->name), 'Rien n\'est écrit.')
~~~~~

## `test_la_garde_ne_refuse_que_les_gestes_d_une_copie_en_lecture_seule`

- **Ligne** : 91
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (6) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $this->assertSame('Copie servie', User::query()->orderBy('id')->firstOrFail()->name, 'Une copie servie écrit.')
3. $this->assertSame('Consultation', User::query()->orderBy('id')->firstOrFail()->name, 'Une page qui s\'affiche garde les traces de sa consultation.')
4. $this->assertSame('Geste permis', User::query()->orderBy('id')->firstOrFail()->name, 'Le changement de compte du bandeau reste permis.')
5. $this->fail('Un geste qui écrit aurait dû être refusé.')
6. $this->assertSame(PlaceDesCopies::MESSAGE, $refus->getMessage())
~~~~~

## `test_une_piece_qui_ferait_depasser_la_place_est_refusee_avec_le_meme_message`

- **Ligne** : 122
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `MARGE_DE_PLACE`.
- **Geste** : `app(ControleDesFichiers::class)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (7) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $this->fail('Le PDF vide aurait dû être refusé, mais pas pour sa place.')
3. $this->assertNotSame(RaisonDuRefus::PlaceDeLaDemonstration, $refus->raison, 'Une pièce qui tient dans la place restante n\'est pas refusée pour sa place.')
4. $this->fail('La pièce aurait dû être refusée.')
5. $this->assertSame(RaisonDuRefus::PlaceDeLaDemonstration, $refus->raison)
6. $this->assertSame('Le fichier « facture.pdf » est refusé. '.PlaceDesCopies::MESSAGE, $refus->getMessage())
7. $this->assertFalse(PlaceDesCopies::depasseraitLaPlace(1024 * 1024), 'Hors d\'une copie, la place ne compte pas.')
~~~~~

## `test_sous_la_place_libre_minimale_du_disque_aucune_copie_neuve_ne_se_cree_et_l_editeur_est_alerte`

- **Ligne** : 153
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EtatDuSite::class)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (5) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $this->assertSame(EtatDUneCopie::EnAttenteDUnePlace, $copie->etat, 'Le disque des copies sous sa place libre minimale : la demande attend une place, sans base créée.')
3. $this->assertNull($copie->nom_de_la_base)
4. $this->assertNotEmpty(array_filter(app(EtatDuSite::class)->construire()['problemes'], static fn (string $probleme): bool => str_contains($probleme, 'plus aucune copie neuve ne se crée')), 'L\'état publié alerte l\'éditeur.')
5. $this->assertSame([], array_filter(app(EtatDuSite::class)->construire()['problemes'], static fn (string $probleme): bool => str_contains($probleme, 'plus aucune copie neuve ne se crée')))
~~~~~

## `test_une_copie_se_cree_quand_le_dossier_des_copies_et_son_parent_n_existent_pas_encore`

- **Ligne** : 168
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (5) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $this->assertDirectoryDoesNotExist($neuf)
3. $this->assertGreaterThan(0, EtatDuSite::placeLibre(), 'La place se mesure sur le premier dossier qui existe en remontant de la racine.')
4. $this->assertSame(EtatDUneCopie::Prete, $copie->etat, 'Un poste neuf, ou une racine de production pas encore créée, n\'empêche aucune copie.')
5. $this->assertDirectoryExists(DossiersDeLaDemonstration::dUneCopie($copie->reference))
~~~~~
