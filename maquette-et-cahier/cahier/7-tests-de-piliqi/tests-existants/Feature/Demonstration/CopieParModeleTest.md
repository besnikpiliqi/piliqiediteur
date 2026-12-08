# `tests/Feature/Demonstration/CopieParModeleTest.php`

- **Sort du fichier** : retirer
- **Module** : 19 (9)
- **Objet** : Site de démonstration (copies, bases modèles, lien, messages signés) : supprimé par le premier lot.
- **Tests** : 9 ; **assertions** (développées dans les aides) : 50 ; sorts : retirer 9

## `test_une_copie_se_fait_depuis_le_modele_de_son_type_sous_un_nom_tire_au_hasard_et_le_modele_reste_intact`

- **Ligne** : 35
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `::dispatchSync(new CreerUneCopie($this->demande('0123456789abcdef0123456789abcdef', 'K7M2QD')))` ; `(new CreerUneCopie($this->demande('0123456789abcdef0123456789abcdef', 'K7M2QD')))`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (13) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $this->assertSame(EtatDUneCopie::Prete, $copie->etat)
3. $this->assertSame($modele->id, $copie->modele_id)
4. $this->assertSame($modele->empreinte_du_schema, $copie->empreinte_du_schema)
5. $this->assertMatchesRegularExpression(BasesDeLaDemonstration::MOTIF_D_UNE_COPIE, (string) $copie->nom_de_la_base)
6. $this->assertStringNotContainsString('0123456789abcdef', (string) $copie->nom_de_la_base, 'Le nom de la base ne dit rien de la demande.')
7. $this->assertSame(1, $copie->liens()->count())
8. $this->assertNotNull($base)
9. $this->assertTrue((bool) $base->datistemplate, 'Le modèle reste un modèle après la copie.')
10. $this->assertFalse((bool) $base->datallowconn)
11. $this->assertSame(SiteDePiliqi::Demonstration, $lu['marque'])
12. $this->assertSame(['La République', 'Les Halles'], $lu['magasins'])
13. $this->assertSame('UTC', $lu['fuseau'])
~~~~~

## `test_une_copie_a_les_reglages_de_la_base_que_la_copie_par_template_ne_reprend_pas`

- **Ligne** : 64
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `::dispatchSync(new CreerUneCopie($this->demande('aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'ACDEFG', TypeDActivite::Services)))` ; `(new CreerUneCopie($this->demande('aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'ACDEFG', TypeDActivite::Services)))`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (5) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $this->assertStringContainsString('TimeZone=UTC', (string) $reglages)
3. $this->assertStringContainsString('demo_app=c/', $droits, 'Le rôle des pages se connecte à la copie.')
4. $this->assertDoesNotMatchRegularExpression('/(^|[{,])=/', $droits, 'PUBLIC ne se connecte plus à la copie.')
5. $this->assertSame(['insertion' => true, 'modification' => false, 'suppression' => false, 'clients' => true], $privileges, 'Le rôle des pages n\'a ni UPDATE ni DELETE sur une table en ajout seul.')
~~~~~

## `test_une_demande_repetee_ne_cree_qu_une_copie`

- **Ligne** : 88
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `::dispatchSync(new CreerUneCopie($demande))` ; `(new CreerUneCopie($demande))`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (2) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $this->assertSame($nom, Copie::on('demo_admin')->sole()->nom_de_la_base, 'La demande répétée rend la copie déjà connue, sans en créer une seconde.')
~~~~~

## `test_sans_modele_en_service_la_creation_echoue_sans_laisser_de_base_et_compte_l_essai`

