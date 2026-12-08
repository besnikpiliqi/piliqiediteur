# `tests/Feature/Demonstration/SiteDePiliqiTest.php`

- **Sort du fichier** : retirer
- **Module** : 19 (30)
- **Objet** : Site de démonstration (copies, bases modèles, lien, messages signés) : supprimé par le premier lot.
- **Tests** : 30 ; **assertions** (développées dans les aides) : 151 ; sorts : retirer 30

## `test_le_site_reel_est_le_site_par_defaut_et_une_valeur_inconnue_empeche_de_demarrer`

- **Ligne** : 65
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (6) :

~~~~~
1. $this->assertSame('reel', (require base_path('config/piliqi.php'))['site'])
2. $this->assertSame(SiteDePiliqi::Reel, SiteDePiliqi::courant())
3. $this->assertSame('PILIQI_SITE vaut « démo » : écrivez PILIQI_SITE=reel pour le site réel, ou PILIQI_SITE=demonstration pour le site de démonstration, dans le fichier .env de ce serveur.', $this->refusDuDemarrage(),)
4. $this->fail('Le démarrage devait être refusé.') ⟵ SiteDePiliqiTest::refusDuDemarrage()
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_operation_propre_a_un_site_s_arrete_sur_l_autre`

- **Ligne** : 79
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (3) :

~~~~~
1. $this->assertThrows(fn () => SiteDePiliqi::exiger(SiteDePiliqi::Demonstration), SiteMalConfigureException::class, 'Cette opération n\'existe que sur le site de démonstration ; ce serveur est le site réel.',)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_site_de_demonstration_demarre_avec_ses_seuls_fournisseurs_factices_meme_en_production`

- **Ligne** : 90
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (3) :

~~~~~
1. $this->assertSame(SiteDePiliqi::Demonstration, SiteDePiliqi::courant())
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_site_de_demonstration_refuse_chaque_vrai_fournisseur_sans_le_remplacer`

- **Ligne** : 117
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (5) :

~~~~~
1. $this->assertSame(sprintf(SiteDePiliqiServiceProvider::MESSAGE_REFUS, 'site de démonstration', sprintf(SiteDePiliqiServiceProvider::MESSAGE_FOURNISSEUR_REEL, $service, strtoupper($service).'_PILOTE', 'faux')), $this->refusDuDemarrage(),)
2. $this->fail('Le démarrage devait être refusé.') ⟵ SiteDePiliqiTest::refusDuDemarrage()
3. $this->assertSame($pilote, config($reglage))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_site_de_demonstration_refuse_de_demarrer_avec_une_configuration_du_reel`

- **Ligne** : 157
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (4) :

~~~~~
1. $this->assertSame(sprintf(SiteDePiliqiServiceProvider::MESSAGE_REFUS, 'site de démonstration', $refus), $this->refusDuDemarrage())
2. $this->fail('Le démarrage devait être refusé.') ⟵ SiteDePiliqiTest::refusDuDemarrage()
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_site_de_demonstration_refuse_l_hote_smtp_ecrit_dans_l_environnement`

- **Ligne** : 165
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (4) :

~~~~~
1. $this->assertSame(sprintf(SiteDePiliqiServiceProvider::MESSAGE_REFUS, 'site de démonstration', sprintf(SiteDePiliqiServiceProvider::MESSAGE_SECRET_D_UN_VRAI_SERVICE, 'MAIL_HOST')), $this->refusDuDemarrage(),)
2. $this->fail('Le démarrage devait être refusé.') ⟵ SiteDePiliqiTest::refusDuDemarrage()
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_site_de_demonstration_refuse_une_cle_de_caisse_qui_n_est_pas_epinglee_pour_lui`

- **Ligne** : 180
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (4) :

