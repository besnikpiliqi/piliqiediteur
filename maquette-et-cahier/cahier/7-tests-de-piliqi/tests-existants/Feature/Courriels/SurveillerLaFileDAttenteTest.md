# `tests/Feature/Courriels/SurveillerLaFileDAttenteTest.php`

- **Sort du fichier** : garder
- **Module** : 1 (5)
- **Objet** : Envoi des e-mails.
- **Tests** : 5 ; **assertions** (développées dans les aides) : 33 ; sorts : garder 5

## `test_une_tache_reservee_au_dela_du_delai_de_reprise_previent_l_editeur`

- **Ligne** : 36
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Emails/EnvoiDesEmailsTest` · `test_domaines_reserves_refuses_en_production`
- **Données de départ** : préparation : setUp ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->artisan('app:surveiller-la-file-d-attente')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. ->expectsOutputToContain('File « default » : 0 tâche(s) disponible(s) depuis plus de 2 minutes, que personne ne prend, et 1 tâche(s) réservée(s) depuis plus de 90 secondes')
2. ->assertFailed()
3. Log::shouldHaveReceived('critical')->withArgs(fn (string $message): bool => str_starts_with($message, 'La file d\'attente ne part plus : File « default »'))->once()
4. Mail::assertSent(AlerteEditeurMail::class, fn (AlerteEditeurMail $alerte): bool => $alerte->hasTo('alertes@editeur.test') && $alerte->objet === 'La file d\'attente ne part plus')
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_tache_recente_ne_declenche_rien`

- **Ligne** : 54
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Emails/EnvoiDesEmailsTest` · `test_relances_dans_l_ordre_et_aux_professionnels`
- **Entrée à créer** : `tests/Feature/Courriels/SurveillerLaFileDAttenteTest` · `test_une_tache_recente_ne_declenche_rien` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : setUp ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->artisan('app:surveiller-la-file-d-attente')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. ->expectsOutput('La file d\'attente part normalement.')
2. ->assertSuccessful()
3. Log::shouldNotHaveReceived('critical')
4. Mail::assertNothingSent()
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_tache_qui_attend_derriere_une_tache_en_cours_ne_declenche_rien`

- **Ligne** : 75
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Emails/EnvoiDesEmailsTest` · `test_plafonds_par_membre_et_par_etablissement`
- **Entrée à créer** : `tests/Feature/Courriels/SurveillerLaFileDAttenteTest` · `test_une_tache_qui_attend_derriere_une_tache_en_cours_ne_declenche_rien` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : setUp ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->artisan('app:surveiller-la-file-d-attente')` ; `DB::table('jobs')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (8) :

~~~~~
1. ->expectsOutput('La file d\'attente part normalement.')
2. ->assertSuccessful()
3. Log::shouldNotHaveReceived('critical')
4. Mail::assertNothingSent()
5. ->expectsOutputToContain('File « telechargements » : 1 tâche(s) disponible(s) depuis plus de 2 minutes, que personne ne prend')
6. ->assertFailed()
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_editeur_n_est_prevenu_qu_une_fois_par_incident`

- **Ligne** : 102
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Emails/EnvoiDesEmailsTest` · `test_e_mail_demande_ne_part_que_si_le_droit_reste`
- **Entrée à créer** : `tests/Feature/Courriels/SurveillerLaFileDAttenteTest` · `test_l_editeur_n_est_prevenu_qu_une_fois_par_incident` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : setUp ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; `$this->travel(5)` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->artisan('app:surveiller-la-file-d-attente')` ; `DB::table('jobs')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (8) :

~~~~~
1. ->assertFailed()
2. ->assertFailed()
3. Mail::assertSentCount(1)
4. ->assertSuccessful()
5. ->assertFailed()
6. Mail::assertSentCount(2)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_alerte_qui_ne_part_pas_par_e_mail_s_ecrit_au_journal`

- **Ligne** : 124
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Emails/EnvoiDesEmailsTest` · `test_e_mail_demande_ne_part_que_si_le_droit_reste`
- **Données de départ** : préparation : setUp ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new TransportException('Connection to "sandbox.smtp.mailtrap.io:2525" timed out.'))` ; `$this->artisan('app:surveiller-la-file-d-attente')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. Mail::shouldReceive('to')->andThrow(new TransportException('Connection to "sandbox.smtp.mailtrap.io:2525" timed out.'))
2. ->assertFailed()
3. Log::shouldHaveReceived('critical')->withArgs(fn (string $message): bool => $message === 'L\'alerte de l\'éditeur « La file d\'attente ne part plus » n\'est pas partie par e-mail : le serveur d\'envoi ne répond pas.')->once()
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