- **Ligne** : 100
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new CreerUneCopie($this->demande('cccccccccccccccccccccccccccccccc', 'DEFGHJ', TypeDActivite::Cabinet)))` ; `(new CopieImpossible(CopiesDeLaDemonstration::CAUSE_SANS_MODELE))`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (8) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $this->fail('La copie devait être refusée sans modèle.')
3. $this->assertSame(CopiesDeLaDemonstration::CAUSE_SANS_MODELE, $refus->getMessage())
4. $this->assertSame(1, $copie->essais)
5. $this->assertSame(EtatDUneCopie::EnPreparation, $copie->etat)
6. $this->assertNull($copie->nom_de_la_base, 'Aucune base n\'est née sans modèle.')
7. $this->assertSame(EtatDUneCopie::EnEchec, $copie->fresh()?->etat)
8. $this->assertSame(CopiesDeLaDemonstration::CAUSE_SANS_MODELE, $copie->fresh()?->cause_de_l_echec)
~~~~~

## `test_le_plafond_met_la_demande_en_attente_et_la_part_reservee_laisse_passer_une_societe_validee`

- **Ligne** : 122
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : horloge : `$this->travelTo(self::aParis('2026-11-16 10:00:00')->addMinutes($minutes))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `::dispatchSync(new CreerUneCopie([...$this->demande($reference, 'EFGHJK', TypeDActivite::Services), 'validee' => $validee]))` ; `(new CreerUneCopie([...$this->demande($reference, 'EFGHJK', TypeDActivite::Services), 'validee' => $validee]))` ; `app(CopiesDeLaDemonstration::class)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (3) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $this->assertSame(['d' => 'prete', 'e' => 'en_attente_d_une_place', 'f' => 'prete', 'a' => 'en_attente_d_une_place',], $etats, 'Une seule place pour les sociétés non validées sur deux ; la société validée passe ; le plafond met la suivante en attente.')
3. $this->assertSame([str_repeat('a', 32), str_repeat('e', 32)], app(CopiesDeLaDemonstration::class)->enAttenteDUnePlace(), 'La place libérée va d\'abord à la plus ancienne demande d\'une société validée.')
~~~~~

## `test_la_place_liberee_par_une_suppression_va_a_la_demande_qui_l_attend_en_premier`

- **Ligne** : 145
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : horloge : `$this->travelTo(self::aParis('2026-11-16 10:00:00'))` ; `$this->travelTo(self::aParis('2026-11-16 10:01:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `::dispatchSync(new CreerUneCopie($this->demande(str_repeat('d', 32), 'EFGHJK', TypeDActivite::Services)))` ; `(new CreerUneCopie($this->demande(str_repeat('d', 32), 'EFGHJK', TypeDActivite::Services)))` ; `::dispatchSync(new CreerUneCopie($this->demande(str_repeat('e', 32), 'EFGHJK', TypeDActivite::Services)))` ; `(new CreerUneCopie($this->demande(str_repeat('e', 32), 'EFGHJK', TypeDActivite::Services)))` ; `::dispatchSync(new ArchiverPuisSupprimerUneCopie(str_repeat('d', 32), 'supprimer'))` ; `(new ArchiverPuisSupprimerUneCopie(str_repeat('d', 32), 'supprimer'))`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (4) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $this->assertSame(EtatDUneCopie::EnAttenteDUnePlace, Copie::on('demo_admin')->where('reference', str_repeat('e', 32))->sole()->etat)
3. $this->assertSame(EtatDUneCopie::Supprimee, Copie::on('demo_admin')->where('reference', str_repeat('d', 32))->sole()->etat)
4. $this->assertSame(EtatDUneCopie::Prete, Copie::on('demo_admin')->where('reference', str_repeat('e', 32))->sole()->etat, 'La demande qui attendait passe prête dès que la place se libère.')
~~~~~

## `test_une_copie_en_echec_reprend_une_heure_apres_son_dernier_essai`

- **Ligne** : 161
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : horloge : `$this->travelTo(self::aParis('2026-11-16 10:00:00'))` ; `$this->travelTo(self::aParis('2026-11-16 10:59:00'))` ; `$this->travelTo(self::aParis('2026-11-16 11:01:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `::dispatchSync(new CreerUneCopie($this->demande($reference, 'EFGHJK', TypeDActivite::Services)))` ; `(new CreerUneCopie($this->demande($reference, 'EFGHJK', TypeDActivite::Services)))` ; `app(CopiesDeLaDemonstration::class)` ; `Artisan::call('demonstration:reprendre-les-copies')`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (5) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $this->assertSame(0, Artisan::call('demonstration:reprendre-les-copies'))
3. $this->assertSame(EtatDUneCopie::EnEchec, Copie::on('demo_admin')->where('reference', $reference)->sole()->etat, 'Pas avant l\'heure.')
4. $this->assertSame(0, Artisan::call('demonstration:reprendre-les-copies'))
5. $this->assertSame(EtatDUneCopie::Prete, Copie::on('demo_admin')->where('reference', $reference)->sole()->etat)
~~~~~

## `test_au_dela_de_cinquante_visites_la_plus_ancienne_est_retiree`

- **Ligne** : 183
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : horloge : `$this->travelTo(self::aParis('2026-11-16 11:00:00'))` ; `$this->travelTo(self::aParis('2026-11-16 12:00:00')->addSeconds($visite))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TemoinsDesVisites::class)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (5) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $reponse->assertOk() ⟵ DemonstrationTestCase::entrerParLeLien()
3. $this->assertNotNull($temoin) ⟵ DemonstrationTestCase::entrerParLeLien()
4. $this->assertSame(TemoinsDesVisites::MAXIMUM_PAR_COPIE, Temoin::on('demo_admin')->where('copie_id', $copie->id)->whereNull('retire_le')->count())
5. $this->assertNull(app(TemoinsDesVisites::class)->retrouver($premier), 'La plus ancienne visite est retirée.')
~~~~~

## `test_le_role_des_pages_ne_cree_aucune_base_et_n_ecrit_au_registre_que_les_temoins_les_nonces_et_les_travaux`

- **Ligne** : 198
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
2. $this->assertFalse((bool) $registre->scalar('select rolcreatedb from pg_roles where rolname = current_user'))
3. $this->assertSame(['archives' => false, 'cache' => true, 'copies' => false, 'jobs' => true, 'liens' => false, 'messages_recus' => true, 'modeles' => false, 'temoins' => true,], collect(['archives', 'cache', 'copies', 'jobs', 'liens', 'messages_recus', 'modeles', 'temoins']) ->mapWithKeys(fn (string $table): array => [$table => (bool) $registre->scalar('select has_table_privilege(?, \'INSERT\')', [$table])]) ->all())
4. $this->assertTrue((bool) DB::connection('demo_admin')->scalar('select rolcreatedb from pg_roles where rolname = current_user'))
5. $this->assertTrue((bool) DB::connection('demo_admin')->scalar("select pg_has_role(current_user, 'pg_signal_backend', 'member')"))
~~~~~