~~~~~
1. $this->assertSame(sprintf(SiteDePiliqiServiceProvider::MESSAGE_REFUS, 'site de démonstration', SiteDePiliqiServiceProvider::MESSAGE_CLE_DE_CAISSE_DE_LA_DEMONSTRATION), $this->refusDuDemarrage())
2. $this->fail('Le démarrage devait être refusé.') ⟵ SiteDePiliqiTest::refusDuDemarrage()
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_site_de_demonstration_refuse_une_cle_d_audit_dont_l_empreinte_n_est_pas_epinglee`

- **Ligne** : 200
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (6) :

~~~~~
1. $this->assertSame(sprintf(SiteDePiliqiServiceProvider::MESSAGE_REFUS, 'site de démonstration', sprintf(SiteDePiliqiServiceProvider::MESSAGE_CLE_D_AUDIT_DE_LA_DEMONSTRATION, 'courante (JOURNAL_AUDIT_CLE)')), $this->refusDuDemarrage(),)
2. $this->fail('Le démarrage devait être refusé.') ⟵ SiteDePiliqiTest::refusDuDemarrage()
3. $this->assertSame(sprintf(SiteDePiliqiServiceProvider::MESSAGE_REFUS, 'site de démonstration', sprintf(SiteDePiliqiServiceProvider::MESSAGE_CLE_D_AUDIT_DE_LA_DEMONSTRATION, 'précédente « demonstration-2025 » (JOURNAL_AUDIT_CLES_PRECEDENTES)')), $this->refusDuDemarrage(),)
4. $this->fail('Le démarrage devait être refusé.') ⟵ SiteDePiliqiTest::refusDuDemarrage()
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_site_de_demonstration_refuse_un_serveur_qui_garde_l_application_en_memoire`

- **Ligne** : 219
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (4) :

~~~~~
1. $this->assertSame(sprintf(SiteDePiliqiServiceProvider::MESSAGE_REFUS, 'site de démonstration', SiteDePiliqiServiceProvider::MESSAGE_SERVEUR_EN_MEMOIRE), $this->refusDuDemarrage())
2. $this->fail('Le démarrage devait être refusé.') ⟵ SiteDePiliqiTest::refusDuDemarrage()
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_en_production_le_site_de_demonstration_refuse_l_antivirus_factice`

- **Ligne** : 227
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (5) :

~~~~~
1. $this->assertSame('factice', config('services.antivirus.pilote'))
2. $this->assertSame(sprintf(SiteDePiliqiServiceProvider::MESSAGE_REFUS, 'site de démonstration', SiteDePiliqiServiceProvider::MESSAGE_ANTIVIRUS), $this->refusDuDemarrage())
3. $this->fail('Le démarrage devait être refusé.') ⟵ SiteDePiliqiTest::refusDuDemarrage()
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_sentinelle_est_refusee_des_qu_elle_a_une_table`

- **Ligne** : 241
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (5) :

~~~~~
1. $this->assertMatchesRegularExpression('/^la base sentinelle « '.preg_quote((string) $connexion->getDatabaseName(), '/').' » du site de démonstration doit rester sans aucune table : elle en a [1-9]\d*\./', (string) SiteDePiliqiServiceProvider::refusDeLaBaseSentinelle($connexion),)
2. $this->assertNull(SiteDePiliqiServiceProvider::refusDeLaBaseSentinelle($connexion), 'Sans aucune table, la base sentinelle sert.')
3. $this->assertSame(sprintf(SiteDePiliqiServiceProvider::MESSAGE_SENTINELLE_REMPLIE, $connexion->getDatabaseName(), 1), SiteDePiliqiServiceProvider::refusDeLaBaseSentinelle($connexion))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_site_de_demonstration_refuse_de_lancer_une_commande_sur_une_base_sentinelle_qui_a_une_table`

- **Ligne** : 258
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Artisan::call('list')`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (6) :

