# `tests/Feature/Fichiers/ClamAvTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (5)
- **Objet** : Fichiers reçus et PDF produits par PILIQI.
- **Tests** : 5 ; **assertions** (développées dans les aides) : 24 ; sorts : adapter 1, garder 4

## `test_le_contenu_part_en_morceaux_par_instream_et_une_reponse_ok_le_dit_sain`

- **Ligne** : 23
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Fichiers/FichiersRecusTest` · `test_type_lu_dans_le_contenu_et_nom_reecrit`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertSame(['unix:///clamd-des-tests.ctl', 5], [$adresse, $delai]) ⟵ ClamAvTest::clamAv()
2. $this->assertTrue($resultat->estSain())
3. $this->assertSame("zINSTREAM\0".pack('N', 65536).str_repeat('a', 65536).pack('N', 3).'fin'.pack('N', 0), $this->envoye())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_menace_trouvee_porte_son_nom`

- **Ligne** : 33
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Fichiers/FichiersRecusTest` · `test_type_lu_dans_le_contenu_et_nom_reecrit`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertSame(['unix:///clamd-des-tests.ctl', 5], [$adresse, $delai]) ⟵ ClamAvTest::clamAv()
2. $this->assertSame('Win.Test.EICAR_HDB-1', $resultat->menace)
3. $this->assertFalse($resultat->estSain())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_erreur_de_clamd_ou_aucune_reponse_le_tient_pour_injoignable`

- **Ligne** : 41
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Fichiers/FichiersRecusTest` · `test_type_lu_dans_le_contenu_et_nom_reecrit`
- **Entrée à créer** : `tests/Feature/Fichiers/ClamAvTest` · `test_une_erreur_de_clamd_ou_aucune_reponse_le_tient_pour_injoignable` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertSame(['unix:///clamd-des-tests.ctl', 5], [$adresse, $delai]) ⟵ ClamAvTest::clamAv()
2. $this->fail('Une réponse qui n\'est pas un verdict ne juge pas le fichier.')
3. $this->assertStringStartsWith('L\'antivirus ne répond pas', $injoignable->getMessage())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_clamd_injoignable_le_dit`

- **Ligne** : 53
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Fichiers/FichiersRecusTest` · `test_antivirus_au_depot_et_au_telechargement`
- **Entrée à créer** : `tests/Feature/Fichiers/ClamAvTest` · `test_un_clamd_injoignable_le_dit` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new ClamAv('unix:///chemin/qui/n/existe/pas.ctl', 1))`.
- **Ce qui change** :
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (4) :

~~~~~
1. $this->expectException(AntivirusInjoignableException::class)
2. $this->expectExceptionMessage('clamd est injoignable à unix:///chemin/qui/n/existe/pas.ctl')
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_description_est_la_version_de_clamd`

- **Ligne** : 61
- **Sort** : garder
- **Module** : 1
- **Clé** : `tests/Feature/Fichiers/FichiersRecusTest` · `test_type_lu_dans_le_contenu_et_nom_reecrit`
- **Entrée à créer** : `tests/Feature/Fichiers/ClamAvTest` · `test_la_description_est_la_version_de_clamd` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertSame('ClamAV 1.4.3/27800/Tue Nov 10 09:00:00 2026', $this->clamAv("ClamAV 1.4.3/27800/Tue Nov 10 09:00:00 2026\0")->description())
2. $this->assertSame(['unix:///clamd-des-tests.ctl', 5], [$adresse, $delai]) ⟵ ClamAvTest::clamAv()
3. $this->assertSame("zVERSION\0", $this->envoye())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
