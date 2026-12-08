# `tests/Unit/ErreursOpenSslTest.php`

- **Sort du fichier** : garder
- **Module** : 1 (3)
- **Objet** : Erreurs d'OpenSSL des clés de signature (journal et registre signés).
- **Tests** : 3 ; **assertions** (développées dans les aides) : 18 ; sorts : garder 3

## `test_le_detail_ne_rend_que_les_erreurs_de_l_operation_chacune_une_fois`

- **Ligne** : 33
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Audit/ChaineDuJournalTest` · `test_empreinte_avec_la_cle_de_production_et_son_identifiant`
- **Entrée à créer** : `tests/Unit/ErreursOpenSslTest` · `test_le_detail_ne_rend_que_les_erreurs_de_l_operation_chacune_une_fois` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (13) :

~~~~~
1. $this->assertFileDoesNotExist(self::CONFIGURATION_ABSENTE) ⟵ ErreursOpenSslTest::genererSansConfiguration()
2. $this->assertFalse(openssl_pkey_new(['private_key_type' => OPENSSL_KEYTYPE_EC, 'curve_name' => 'prime256v1', 'config' => self::CONFIGURATION_ABSENTE])) ⟵ ErreursOpenSslTest::genererSansConfiguration()
3. $this->assertFileDoesNotExist(self::CONFIGURATION_ABSENTE) ⟵ ErreursOpenSslTest::genererSansConfiguration()
4. $this->assertFalse(openssl_pkey_new(['private_key_type' => OPENSSL_KEYTYPE_EC, 'curve_name' => 'prime256v1', 'config' => self::CONFIGURATION_ABSENTE])) ⟵ ErreursOpenSslTest::genererSansConfiguration()
5. $this->assertFileDoesNotExist(self::CONFIGURATION_ABSENTE) ⟵ ErreursOpenSslTest::genererSansConfiguration()
6. $this->assertFalse(openssl_pkey_new(['private_key_type' => OPENSSL_KEYTYPE_EC, 'curve_name' => 'prime256v1', 'config' => self::CONFIGURATION_ABSENTE])) ⟵ ErreursOpenSslTest::genererSansConfiguration()
7. $this->assertIsString($erreurPrecedente)
8. $this->assertStringStartsWith('Erreurs d\'OpenSSL : error:', $detail)
9. $this->assertStringEndsWith('.', $detail)
10. $this->assertStringNotContainsString($erreurPrecedente, $detail)
11. $this->assertSame($detailDUnEchec, $detail)
12. $this->assertStringNotContainsString('OPENSSL_CONF', $detail)
13. $this->assertFalse(openssl_error_string())
~~~~~

## `test_sous_windows_le_detail_dit_de_regler_openssl_conf_sur_le_fichier_openssl_cnf_de_php`

- **Ligne** : 56
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Audit/ChaineDuJournalTest` · `test_empreinte_avec_la_cle_de_production_et_son_identifiant`
- **Entrée à créer** : `tests/Unit/ErreursOpenSslTest` · `test_sous_windows_le_detail_dit_de_regler_openssl_conf_sur_le_fichier_openssl_cnf_de_php` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertFileDoesNotExist(self::CONFIGURATION_ABSENTE) ⟵ ErreursOpenSslTest::genererSansConfiguration()
2. $this->assertFalse(openssl_pkey_new(['private_key_type' => OPENSSL_KEYTYPE_EC, 'curve_name' => 'prime256v1', 'config' => self::CONFIGURATION_ABSENTE])) ⟵ ErreursOpenSslTest::genererSansConfiguration()
3. $this->assertStringStartsWith('Erreurs d\'OpenSSL : error:', $detail)
4. $this->assertStringEndsWith('. Sous Windows, PHP ne trouve pas le fichier openssl.cnf tant que la variable d\'environnement OPENSSL_CONF ne le désigne pas : ' .'réglez-la sur le fichier openssl.cnf de PHP, extras\\ssl\\openssl.cnf dans le dossier de PHP (dans une invite de commandes : setx OPENSSL_CONF "<dossier de PHP>\\extras\\ssl\\openssl.cnf"), ' .'puis fermez et rouvrez le terminal et l\'éditeur de code qui l\'ouvre, qui ne voient la variable qu\'à leur lancement. ' .'Si le programme qui sert l\'application tourne comme service Windows, réglez-la pour tout le système (setx /M OPENSSL_CONF "<dossier de PHP>\\extras\\ssl\\openssl.cnf", dans une invite de commandes lancée en administrateur), puis redémarrez Windows : un service du compte Système local ne voit ni une variable d\'utilisateur ni une variable du système réglée après le démarrage. ' .'Relancez ensuite php artisan caisse:diagnostiquer.', $detail)
~~~~~

## `test_sans_erreur_d_openssl_le_detail_le_dit`

- **Ligne** : 71
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/CaisseSecurisee/RegistreSigneTest` · `test_signature_du_registre_avec_la_cle_de_production`
- **Entrée à créer** : `tests/Unit/ErreursOpenSslTest` · `test_sans_erreur_d_openssl_le_detail_le_dit` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->assertSame('OpenSSL n\'a laissé aucun message d\'erreur.', $detail)
~~~~~