~~~~~
1. $sentinelle->shouldReceive('getDatabaseName')->andReturn(SiteDePiliqiServiceProvider::BASE_SENTINELLE)
2. $sentinelle->shouldReceive('scalar')->andReturn(2)
3. DB::shouldReceive('connection')->andReturn($sentinelle)
4. $this->assertThrows(fn () => Artisan::call('list'), SiteMalConfigureException::class, sprintf(SiteDePiliqiServiceProvider::MESSAGE_REFUS, 'site de démonstration', sprintf(SiteDePiliqiServiceProvider::MESSAGE_SENTINELLE_REMPLIE, SiteDePiliqiServiceProvider::BASE_SENTINELLE, 2)),)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_commandes_qui_preparent_le_env_demarrent_avant_la_base_sentinelle`

- **Ligne** : 299
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Artisan::call($commande, $options)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (7) :

~~~~~
1. $this->assertSame(['key:generate', 'caisse:generer-cle', 'journal-audit:epingler-la-cle', 'demonstration:generer-cle'], SiteDePiliqiServiceProvider::COMMANDES_QUI_NE_LISENT_AUCUNE_BASE)
2. $sentinelle->shouldReceive('getDatabaseName')->andReturn(SiteDePiliqiServiceProvider::BASE_SENTINELLE)
3. $sentinelle->shouldReceive('scalar')->never()
4. DB::shouldReceive('connection')->andReturn($sentinelle)
5. $this->assertSame(0, Artisan::call($commande, $options), Artisan::output())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_en_production_le_site_de_demonstration_exige_le_temoin_host_securise`

- **Ligne** : 317
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (4) :

~~~~~
1. $this->assertSame(sprintf(SiteDePiliqiServiceProvider::MESSAGE_REFUS, 'site de démonstration', sprintf(SiteDePiliqiServiceProvider::MESSAGE_TEMOIN_DE_SESSION, '__Host-piliqi-demo-session', 'piliqi-demo-session').' '.SiteDePiliqiServiceProvider::MESSAGE_TEMOIN_DE_PRODUCTION), $this->refusDuDemarrage(),)
2. $this->fail('Le démarrage devait être refusé.') ⟵ SiteDePiliqiTest::refusDuDemarrage()
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_site_reel_refuse_de_demarrer_avec_une_configuration_de_la_demonstration`

- **Ligne** : 348
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (4) :

~~~~~
1. $this->assertSame(sprintf(SiteDePiliqiServiceProvider::MESSAGE_REFUS, 'site réel', $refus), $this->refusDuDemarrage())
2. $this->fail('Le démarrage devait être refusé.') ⟵ SiteDePiliqiTest::refusDuDemarrage()
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_site_reel_refuse_une_cle_de_caisse_ou_d_audit_epinglee_pour_la_demonstration`

- **Ligne** : 355
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (6) :

~~~~~
1. $this->assertSame(sprintf(SiteDePiliqiServiceProvider::MESSAGE_REFUS, 'site réel', SiteDePiliqiServiceProvider::MESSAGE_CLE_DE_CAISSE_DU_SITE_REEL), $this->refusDuDemarrage())
2. $this->fail('Le démarrage devait être refusé.') ⟵ SiteDePiliqiTest::refusDuDemarrage()
3. $this->assertSame(sprintf(SiteDePiliqiServiceProvider::MESSAGE_REFUS, 'site réel', sprintf(SiteDePiliqiServiceProvider::MESSAGE_CLE_D_AUDIT_DU_SITE_REEL, 'courante (JOURNAL_AUDIT_CLE)')), $this->refusDuDemarrage(),)
4. $this->fail('Le démarrage devait être refusé.') ⟵ SiteDePiliqiTest::refusDuDemarrage()
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_site_reel_s_arrete_devant_une_route_de_la_demonstration`

- **Ligne** : 381
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (4) :

~~~~~
1. $this->assertSame(sprintf(SiteDePiliqiServiceProvider::MESSAGE_REFUS, 'site réel', sprintf(SiteDePiliqiServiceProvider::MESSAGE_ROUTE_DE_LA_DEMONSTRATION, 'demonstration.choisir')), $this->refusDuDemarrage(),)
2. $this->fail('Le démarrage devait être refusé.') ⟵ SiteDePiliqiTest::refusDuDemarrage()
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_en_production_le_site_reel_exige_le_temoin_host_et_des_hotes_de_confiance_exacts`

- **Ligne** : 392
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (6) :

