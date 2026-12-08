# `tests/Feature/Integrations/TransportMailtrapTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (4)
- **Objet** : Services extérieurs du socle (répertoire Sirene, boîte de test des e-mails).
- **Tests** : 4 ; **assertions** (développées dans les aides) : 39 ; sorts : adapter 2, garder 2

## `test_le_message_part_a_la_boite_de_test_avec_ses_adresses_son_contenu_et_sa_piece_jointe`

- **Ligne** : 51
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Emails/EnvoiDesEmailsTest` · `test_e_mail_demande_ne_part_que_si_le_droit_reste`
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `ADRESSE`, `JETON`, `BOITE`.
- **Geste** : `(new Address('client@exemple.test', 'Client Fictif'))`.
- **Ce qui change** :
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (17) :

~~~~~
1. Http::assertSentCount(1)
2. Http::assertSent(function (Request $requete): bool { $this->assertSame('POST', $requete->method()); $this->assertSame(self::ADRESSE, $requete->url()); $this->assertTrue($requete->hasHeader('Api-Token', self::JETON)); $corps = $requete->data(); $this->assertSame(['email' => 'boutique@exemple.test', 'name' => 'Boutique Fictive'], $corps['from']); $this->assertSame([['email' => 'client@exemple.test', 'name' => 'Client Fictif']], $corps['to']); $this->assertSame([['email' => 'comptable@exemple.test']], $corps['cc']); $this->assertSame([['email' => 'archive@exemple.test']], $corps['bcc']); $this->assertSame(['email' => 'reponses@exemple.test', 'name' => 'Boutique Fictive'], $corps['reply_to']); $this->assertSame('Facture FAC-ESSAI-2026-000001 — Boutique Fictive', $corps['subject']); $this->assertStringContainsString('Veuillez trouver ci-joint notre facture.', $corps['html']); $this->assertStringContainsString('Veuillez trouver ci-joint notre facture.', $corps['text']); $this->assertStringNotContainsString('<p>', $corps['text']); $this->assertSame([['content' => base64_encode("%PDF-1.4\ncontenu fictif"), 'filename' => 'facture-FAC-ESSAI-2026-000001.pdf', 'type' => 'application/pdf', 'disposition' => 'attachment',]], $corps['attachments']); return true; })
3. $this->assertSame('POST', $requete->method())
4. $this->assertSame(self::ADRESSE, $requete->url())
5. $this->assertTrue($requete->hasHeader('Api-Token', self::JETON))
6. $this->assertSame(['email' => 'boutique@exemple.test', 'name' => 'Boutique Fictive'], $corps['from'])
7. $this->assertSame([['email' => 'client@exemple.test', 'name' => 'Client Fictif']], $corps['to'])
8. $this->assertSame([['email' => 'comptable@exemple.test']], $corps['cc'])
9. $this->assertSame([['email' => 'archive@exemple.test']], $corps['bcc'])
10. $this->assertSame(['email' => 'reponses@exemple.test', 'name' => 'Boutique Fictive'], $corps['reply_to'])
11. $this->assertSame('Facture FAC-ESSAI-2026-000001 — Boutique Fictive', $corps['subject'])
12. $this->assertStringContainsString('Veuillez trouver ci-joint notre facture.', $corps['html'])
13. $this->assertStringContainsString('Veuillez trouver ci-joint notre facture.', $corps['text'])
14. $this->assertStringNotContainsString('<p>', $corps['text'])
15. $this->assertSame([['content' => base64_encode("%PDF-1.4\ncontenu fictif"), 'filename' => 'facture-FAC-ESSAI-2026-000001.pdf', 'type' => 'application/pdf', 'disposition' => 'attachment',]], $corps['attachments'])
16. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
17. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_refus_de_l_api_leve_une_exception_claire_sans_le_jeton_ni_la_boite`

- **Ligne** : 95
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Emails/EnvoiDesEmailsTest` · `test_nouvel_essai_aux_trois_delais_puis_cause_en_clair`
- **Entrée à créer** : `tests/Feature/Integrations/TransportMailtrapTest` · `test_un_refus_de_l_api_leve_une_exception_claire_sans_le_jeton_ni_la_boite` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : setUp, DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `ADRESSE`, `JETON`, `BOITE`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (9) :

~~~~~
1. $this->fail('Le refus de l\'API devait lever une exception.')
2. $this->assertStringContainsString($attendu, $refus->getMessage())
3. $this->assertSame($statut, $refus->getCode())
4. $this->assertSame($cause, CauseDEchecDEnvoi::de($refus))
5. $this->assertStringNotContainsString(self::JETON, $exception->getMessage()) ⟵ TransportMailtrapTest::assertSecretsAbsents()
6. $this->assertStringNotContainsString(self::BOITE, $exception->getMessage()) ⟵ TransportMailtrapTest::assertSecretsAbsents()
7. $this->assertSecretsAbsents($refus)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_api_injoignable_fait_echouer_l_envoi_sans_l_adresse_de_la_boite`

- **Ligne** : 130
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Emails/EnvoiDesEmailsTest` · `test_domaines_reserves_refuses_en_production`
- **Entrée à créer** : `tests/Feature/Integrations/TransportMailtrapTest` · `test_une_api_injoignable_fait_echouer_l_envoi_sans_l_adresse_de_la_boite` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `ADRESSE`, `JETON`, `BOITE`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (8) :

~~~~~
1. $this->fail('Une API injoignable devait lever une exception.')
2. $this->assertSame(CauseDEchecDEnvoi::Indisponible, CauseDEchecDEnvoi::de($refus))
3. $this->assertSame('La boîte de test de Mailtrap n\'a pas répondu dans le délai de 10 secondes (MAIL_TIMEOUT), ou ne se joint pas : vérifiez l\'accès à sandbox.api.mailtrap.io, puis réessayez. L\'e-mail n\'est pas parti.', $refus->getMessage())
4. $this->assertStringNotContainsString(self::JETON, $exception->getMessage()) ⟵ TransportMailtrapTest::assertSecretsAbsents()
5. $this->assertStringNotContainsString(self::BOITE, $exception->getMessage()) ⟵ TransportMailtrapTest::assertSecretsAbsents()
6. $this->assertSecretsAbsents($refus)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_sans_jeton_ni_boite_rien_ne_part_et_l_exception_dit_ce_qui_manque`

- **Ligne** : 148
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Emails/EnvoiDesEmailsTest` · `test_e_mail_demande_ne_part_que_si_le_droit_reste`
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `JETON`, `BOITE`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (5) :

~~~~~
1. $this->expectException(RefusDeMailtrap::class)
2. $this->expectExceptionMessage('Le transport « mailtrap » demande MAILTRAP_API_TOKEN et MAILTRAP_INBOX_ID dans le fichier .env (voir config/services.php) : l\'e-mail n\'est pas parti.')
3. Http::assertNothingSent()
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
