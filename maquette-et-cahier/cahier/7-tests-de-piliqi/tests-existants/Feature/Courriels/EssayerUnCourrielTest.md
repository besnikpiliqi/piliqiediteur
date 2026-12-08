# `tests/Feature/Courriels/EssayerUnCourrielTest.php`

- **Sort du fichier** : garder
- **Module** : 1 (9)
- **Objet** : Envoi des e-mails.
- **Tests** : 9 ; **assertions** (développées dans les aides) : 47 ; sorts : garder 9

## `test_un_serveur_qui_accepte_l_e_mail_le_dit`

- **Ligne** : 40
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Emails/EnvoiDesEmailsTest` · `test_e_mail_demande_ne_part_que_si_le_droit_reste`
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->artisan('courriel:essayer', ['adresse' => 'essai@exemple.test'])`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. ->expectsOutputToContain("Transport : « smtp », serveur SMTP 127.0.0.1:{$port}, chiffrement automatique (MAIL_SCHEME=null), délai de 1 s (MAIL_TIMEOUT).")
2. ->expectsOutputToContain('L\'e-mail d\'essai a été accepté par le serveur')
3. ->expectsOutput(EssayerUnCourriel::RAPPEL)
4. ->assertSuccessful()
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_serveur_muet_echoue_dans_le_delai_avec_son_remede`

- **Ligne** : 60
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Emails/EnvoiDesEmailsTest` · `test_domaines_reserves_refuses_en_production`
- **Entrée à créer** : `tests/Feature/Courriels/EssayerUnCourrielTest` · `test_un_serveur_muet_echoue_dans_le_delai_avec_son_remede` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : setUp ; aides : `avecDesIdentifiants()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `IDENTIFIANT`, `MOT_DE_PASSE`.
- **Geste** : `$this->artisan('courriel:essayer', ['adresse' => 'essai@exemple.test'])`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (7) :

~~~~~
1. $this->assertIsResource($serveur)
2. ->expectsOutputToContain('le serveur d\'envoi ne répond pas.')
3. ->expectsOutputToContain('un antivirus ou un pare-feu qui intercepte les e-mails en est souvent la cause')
4. ->assertFailed()
5. $this->assertLessThan(5.0, (hrtime(true) - $debut) / 1e9)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_port_ferme_dit_que_rien_n_ecoute`

- **Ligne** : 83
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Emails/EnvoiDesEmailsTest` · `test_domaines_reserves_refuses_en_production`
- **Entrée à créer** : `tests/Feature/Courriels/EssayerUnCourrielTest` · `test_un_port_ferme_dit_que_rien_n_ecoute` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : setUp ; aides : `avecDesIdentifiants()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `IDENTIFIANT`.
- **Geste** : `$this->artisan('courriel:essayer', ['adresse' => 'essai@exemple.test'])`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. $this->assertIsResource($libre)
2. ->expectsOutputToContain('le serveur d\'envoi refuse la connexion.')
3. ->expectsOutputToContain('Rien n\'écoute à cette adresse : vérifiez MAIL_HOST et MAIL_PORT')
4. ->assertFailed()
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_mail_scheme_tls_est_refuse_avec_son_remede`

- **Ligne** : 100
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Emails/EnvoiDesEmailsTest` · `test_e_mail_demande_ne_part_que_si_le_droit_reste`
- **Données de départ** : préparation : setUp ; aides : `avecDesIdentifiants()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `MOT_DE_PASSE`.
- **Geste** : `$this->artisan('courriel:essayer', ['adresse' => 'essai@exemple.test'])`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. ->expectsOutputToContain('le chiffrement du serveur d\'envoi est mal réglé.')
2. ->expectsOutputToContain('MAIL_SCHEME n\'accepte que smtp, smtps ou null, jamais tls')
3. ->assertFailed()
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_des_identifiants_refuses_ne_montrent_jamais_l_identifiant`

- **Ligne** : 116
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Emails/EnvoiDesEmailsTest` · `test_domaines_reserves_refuses_en_production`
- **Données de départ** : préparation : setUp ; aides : `avecDesIdentifiants()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `IDENTIFIANT`, `MOT_DE_PASSE`.
- **Geste** : `$this->artisan('courriel:essayer', ['adresse' => 'essai@exemple.test'])`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. ->expectsOutputToContain('le serveur d\'envoi a refusé les identifiants de la plateforme.')
2. ->expectsOutputToContain('recopiez MAIL_USERNAME et MAIL_PASSWORD depuis l\'onglet SMTP de la boîte Mailtrap')
3. ->assertFailed()
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_avec_mail_mailer_log_l_e_mail_s_ecrit_dans_le_journal`

- **Ligne** : 135
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Emails/EnvoiDesEmailsTest` · `test_e_mail_demande_ne_part_que_si_le_droit_reste`
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->artisan('courriel:essayer', ['adresse' => 'essai@exemple.test'])`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. ->expectsOutputToContain('Transport : « log » : chaque e-mail s\'écrit dans storage/logs/laravel.log, sans partir.')
2. ->expectsOutputToContain('L\'e-mail d\'essai s\'est écrit dans storage/logs/laravel.log')
3. ->assertSuccessful()
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_commande_dit_l_etat_de_la_file_d_attente`

- **Ligne** : 150
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Emails/EnvoiDesEmailsTest` · `test_plafonds_par_membre_et_par_etablissement`
- **Entrée à créer** : `tests/Feature/Courriels/EssayerUnCourrielTest` · `test_la_commande_dit_l_etat_de_la_file_d_attente` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : setUp ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('jobs')` ; `$this->artisan('courriel:essayer', ['adresse' => 'essai@exemple.test'])`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. ->expectsOutput('File d\'attente : 1 tâche(s) en attente, 1 en attente d\'une nouvelle tentative, 1 réservée(s) par un travailleur arrêté.')
2. ->expectsOutputToContain('php artisan queue:listen doit tourner')
3. ->assertSuccessful()
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_commande_dit_qu_avec_la_file_sync_un_envoi_n_a_qu_une_tentative`

- **Ligne** : 169
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Emails/EnvoiDesEmailsTest` · `test_e_mail_demande_ne_part_que_si_le_droit_reste`
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->artisan('courriel:essayer', ['adresse' => 'essai@exemple.test'])`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. ->expectsOutput('File d\'attente : « sync » : les e-mails des documents partent pendant le geste, en une seule tentative ; un refus du serveur d\'envoi fait aussitôt échouer l\'envoi. Pour les trois tentatives, QUEUE_CONNECTION=database et php artisan queue:listen.')
2. ->assertSuccessful()
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_adresse_invalide_est_refusee`

- **Ligne** : 178
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Emails/EnvoiDesEmailsTest` · `test_domaines_reserves_refuses_en_production`
- **Entrée à créer** : `tests/Feature/Courriels/EssayerUnCourrielTest` · `test_une_adresse_invalide_est_refusee` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->artisan('courriel:essayer', ['adresse' => 'pas-une-adresse'])`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. ->expectsOutput('« pas-une-adresse » n\'est pas une adresse e-mail valide.')
2. ->assertFailed()
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
