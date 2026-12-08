# `tests/Feature/EnTetesDeSecuriteTest.php`

- **Sort du fichier** : adapter
- **Module** : tests généraux (4)
- **Objet** : Outillage et protections communs.
- **Tests** : 4 ; **assertions** (développées dans les aides) : 35 ; sorts : adapter 1, garder 3

## `test_chaque_reponse_porte_les_en_tetes_de_securite`

- **Ligne** : 40
- **Sort** : adapter
- **Module** : tests généraux
- **Clé** : `tests/Feature/Socle/PolitiqueDeContenuTest` · `test_en_tetes_de_chaque_page`
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->getJson($adresse)` ; `$this->get($adresse)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $reponse->assertStatus($statut)
2. $reponse->assertHeader('Content-Security-Policy', AjouterLesEnTetesDeSecurite::POLITIQUE_DE_CONTENU) ⟵ EnTetesDeSecuriteTest::verifierLesEnTetes()
3. $reponse->assertHeader('X-Content-Type-Options', 'nosniff') ⟵ EnTetesDeSecuriteTest::verifierLesEnTetes()
4. $reponse->assertHeader('X-Frame-Options', 'DENY') ⟵ EnTetesDeSecuriteTest::verifierLesEnTetes()
5. $reponse->assertHeader('Permissions-Policy', AjouterLesEnTetesDeSecurite::POLITIQUE_DES_FONCTIONS) ⟵ EnTetesDeSecuriteTest::verifierLesEnTetes()
6. $reponse->assertHeader('Cross-Origin-Opener-Policy', 'same-origin') ⟵ EnTetesDeSecuriteTest::verifierLesEnTetes()
7. $reponse->assertHeader('Referrer-Policy', 'same-origin') ⟵ EnTetesDeSecuriteTest::verifierLesEnTetes()
8. $reponse->assertHeaderMissing('Strict-Transport-Security')
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_politique_de_contenu_ne_permet_aucune_source_tierce_ni_objet_ni_cadre`

- **Ligne** : 49
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Feature/Socle/PolitiqueDeContenuTest` · `test_en_tetes_de_chaque_page`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (11) :

~~~~~
1. $this->assertSame(["'self'"], $directives['default-src'])
2. $this->assertSame(["'none'"], $directives['object-src'])
3. $this->assertSame(["'self'"], $directives['base-uri'])
4. $this->assertSame(["'self'"], $directives['form-action'])
5. $this->assertSame(["'none'"], $directives['frame-ancestors'])
6. $this->assertSame(["'self'"], $directives['connect-src'])
7. $this->assertSame(["'self'"], $directives['font-src'])
8. $this->assertSame(["'self'", 'blob:'], $directives['worker-src'])
9. $this->assertContains($source, ["'self'", "'none'", "'unsafe-inline'", "'unsafe-eval'", 'data:', 'blob:'], "{$nom} ne nomme que PILIQI : {$source}")
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_en_production_le_transport_strict_s_ajoute`

- **Ligne** : 74
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Feature/Socle/PolitiqueDeContenuTest` · `test_en_tetes_de_chaque_page`
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->get('/app/login')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (10) :

~~~~~
1. $reponse->assertOk()
2. ->assertHeader('Strict-Transport-Security', 'max-age=31536000; includeSubDomains')
3. $reponse->assertHeader('Content-Security-Policy', AjouterLesEnTetesDeSecurite::POLITIQUE_DE_CONTENU) ⟵ EnTetesDeSecuriteTest::verifierLesEnTetes()
4. $reponse->assertHeader('X-Content-Type-Options', 'nosniff') ⟵ EnTetesDeSecuriteTest::verifierLesEnTetes()
5. $reponse->assertHeader('X-Frame-Options', 'DENY') ⟵ EnTetesDeSecuriteTest::verifierLesEnTetes()
6. $reponse->assertHeader('Permissions-Policy', AjouterLesEnTetesDeSecurite::POLITIQUE_DES_FONCTIONS) ⟵ EnTetesDeSecuriteTest::verifierLesEnTetes()
7. $reponse->assertHeader('Cross-Origin-Opener-Policy', 'same-origin') ⟵ EnTetesDeSecuriteTest::verifierLesEnTetes()
8. $reponse->assertHeader('Referrer-Policy', 'same-origin') ⟵ EnTetesDeSecuriteTest::verifierLesEnTetes()
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_en_tete_deja_pose_par_la_reponse_est_garde`

- **Ligne** : 89
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Feature/Socle/PolitiqueDeContenuTest` · `test_en_tetes_de_chaque_page`
- **Entrée à créer** : `tests/Feature/EnTetesDeSecuriteTest` · `test_un_en_tete_deja_pose_par_la_reponse_est_garde` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->get('/inscription/'.str_repeat('a', 64))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $reponse->assertHeader('Referrer-Policy', 'no-referrer')
2. $reponse->assertHeader('Content-Security-Policy', AjouterLesEnTetesDeSecurite::POLITIQUE_DE_CONTENU)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
