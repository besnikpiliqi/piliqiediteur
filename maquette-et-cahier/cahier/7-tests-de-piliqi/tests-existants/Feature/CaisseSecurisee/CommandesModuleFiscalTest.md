# `tests/Feature/CaisseSecurisee/CommandesModuleFiscalTest.php`

- **Sort du fichier** : garder
- **Module** : 6 (15)
- **Objet** : Caisse sécurisée : registre, signature, JET, intégrité.
- **Tests** : 15 ; **assertions** (développées dans les aides) : 99 ; sorts : garder 15

## `test_le_diagnostic_signale_une_verification_de_l_isolation_sans_reussite_depuis_plus_de_36_heures`

- **Ligne** : 53
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; horloge : `$this->travelTo(self::aParis('2026-11-15 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `Artisan::call('caisse:diagnostiquer')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (9) :

~~~~~
1. $this->assertSame(0, $code, $sortie)
2. $this->assertMatchesRegularExpression("/\\| Vérification de l'isolation +\\| OK +\\| dernière vérification sans problème le 13\\/11\\/2026 à 22:01 \\(heure de Paris\\)/u", $sortie)
3. $this->assertSame(1, Artisan::call('caisse:diagnostiquer'))
4. $this->assertMatchesRegularExpression("/\\| Vérification de l'isolation +\\| ÉCHEC +\\| La vérification de l'isolation n'a pas réussi depuis plus de 36 heures \\(dernière vérification sans problème le 13\\/11\\/2026 à 21:59 \\(heure de Paris\\)\\)/u", $sortie)
5. $this->assertStringContainsString('Caisse sécurisée non opérationnelle : 1 contrôle(s) en échec.', $sortie)
6. $this->assertSame(1, Artisan::call('caisse:diagnostiquer'))
7. $this->assertStringContainsString("Aucune vérification de l'isolation n'a réussi ici, ou le cache de l'application a été vidé depuis : lancez php artisan app:verifier-isolation", Artisan::output())
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_generer_cle_epingle_la_cle_publique_et_affiche_une_seule_fois_la_cle_privee`

- **Ligne** : 94
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Artisan::call('caisse:generer-cle')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (11) :

~~~~~
1. $this->assertSame(0, $code)
2. $this->assertCount(1, $fichiers)
3. $this->assertSame($cleId.'.pem', $fichiers[0]->getFilename())
4. $this->assertStringStartsWith('-----BEGIN PUBLIC KEY-----', $clePublique)
5. $this->assertStringNotContainsString('PRIVATE', $clePublique)
6. $this->assertStringContainsString("Empreinte (cle_id) : {$cleId}", $sortie)
7. $this->assertSame(1, preg_match('/^CAISSE_SECURISEE_CLE_PRIVEE=(\S+)\r?$/m', $sortie, $ligne), 'La sortie doit afficher la clé privée sur sa propre ligne.') ⟵ CommandesModuleFiscalTest::clePriveeAffichee()
8. $this->assertSame($cleId, $signataire->cleId())
9. $this->assertSame(1, openssl_verify('contenu signé', base64_decode(strtr($signature, '-_', '+/')), $clePublique, OPENSSL_ALGO_SHA256))
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_cle_privee_se_lit_dans_une_sortie_aux_fins_de_ligne_de_windows`

- **Ligne** : 139
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Artisan::call('caisse:generer-cle')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertSame(0, Artisan::call('caisse:generer-cle'))
2. $this->assertSame(1, preg_match('/^CAISSE_SECURISEE_CLE_PRIVEE=(\S+)\r?$/m', $sortie, $ligne), 'La sortie doit afficher la clé privée sur sa propre ligne.') ⟵ CommandesModuleFiscalTest::clePriveeAffichee()
3. $this->assertTrue($signataire->verifier('contenu signé', $signataire->signer('contenu signé'), $this->cleIdDe($clePublique->getContents())))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_diagnostic_controle_l_horloge_du_serveur_sur_celle_du_serveur_de_base`

- **Ligne** : 165
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; aides : `poserLHorlogeDuSysteme()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Artisan::call('caisse:diagnostiquer')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (8) :