~~~~~
1. $this->assertSame(sprintf(SiteDePiliqiServiceProvider::MESSAGE_REFUS, 'site réel', SiteDePiliqiServiceProvider::MESSAGE_TEMOIN_DE_PRODUCTION), $this->refusDuDemarrage())
2. $this->fail('Le démarrage devait être refusé.') ⟵ SiteDePiliqiTest::refusDuDemarrage()
3. $this->assertSame(sprintf(SiteDePiliqiServiceProvider::MESSAGE_REFUS, 'site réel', sprintf(SiteDePiliqiServiceProvider::MESSAGE_HOTE_DE_CONFIANCE, '*.piliqi.fr')), $this->refusDuDemarrage())
4. $this->fail('Le démarrage devait être refusé.') ⟵ SiteDePiliqiTest::refusDuDemarrage()
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_seules_les_commandes_de_la_construction_du_paquet_demarrent_sans_la_garde`

- **Ligne** : 411
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (8) :

~~~~~
1. $this->assertStringContainsString(SiteDePiliqiServiceProvider::MESSAGE_TEMOIN_DE_PRODUCTION, $this->refusDuDemarrage())
2. $this->fail('Le démarrage devait être refusé.') ⟵ SiteDePiliqiTest::refusDuDemarrage()
3. $this->assertIsArray($composer)
4. $this->assertIsArray($composer['scripts'])
5. $this->assertNotSame([], $lancees)
6. $this->assertSame([], array_values(array_diff($lancees, SiteDePiliqiServiceProvider::COMMANDES_DE_LA_CONSTRUCTION_DU_PAQUET)), 'Chaque commande que Composer lance en construisant le paquet démarre sans .env.')
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_nom_de_la_commande_est_le_premier_mot_qui_n_est_pas_une_option`

- **Ligne** : 473
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (3) :

~~~~~
1. $this->assertSame($attendu, SiteDePiliqiServiceProvider::nomDeLaCommande($ligne))
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_commande_qui_epingle_la_cle_d_audit_demarre_avant_qu_elle_le_soit_quelle_que_soit_la_place_de_env`

- **Ligne** : 486
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (5) :

~~~~~
1. $this->assertNull($this->refusEventuelDuDemarrage(), 'La commande qui épingle la clé démarre avant qu\'elle le soit.')
2. $this->assertSame(sprintf(SiteDePiliqiServiceProvider::MESSAGE_REFUS, 'site de démonstration', sprintf(SiteDePiliqiServiceProvider::MESSAGE_CLE_D_AUDIT_DE_LA_DEMONSTRATION, 'courante (JOURNAL_AUDIT_CLE)')), $this->refusDuDemarrage(),)
3. $this->fail('Le démarrage devait être refusé.') ⟵ SiteDePiliqiTest::refusDuDemarrage()
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_commandes_de_la_construction_du_paquet_demarrent_sans_la_garde_avec_des_options_avant_leur_nom`

- **Ligne** : 523
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (3) :

~~~~~
1. $this->assertNull($this->refusEventuelDuDemarrage(), "« {$commande} » démarre sans la garde, même avec des options avant son nom.")
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_composer_construit_le_paquet_en_production_sans_env`

- **Ligne** : 544
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `->run()`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (5) :

~~~~~
1. $this->assertSame(0, $construction->getExitCode(), $construction->getOutput().$construction->getErrorOutput())
2. $this->assertSame(1, $autre->getExitCode())
3. $this->assertStringContainsString('le témoin de session porte le préfixe __Host-', $autre->getOutput().$autre->getErrorOutput())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_hotes_de_confiance_sont_exacts_sans_sous_domaine`

- **Ligne** : 563
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `->handle($requete, fn () => response('servi'))`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (6) :

