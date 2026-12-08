# `tests/Feature/Calendrier/FuseauParDefautDeLaBaseTest.php`

- **Sort du fichier** : garder
- **Module** : tests généraux (8)
- **Objet** : Instants en UTC, fuseau de la base, tâches planifiées, règles du calendrier.
- **Tests** : 8 ; **assertions** (développées dans les aides) : 41 ; sorts : garder 8

## `test_les_migrations_fixent_a_utc_le_fuseau_par_defaut_de_la_base`

- **Ligne** : 174
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Feature/Socle/BaseDeDonneesTest` · `test_session_en_utc_et_aucune_heure_par_defaut`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertSame('UTC', $fuseauApresLesMigrations)
2. $this->assertSame([], $reglagesRetires)
3. $this->assertSame(['TimeZone=UTC'], $this->reglagesDeLaBase())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_le_droit_de_changer_les_reglages_de_la_base_la_migration_echoue_en_disant_quoi_faire`

- **Ligne** : 196
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Feature/Socle/BaseDeDonneesTest` · `test_base_en_utf8_et_collation_c_utf8`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. $connexion->shouldReceive('selectOne')->once()->andReturn((object) ['base' => 'piliqi', 'role' => 'piliqi_migrations', 'proprietaire' => 'postgres', 'fuseau' => 'UTC', 'fuseau_du_role_dans_la_base' => null, 'fuseau_du_role' => null, 'fuseau_de_la_base' => null, ...$etat,]) ⟵ FuseauParDefautDeLaBaseTest::connexionSimulee()
2. $connexion->shouldReceive('unprepared')->once()->andThrow($refus)
3. $this->assertThrows(fn () => FuseauParDefautDeLaBase::fixerAUtc($droitInsuffisant), RuntimeException::class, 'Le fuseau par défaut de la base « piliqi » n\'a pas pu être fixé à UTC : le rôle « piliqi_migrations », qui lance les migrations, n\'est pas propriétaire de cette base, qui appartient à « postgres ». ' .'Faites exécuter par « postgres » ou un superutilisateur ALTER DATABASE "piliqi" SET timezone TO \'UTC\'; puis relancez php artisan migrate, qui trouvera ce réglage en place ; ' .'ou faites donner la base au rôle « piliqi_migrations » par un superutilisateur (ALTER DATABASE "piliqi" OWNER TO "piliqi_migrations";), puis relancez php artisan migrate. ' .'Ce fuseau protège les sessions ouvertes hors de l\'application (psql, sauvegardes, scripts), qui liraient sinon les horodatages dans un autre fuseau.',)
4. $this->assertThrows(fn () => FuseauParDefautDeLaBase::fixerAUtc($refusePar($autreErreur)), fn (QueryException $exception): bool => $exception === $autreErreur)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_base_deja_a_utc_laisse_passer_la_migration_d_un_role_sans_le_droit_de_changer_ses_reglages`

- **Ligne** : 229
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Feature/Socle/BaseDeDonneesTest` · `test_session_en_utc_et_aucune_heure_par_defaut`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. $connexion->shouldReceive('selectOne')->once()->andReturn((object) ['base' => 'piliqi', 'role' => 'piliqi_migrations', 'proprietaire' => 'postgres', 'fuseau' => 'UTC', 'fuseau_du_role_dans_la_base' => null, 'fuseau_du_role' => null, 'fuseau_de_la_base' => null, ...$etat,]) ⟵ FuseauParDefautDeLaBaseTest::connexionSimulee()
2. $connexion->shouldReceive('selectOne')->once()->andReturn((object) ['base' => 'piliqi', 'role' => 'piliqi_migrations', 'proprietaire' => 'postgres', 'fuseau' => 'UTC', 'fuseau_du_role_dans_la_base' => null, 'fuseau_du_role' => null, 'fuseau_de_la_base' => null, ...$etat,]) ⟵ FuseauParDefautDeLaBaseTest::connexionSimulee()
3. $dejaAUtc->shouldNotReceive('unprepared')
4. $dejaAEtcUtc->shouldNotReceive('unprepared')
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_reglage_de_la_base_le_diagnostic_nomme_le_fuseau_du_serveur_et_la_commande_qui_le_corrige`