~~~~~
1. $this->assertSame(0, Artisan::call('caisse:diagnostiquer'))
2. $this->assertMatchesRegularExpression('/\| Horloge du serveur +\| OK +\| écart de -?0,0\d\d s avec le serveur de base/u', Artisan::output())
3. $this->assertSame(1, Artisan::call('caisse:diagnostiquer'))
4. $this->assertMatchesRegularExpression("/\\| Horloge du serveur +\\| ÉCHEC +\\| L'horloge de ce serveur s'écarte de (1,9\\d\\d|2,0\\d\\d) s de celle du serveur de base/u", $sortie)
5. $this->assertStringContainsString("Synchronisez l'horloge de chaque machine qui écrit au registre fiscal (serveur web, travailleurs des files, planificateur) par NTP", $sortie)
6. $this->assertStringContainsString('Caisse sécurisée non opérationnelle : 1 contrôle(s) en échec.', $sortie)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_diagnostiquer_reussit_quand_la_cle_de_signature_est_epinglee`

- **Ligne** : 196
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->artisan('caisse:diagnostiquer')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (8) :

~~~~~
1. ->expectsOutputToContain('clé d\'essai générée et exportée, puis jetée')
2. ->expectsOutputToContain("cle_id {$cleId}, signature ES256 vérifiée avec la clé épinglée")
3. ->expectsOutputToContain('clé (JOURNAL_AUDIT_CLE) et identifiant (JOURNAL_AUDIT_CLE_ID) configurés, valeurs non affichées')
4. ->expectsOutputToContain(ModuleFiscal::VERSION)
5. ->expectsOutputToContain('Caisse sécurisée opérationnelle.')
6. ->assertSuccessful()
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_diagnostic_controle_gd_qpdf_et_l_antivirus`

- **Ligne** : 215
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->artisan('caisse:diagnostiquer')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. ->expectsOutputToContain('version '.phpversion('gd'))
2. ->expectsOutputToContain('qpdf version')
3. ->expectsOutputToContain('antivirus factice, qui ne reconnaît que le fichier de test EICAR, fichier de test EICAR reconnu (Eicar-Test-Signature)')
4. ->assertSuccessful()
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_diagnostic_echoue_avec_l_antivirus_factice_en_production_ou_sans_qpdf`

- **Ligne** : 229
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->artisan('caisse:diagnostiquer')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. ->expectsOutputToContain('L\'antivirus factice (ANTIVIRUS_PILOTE=factice) ne sert jamais en production')
2. ->expectsOutputToContain('qpdf ne se lance pas (/chemin/qui/n/existe/pas/qpdf)')
3. ->expectsOutputToContain('Caisse sécurisée non opérationnelle')
4. ->assertFailed()
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_diagnostic_exige_qpdf_11_ou_plus`

- **Ligne** : 247
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->artisan('caisse:diagnostiquer')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. $this->assertSame([false, false, true, true, false], array_map(AnalyseurDePdf::versionAdmise(...), ['qpdf version 10.1.0', 'qpdf version 9.1.1', 'qpdf version 11.0.0', "qpdf version 12.2.0\nRun qpdf --copyright", 'PHP 8.3.6 (cli)']),)
2. ->expectsOutputToContain('l\'analyse des PDF demande qpdf 11 ou plus')
3. ->expectsOutputToContain('Caisse sécurisée non opérationnelle : 1 contrôle(s) en échec.')
4. ->assertFailed()
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_diagnostic_lit_la_version_de_qpdf_sans_le_retour_chariot_de_windows`

- **Ligne** : 270
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Artisan::call('caisse:diagnostiquer')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (8) :

~~~~~
1. $this->assertSame('qpdf version 12.2.0', AnalyseurDePdf::premiereLigne($sortieDeWindows))
2. $this->assertTrue(AnalyseurDePdf::versionAdmise($sortieDeWindows))
3. $this->assertIsString($qpdfDeWindows)
4. $this->assertSame(0, $code, $sortie)
5. $this->assertMatchesRegularExpression('/\| Analyseur des PDF \(qpdf\) +\| OK +\| qpdf version 12\.2\.0 +\|/u', $sortie)
6. $this->assertStringNotContainsString("\r", $sortie)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_diagnostiquer_dit_les_erreurs_d_openssl_quand_il_ne_trouve_pas_son_fichier_de_configuration`

