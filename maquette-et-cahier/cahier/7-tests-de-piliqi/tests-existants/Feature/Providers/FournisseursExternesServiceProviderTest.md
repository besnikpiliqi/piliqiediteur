# `tests/Feature/Providers/FournisseursExternesServiceProviderTest.php`

- **Sort du fichier** : garder
- **Module** : tests généraux (4)
- **Objet** : Câblage, qualité, recherche et styles communs.
- **Tests** : 4 ; **assertions** (développées dans les aides) : 23 ; sorts : garder 4

## `test_aucun_pilote_factice_n_est_accepte_en_production`

- **Ligne** : 34
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Feature/Protections/DiagnosticDeProductionTest` · `test_configuration_dangereuse_refusee`
- **Entrée à créer** : `tests/Feature/Providers/FournisseursExternesServiceProviderTest` · `test_aucun_pilote_factice_n_est_accepte_en_production` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new SiteDePiliqiServiceProvider($this->app))`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertThrows(fn () => (new SiteDePiliqiServiceProvider($this->app))->boot(), RuntimeException::class, "Le fournisseur factice de « {$service} » (pilote {$pilote}) ne sert jamais en production.")
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_chaque_fournisseur_suit_son_pilote_et_un_pilote_inconnu_est_refuse`

- **Ligne** : 58
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Feature/Protections/DiagnosticDeProductionTest` · `test_configuration_dangereuse_refusee`
- **Entrée à créer** : `tests/Feature/Providers/FournisseursExternesServiceProviderTest` · `test_chaque_fournisseur_suit_son_pilote_et_un_pilote_inconnu_est_refuse` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertInstanceOf(InseeSirene::class, $this->app->make(RepertoireSirene::class))
2. $this->assertInstanceOf(InpiRne::class, $this->app->make(RegistreNationalDesEntreprises::class))
3. $this->assertThrows(fn () => $this->app->make(RepertoireSirene::class), RuntimeException::class, 'Pilote inconnu pour sirene : « annuaire » (insee ou faux).')
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_plateforme_agreee_suit_son_pilote`

- **Ligne** : 77
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Feature/Protections/DiagnosticDeProductionTest` · `test_configuration_dangereuse_refusee`
- **Entrée à créer** : `tests/Feature/Providers/FournisseursExternesServiceProviderTest` · `test_la_plateforme_agreee_suit_son_pilote` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertInstanceOf(FakePdpGateway::class, $this->app->make(PdpGatewayInterface::class))
2. $this->assertSame($this->app->make(PdpGatewayInterface::class), $this->app->make(PdpGatewayInterface::class))
3. $this->assertThrows(fn () => $this->app->make(PdpGatewayInterface::class), RuntimeException::class, 'Pilote inconnu pour pdp : « superpdp » (faux).')
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_vies_suit_son_pilote_et_le_faux_ne_joint_jamais_l_exterieur`

- **Ligne** : 94
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Feature/Protections/DiagnosticDeProductionTest` · `test_configuration_dangereuse_refusee`
- **Entrée à créer** : `tests/Feature/Providers/FournisseursExternesServiceProviderTest` · `test_vies_suit_son_pilote_et_le_faux_ne_joint_jamais_l_exterieur` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (10) :

~~~~~
1. $this->assertInstanceOf(ClientVies::class, $this->app->make(ServiceVies::class))
2. $this->assertInstanceOf(FauxVies::class, $vies)
3. $this->assertTrue($resultat->valide)
4. $this->assertNull($resultat->nom)
5. $this->assertSame(FauxVies::IDENTIFIANT_DE_CONSULTATION, $resultat->identifiantConsultation)
6. Http::assertNothingSent()
7. $this->assertThrows(fn () => $vies->verifier('CH123456789', null), InvalidArgumentException::class, 'VIES ne vérifie que les n° de TVA de l\'Union européenne et d\'Irlande du Nord.')
8. $this->assertThrows(fn () => $this->app->make(ServiceVies::class), RuntimeException::class, 'Pilote inconnu pour vies : « ec » (reel ou faux).')
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
