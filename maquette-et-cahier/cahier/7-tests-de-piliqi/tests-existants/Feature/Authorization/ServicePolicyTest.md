# `tests/Feature/Authorization/ServicePolicyTest.php`

- **Sort du fichier** : adapter
- **Module** : 4 (3)
- **Objet** : Autorisations du catalogue (clients, fournisseurs, services).
- **Tests** : 3 ; **assertions** (développées dans les aides) : 20 ; sorts : adapter 2, garder 1

## `test_chaque_role_voit_les_services_et_seuls_les_gestionnaires_les_modifient`

- **Ligne** : 40
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : DataProvider ; fabriques : `Service` ; aides : `creerMagasin()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->creerMagasin()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ServicePolicyTest::creerMagasin() → TestCase::ouvrirUneSociete()
2. $this->assertTrue($membre->can('viewAny', Service::class))
3. $this->assertTrue($membre->can('view', $service))
4. $this->assertSame($gereLeCatalogue, $membre->can('create', Service::class))
5. $this->assertSame($gereLeCatalogue, $membre->can('update', $service))
6. $this->assertFalse($membre->can('delete', $service))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_proprietaire_cree_et_modifie_mais_ne_supprime_jamais_un_service`

- **Ligne** : 55
- **Sort** : garder
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `User`, `Service` ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertTrue($proprietaire->can('create', Service::class))
3. $this->assertTrue($proprietaire->can('update', $service))
4. $this->assertFalse($proprietaire->can('delete', $service))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_service_d_un_autre_magasin_reste_refuse_meme_avec_la_permission`

- **Ligne** : 66
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : fabriques : `User`, `Service` ; aides : `ouvrirUneSociete()`, `creerMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->creerMagasin()` ; `app(TenantContext::class)` ; `->set($magasin)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ServicePolicyTest::creerMagasin() → TestCase::ouvrirUneSociete()
3. $this->assertFalse($proprietaire->can('view', $serviceAutreMagasin))
4. $this->assertFalse($proprietaire->can('update', $serviceAutreMagasin))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
