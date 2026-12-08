# `tests/Feature/Courriels/DelaiDEnvoiTest.php`

- **Sort du fichier** : garder
- **Module** : 1 (4)
- **Objet** : Envoi des e-mails.
- **Tests** : 4 ; **assertions** (développées dans les aides) : 18 ; sorts : garder 4

## `test_le_transport_smtp_attend_dix_secondes_par_defaut`

- **Ligne** : 23
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Emails/EnvoiDesEmailsTest` · `test_plafonds_par_membre_et_par_etablissement`
- **Entrée à créer** : `tests/Feature/Courriels/DelaiDEnvoiTest` · `test_le_transport_smtp_attend_dix_secondes_par_defaut` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertInstanceOf(EsmtpTransport::class, $transport)
2. $this->assertInstanceOf(SocketStream::class, $flux)
3. $this->assertSame(10.0, $flux->getTimeout())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_mail_timeout_donne_un_delai_toujours_positif`

- **Ligne** : 39
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Emails/EnvoiDesEmailsTest` · `test_e_mail_demande_ne_part_que_si_le_droit_reste`
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertSame($attendu, $configuration['mailers']['smtp']['timeout'])
2. $this->assertSame($attendu, $configuration['mailers']['mailtrap']['timeout'])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_serveur_muet_fait_echouer_l_envoi_dans_le_delai`

- **Ligne** : 75
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Emails/EnvoiDesEmailsTest` · `test_nouvel_essai_aux_trois_delais_puis_cause_en_clair`
- **Entrée à créer** : `tests/Feature/Courriels/DelaiDEnvoiTest` · `test_un_serveur_muet_fait_echouer_l_envoi_dans_le_delai` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. $this->assertIsResource($serveur)
2. $this->fail('Un serveur muet devait faire échouer l\'envoi.')
3. $this->assertStringContainsString('timed out', $erreur->getMessage())
4. $this->assertLessThan(3.0, (hrtime(true) - $debut) / 1e9)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_chaque_variable_de_la_configuration_des_e_mails_figure_dans_env_example`

- **Ligne** : 99
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Emails/EnvoiDesEmailsTest` · `test_domaines_reserves_refuses_en_production`
- **Entrée à créer** : `tests/Feature/Courriels/DelaiDEnvoiTest` · `test_chaque_variable_de_la_configuration_des_e_mails_figure_dans_env_example` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertMatchesRegularExpression("/^(#)?{$variable}=/m", $exemple, "{$variable} manque dans .env.example.")
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