- **Ligne** : 301
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `->run([PHP_BINARY, 'artisan', 'caisse:diagnostiquer'])`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertFileDoesNotExist($configurationAbsente)
2. $this->assertSame(1, $diagnostic->exitCode())
3. $this->assertMatchesRegularExpression("/\\| Génération d'une clé P-256 +\\| ÉCHEC +\\| OpenSSL n'a pas pu générer de clé ECDSA P-256\\. Erreurs d'OpenSSL : error:/u", $diagnostic->output())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_diagnostiquer_signale_une_cle_du_journal_d_audit_inutilisable_sans_afficher_aucune_valeur`

- **Ligne** : 334
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp, DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->artisan('caisse:diagnostiquer')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $diagnostic->expectsOutputToContain('La clé du journal d\'audit (JOURNAL_AUDIT_CLE, au moins 32 octets aléatoires en base64) ou son identifiant (JOURNAL_AUDIT_CLE_ID) est absent ou invalide : aucune action auditée ne s\'enregistre, confirmation d\'une inscription comprise. Générez une clé par php -r "echo base64_encode(random_bytes(32)), PHP_EOL;", placez-la dans JOURNAL_AUDIT_CLE et donnez-lui un identifiant de votre choix dans JOURNAL_AUDIT_CLE_ID.')
2. ->expectsOutputToContain('Caisse sécurisée non opérationnelle : 1 contrôle(s) en échec.')
3. ->assertFailed()
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_diagnostiquer_echoue_quand_la_cle_privee_est_absente`

- **Ligne** : 348
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->artisan('caisse:diagnostiquer')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. ->expectsOutputToContain('la clé privée de signature (CAISSE_SECURISEE_CLE_PRIVEE) est absente')
2. ->expectsOutputToContain('Caisse sécurisée non opérationnelle : 1 contrôle(s) en échec.')
3. ->assertFailed()
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_diagnostiquer_echoue_quand_aucune_cle_n_est_epinglee`

- **Ligne** : 358
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->artisan('caisse:diagnostiquer')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. ->expectsOutputToContain('Aucune clé publique épinglée dans /srv/piliqi/resources/caisse-securisee/cles.')
2. ->expectsOutputToContain("n'est pas épinglée")
3. ->expectsOutputToContain('Caisse sécurisée non opérationnelle : 2 contrôle(s) en échec.')
4. ->assertFailed()
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_diagnostiquer_echoue_quand_le_fuseau_par_defaut_de_la_base_n_est_pas_utc`

- **Ligne** : 384
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::selectOne('show timezone')` ; `$this->artisan('caisse:diagnostiquer')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. $this->assertSame('UTC', DB::selectOne('show timezone')->TimeZone)
2. ->expectsOutputToContain('est « '.Calendrier::deParis()->fuseau().' », et non UTC : les options de la connexion le fixent')
3. ->expectsOutputToContain('Caisse sécurisée non opérationnelle : 1 contrôle(s) en échec.')
4. ->assertFailed()
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_diagnostiquer_echoue_quand_le_fuseau_de_l_application_n_est_pas_utc`

- **Ligne** : 405
- **Sort** : garder
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->artisan('caisse:diagnostiquer')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. ->expectsOutputToContain("Le fuseau de l'application doit être UTC")
2. ->expectsOutputToContain('Caisse sécurisée non opérationnelle : 1 contrôle(s) en échec.')
3. ->assertFailed()
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