- **Ligne** : 246
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Feature/Socle/BaseDeDonneesTest` · `test_base_en_utf8_et_collation_c_utf8`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (7) :

~~~~~
1. $this->assertSame(1, preg_match('/ALTER (?:DATABASE|ROLE) "[^;]+;/u', $message, $commande), "Aucune commande dans : {$message}") ⟵ FuseauParDefautDeLaBaseTest::commandeDuMessage()
2. $this->assertSame("Le fuseau par défaut que reçoit une session de la base « {$base} » est « {$paris} », et non UTC : la base n'a aucun réglage de fuseau, et une session reçoit celui de la configuration du serveur (postgresql.conf) ou des options de la connexion. " .'php artisan migrate fixe ce réglage dans une base neuve, mais ne le refait pas une fois ses migrations passées, et une sauvegarde logique restaurée sans --create le perd. ' ."Faites exécuter par le propriétaire de la base (« {$role} ») ou un superutilisateur ALTER DATABASE \"{$base}\" SET timezone TO 'UTC'; Relancez ensuite php artisan caisse:diagnostiquer.", $detail,)
3. $this->assertSame([], $reglagesRetires)
4. $this->assertSame(['TimeZone=UTC'], $reglagesApresLaCommande)
5. $this->assertSame('UTC', $detailApresLaCommande)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_reglage_de_la_base_qui_n_est_pas_utc_est_nomme_avec_la_commande_qui_le_corrige`

- **Ligne** : 274
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Feature/Socle/BaseDeDonneesTest` · `test_session_en_utc_et_aucune_heure_par_defaut`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertSame(1, preg_match('/ALTER (?:DATABASE|ROLE) "[^;]+;/u', $message, $commande), "Aucune commande dans : {$message}") ⟵ FuseauParDefautDeLaBaseTest::commandeDuMessage()
2. $this->assertSame("Le fuseau par défaut que reçoit une session de la base « {$base} » est « {$paris} », et non UTC : le réglage de la base (ALTER DATABASE … SET timezone) le fixe. " ."Faites exécuter par le propriétaire de la base (« {$role} ») ou un superutilisateur ALTER DATABASE \"{$base}\" SET timezone TO 'UTC'; Relancez ensuite php artisan caisse:diagnostiquer.", $detail,)
3. $this->assertSame('UTC', $detailApresLaCommande)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_reglage_du_role_dans_la_base_est_nomme_avec_la_commande_qui_le_retire`

- **Ligne** : 297
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Feature/Socle/BaseDeDonneesTest` · `test_base_en_utf8_et_collation_c_utf8`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertSame(1, preg_match('/ALTER (?:DATABASE|ROLE) "[^;]+;/u', $message, $commande), "Aucune commande dans : {$message}") ⟵ FuseauParDefautDeLaBaseTest::commandeDuMessage()
2. $this->assertSame("Le fuseau par défaut que reçoit une session de la base « {$base} » est « {$paris} », et non UTC : le réglage du rôle « {$role} » dans cette base (ALTER ROLE … IN DATABASE … SET timezone) le fixe, avant celui de la base. " ."Faites exécuter par ce rôle ou un superutilisateur ALTER ROLE \"{$role}\" IN DATABASE \"{$base}\" RESET timezone; Relancez ensuite php artisan caisse:diagnostiquer.", $detail,)
3. $this->assertSame('UTC', $detailApresLaCommande)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_reglage_du_role_est_nomme_avec_la_commande_qui_le_retire`

- **Ligne** : 324
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Feature/Socle/BaseDeDonneesTest` · `test_session_en_utc_et_aucune_heure_par_defaut`
- **Entrée à créer** : `tests/Feature/Calendrier/FuseauParDefautDeLaBaseTest` · `test_un_reglage_du_role_est_nomme_avec_la_commande_qui_le_retire` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $connexion->shouldReceive('selectOne')->once()->andReturn((object) ['base' => 'piliqi', 'role' => 'piliqi_migrations', 'proprietaire' => 'postgres', 'fuseau' => 'UTC', 'fuseau_du_role_dans_la_base' => null, 'fuseau_du_role' => null, 'fuseau_de_la_base' => null, ...$etat,]) ⟵ FuseauParDefautDeLaBaseTest::connexionSimulee()
2. $this->assertThrows(fn () => FuseauParDefautDeLaBase::exigerUtc($connexion), RuntimeException::class, "Le fuseau par défaut que reçoit une session de la base « piliqi » est « {$paris} », et non UTC : le réglage du rôle « piliqi » (ALTER ROLE … SET timezone) le fixe, avant celui de la base. " .'Faites exécuter par ce rôle ou un superutilisateur ALTER ROLE "piliqi" RESET timezone; Relancez ensuite php artisan caisse:diagnostiquer.',)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_des_options_de_connexion_qui_remplacent_l_utc_de_la_base_sont_nommees`

- **Ligne** : 337
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Feature/Socle/BaseDeDonneesTest` · `test_session_en_utc_et_aucune_heure_par_defaut`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame("Le fuseau par défaut que reçoit une session de la base « {$base} » est « {$martinique} », et non UTC : les options de la connexion le fixent (variable d'environnement PGOPTIONS, server_options de config/database.php ou options d'un répartiteur de connexions), avant les réglages du rôle et de la base, qui le fixent à UTC. " .'Retirez-en l\'option timezone. Relancez ensuite php artisan caisse:diagnostiquer.', $detail,)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