~~~~~
1. $this->assertTrue($servi, "L'hôte {$hote} ne doit pas être servi.")
2. $this->assertFalse($servi, "L'hôte {$hote} doit être servi.")
3. $this->assertSame(['^piliqi\.fr$'], HotesDeConfiance::motifs())
4. $this->assertSame(['^piliqi\.fr$'], HotesDeConfiance::motifs())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_porte_la_marque_du_site_qui_l_a_creee_et_chaque_site_refuse_celle_de_l_autre`

- **Ligne** : 602
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::statement('ALTER TABLE site_de_la_base DISABLE TRIGGER garde_site_de_la_base')` ; `DB::table('site_de_la_base')` ; `DB::statement('ALTER TABLE site_de_la_base ENABLE TRIGGER garde_site_de_la_base')` ; `$this->artisan('caisse:diagnostiquer')`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (7) :

~~~~~
1. $this->assertSame(SiteDePiliqi::Reel, MarqueDeLaBase::lire(DB::connection()))
2. $this->assertThrows(fn () => MarqueDeLaBase::exigerPour(SiteDePiliqi::Demonstration, DB::connection()), SiteMalConfigureException::class, sprintf(MarqueDeLaBase::MESSAGE_AUTRE_MARQUE, DB::connection()->getDatabaseName(), 'reel', 'site de démonstration'),)
3. $this->assertThrows(fn () => MarqueDeLaBase::exigerPour(SiteDePiliqi::Reel, DB::connection()), SiteMalConfigureException::class, sprintf(MarqueDeLaBase::MESSAGE_AUTRE_MARQUE, DB::connection()->getDatabaseName(), 'demonstration', 'site réel'),)
4. ->expectsOutputToContain('le site réel ne la sert pas')
5. ->assertFailed()
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_toute_ecriture_de_sa_marque`

- **Ligne** : 639
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::transaction(fn () => DB::statement($ecriture))` ; `DB::statement($ecriture)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (4) :

~~~~~
1. $this->assertThrows(fn () => DB::transaction(fn () => DB::statement($ecriture)), QueryException::class, MarqueDeLaBase::MESSAGE_GARDE)
2. $this->assertSame(['reel'], DB::table('site_de_la_base')->pluck('site')->all())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_pied_de_page_dit_la_version_et_le_site_servi`

- **Ligne** : 649
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->get(route('code.afficher'))`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (7) :

~~~~~
1. ->assertOk()
2. ->assertSee('PILIQI · version de développement · site réel')
3. $this->assertSame('PILIQI · version 2026-11-16 7f9e16c · site réel', VersionServie::texte())
4. ->assertSee('PILIQI · version 2026-11-16 7f9e16c · site réel')
5. $this->assertSame('PILIQI · version 2026-11-16 7f9e16c · site de démonstration', VersionServie::texte())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_site_de_demonstration_ne_s_indexe_pas`

- **Ligne** : 666
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->get('/robots.txt')`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (11) :

~~~~~
1. ->assertOk()
2. ->assertHeader('Referrer-Policy', 'same-origin')
3. ->assertHeaderMissing('X-Robots-Tag')
4. ->assertContent("User-agent: *\nDisallow:\n")
5. ->assertOk()
6. ->assertHeader('Content-Type', 'text/plain; charset=UTF-8')
7. ->assertHeader('X-Robots-Tag', 'noindex, nofollow')
8. ->assertHeader('Referrer-Policy', 'no-referrer')
9. ->assertContent("User-agent: *\nDisallow: /\n")
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_site_de_demonstration_ne_migre_que_les_copies_les_modeles_et_son_registre`

- **Ligne** : 712
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (3) :

~~~~~
1. $this->assertSame($permise, $refus === null, (string) $refus)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_site_de_demonstration_arrete_une_commande_du_schema_avant_qu_elle_ne_touche_la_base`

- **Ligne** : 732
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Artisan::call($commande, ['--database' => 'sentinelle_d_essai', '--force' => true])`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (3) :

~~~~~
1. $this->assertThrows(fn () => Artisan::call($commande, ['--database' => 'sentinelle_d_essai', '--force' => true]), SiteMalConfigureException::class, sprintf(SiteDePiliqiServiceProvider::MESSAGE_COMMANDE_DU_SCHEMA, $commande, SiteDePiliqiServiceProvider::BASE_SENTINELLE.'_absente'),)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
